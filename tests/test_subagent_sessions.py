"""Sub-agent child sessions: persistence, lineage, panel, run_subagent capture.

All DB access is isolated to a per-test temp sqlite file — SessionLocal is
patched in BOTH core.database and core.session_manager before any manager is
constructed, so the developer's real data directory is never touched.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import core.database as cdb
import core.session_manager as csm
from core import models as cmodels
from src import subagent_sessions as sas


@pytest.fixture()
def env(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'subagent-test.db'}")
    cdb.Base.metadata.create_all(engine)
    TestSession = sessionmaker(bind=engine)
    monkeypatch.setattr(cdb, "SessionLocal", TestSession)
    monkeypatch.setattr(csm, "SessionLocal", TestSession)

    previous_manager = cmodels.get_session_manager_instance()
    manager = csm.SessionManager()
    cmodels.set_session_manager_instance(manager)
    try:
        yield manager, TestSession
    finally:
        cmodels.set_session_manager_instance(previous_manager)


def _make_parent(manager, parent_id="parent-1"):
    return manager.create_session(
        session_id=parent_id, name="Parent chat", endpoint_url="http://ep", model="m"
    )


def test_begin_creates_hidden_linked_child(env):
    manager, _ = env
    _make_parent(manager)
    ok = sas.begin_child_session(
        parent_session_id="parent-1",
        child_session_id="parent-1-subagent-abcd1234",
        task="Hunt down the answer",
        model="test-model",
        endpoint_url="http://ep",
        owner=None,
        job_id="job-9",
    )
    assert ok
    child = manager.get_session("parent-1-subagent-abcd1234")
    assert child.parent_session_id == "parent-1"
    assert child.subagent_meta["status"] == "running"
    assert child.subagent_meta["job_id"] == "job-9"
    assert child.name.startswith("🐾 ")
    # Hidden from sidebar session lists.
    assert "parent-1-subagent-abcd1234" not in manager.get_sessions_for_user(None)
    assert "parent-1" in manager.get_sessions_for_user(None)


def test_begin_without_parent_is_noop(env):
    manager, _ = env
    assert not sas.begin_child_session(
        parent_session_id=None,
        child_session_id="orphan-subagent-1",
        task="t", model="m", endpoint_url="http://ep", owner=None,
    )
    with pytest.raises(KeyError):
        manager.get_session("orphan-subagent-1")


def test_finalize_persists_transcript_and_status(env):
    manager, TestSession = env
    _make_parent(manager)
    sas.begin_child_session(
        parent_session_id="parent-1", child_session_id="kid-1",
        task="do the thing", model="m", endpoint_url="http://ep", owner=None,
    )
    sas.finalize_child_session(
        "kid-1",
        rounds=[
            {"text": "Working…", "tool_events": [
                {"round": 1, "tool": "bash", "command": "ls", "output": "files", "exit_code": 0}
            ]},
            {"text": "", "tool_events": []},  # empty round is skipped
            {"text": "Final report", "tool_events": []},
        ],
        status="done", model="m", round_count=2,
    )
    child = manager.get_session("kid-1")
    roles = [m.role for m in child.history]
    assert roles == ["user", "assistant", "assistant"]
    assert child.history[0].content == "do the thing"
    assert child.history[1].metadata["tool_events"][0]["tool"] == "bash"
    assert child.history[1].metadata["subagent_round"] == 1
    assert child.history[2].content == "Final report"
    assert child.subagent_meta["status"] == "done"
    assert child.subagent_meta["finished_at"]
    # Rows really landed in the (temp) DB.
    db = TestSession()
    try:
        count = db.query(cdb.ChatMessage).filter(cdb.ChatMessage.session_id == "kid-1").count()
        assert count == 3
        row = db.query(cdb.Session).filter(cdb.Session.id == "kid-1").one()
        assert row.parent_session_id == "parent-1"
        assert row.subagent_meta["status"] == "done"
    finally:
        db.close()


def test_panel_parent_and_child(env):
    manager, _ = env
    _make_parent(manager)
    sas.begin_child_session(
        parent_session_id="parent-1", child_session_id="kid-1",
        task="task one", model="m", endpoint_url="http://ep", owner=None,
    )
    sas.finalize_child_session("kid-1", rounds=[{"text": "done", "tool_events": []}],
                               status="done", model="m", round_count=1)

    parent_panel = sas.get_subagent_panel("parent-1", None)
    assert parent_panel["parent"] is None
    assert len(parent_panel["subagents"]) == 1
    kid = parent_panel["subagents"][0]
    assert kid["id"] == "kid-1" and kid["status"] == "done" and kid["rounds"] == 1

    child_panel = sas.get_subagent_panel("kid-1", None)
    assert child_panel["parent"] == {"id": "parent-1", "name": "Parent chat"}
    assert [k["id"] for k in child_panel["subagents"]] == ["kid-1"]


def test_stale_running_reports_interrupted(env):
    manager, _ = env
    _make_parent(manager)
    sas.begin_child_session(
        parent_session_id="parent-1", child_session_id="kid-stale",
        task="t", model="m", endpoint_url="http://ep", owner=None,
    )
    child = manager.get_session("kid-stale")
    child.subagent_meta = dict(child.subagent_meta, started_at="2000-01-01T00:00:00+00:00")
    db = cdb.SessionLocal()
    try:
        db.query(cdb.Session).filter(cdb.Session.id == "kid-stale").update(
            {cdb.Session.subagent_meta: child.subagent_meta}, synchronize_session=False
        )
        db.commit()
    finally:
        db.close()
    panel = sas.get_subagent_panel("parent-1", None)
    assert panel["subagents"][0]["status"] == "interrupted"


def test_normalize_tool_event_shape_and_truncation():
    ev = sas.normalize_tool_event(
        {"tool": "bash", "command": "yes", "output": "x" * (sas._TOOL_OUTPUT_MAX + 50), "exit_code": 0},
        3,
    )
    assert ev["round"] == 3 and ev["tool"] == "bash"
    assert ev["output"].endswith("... (truncated)")
    assert len(ev["output"]) < sas._TOOL_OUTPUT_MAX + 50


@pytest.mark.asyncio
async def test_run_subagent_persists_child_transcript(env, monkeypatch):
    manager, _ = env
    _make_parent(manager)

    async def fake_stream(**kwargs):
        yield 'data: {"delta": "Hello "}\n\n'
        yield 'data: {"type": "tool_output", "tool": "bash", "command": "ls", "output": "files", "exit_code": 0}\n\n'
        yield 'data: {"type": "agent_step", "round": 2}\n\n'
        yield 'data: {"delta": "world"}\n\n'
        yield "data: [DONE]\n\n"

    monkeypatch.setattr("src.agent_loop.stream_agent_loop", fake_stream)
    from src.agent_tools.spawn_agent_tools import run_subagent

    res = await run_subagent(
        task="say hello",
        preresolved=("http://ep", "test-model", {}),
        session_id="parent-1",
        owner=None,
    )
    assert "Hello" in res["response"] and "world" in res["response"]

    panel = sas.get_subagent_panel("parent-1", None)
    assert len(panel["subagents"]) == 1
    kid = panel["subagents"][0]
    assert kid["status"] == "done" and kid["rounds"] == 2

    child = manager.get_session(kid["id"])
    assert [m.role for m in child.history] == ["user", "assistant", "assistant"]
    assert child.history[1].content == "Hello "
    assert child.history[1].metadata["tool_events"][0]["output"] == "files"
    assert child.history[2].content == "world"


@pytest.mark.asyncio
async def test_run_subagent_failure_marks_child_failed(env, monkeypatch):
    manager, _ = env
    _make_parent(manager)

    async def boom_stream(**kwargs):
        yield 'data: {"delta": "partial"}\n\n'
        raise RuntimeError("model exploded")

    monkeypatch.setattr("src.agent_loop.stream_agent_loop", boom_stream)
    from src.agent_tools.spawn_agent_tools import run_subagent

    res = await run_subagent(
        task="doomed", preresolved=("http://ep", "m", {}), session_id="parent-1", owner=None,
    )
    assert "error" in res
    panel = sas.get_subagent_panel("parent-1", None)
    kid = panel["subagents"][0]
    assert kid["status"] == "failed"
    assert "model exploded" in (kid["error"] or "")
    # Partial transcript still saved.
    child = manager.get_session(kid["id"])
    assert any("partial" in (m.content or "") for m in child.history)
