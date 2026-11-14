"""Guard for the memory request-shape gate.

Mentioning the memory system used to arm manage_memory (memory domain +
keyword fallback) AND seal a manage_memory list read in the turn contract
(_natural_safe_inventory_operation fired off the weak read verb "see" in
"so we can see *why* it did what it did"). Enabled, the contract's
deterministic terminal rendered the whole memory index as the response —
Sir's "mem0ry" dump, live 2026-11-12 and again 2026-11-14 10:39/10:56.
Disabled, the sealed op voided the contract into the canned refusal
"I can't perform this request with the currently permitted tools
(unavailable: capability:memory, manage_memory). I haven't substituted
another tool."

The gate lives in src/turn_contract.py (memory_request_shape) so the tool
arming (agent_loop) and the required-read parsers (turn_contract) share one
definition. turn_contract imports cleanly in tests (no app stack).
"""

from __future__ import annotations

import pytest

from src.turn_contract import (
    memory_request_shape,
    required_read_operation_for_request,
)

# The exact message that produced the dump (2026-11-12) and the canned
# refusal (2026-11-14, manage_memory disabled).
SIRS_MESSAGE = (
    "Oh btw idk if I mentioned this but I want the full log to include "
    "reasoning too, so we can see *why* it did what it did\r\n"
    "Also btw the user-memory bit seems...a bit too much. "
    "`/run/media/crao/BTnvme/LLM/irisbot/memory/590764218622672909.txt` is "
    "for me, and it logs what I feel is a bit much.\r\n"
    "\"- Sent a sticker/attachment with no text in recent conversation\" is "
    "probably not something that needs to be remembered"
)


class TestMetaDiscussionDoesNotAct:
    """The exact shapes that used to trigger the index dump / refusal."""

    def test_sirs_live_trigger_message(self):
        assert memory_request_shape(SIRS_MESSAGE) is False

    def test_no_sealed_read_operation_for_the_incident(self):
        # The fuzzy inventory parser sealed manage_memory list off "see" +
        # the incidental family noun. It must infer nothing now.
        assert required_read_operation_for_request(SIRS_MESSAGE) is None

    def test_meta_discussion_of_the_feature(self):
        assert memory_request_shape("the memory system is buggy") is False
        assert memory_request_shape("I think the memory feature dumps too much") is False
        assert memory_request_shape("how does the memory panel work?") is False

    def test_bare_mention(self):
        assert memory_request_shape("memory") is False
        assert memory_request_shape("what is a memory") is False


class TestRealRequestsStillWork:
    """Legit memory requests keep the tool AND the sealed read."""

    def test_read_requests_arm(self):
        assert memory_request_shape("list my memories") is True
        assert memory_request_shape("show me your memories") is True
        assert memory_request_shape("search memory for GreenDex") is True
        assert memory_request_shape("what do you remember about me") is True
        # Weak verbs the turn contract's fuzzy parser accepts — now also
        # recognized by the shape gate so legit reads keep working.
        assert memory_request_shape("glance at my memories") is True
        assert memory_request_shape("peek at my memory") is True
        assert memory_request_shape("pull up my memories") is True

    def test_read_requests_still_seal_the_op(self):
        op = required_read_operation_for_request("list my memories")
        assert op is not None and op.tool == "manage_memory"
        op = required_read_operation_for_request("glance at my memories")
        assert op is not None and op.tool == "manage_memory"

    def test_write_requests_arm(self):
        assert memory_request_shape("remember this: I like engines") is True
        assert memory_request_shape("add a memory that my favorite car is a DeLorean") is True
        assert memory_request_shape("delete the memory about the old server") is True

    def test_fix_requests_arm(self):
        assert memory_request_shape("my memory about X is wrong, fix it") is True


def test_gate_catches_a_regression_to_always_arm():
    """Red proof: if the gate degenerates to always-True (the old behavior),
    the meta-discussion assertions above must fail."""
    always_arm = lambda text: True  # noqa: E731
    corpus_meta = ["the memory system is buggy", "the user-memory bit seems...a bit too much."]
    assert any(always_arm(t) != memory_request_shape(t) for t in corpus_meta)
