"""Sub-agent tool authority follows the parent ceiling into the child session."""

import asyncio
from unittest.mock import AsyncMock

import pytest

from src.agent_runtime.authority import (
    MISSING_AUTHORITY,
    ExactOperation,
    OperationGrant,
    RequestAuthority,
    active_request_authority,
    bind_request_authority,
    bind_request_continuation,
    with_request_authority,
)
from src.agent_tools.spawn_agent_tools import run_subagent
from src.tool_types import ToolBlock


@pytest.mark.asyncio
@pytest.mark.parametrize("use_background_task", [False, True])
async def test_subagent_rebinds_parent_grants_without_widening(
    monkeypatch, tmp_path, use_background_task
):
    """A granted tool runs; an ungranted class remains denied in both modes."""
    import src.agent_loop as loop
    import src.subagent_sessions as sessions
    from src import tool_execution as execution

    monkeypatch.setattr(sessions, "begin_child_session", lambda **kwargs: False)
    implementation = AsyncMock(return_value=("bash", {"exit_code": 0, "output": "ok"}))
    monkeypatch.setattr(execution, "_execute_tool_block_impl", implementation)
    observed = {}

    @with_request_authority
    async def fake_agent_loop(
        *, session_id, owner, workspace=None,
        request_authority=MISSING_AUTHORITY, **kwargs
    ):
        authority = active_request_authority()
        observed["authority"] = authority
        observed["session_id"] = session_id
        for tool in ("bash", "python"):
            _, result = await execution.execute_tool_block(
                ToolBlock(tool, "pwd"),
                session_id=session_id,
                owner=owner,
                workspace=workspace,
                security_context=execution.NO_TOOL_SECURITY_CONTEXT,
                request_authority=authority,
            )
            observed[tool] = result
        yield 'data: {"delta": "sub-agent finished"}\n\n'

    monkeypatch.setattr(loop, "stream_agent_loop", fake_agent_loop)
    parent = RequestAuthority(
        "parent-request", "alice", "parent-chat", str(tmp_path),
        (OperationGrant("bash"),),
    )

    async def invoke():
        return await run_subagent(
            task="inspect the workspace",
            session_id="parent-chat",
            owner="alice",
            preresolved=("http://model.invalid/v1", "test-model", {}),
        )

    with bind_request_authority(parent):
        if use_background_task:
            result = await asyncio.create_task(invoke())
        else:
            result = await invoke()
        assert active_request_authority() is parent

    assert "sub-agent finished" in result["response"]
    assert observed["session_id"] != parent.session_id
    assert observed["authority"].session_id == observed["session_id"]
    assert observed["authority"].workspace == parent.workspace
    assert observed["authority"].request_id == parent.request_id
    assert observed["authority"].inherited is True
    assert observed["bash"].get("exit_code") == 0, observed["bash"]
    assert observed["python"]["failure_kind"] == "request_authority_denied"
    assert implementation.await_count == 1


def test_child_continuation_fails_closed_across_owners_and_keeps_policy(tmp_path):
    parent = RequestAuthority(
        "parent-request", "alice", "parent-chat", str(tmp_path),
        (OperationGrant("bash"),),
    ).restrict(disabled_tools={"web_fetch"})
    with bind_request_authority(parent):
        with bind_request_continuation(owner="mallory", session_id="child-chat") as child:
            assert child.owner == "mallory"
            assert child.session_id == "child-chat"
            assert child.grants == ()
            assert not child.permits(ExactOperation.normalize("bash", "{}"))
        with bind_request_continuation(owner="alice", session_id="child-chat") as child:
            assert child.grants == parent.grants
            assert "web_fetch" in child.denied
        assert active_request_authority() is parent
    assert active_request_authority() is None
