import json

import pytest

import src.context_compactor as cc


VALID_SUMMARY = """## Conversation Summary
### User Goal
Preserve the active task and the user's constraints.
### What Was Done
- Inspected and changed concrete files.
### Current State
The task remains active with recent messages intact.
### Pending / Next Steps
- Continue from the recorded next action.
### Key Context
- Preserve exact paths, decisions, failures, and tool outcomes.
"""


def _call(call_id, command, tool="bash"):
    return {
        "id": call_id,
        "type": "function",
        "function": {
            "name": tool,
            "arguments": json.dumps({"command": command}),
        },
    }


def _exchange(call_id, command, output="ok", *, tool="bash", prose=""):
    return [
        {
            "role": "assistant",
            "content": prose,
            "tool_calls": [_call(call_id, command, tool)],
        },
        {"role": "tool", "tool_call_id": call_id, "content": output},
    ]


def _patch_runtime(monkeypatch, summary=VALID_SUMMARY, captured=None):
    monkeypatch.setattr(
        cc, "resolve_endpoint", lambda *args, **kwargs: (None, None, None)
    )
    monkeypatch.setattr(cc, "get_context_length", lambda *args: 1000)
    monkeypatch.setattr(cc, "estimate_tokens", lambda messages: 1000)

    async def fake_llm(*args, **kwargs):
        if captured is not None:
            captured.append({"args": args, "kwargs": kwargs})
        return summary

    monkeypatch.setattr(cc, "llm_call_async", fake_llm)


def test_prunes_original_awk_scan_and_preserves_prose_and_mutation():
    messages = []
    for i in range(6):
        start = 2050 + i * 160
        command = (
            "cd /repo && awk 'NR>={start} && NR<={end} && /vision_types/ "
            "{{print NR\": \"$0}}' tests/test_vision.py"
        ).format(start=start, end=start + 40)
        messages += _exchange(
            f"awk-{i}", command, output="",
            prose="Keep this investigative conclusion" if i == 2 else "",
        )
    messages += _exchange(
        "patch-1", "*** Update File: src/example.py", output="applied",
        tool="apply_patch",
    )

    pruned, stats = cc.prune_redundant_tool_noise(messages)
    text = cc._build_convo_text(pruned)

    assert stats == {"pruned_calls": 4, "pruned_results": 4}
    assert "NR>=2050" in text
    assert "NR>=2850" in text
    assert "NR>=2370" not in text
    assert "Keep this investigative conclusion" in text
    assert "ASSISTANT TOOL CALL apply_patch" in text
    assert "*** Update File: src/example.py" in text


def test_exact_duplicate_reads_collapse_but_unsafe_shell_does_not():
    messages = []
    for i in range(3):
        messages += _exchange(f"status-{i}", "cd /repo && git status", output="clean")
    pruned, stats = cc.prune_redundant_tool_noise(messages)
    assert stats["pruned_calls"] == 2
    assert len(pruned) == 2
    assert pruned[0]["tool_calls"][0]["id"] == "status-2"

    unsafe = []
    for i in range(6):
        unsafe += _exchange(
            f"unsafe-{i}", "cd /repo && git status && rm -rf build", output="done"
        )
    unchanged, stats = cc.prune_redundant_tool_noise(unsafe)
    assert stats["pruned_calls"] == 0
    assert unchanged == unsafe
    assert not cc._read_only_shell_for_compaction(
        "cd /repo && awk '{print > \"state.txt\"}' input.txt"
    )
    for command in (
        "git diff --output=state.txt",
        "git branch -d obsolete",
        "sort -o sorted.txt input.txt",
        "find . -fprintf listing.txt '%p\\n'",
        "sed '1w first-line.txt' input.txt",
    ):
        assert not cc._read_only_shell_for_compaction(command)


@pytest.mark.asyncio
async def test_summary_replays_and_prunes_git_spam_before_input_cap(monkeypatch):
    commands = [
        f"cd /repo && git diff --shortstat HEAD~{i} -- chat/example.py"
        for i in range(6)
    ]
    older = [{
        "role": "assistant",
        "content": "Inspecting the diff",
        "metadata": {
            "tool_events": [
                {"tool": "bash", "command": command, "output": "x" * 100000}
                for command in commands
            ],
        },
    }]
    captured = []
    _patch_runtime(monkeypatch, captured=captured)
    # Use a large summarizer window so this isolates replay's former 64k cap,
    # not _build_convo_text's independent whole-input budget.
    monkeypatch.setattr(cc, "get_context_length", lambda *args: 2_000_000)
    result = await cc.generate_compaction_summary(
        older, endpoint_url="http://test", model="test"
    )

    prompt = captured[0]["args"][2][1]["content"]
    assert result.pruned_calls == 4
    assert "ASSISTANT TOOL CALL bash" in prompt
    assert commands[0] in prompt
    assert commands[-1] in prompt
    assert commands[2] not in prompt


@pytest.mark.asyncio
async def test_prior_summary_survives_input_truncation_and_budget_placeholder(monkeypatch):
    marker = "UNIQUE-MIDDLE-STATE-THAT-MUST-SURVIVE"
    prior = {
        "role": "system",
        "content": "[Conversation summary]\n" + "a" * 2000 + marker + "b" * 2000,
        "metadata": {"compacted": True},
    }
    older = [
        {"role": "user" if i % 2 == 0 else "assistant", "content": str(i) * 500}
        for i in range(20)
    ]
    captured = []
    _patch_runtime(monkeypatch, captured=captured)

    result = await cc.generate_compaction_summary(
        older,
        endpoint_url="http://test",
        model="test",
        prior_summaries=[prior],
    )

    system_prompt = captured[0]["args"][2][0]["content"]
    source_prompt = captured[0]["args"][2][1]["content"]
    assert marker in source_prompt
    assert "earliest message(s) omitted" in source_prompt
    assert "{budget}" not in system_prompt
    assert "**Compactions so far:** 2" in system_prompt
    assert captured[0]["kwargs"]["max_tokens"] == 4096
    assert result.budget == 4096


@pytest.mark.asyncio
async def test_percentage_and_mid_message_thresholds_use_whichever_comes_first(monkeypatch):
    messages = [{"role": "system", "content": "prompt"}] + [
        {"role": "user" if i % 2 == 0 else "assistant", "content": f"turn {i}"}
        for i in range(6)
    ]
    monkeypatch.setattr(cc, "get_context_length", lambda *args: 1000)
    monkeypatch.setattr(cc, "estimate_tokens", lambda messages: 900)
    monkeypatch.setattr(cc, "auto_compact_threshold_percent", lambda: 95)

    async def forbidden(*args, **kwargs):
        raise AssertionError("95% threshold must not compact at 90%")

    monkeypatch.setattr(cc, "generate_compaction_summary", forbidden)
    unchanged = await cc.maybe_compact(None, "http://test", "test", messages)
    assert unchanged == (messages, 1000, False)

    monkeypatch.setattr(cc, "auto_compact_threshold_percent", lambda: 85)

    async def fake_summary(*args, **kwargs):
        return cc.CompactionSummaryResult(VALID_SUMMARY, 4096, 100)

    monkeypatch.setattr(cc, "generate_compaction_summary", fake_summary)
    compacted, _, changed = await cc.maybe_compact(
        None, "http://test", "test", messages,
        force_threshold_tokens=600,
    )
    assert changed is True
    assert len(compacted) < len(messages)


@pytest.mark.asyncio
async def test_repeated_auto_compaction_carries_and_replaces_old_summary(monkeypatch):
    previous = {
        "role": "system",
        "content": "[Conversation summary]\nEarlier durable state",
        "metadata": {"compacted": True},
    }
    messages = [{"role": "system", "content": "base prompt"}, previous] + [
        {"role": "user" if i % 2 == 0 else "assistant", "content": f"turn {i}"}
        for i in range(8)
    ]
    monkeypatch.setattr(cc, "get_context_length", lambda *args: 1000)
    monkeypatch.setattr(cc, "estimate_tokens", lambda messages: 900)
    monkeypatch.setattr(cc, "auto_compact_threshold_percent", lambda: 80)
    captured = {}

    async def fake_summary(older, **kwargs):
        captured["prior"] = kwargs["prior_summaries"]
        return cc.CompactionSummaryResult(VALID_SUMMARY, 4096, 100)

    monkeypatch.setattr(cc, "generate_compaction_summary", fake_summary)
    compacted, _, changed = await cc.maybe_compact(None, "http://test", "test", messages)

    summaries = [m for m in compacted if cc._is_compaction_summary_message(m)]
    assert changed is True
    assert captured["prior"] == [previous]
    assert len(summaries) == 1
    assert "Earlier durable state" not in summaries[0]["content"]
    assert "Preserve the active task" in summaries[0]["content"]


@pytest.mark.asyncio
async def test_invalid_raw_tool_dump_is_retried_then_left_uncompacted(monkeypatch):
    messages = [{"role": "system", "content": "prompt"}] + [
        {"role": "user" if i % 2 == 0 else "assistant", "content": f"turn {i}"}
        for i in range(6)
    ]
    monkeypatch.setattr(cc, "get_context_length", lambda *args: 1000)
    monkeypatch.setattr(cc, "estimate_tokens", lambda messages: 900)
    monkeypatch.setattr(cc, "auto_compact_threshold_percent", lambda: 80)
    monkeypatch.setattr(cc, "resolve_endpoint", lambda *args, **kwargs: (None, None, None))
    calls = []

    async def raw_dump(*args, **kwargs):
        calls.append(args[2])
        return "TOOL: raw output\n" * 20

    monkeypatch.setattr(cc, "llm_call_async", raw_dump)
    result = await cc.maybe_compact(None, "http://test", "test", messages)

    assert result == (messages, 1000, False)
    assert len(calls) == 2
    assert "previous answer failed validation" in calls[1][0]["content"]

