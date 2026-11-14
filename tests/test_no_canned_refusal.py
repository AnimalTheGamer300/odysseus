"""Pin the nuke of the canned pre-LLM refusal (2026-11-14, Sir's call).

The turn contract used to void its whole tool surface whenever a required
tool was unavailable, and stream_agent_loop answered FOR the model with
"I can't perform this request with the currently permitted tools
(unavailable: ...)". Live incidents: capability:memory (2026-11-14 morning),
capability:cookbook_admin/ui + list_models/ui_control (2026-11-14 midday).
The LLM sat out its own turn twice. Nuked: the contract degrades (keeps the
surviving surface, drops an unavailable sealed op, records the miss on the
audit) and the model always answers.
"""

from pathlib import Path

AGENT_LOOP = Path(__file__).resolve().parents[1] / "src" / "agent_loop.py"
TURN_CONTRACT = Path(__file__).resolve().parents[1] / "src" / "turn_contract.py"


def test_the_canned_refusal_strings_are_gone():
    agent = AGENT_LOOP.read_text(encoding="utf-8")
    assert "currently permitted tools" not in agent
    assert "haven’t substituted another tool" not in agent
    assert "haven't substituted another tool" not in agent


def test_the_blockers_and_reply_helpers_are_gone():
    agent = AGENT_LOOP.read_text(encoding="utf-8")
    # Pin by definition and call site, not by prose: the nuke comments in
    # agent_loop.py legitimately mention the deleted names when documenting
    # what used to live there.
    assert "def _blocks_before_inference" not in agent
    assert "def _spec_unavailable_reply" not in agent
    assert "_blocks_before_inference(" not in agent
    assert "_spec_unavailable_reply(" not in agent
    assert "The tool needed for this request is unavailable in this chat" not in agent


def test_the_surface_voiding_is_gone():
    tc = TURN_CONTRACT.read_text(encoding="utf-8")
    assert "offered = frozenset()" not in tc


def test_the_degrade_path_is_in_place():
    tc = TURN_CONTRACT.read_text(encoding="utf-8")
    assert "degrading not voiding" in tc


def test_the_contract_audit_telemetry_survives():
    agent = AGENT_LOOP.read_text(encoding="utf-8")
    assert agent.count('"type": "turn_contract"') >= 2
