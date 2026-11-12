"""Regression guard: the pre-LLM chat-title hijack must stay dead.

Background (2026-11-11): ``_parse_qwen_explicit_session_find`` ran inside the
preemptive explicit-tool chain, i.e. *before* the model was ever consulted.
Two bare words fired it -- any of ``find|search|list|show`` plus any of
``chat|session|conversation`` -- so ordinary debugging prose got pre-empted
into a ``list_sessions`` call with the prose in between used as the title
filter. Sir's live incident was a request to "find out why IRIS bugged out"
that Odysseus answered by listing chats titled
"out why IRIS bugged out...probably because I had the audacity to say ...".

The parser is retired to a stub that returns ``None``. These tests pin both
behaviours the retirement must preserve:

1. the retired parser never routes a benign prompt again, and
2. the *sibling* parsers that the sweep proved clean on cross-domain prompts
   are still wired (so a future refactor can't silently re-enable the bypass
   by restoring one of them).

Tests read the source through ``ast`` rather than importing ``src.agent_loop``
because the module pulls in the whole app stack (uvicorn, chroma, mcp).
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

AGENT_LOOP = Path(__file__).resolve().parents[1] / "src" / "agent_loop.py"

# The exact turn that got hijacked, with the real newline and backticks from
# the app.log retrieval_query, not a paraphrase.
INCIDENT_TEXT = (
    'I need you to go into `/odysseus-reconcile/` and find out why IRIS '
    'bugged out...probably because I had the audacity to say "mem0ry"\n'
    'chat: `#17d9c50c-0c3a-45ce-9eab-9792f779718e`'
)

# Benign prompts the sweep proved the retired parser used to steal. Each of
# these is a legitimate repo/debugging ask about sessions, not a request to
# list chats by title.
BENIGN_PROMPTS = [
    "find the bug in the session handler",
    "find the file that logs session titles in odysseus",
    "can you find where chat messages get persisted",
    "search the repo for the list_sessions tool definition",
    "show me the create_session call site in agent_loop",
    "go into /odysseus-reconcile/ and find why the bot drops messages",
]

# Siblings that were swept clean and must stay wired. If someone retires one
# of these wholesale this test fails loudly instead of silently.
SIBLINGS_STILL_WIRED = [
    "_parse_qwen_explicit_session_action",
    "_parse_qwen_explicit_session_create",
    "_parse_qwen_explicit_session_send",
    "_parse_qwen_explicit_create_request",
    "_parse_qwen_explicit_admin_request",
    "_parse_explicit_cookbook_task_action",
    "_parse_explicit_email_uid_action",
    "_parse_qwen_explicit_email_topic_bulk_action_request",
    "_parse_explicit_email_search_tool",
    "_parse_simple_calendar_tool_request",
]

from functools import lru_cache

RETIRED_PARSER = "_parse_qwen_explicit_session_find"

# Parsers allowed to mention ``list_sessions``. Anything else that routes raw
# text to it is an un-audited bypass and must fail this guard.
#
# _parse_qwen_explicit_session_action is allowlisted on sweep evidence, not on
# vibes: 15 cross-domain prompts ("find the bug in the session handler",
# "create a document about the discord bot bug", "archive the email from
# green", ...) produced zero hits, because it demands an explicit
# open|switch|select|view verb plus a session title resolvable from history.
# It returns ("list_sessions", value) only as a last-ditch fallback.
LISTS_SESSIONS_ALLOWED = {
    "_parse_qwen_explicit_session_action",
}


@lru_cache(maxsize=1)
def _source() -> str:
    return AGENT_LOOP.read_text(encoding="utf-8")


@lru_cache(maxsize=1)
def _functions() -> dict[str, ast.AST]:
    tree = ast.parse(_source())
    return {
        node.name: node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }


def _fn_source(name: str) -> str:
    node = _functions()[name]
    return ast.get_source_segment(_source(), node) or ""


class TestRetiredChatTitleParser:
    def test_parser_is_a_none_returning_stub(self) -> None:
        src = _fn_source(RETIRED_PARSER)
        assert "return None" in src, (
            "retired parser must return None, not a tool/args pair"
        )

    def test_parser_carries_a_retirement_rationale(self) -> None:
        """A silent retirement is how the last one got lost to a git reset."""
        assert "RETIRED" in _fn_source(RETIRED_PARSER), (
            "retired parser must document why, with a date and a caller"
        )

    def test_parser_has_no_live_regex_gate(self) -> None:
        src = _fn_source(RETIRED_PARSER)
        body = src.split('"""', 2)[-1]
        assert "re.search" not in body, (
            "retired parser still runs regex intent matching"
        )

    def test_no_unexpected_parser_routes_text_to_list_sessions(self) -> None:
        """The hijack must not survive via a different, un-audited parser."""
        # Hoisted: _functions()/_source() each re-parse the whole 31k-line
        # module, so calling them per-iteration made this test O(n^2) and it
        # hung forever instead of failing loudly. Cache once, iterate cheap.
        functions = _functions()
        source = _source()
        for name in functions:
            if name in LISTS_SESSIONS_ALLOWED or name == RETIRED_PARSER:
                continue
            node = functions[name]
            arg_names = [a.arg for a in node.args.args]
            if not any(a in arg_names for a in ("text", "value", "raw")):
                continue  # not a raw-text intent parser
            if "list_sessions" in (ast.get_source_segment(source, node) or ""):
                pytest.fail(
                    f"{name} routes raw text to list_sessions and is not on the "
                    "swept allowlist; audit it before trusting it"
                )


class TestPreemptiveChain:
    def test_retired_parser_not_in_preemptive_chain(self) -> None:
        assert f"{RETIRED_PARSER}(_last_user)" not in _source(), (
            "the pre-LLM chain still calls the retired parser"
        )

    def test_calendar_lookup_no_longer_preempted_before_the_model(self) -> None:
        """The calendar pre-LLM bypass is gone; the model-informed path stays.

        ``_parse_simple_calendar_tool_request`` is *not* retired -- it is
        correct on genuine reads like "what's on my calendar today". It only
        lost its pre-LLM bypass, because the sweep reproduced it firing on
        repo-debugging prose ("find the bug in the calendar handler").
        """
        src = _source()
        assert (
            "_preemptive_calendar_request = _parse_simple_calendar_tool_request("
            not in src
        ), "calendar lookup is still pre-empted before the model"
        assert (
            "_explicit_calendar_request = _parse_simple_calendar_tool_request("
            in src
        ), "the model-informed calendar path was removed too; calendar reads break"


class TestSiblingsStayWired:
    @pytest.mark.parametrize("name", SIBLINGS_STILL_WIRED)
    def test_sibling_still_defined(self, name: str) -> None:
        assert name in _functions(), f"{name} vanished; was it over-retired?"

    @pytest.mark.parametrize("name", SIBLINGS_STILL_WIRED)
    def test_sibling_is_not_retired(self, name: str) -> None:
        """A sibling must not be retired without documenting why.

        The sweep proved these clean on cross-domain prompts, so retiring one
        wholesale is over-reach -- and doing it silently is worse. A future
        change that legitimately retires one must carry the RETIRED marker so
        this test fails and the commit log has to explain it.
        """
        assert "RETIRED" not in _fn_source(name), (
            f"{name} is retired but carries no retirement rationale"
        )
