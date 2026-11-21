"""Native replay must teach useful tool use without teaching spam."""

import copy
import json

from src.tool_replay import replay_tool_events_as_native


def _event(tool, command, *, round=1, output="ok", exit_code=0):
    return {
        "round": round,
        "tool": tool,
        "command": command,
        "output": output,
        "exit_code": exit_code,
    }


def _assistant(events, *, content="final answer", round_texts=None):
    metadata = {"tool_events": events}
    if round_texts is not None:
        metadata["round_texts"] = round_texts
    return {"role": "assistant", "content": content, "metadata": metadata}


def _tool_messages(messages):
    return [m for m in messages if m.get("role") == "assistant" and m.get("tool_calls")]


def test_replay_preserves_round_boundaries_and_round_text():
    messages = [
        {"role": "user", "content": "inspect"},
        _assistant(
            [
                _event("read_file", '{"path":"a.py"}', output="A"),
                _event("read_file", '{"path":"b.py"}', output="B"),
                _event("bash", "git status --short", round=2, output="clean"),
            ],
            round_texts=["first pass", "second pass", "final answer"],
        ),
    ]

    assert replay_tool_events_as_native(messages) == 1
    native = _tool_messages(messages)
    assert [len(m["tool_calls"]) for m in native] == [2, 1]
    assert [m["content"] for m in native] == ["first pass", "second pass"]
    assert messages[-1] == {"role": "assistant", "content": "final answer"}
    assert [m["role"] for m in messages].count("tool") == 3


def test_replay_filters_disabled_datetime_and_malformed_calls_but_keeps_errors(monkeypatch):
    monkeypatch.setattr(
        "src.settings.get_setting",
        lambda key, default=None: ["get_workspace"] if key == "disabled_tools" else default,
    )
    messages = [_assistant([
        _event("get_workspace", ""),
        _event("get_current_datetime", ""),
        _event("manage_settings", '{"action":"get","key":"__error__"}', exit_code=1),
        _event("read_file", '{"path":"keep.py"}', output="source"),
        _event("bash", "pytest -q", output="1 failed", exit_code=1),
    ])]

    assert replay_tool_events_as_native(messages) == 1
    calls = _tool_messages(messages)[0]["tool_calls"]
    assert [c["function"]["name"] for c in calls] == ["read_file", "bash"]
    results = [m for m in messages if m.get("role") == "tool"]
    assert "[exit_code: 1]" in results[-1]["content"]


def test_legitimate_parallel_reads_are_not_capped_per_round():
    paths = ["alpha", "beta", "gamma", "delta", "epsilon", "zeta"]
    messages = [_assistant([
        _event("read_file", json.dumps({"path": f"{name}.py"}), output=name)
        for name in paths
    ])]

    replay_tool_events_as_native(messages)
    calls = _tool_messages(messages)[0]["tool_calls"]
    assert len(calls) == len(paths)
    assert {json.loads(c["function"]["arguments"])["path"] for c in calls} == {
        f"{name}.py" for name in paths
    }


def test_obvious_git_spam_collapses_but_mutation_and_unique_read_survive():
    events = [
        _event("bash", f"cd /repo && git diff --shortstat HEAD~{i} -- file.py", output=f"diff {i}")
        for i in range(6)
    ]
    events.extend([
        _event("apply_patch", '{"patch":"update file.py"}', output="applied"),
        _event("read_file", '{"path":"other.py"}', output="other"),
    ])
    messages = [_assistant(events)]

    replay_tool_events_as_native(messages)
    calls = _tool_messages(messages)[0]["tool_calls"]
    bash_args = [
        json.loads(c["function"]["arguments"])["command"]
        for c in calls if c["function"]["name"] == "bash"
    ]
    assert len(bash_args) == 2
    assert "HEAD~0" in bash_args[0]
    assert "HEAD~5" in bash_args[-1]
    assert {c["function"]["name"] for c in calls} == {"bash", "apply_patch", "read_file"}


def test_replay_is_deterministic_and_idempotent():
    original = [_assistant([
        _event("read_file", '{"path":"a.py"}', output="A"),
        _event("bash", "git status --short", round=2, output="clean"),
    ], round_texts=["read", "status", "final answer"])]
    first = copy.deepcopy(original)
    second = copy.deepcopy(original)

    assert replay_tool_events_as_native(first) == 1
    assert replay_tool_events_as_native(second) == 1
    assert first == second
    snapshot = copy.deepcopy(first)
    assert replay_tool_events_as_native(first) == 0
    assert first == snapshot


def test_turn_budget_prioritizes_mutation_and_failure_over_read_spam():
    names = list("abcdefghijklmnopqrst")
    events = [
        _event("read_file", json.dumps({"path": f"file-{name}.py"}), output=name)
        for name in names
    ]
    events.extend([
        _event("edit_file", '{"path":"target.py","old":"a","new":"b"}', output="edited"),
        _event("bash", "pytest -q", output="failed", exit_code=1),
    ])
    messages = [_assistant(events)]

    replay_tool_events_as_native(messages, max_events_per_turn=4)
    calls = _tool_messages(messages)[0]["tool_calls"]
    assert len(calls) == 4
    assert {c["function"]["name"] for c in calls} == {"read_file", "edit_file", "bash"}
    kept_reads = {
        json.loads(c["function"]["arguments"])["path"]
        for c in calls if c["function"]["name"] == "read_file"
    }
    assert kept_reads == {"file-s.py", "file-t.py"}
