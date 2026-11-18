"""Unit tests for _tool_result_signature — the observable-result fingerprint
consumed by the unchanged-tool-results and artifact-mutation-failure guards.

(Formerly lived in test_loop_breaker_runaway.py alongside the runaway-backstop
tests; the stall detector that used _detect_runaway_call was removed
2026-11-18, so only the still-live signature tests remain here.)
"""
import sys
from unittest.mock import MagicMock

# Mock heavy deps so importing src.agent_loop doesn't load the full app stack.
_MOCKED = [
    'sqlalchemy', 'sqlalchemy.orm', 'sqlalchemy.ext', 'sqlalchemy.ext.declarative',
    'sqlalchemy.ext.hybrid', 'sqlalchemy.sql', 'sqlalchemy.sql.expression',
    'src.database', 'src.agent_tools', 'core.models', 'core.database',
]
for _m in _MOCKED:
    sys.modules.setdefault(_m, MagicMock())

from src.agent_loop import _tool_result_signature


def test_tool_result_signature_ignores_different_commands():
    first = _tool_result_signature([
        {"tool_name": "host_shell", "content": '{"command":"pwd"}', "result": {"output": "/work", "exit_code": 0}},
    ])
    second = _tool_result_signature([
        {"tool_name": "host_shell", "content": '{"command":"printf /work"}', "result": {"output": "/work", "exit_code": 0}},
    ])
    assert first == second


def test_tool_result_signature_changes_when_evidence_changes():
    first = _tool_result_signature([
        {"tool_name": "host_shell", "result": {"output": "one", "exit_code": 0}},
    ])
    second = _tool_result_signature([
        {"tool_name": "host_shell", "result": {"output": "two", "exit_code": 0}},
    ])
    assert first != second


def test_tool_result_signature_ignores_batch_shape():
    one = _tool_result_signature([
        {"tool_name": "host_shell", "result": {"output": "/home/pewds", "exit_code": 0}},
    ])
    two = _tool_result_signature([
        {"tool_name": "host_shell", "result": {"output": "/home/pewds", "exit_code": 0}},
        {"tool_name": "host_shell", "result": {"output": "/home/pewds", "exit_code": 0}},
    ])
    assert one == two
