"""subagent_sessions.py — persist spawn_agent runs as linked child sessions.

Every sub-agent run (blocking or background) gets a REAL chat session holding
its full transcript: the task as the first user message, then one assistant
message per round with the same ``tool_events`` metadata shape the normal
chat pipeline persists — so the transcript renders through the stock chat
view and the session is fully interactive (Sir can keep chatting with the
sub-agent, continuing its context as a normal agent session with tools).

Lineage lives on the sessions row: ``parent_session_id`` + ``subagent_meta``
JSON ({task, status, job_id, rounds, started_at, finished_at, error,
system_prompt}). Children are hidden from the sidebar (session_manager
filters them) and surfaced by the parent chat's sub-agent dropdown via
GET /api/session/<sid>/subagents.

Everything here is best-effort: transcript persistence must NEVER break a
spawn — the parent only needs the report. All public functions swallow and
log their own errors.
"""

from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

_NAME_MAX = 70
_TASK_META_MAX = 500
_SYSTEM_PROMPT_META_MAX = 4000
_TOOL_OUTPUT_MAX = 8000
# Hard timeout cap for a sub-agent is 30min; a child still marked "running"
# this long after its start survived an app restart, not a legit run.
_STALE_RUNNING_S = 35 * 60

_STATUS_LABELS = {
    "running": "running",
    "done": "done",
    "timeout": "timed out",
    "failed": "failed",
    "interrupted": "interrupted",
}


def _manager():
    from core.models import get_session_manager_instance

    return get_session_manager_instance()


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def begin_child_session(
    *,
    parent_session_id: Optional[str],
    child_session_id: str,
    task: str,
    model: str,
    endpoint_url: str,
    owner: Optional[str],
    job_id: Optional[str] = None,
    system_prompt: str = "",
) -> bool:
    """Create the linked child session row (status=running). True on success.

    No parent session id (e.g. task_scheduler-spawned agents) → skip: there
    is no chat to hang the transcript off of.
    """
    if not parent_session_id:
        return False
    try:
        manager = _manager()
        if manager is None:
            return False
        first_line = (task or "").strip().splitlines()[0] if task.strip() else "Sub-agent"
        name = "🐾 " + first_line[:_NAME_MAX]
        meta = {
            "task": (task or "")[:_TASK_META_MAX],
            "status": "running",
            "job_id": job_id,
            "rounds": 0,
            "started_at": _now_iso(),
            "finished_at": None,
            "error": None,
            "system_prompt": (system_prompt or "")[:_SYSTEM_PROMPT_META_MAX],
        }
        manager.create_session(
            session_id=child_session_id,
            name=name,
            endpoint_url=endpoint_url or "",
            model=model or "",
            owner=owner,
            parent_session_id=parent_session_id,
            subagent_meta=meta,
        )
        return True
    except Exception as e:
        logger.warning("[subagent_sessions] begin failed for %s: %s", child_session_id, e)
        return False


def finalize_child_session(
    child_session_id: str,
    *,
    rounds: List[Dict],
    status: str,
    model: str,
    round_count: int,
    error: Optional[str] = None,
) -> None:
    """Write the transcript + terminal status. No-op if begin didn't run.

    ``rounds``: [{"text": str, "tool_events": [event, ...]}, ...] in stream
    order. Events are stored in the UI-native shape ({round, tool, command,
    output, exit_code}) so the stock renderer draws the tool cards.
    """
    try:
        manager = _manager()
        if manager is None:
            return
        session = manager.get_session(child_session_id)
        if session is None:
            return
        meta = dict(session.subagent_meta or {})
        task = meta.get("task") or ""

        from core.models import ChatMessage

        # Skip the initial user message if a retry already wrote it.
        if not session.history:
            manager.add_message(child_session_id, ChatMessage("user", task))
        for i, rnd in enumerate(rounds, start=1):
            text = (rnd.get("text") or "").strip()
            events = rnd.get("tool_events") or []
            if not text and not events:
                continue
            manager.add_message(
                child_session_id,
                ChatMessage(
                    "assistant",
                    rnd.get("text") or "",
                    metadata={
                        "tool_events": events,
                        "model": model,
                        "subagent_round": i,
                    },
                ),
            )

        meta.update(
            {
                "status": status,
                "rounds": round_count,
                "finished_at": _now_iso(),
                "error": (str(error)[:500] if error else None),
            }
        )
        session.subagent_meta = meta
        from core.database import SessionLocal, Session as DbSession

        db = SessionLocal()
        try:
            db.query(DbSession).filter(DbSession.id == child_session_id).update(
                {DbSession.subagent_meta: meta}, synchronize_session=False
            )
            db.commit()
        finally:
            db.close()
    except Exception as e:
        logger.warning("[subagent_sessions] finalize failed for %s: %s", child_session_id, e)


def normalize_tool_event(data: Dict, round_no: int) -> Dict:
    """Stream tool_output event → the UI-native tool_events shape."""
    output = (
        data.get("stdout") or data.get("output") or data.get("result")
        or data.get("response") or ""
    )
    if not isinstance(output, str):
        output = str(output)
    if len(output) > _TOOL_OUTPUT_MAX:
        output = output[:_TOOL_OUTPUT_MAX] + "\n... (truncated)"
    return {
        "round": round_no,
        "tool": data.get("tool", "?"),
        "command": data.get("command") or data.get("input") or "",
        "output": output,
        "exit_code": data.get("exit_code", 0),
    }


def _child_summary(row, now: datetime) -> Dict:
    meta = row.subagent_meta or {}
    if isinstance(meta, str):
        import json

        try:
            meta = json.loads(meta)
        except Exception:
            meta = {}
    status = meta.get("status") or "done"
    started_at = meta.get("started_at")
    if status == "running" and started_at:
        try:
            started = datetime.fromisoformat(started_at)
            if (now - started).total_seconds() > _STALE_RUNNING_S:
                status = "interrupted"
        except Exception:
            pass
    return {
        "id": row.id,
        "name": row.name,
        "task": meta.get("task") or "",
        "status": status,
        "status_label": _STATUS_LABELS.get(status, status),
        "model": row.model,
        "job_id": meta.get("job_id"),
        "rounds": meta.get("rounds") or 0,
        "started_at": started_at,
        "finished_at": meta.get("finished_at"),
        "error": meta.get("error"),
        "created_at": row.created_at.isoformat() if row.created_at else None,
    }


def get_subagent_panel(session_id: str, owner: Optional[str]) -> Dict:
    """Dropdown/banner payload for one chat session.

    Parent session → its children. Child session → parent info (banner with
    back-link) + its siblings, so the dropdown works from inside a child too.
    """
    from core.database import SessionLocal, Session as DbSession
    from src.auth_helpers import owner_filter

    db = SessionLocal()
    try:
        q = db.query(DbSession).filter(DbSession.id == session_id)
        q = owner_filter(q, DbSession, owner)
        row = q.first()
        if row is None:
            return {"error": "Session not found", "parent": None, "subagents": []}

        parent = None
        children_parent_id = session_id
        if row.parent_session_id:
            pq = db.query(DbSession).filter(DbSession.id == row.parent_session_id)
            pq = owner_filter(pq, DbSession, owner)
            prow = pq.first()
            if prow is not None:
                parent = {"id": prow.id, "name": prow.name}
            children_parent_id = row.parent_session_id

        cq = db.query(DbSession).filter(DbSession.parent_session_id == children_parent_id)
        cq = owner_filter(cq, DbSession, owner)
        now = datetime.now(timezone.utc)
        children = [_child_summary(r, now) for r in cq.order_by(DbSession.created_at).all()]
        return {"parent": parent, "subagents": children}
    except Exception as e:
        logger.warning("[subagent_sessions] panel failed for %s: %s", session_id, e)
        return {"error": str(e), "parent": None, "subagents": []}
    finally:
        db.close()
