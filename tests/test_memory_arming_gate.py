"""Guard for the memory-arming gate.

Mentioning the memory system used to arm manage_memory (memory domain +
keyword fallback), the model called list, and the reply was the entire
memory index — Sir's "mem0ry" bug, seen live on 2026-11-12 when the message
"Also btw the user-memory bit seems...a bit too much" came back as
"Memory: 296 saved entries ...". The gate arms manage_memory only for
actual memory requests.

agent_loop.py cannot be imported in tests (it pulls the whole app stack),
so the helper is extracted by AST and exec'd standalone — same pattern as
test_preemptive_find_guard.py.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

AGENT_LOOP = Path(__file__).resolve().parents[1] / "src" / "agent_loop.py"


def _extract(names: set[str]) -> dict:
    """Exec just the gate helper + its regex from agent_loop.py."""
    source = AGENT_LOOP.read_text(encoding="utf-8")
    tree = ast.parse(source)
    wanted = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in names:
            wanted[node.name] = node
        elif isinstance(node, ast.Assign):
            target = node.targets[0]
            if isinstance(target, ast.Name) and target.id in names:
                wanted[target.id] = node
    missing = names - set(wanted)
    assert not missing, f"gate symbols missing from agent_loop.py: {missing}"
    namespace = {"re": __import__("re")}
    for node in wanted.values():
        exec(compile(ast.get_source_segment(source, node), "<gate>", "exec"), namespace)
    return namespace


@pytest.fixture()
def gate():
    ns = _extract({"_memory_request_shape", "_MEMORY_REQUEST_SHAPE"})
    return ns["_memory_request_shape"]


class TestMetaDiscussionDoesNotArm:
    """The exact shapes that used to trigger the index dump."""

    def test_sirs_live_trigger_message(self, gate):
        # The message that produced "Memory: 296 saved entries ..." as the
        # reply on 2026-11-12. It must NOT arm manage_memory.
        assert gate(
            "Oh btw idk if I mentioned this but I want the full log to include "
            "reasoning too, so we can see *why* it did what it did\r\n"
            "Also btw the user-memory bit seems...a bit too much."
        ) is False

    def test_meta_discussion_of_the_feature(self, gate):
        assert gate("the memory system is buggy") is False
        assert gate("I think the memory feature dumps too much") is False
        assert gate("how does the memory panel work?") is False

    def test_bare_mention(self, gate):
        assert gate("memory") is False
        assert gate("what is a memory") is False


class TestRealRequestsStillArm:
    """Legit memory requests must keep the tool."""

    def test_read_requests(self, gate):
        assert gate("list my memories") is True
        assert gate("show me your memories") is True
        assert gate("search memory for GreenDex") is True
        assert gate("what do you remember about me") is True

    def test_write_requests(self, gate):
        assert gate("remember this: I like engines") is True
        assert gate("add a memory that my favorite car is a DeLorean") is True
        assert gate("delete the memory about the old server") is True

    def test_fix_requests(self, gate):
        assert gate("my memory about X is wrong, fix it") is True


def test_gate_catches_a_regession_to_always_arm():
    """Red proof: if the gate degenerates to always-True (the old behavior),
    the meta-discussion assertions above must fail."""
    ns = _extract({"_memory_request_shape", "_MEMORY_REQUEST_SHAPE"})
    broken = ns["_memory_request_shape"]
    assert broken("the memory system is buggy") is False  # sanity on the real gate
    # Simulate the pre-gate behavior and confirm the test corpus disagrees.
    always_arm = lambda text: True  # noqa: E731
    corpus_meta = ["the memory system is buggy", "the user-memory bit seems...a bit too much."]
    assert any(always_arm(t) != broken(t) for t in corpus_meta)
