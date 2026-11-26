"""Prior-turn tool output replay for chat context.

Persisted history stores each assistant turn as ONE message carrying
metadata.tool_events = [{round, tool, desc, command, output, exit_code}, ...].
Raw role=tool results are only ever fed back WITHIN the current turn
(agent_loop._append_tool_results); on the NEXT turn the model sees just its
own prose narration of them. When it doubted that narration it had nothing
to check against, so it re-ran the same commands turn after turn purely to
re-verify outputs it had already received — or second-guessed accurate
recall entirely (the 2026-10-20 "14:32 boot time" incident).

prior_tool_outputs_context_message() rebuilds those persisted outputs into a
single tail context message so earlier tool results stay readable for the
whole session. Request-only: nothing here mutates saved history.

Turn labels ("turn -1", "turn -2", ...) are relative ordering among the
tool-using turns of the session, counted from newest.
"""

from __future__ import annotations

import hashlib
import json

from typing import Dict, List, Optional

# Per-output fidelity window before head+tail truncation kicks in.
OUTPUT_MAX_CHARS = 4000
OUTPUT_HEAD_CHARS = 2800
OUTPUT_TAIL_CHARS = 800
# Whole-digest cap; newest turns win, oldest are dropped first.
DIGEST_MAX_CHARS = 24000
# Command echo cap (a giant pasted heredoc is not worth replaying in full).
COMMAND_MAX_CHARS = 500

_HEADER = (
    "[Context: tool results from earlier turns in this session. These "
    "tools/commands already ran; the outputs below are authoritative. Do not "
    "re-run them just to re-verify — only call a tool again when you need "
    "NEW or different data.]"
)

# Native replay (2026-10-30): persisted tool_events are reconstructed as real
# assistant tool_calls + role=tool results in request history, so the model
# sees its own past calls in the exact shape the provider API expects. Without
# this, cross-turn history is prose-only and long sessions teach the model
# that turns end with narration instead of tool calls (the "announces the
# hunt, never fires the tool" failure — never occurs in a fresh session).
NATIVE_REPLAY_NOTE = (
    "[Context: earlier turns' tool calls and their outputs are replayed in "
    "history as native tool messages. They already ran — do not re-run them "
    "just to re-verify; only call a tool again when you need NEW or "
    "different data.]"
)
# Per-assistant-turn caps for native replay. Both are deterministic per
# message, so a given turn renders byte-identically on every request and
# local KV-cache prefixes survive (same slot reasoning as the digest above).
NATIVE_REPLAY_MAX_EVENTS_PER_TURN = 12
NATIVE_REPLAY_MAX_CHARS_PER_TURN = 16000


def _format_output(output) -> str:
    text = str(output or "").strip()
    if not text:
        return ""
    if len(text) <= OUTPUT_MAX_CHARS:
        return text
    dropped = len(text) - OUTPUT_HEAD_CHARS - OUTPUT_TAIL_CHARS
    return (
        text[:OUTPUT_HEAD_CHARS].rstrip()
        + f"\n[... {dropped} chars trimmed ...]\n"
        + text[-OUTPUT_TAIL_CHARS:].lstrip()
    )


def _format_event(event: Dict) -> str:
    tool = str(event.get("tool") or event.get("desc") or "tool").strip()
    command = str(event.get("command") or "").strip()
    if len(command) > COMMAND_MAX_CHARS:
        command = command[:COMMAND_MAX_CHARS].rstrip() + " ..."
    output = _format_output(event.get("output"))
    exit_code = event.get("exit_code")
    lines = [f"[{tool}]"]
    if command:
        lines.append(f"cmd: {command}")
    if output:
        lines.append(f"out:\n{output}")
    if exit_code not in (None, 0, "0"):
        lines.append(f"exit_code: {exit_code}")
    return "\n".join(lines)


def collect_prior_tool_event_groups(messages: List[Dict]) -> List[List[Dict]]:
    """Group persisted tool events per assistant turn, oldest first."""
    groups: List[List[Dict]] = []
    for message in messages or []:
        if not isinstance(message, dict):
            continue
        metadata = message.get("metadata")
        if not isinstance(metadata, dict):
            continue
        raw = metadata.get("tool_events")
        if not isinstance(raw, list):
            continue
        events = [e for e in raw if isinstance(e, dict)]
        if events:
            groups.append(events)
    return groups


def prior_tool_outputs_context_message(messages: List[Dict]) -> Optional[Dict]:
    """Build the replay message, or None when history has no tool events.

    Newest turns are kept under the char budget; when the budget runs out,
    the oldest turns are dropped and noted in the header.
    """
    groups = collect_prior_tool_event_groups(messages)
    if not groups:
        return None

    # The digest exists to carry OUTPUTS; an event whose output was never
    # persisted (empty) adds nothing re-verifiable and is skipped even if
    # it has a command echo.
    group_parts: List[List[str]] = []
    for g in groups:
        parts: List[str] = []
        for e in g:
            if not _format_output(e.get("output")):
                continue
            formatted = _format_event(e)
            if formatted.strip():
                parts.append(formatted)
        group_parts.append(parts)

    total = len(group_parts)
    budget = DIGEST_MAX_CHARS - len(_HEADER) - 64
    kept: List[str] = []  # newest first
    for idx in range(total - 1, -1, -1):
        parts = group_parts[idx]
        if not parts:
            continue
        block = f"--- turn -{total - idx} ---\n" + "\n\n".join(parts)
        if len(block) <= budget:
            kept.append(block)
            budget -= len(block) + 2
            continue
        if budget > 800:
            kept.append(block[:budget].rstrip() + "\n[... truncated ...]")
        break

    if not kept:
        return None

    contentful = sum(1 for p in group_parts if p)
    dropped_turns = contentful - len(kept)
    body = "\n\n".join(reversed(kept))
    header = _HEADER
    if dropped_turns > 0:
        header += (
            f" ({dropped_turns} earlier turn(s) with tool output omitted "
            f"for space)"
        )
    return {"role": "user", "content": f"{header}\n\n{body}"}


def _stable_call_id(content: str, tool: str, event_index: int, command: str) -> str:
    """Deterministic tool_call id derived from message content.

    Random ids would re-render history differently on every request and
    invalidate local KV-cache prefixes; a content-derived id keeps the
    rendered bytes stable across requests.
    """
    basis = f"{content[:200]}|{tool}|{event_index}|{command[:200]}"
    return "hist_" + hashlib.md5(basis.encode("utf-8", "ignore")).hexdigest()[:16]


def _native_args_for_event(command: str) -> str:
    """Best-effort arguments JSON for a persisted event's command echo.

    Most agent tools take a single ``command`` string; a few persist their
    full args dict as JSON (e.g. app_api). Pass JSON dicts through as-is,
    fall back to ``{"command": ...}`` otherwise. Historical arguments are
    not schema-validated by providers — the structural pattern (call +
    result pair) is what the model needs to see.
    """
    text = (command or "").strip()
    if text:
        try:
            parsed = json.loads(text)
            if isinstance(parsed, dict) and parsed:
                return json.dumps(parsed, ensure_ascii=False)
        except Exception:
            pass
    return json.dumps({"command": text}, ensure_ascii=False)


# Older development builds briefly persisted this synthetic call. Keep it out
# of reconstructed native history even though current builds never create it.
_REPLAY_ALWAYS_EXCLUDED_TOOLS = {"get_current_datetime"}


def _event_round(event: Dict) -> int:
    try:
        return max(0, int(event.get("round") or 0))
    except (TypeError, ValueError):
        return 0


def _event_failed(event: Dict) -> bool:
    return event.get("exit_code") not in (None, 0, "0")


def _native_pair(event: Dict, content: str, index: int) -> Dict:
    tool = str(event.get("tool") or "").strip()
    command = str(event.get("command") or "")
    call_id = _stable_call_id(content, tool, index, command)
    call = {
        "id": call_id,
        "type": "function",
        "function": {"name": tool, "arguments": _native_args_for_event(command)},
    }
    out = _format_output(event.get("output")) or "(no output persisted)"
    if _event_failed(event):
        out = f"{out}\n[exit_code: {event.get('exit_code')}]"
    result = {"role": "tool", "tool_call_id": call_id, "content": out}
    meta = {}
    if event.get("ts"):
        meta["ts"] = event["ts"]
    if event.get("duration_ms") is not None:
        meta["duration_ms"] = event["duration_ms"]
    if meta:
        result["metadata"] = meta
    return {
        "index": index,
        "round": _event_round(event),
        "event": event,
        "call": call,
        "result": result,
    }


def _read_only_pair(pair: Dict) -> bool:
    if _event_failed(pair["event"]):
        return False
    try:
        # Lazy import avoids a module cycle: the compactor calls this replay
        # module while preparing its own prune-first summary source.
        from src.context_compactor import _read_only_tool_call
        return bool(_read_only_tool_call(pair["call"]))
    except Exception:
        return False


def _prune_pairs_by_round(pairs: List[Dict]) -> List[Dict]:
    """Reuse compaction's conservative spam pruning inside each real round.

    Unique parallel reads, mutations, failures, and assistant prose survive.
    Only exact duplicates and large near-identical read-only families lose
    redundant middle observations. Failure to import the helper fails open.
    """
    groups: Dict[int, List[Dict]] = {}
    for pair in pairs:
        groups.setdefault(pair["round"], []).append(pair)
    kept: List[Dict] = []
    try:
        from src.context_compactor import prune_redundant_tool_noise
    except Exception:
        return pairs
    for round_num, group in groups.items():
        native = [{
            "role": "assistant",
            "content": "",
            "tool_calls": [pair["call"] for pair in group],
        }] + [pair["result"] for pair in group]
        try:
            pruned = prune_redundant_tool_noise(native)[0]
        except Exception:
            kept.extend(group)
            continue
        kept_ids = {
            str(call.get("id"))
            for message in pruned
            for call in (message.get("tool_calls") or [])
            if isinstance(call, dict)
        }
        kept.extend(pair for pair in group if pair["call"]["id"] in kept_ids)
    return sorted(kept, key=lambda pair: pair["index"])


def _select_replay_pairs(
    pairs: List[Dict], max_events: int, max_chars: int, prune_spam: bool,
) -> List[Dict]:
    """Apply the existing turn budgets without letting spam crowd out state.

    Mutations and failures get first claim on the event budget. Read-only
    observations fill what remains, newest first. Final rendering restores
    chronological order. This is history selection only — live tool execution
    is neither capped nor filtered here.
    """
    if prune_spam:
        pairs = _prune_pairs_by_round(pairs)
    limit = max(1, int(max_events))
    if len(pairs) > limit:
        important = [pair for pair in pairs if not _read_only_pair(pair)]
        if len(important) >= limit:
            pairs = important[-limit:]
        else:
            important_ids = {pair["index"] for pair in important}
            optional = [pair for pair in pairs if pair["index"] not in important_ids]
            pairs = important + optional[-(limit - len(important)):]
        pairs.sort(key=lambda pair: pair["index"])
    while max_chars and len(pairs) > 1:
        total = sum(
            len(pair["result"].get("content") or "")
            + len(pair["call"]["function"]["arguments"])
            for pair in pairs
        )
        if total <= max(1, int(max_chars)):
            break
        pairs.pop(0)
    return pairs


def replay_tool_events_as_native(
    messages: List[Dict],
    *,
    max_events_per_turn: int = NATIVE_REPLAY_MAX_EVENTS_PER_TURN,
    max_chars_per_turn: int = NATIVE_REPLAY_MAX_CHARS_PER_TURN,
    respect_disabled_tools: bool = True,
    excluded_tools: Optional[set] = None,
    prune_spam: bool = True,
) -> int:
    """Replay persisted tool history without teaching malformed batch shapes.

    Real round boundaries and round_texts are restored instead of gluing every
    call in a multi-round turn onto one assistant message. Disabled tools,
    synthetic datetime calls, and __error__ placeholder invocations are not
    demonstrated as reusable behavior. Meaningful failures remain as evidence.

    Selection and rendering are deterministic and request-only. No live tool
    execution limit or policy is changed by this function.
    """
    if not messages:
        return 0
    excluded = set(excluded_tools or ()) | _REPLAY_ALWAYS_EXCLUDED_TOOLS
    if respect_disabled_tools:
        try:
            from src.settings import get_setting
            disabled = get_setting("disabled_tools", [])
            if isinstance(disabled, (list, tuple, set)):
                excluded.update(str(name) for name in disabled)
        except Exception:
            pass

    built: List[Dict] = []
    augmented = 0
    for message in messages:
        built.append(message)
        if not isinstance(message, dict) or message.get("role") != "assistant":
            continue
        if message.get("tool_calls"):
            continue
        metadata = message.get("metadata")
        if not isinstance(metadata, dict):
            continue
        raw = metadata.get("tool_events")
        if not isinstance(raw, list):
            continue
        events = []
        for event in raw:
            if not isinstance(event, dict) or not str(event.get("tool") or "").strip():
                continue
            tool = str(event.get("tool") or "").strip()
            command = str(event.get("command") or "")
            if tool in excluded or "__error__" in command.lower():
                continue
            events.append(event)
        if not events:
            continue

        content = str(message.get("content") or "")
        pairs = _select_replay_pairs(
            [_native_pair(event, content, index) for index, event in enumerate(events)],
            max_events_per_turn,
            max_chars_per_turn,
            prune_spam,
        )
        if not pairs:
            continue
        augmented += 1

        # Legacy rows without round metadata keep their original shape.
        if not any(pair["round"] > 0 for pair in pairs):
            message["tool_calls"] = [pair["call"] for pair in pairs]
            built.extend(pair["result"] for pair in pairs)
            continue

        # Replace the original final assistant row with chronological native
        # rounds. Constructed rows intentionally omit persisted metadata so a
        # second replay pass cannot recursively expand them.
        built.pop()
        by_round: Dict[int, List[Dict]] = {}
        for pair in pairs:
            by_round.setdefault(pair["round"], []).append(pair)
        round_texts = metadata.get("round_texts")
        if not isinstance(round_texts, list):
            round_texts = []
        round_texts = [str(text or "") for text in round_texts]
        max_round = max(len(round_texts), max(by_round) if by_round else 0)

        if 0 in by_round:
            group = by_round[0]
            built.append({
                "role": "assistant", "content": "",
                "tool_calls": [pair["call"] for pair in group],
            })
            built.extend(pair["result"] for pair in group)
        for round_num in range(1, max_round + 1):
            text = round_texts[round_num - 1] if round_num <= len(round_texts) else ""
            group = by_round.get(round_num, [])
            if group:
                built.append({
                    "role": "assistant", "content": text,
                    "tool_calls": [pair["call"] for pair in group],
                })
                built.extend(pair["result"] for pair in group)
            elif text:
                built.append({"role": "assistant", "content": text})

        joined_round_text = "\n".join(text for text in round_texts if text).strip()
        content_represented = (
            content.strip() in {text.strip() for text in round_texts if text}
            or (joined_round_text and content.strip() == joined_round_text)
        )
        if content and not content_represented:
            built.append({"role": "assistant", "content": content})
    if augmented:
        messages[:] = built
    return augmented
# --- Continue separator ------------------------------------------------------
# Synthetic tool pair injected on Continue (agent mode) so a stopped assistant
# row is never glued directly to the resumed generation: two adjacent
# assistant messages confuse models, and some providers reject them outright.
# Request-only, like the replay above — nothing here mutates saved history.
# The tool name is deliberately NOT in FUNCTION_TOOL_SCHEMAS, so the model can
# never call it; it only ever appears as injected history.

CONTINUE_SEPARATOR_TOOL = "odysseus_continue"
CONTINUE_SEPARATOR_OUTPUT = (
    "This tool call was auto-generated by Odysseus for the Continue function; "
    "the model did not call it. The assistant message above was interrupted "
    "mid-stream (e.g. HTTP 502/504) and is a partial reply — resume the response "
    "from where it stopped. Tool calls whose results already appear above have "
    "run; do not re-run them just to re-verify."
)


def inject_continue_separator(messages: List[Dict], is_api_model: bool) -> int:
    """Append a synthetic tool pair marking a Continue turn at the tail.

    API models: attach the synthetic call to the trailing assistant message
    (on a copy — never mutate the history row in place) or append a fresh
    assistant message, then the matching role=tool result, so the pair stays
    adjacent and the sanitizer sees an answered tool_call. Fenced/local
    models have no native tool role, so a plain user note separates the
    turns instead. Returns 1 when injected, 0 otherwise.
    """
    if not messages:
        return 0
    # Already persisted on the stopped row and replayed into this request?
    # Then the boundary exists — don't double-inject.
    for m in messages:
        for c in (m.get("tool_calls") or []):
            if isinstance(c, dict) and (c.get("function") or {}).get("name") == CONTINUE_SEPARATOR_TOOL:
                return 0
    call_id = "call_odysseus_continue"
    call = {
        "id": call_id,
        "type": "function",
        "function": {"name": CONTINUE_SEPARATOR_TOOL, "arguments": "{}"},
    }
    if is_api_model:
        last = messages[-1]
        if last.get("role") == "assistant":
            new_last = dict(last)
            calls = list(new_last.get("tool_calls") or [])
            calls.append(call)
            new_last["tool_calls"] = calls
            messages[-1] = new_last
        else:
            messages.append({"role": "assistant", "content": "", "tool_calls": [call]})
        messages.append({"role": "tool", "tool_call_id": call_id, "content": CONTINUE_SEPARATOR_OUTPUT})
    else:
        messages.append({
            "role": "user",
            "content": f"[Odysseus Continue] {CONTINUE_SEPARATOR_OUTPUT}",
        })
    return 1


def build_continue_separator_event(round_num: int = 1) -> Dict:
    """Synthetic tool_event persisted on a stopped assistant row at Continue.

    (2026-11-01) Renders in the UI through the normal tool_events path and
    replays as a native tool pair for API models, so the stopped row is never
    glued directly to the resumed generation — in the transcript or in context.
    The command is a JSON dict so native replay passes it through as arguments.
    """
    return {
        "tool": CONTINUE_SEPARATOR_TOOL,
        "command": json.dumps({"note": "auto-generated by Odysseus for the Continue function"}),
        "output": CONTINUE_SEPARATOR_OUTPUT,
        "exit_code": 0,
        "round": round_num,
        "synthetic": True,
    }
