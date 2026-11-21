"""
context_compactor.py

Auto-compacts conversation history when approaching context window limits.
Summarizes older messages via the same LLM, preserving key context.
"""

import copy
import json
import logging
import re
import shlex
from dataclasses import dataclass
from typing import Any, Dict, List, Optional

from src.model_context import estimate_text_tokens, get_context_length, estimate_tokens
from src.llm_core import llm_call_async
from src.endpoint_resolver import resolve_endpoint
from src.utility_effort import effort_for_call
from src.settings import get_setting
from core.models import ChatMessage

logger = logging.getLogger(__name__)


def _content_as_text(content: Any) -> str:
    """Flatten a message's content to plain text.

    Handles the three shapes that flow through history: a plain string, a
    multimodal list of content blocks (vision/image attachments), and None
    (assistant turns that carried only native tool_calls persist content as
    None). Returns "" for anything without text so callers can safely slice
    the result.
    """
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return " ".join(
            b.get("text", "") for b in content
            if isinstance(b, dict) and b.get("text")
        )
    return ""


_MULTIMODAL_IMAGE_TYPES = {"image_url", "input_image", "image"}


def prune_multimodal_images(
    messages: List[Dict],
    *,
    max_images: int = 8,
) -> List[Dict]:
    """Keep uniformly sampled visual blocks across a multimodal history."""

    image_locations = []
    for message_index, message in enumerate(messages):
        content = message.get("content") if isinstance(message, dict) else None
        if not isinstance(content, list):
            continue
        for content_index, item in enumerate(content):
            if isinstance(item, dict) and item.get("type") in _MULTIMODAL_IMAGE_TYPES:
                image_locations.append((message_index, content_index))

    limit = max(0, int(max_images))
    if len(image_locations) <= limit:
        return list(messages)
    if limit == 0:
        selected = set()
    elif limit == 1:
        selected = {image_locations[-1]}
    else:
        last = len(image_locations) - 1
        selected = {
            image_locations[round(index * last / (limit - 1))]
            for index in range(limit)
        }

    pruned = []
    for message_index, message in enumerate(messages):
        if not isinstance(message, dict):
            pruned.append(message)
            continue
        cloned = dict(message)
        content = message.get("content")
        if isinstance(content, list):
            cloned["content"] = [
                item for content_index, item in enumerate(content)
                if not (
                    isinstance(item, dict)
                    and item.get("type") in _MULTIMODAL_IMAGE_TYPES
                    and (message_index, content_index) not in selected
                )
            ]
        pruned.append(cloned)
    return pruned


_IMAGE_TURN_LABEL_RE = re.compile(r"\[Image(?:s)?(?:[ \t]{1,64}attached)?:[ \t]{0,64}([^\]]{1,512})\]", re.IGNORECASE)


def _image_turn_label(message: Dict) -> str:
    """Best-effort '[Image: name]' label for a message whose image parts are dropped."""
    name = ""
    content = message.get("content") if isinstance(message, dict) else None
    if isinstance(content, list):
        for item in content:
            if isinstance(item, dict) and item.get("type") in _MULTIMODAL_IMAGE_TYPES:
                image_url = item.get("image_url")
                candidate = item.get("name") or (image_url.get("name") if isinstance(image_url, dict) else None)
                if candidate:
                    name = str(candidate)
                    break
        if not name:
            text = _content_as_text(content)
            match = _IMAGE_TURN_LABEL_RE.search(text)
            if match:
                name = match.group(1).strip()
    return f"[Image: {name}]" if name else "[Image]"


def keep_recent_image_turns(messages: List[Dict], *, keep: int = 2) -> List[Dict]:
    """Keep image parts only for the last `keep` messages that carry an image.

    Older image blocks are dropped and replaced with a short ``[Image: name]``
    text label so the model still knows a picture was shared (and its name)
    without paying the image tokens on every later turn. Non-text, non-image
    multimodal blocks (e.g. audio) are left untouched.
    """
    limit = max(0, int(keep))
    image_messages = [
        index for index, message in enumerate(messages)
        if isinstance(message, dict)
        and isinstance(message.get("content"), list)
        and any(
            isinstance(item, dict) and item.get("type") in _MULTIMODAL_IMAGE_TYPES
            for item in message["content"]
        )
    ]
    if len(image_messages) <= limit:
        return list(messages)
    selected = set(image_messages[len(image_messages) - limit:]) if limit else set()

    trimmed: List[Dict] = []
    for message_index, message in enumerate(messages):
        if message_index in selected or not isinstance(message, dict):
            trimmed.append(message)
            continue
        content = message.get("content")
        if not isinstance(content, list):
            trimmed.append(message)
            continue
        kept_blocks = [
            dict(item) if isinstance(item, dict) else item for item in content
            if not (isinstance(item, dict) and item.get("type") in _MULTIMODAL_IMAGE_TYPES)
        ]
        if len(kept_blocks) == len(content):
            trimmed.append(message)
            continue
        label = _image_turn_label(message)
        # Attach the label to the trailing text block when possible so we do not
        # introduce an extra content block; otherwise append a fresh text block.
        labelled = False
        for item in reversed(kept_blocks):
            if isinstance(item, dict) and item.get("type") == "text":
                item["text"] = (item.get("text") or "").rstrip() + f"\n{label}"
                labelled = True
                break
        if not labelled:
            kept_blocks.append({"type": "text", "text": label})
        cloned = dict(message)
        cloned["content"] = kept_blocks
        trimmed.append(cloned)
    return trimmed


COMPACT_THRESHOLD = 0.85  # Backstop when no threshold is configured.
SUMMARY_MAX_TOKENS = 4096  # High-fidelity floor for coding/session state.
# Ceiling: the summary must never re-consume a large share of the context it
# just freed. 16384 tokens ≈ 64KB ≈ 12k words — beyond any session's genuinely
# non-redundant state (file paths, decisions, todos); past that the marginal
# bullets are mostly rephrasing. Cranked from 4096 on request 2026-08-09.
SUMMARY_MAX_TOKENS_HARD = 16384
# Adaptive budget: scales with how much context the summary replaces, capped at
# 25% of the pruned source tokens (older // 4) and clamped to [floor, ceiling].
# A big coding-session compaction legitimately gets more room; a small chat
# stays cheap. Cost is moot (free models), but determinism isn't — an uncapped
# summary would re-fill the window it just emptied and skew the next
# compaction's split math.
SUMMARY_REPLACE_FRACTION = 4
SMALL_CONTEXT_LIMIT = 8192  # Models with context <= this get aggressive trimming


def auto_compact_threshold_percent() -> int:
    """Configured auto-compaction threshold, clamped to a sane UI range."""
    try:
        value = int(get_setting("auto_compact_threshold_percent", int(COMPACT_THRESHOLD * 100)) or 85)
    except (TypeError, ValueError):
        value = int(COMPACT_THRESHOLD * 100)
    return max(50, min(95, value))


def mid_message_compact_trigger_tokens() -> int:
    """Absolute within-turn trigger; zero disables only this extra trigger."""
    try:
        return max(0, int(get_setting("agent_mid_message_compact_trigger", 600000) or 0))
    except (TypeError, ValueError):
        return 600000

# Cursor-style self-summarization prompt — produces structured, dense summaries
SELF_SUMMARY_SYSTEM_PROMPT = """You are summarizing a conversation with Ajax, the user's AI assistant, to preserve context after compaction. Produce a structured summary that lets Ajax continue seamlessly. Ajax is the assistant's name; Odysseus is the app name.

Use this format:

## Conversation Summary
**Turns summarized:** {count}  |  **Compactions so far:** {n}

### User Goal
One sentence describing what the user is trying to accomplish.

### What Was Done
- Bullet points of completed actions, decisions made, and key outputs
- Include specific file paths, function names, variable names, URLs, and config values
- Note any errors encountered and how they were resolved

### Current State
What is the system/code/task state right now? What was the last thing discussed?

### Pending / Next Steps
- What remains to be done
- Any open questions or blockers

### Key Context
- Important constraints, preferences, or decisions that must not be forgotten
- Specific values: model names, ports, paths, credentials references, versions

Use the token budget available ({budget} tokens max) — be dense, every token should carry information. Spend more of the budget when the session was long or high-stakes (file paths, function names, decisions, config values); spend less when little happened. Prior compaction summaries in the input are authoritative state to carry forward, not disposable preamble. Tool calls and outputs are evidence: preserve meaningful mutations, failures, paths, and outcomes; do not copy raw tool dumps. Redundant read-only noise may already have been pruned. Do not include pleasantries or meta-commentary, and always include every required heading even when a section is empty."""


_THINK_BLOCK_RE = re.compile(
    r"<mm:think[^>]*>.*?</mm:think>|<think>.*?</think>",
    re.DOTALL | re.IGNORECASE,
)


def _strip_think_blocks(text: str) -> str:
    """Remove visible reasoning blocks (<think>…</think>, <mm:think>…</mm:think>).

    Some gateways serve a thinking model's chain-of-thought as content tags
    instead of a reasoning_content field; those blocks must never land in a
    persisted compaction summary. Defense-in-depth on top of the compactor's
    disable_thinking=True summary call.
    """
    if not text:
        return text
    return _THINK_BLOCK_RE.sub("", text).strip()


def _message_excerpt(text: str, max_chars: int = 1600) -> str:
    """Keep head+tail of a long message so decisions at the END aren't lost.

    The old compactor cut every message at its first 2000 chars — for a long
    user paste or a big tool result, the resolution/result at the bottom was
    silently dropped from the summary input. Head+tail keeps both ends with a
    visible ellipsis marker.
    """
    if not isinstance(text, str) or not text:
        return ""
    if len(text) <= max_chars:
        return text
    head = max(200, int(max_chars * 0.65))
    tail = max(120, max_chars - head)
    return (
        text[:head].rstrip()
        + "\n…[middle truncated]…\n"
        + text[-tail:].lstrip()
    )


def _build_convo_text(older: List[Dict], max_chars: Optional[int] = None,
                      per_msg_chars: int = 4000) -> str:
    """Flatten the older half into the summarizer's input text.

    Each message is head+tail truncated (``_message_excerpt``). When
    ``max_chars`` is set, messages are dropped from the OLDEST end once the
    total exceeds it, with a visible notice — so a huge conversation can't
    blow the summary model's own context window, and the most recent (most
    relevant) context is the last to go.
    """
    lines = []
    total = 0
    for msg in older:
        content = _content_as_text(msg.get("content"))
        tool_calls = msg.get("tool_calls") or []
        if content or not tool_calls:
            # A prior summary is already a lossy artifact. Truncating its
            # middle again before re-compaction defeats the carry-forward
            # guarantee, so preserve up to the full 16k-token output size.
            content_limit = (
                max(65536, per_msg_chars * 16)
                if _is_compaction_summary_message(msg)
                else per_msg_chars
            )
            line = f"{msg.get('role', 'user').upper()}: {_message_excerpt(content, content_limit)}"
            lines.append(line)
            total += len(line) + 1
        # Arguments are the missing half of native tool history. Without them
        # the summarizer sees contextless output and cannot preserve which
        # command or mutation produced a state change.
        for call in tool_calls:
            if not isinstance(call, dict):
                continue
            function = call.get("function") or {}
            name = str(function.get("name") or call.get("name") or "tool")
            arguments = function.get("arguments", call.get("arguments", ""))
            if not isinstance(arguments, str):
                arguments = json.dumps(arguments, ensure_ascii=False)
            limit = per_msg_chars * (4 if not _read_only_tool_call(call) else 1)
            line = f"ASSISTANT TOOL CALL {name}: {_message_excerpt(arguments, limit)}"
            lines.append(line)
            total += len(line) + 1
    if max_chars is not None and max_chars > 0 and total > max_chars:
        # Drop from the OLDEST end: recent context matters more than old.
        # Prior compaction summaries are the only durable record of already
        # removed turns; never silently discard them to fit the input budget.
        dropped = 0
        while lines and total > max_chars:
            removable = next((
                i for i, line in enumerate(lines)
                if not line.startswith("SYSTEM: [Conversation summary")
            ), None)
            if removable is None:
                break
            removed = lines.pop(removable)
            total -= len(removed) + 1
            dropped += 1
        if dropped:
            lines.insert(
                0,
                f"…[{dropped} earliest message(s) omitted — summary input budget reached]…",
            )
    return "\n".join(lines)


_READ_ONLY_TOOLS = {
    "read_file", "grep", "glob", "ls", "web_search", "web_fetch",
    "extract_text", "pdf_extract", "list_sessions", "search_chats",
}


def _tool_call_parts(call: Dict) -> tuple[str, str, Any]:
    function = call.get("function") or {}
    name = str(function.get("name") or call.get("name") or "").strip().lower()
    raw_args = function.get("arguments", call.get("arguments", ""))
    parsed = None
    if isinstance(raw_args, str):
        try:
            parsed = json.loads(raw_args)
        except (TypeError, ValueError):
            parsed = None
    elif isinstance(raw_args, dict):
        parsed = raw_args
    if isinstance(raw_args, dict):
        args_text = json.dumps(raw_args, sort_keys=True, ensure_ascii=False)
    else:
        args_text = str(raw_args or "")
    return name, args_text, parsed


def _read_only_shell_for_compaction(command: str) -> bool:
    """Conservative shell whitelist used only to prune redundant old reads.

    Unknown syntax is considered meaningful and retained. This does not
    execute or authorize commands; execution policy lives elsewhere.
    """
    text = str(command or "").strip()
    if not text or any(marker in text for marker in ("`", "$(", "\n")):
        return False
    if re.search(r"\bsed\s+-i\b", text) or re.search(
        r"\bfind\b[^|;&]*-(?:delete|exec|execdir|ok|okdir|fprintf|fprintf0|fprint|fprint0|fls)\b",
        text,
    ):
        return False
    try:
        lexer = shlex.shlex(text, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        tokens = list(lexer)
    except ValueError:
        return False
    segments: List[List[str]] = [[]]
    redirection = False
    for token in tokens:
        if token in {"&&", "||", ";", "|"}:
            if not segments[-1]:
                return False
            segments.append([])
            continue
        if re.fullmatch(r"[<>;&|]+", token):
            if "<" in token or ">" in token:
                redirection = True
            else:
                return False
            continue
        segments[-1].append(token)
    if redirection or not segments or any(not segment for segment in segments):
        return False
    allowed = re.compile(
        r"^(?:cd|pwd|ls|find|rg|grep|awk|git\s+(?:status|diff|log|show|branch)|"
        r"sed|head|tail|cat|stat|file|wc|sort|uniq|cut|echo|printf|test|true|false|:)\b",
        re.IGNORECASE,
    )
    for segment in segments:
        stripped = " ".join(segment).strip()
        if not allowed.match(stripped):
            return False
        command_name = segment[0].lower()
        if command_name == "git":
            subcommand = segment[1].lower() if len(segment) > 1 else ""
            if any(
                arg == "--output" or arg.startswith("--output=")
                for arg in segment[2:]
            ):
                return False
            if subcommand == "branch" and any(
                arg not in {
                    "-a", "--all", "-v", "-vv", "--verbose", "--list",
                    "--show-current", "-r", "--remotes",
                }
                for arg in segment[2:]
            ):
                return False
        if command_name == "sort" and any(
            arg == "-o" or arg.startswith("-o") or arg.startswith("--output")
            for arg in segment[1:]
        ):
            return False
        if command_name == "sed" and re.search(
            r"(?:^|[0-9,;$/{}\s!])[we](?:\s|$)", stripped,
        ):
            return False
        if re.match(r"^awk\b", stripped, re.IGNORECASE):
            # Awk programs routinely use NR>=x / NR<=y comparisons. Those
            # are not shell redirections; only actual writes/subprocesses
            # disqualify the command from read-only pruning.
            if re.search(r"\bsystem\s*\(", stripped) or re.search(
                r"\b(?:print|printf)\b[^;]*>>?", stripped,
            ) or re.search(r"\bgetline\b[^;]*<", stripped):
                return False
            continue
    return True


def _read_only_tool_call(call: Dict) -> bool:
    name, args_text, parsed = _tool_call_parts(call)
    if name in _READ_ONLY_TOOLS:
        return True
    if name not in {"bash", "shell"}:
        return False
    command = ""
    if isinstance(parsed, dict):
        command = str(parsed.get("command") or parsed.get("cmd") or "")
    if not command:
        command = args_text
    return _read_only_shell_for_compaction(command)


def _spam_signature(record: Dict) -> Optional[tuple]:
    if not record["read_only"] or record["error"]:
        return None
    command = record["args"]
    if record["name"] in {"bash", "shell"} and isinstance(record["parsed"], dict):
        command = str(record["parsed"].get("command") or record["parsed"].get("cmd") or "")
    normalized = re.sub(r"\d+", "#", str(command))
    if record["name"] in {"bash", "shell"} and re.search(r"\bgit\s+diff\b", normalized):
        normalized = normalized.split("git diff", 1)[0] + "git diff"
    return record["epoch"], record["name"], normalized


def prune_redundant_tool_noise(messages: List[Dict]) -> tuple[List[Dict], Dict[str, int]]:
    """Prune demonstrably redundant read-only exchanges from old input only.

    Exact call+output duplicates collapse to the newest copy within the same
    mutation epoch. Six or more normalized read-only variants collapse to
    their first and last examples. Mutations, failures, and prose remain.
    """
    work = copy.deepcopy(list(messages or []))
    records: List[Dict] = []
    result_records: Dict[int, Dict] = {}
    epoch = 0
    for index, message in enumerate(work):
        if not isinstance(message, dict) or message.get("role") != "assistant":
            continue
        calls = [c for c in (message.get("tool_calls") or []) if isinstance(c, dict)]
        if not calls:
            continue
        tool_results: List[tuple[int, Dict]] = []
        cursor = index + 1
        while cursor < len(work) and isinstance(work[cursor], dict) and work[cursor].get("role") == "tool":
            tool_results.append((cursor, work[cursor]))
            cursor += 1
        by_id = {m.get("tool_call_id"): (mi, m) for mi, m in tool_results if m.get("tool_call_id")}
        for call_index, call in enumerate(calls):
            name, args, parsed = _tool_call_parts(call)
            matched = by_id.get(call.get("id"))
            if matched is None and call_index < len(tool_results):
                matched = tool_results[call_index]
            result_index, result = matched if matched else (None, {})
            output = _content_as_text(result.get("content"))
            read_only = _read_only_tool_call(call)
            if not read_only:
                epoch += 1
            record = {
                "message_index": index, "call_index": call_index,
                "result_index": result_index, "name": name, "args": args,
                "parsed": parsed, "output": output, "read_only": read_only,
                "error": bool(re.search(r"(?:\[exit_code:|\btraceback\b|\berror\b|\bfailed\b)", output, re.I)),
                "epoch": epoch,
            }
            records.append(record)
            if result_index is not None:
                result_records[result_index] = record

    pruned: set[tuple[int, int]] = set()
    latest_exact: Dict[tuple, Dict] = {}
    for record in records:
        if not record["read_only"] or record["error"]:
            continue
        key = (record["epoch"], record["name"], record["args"], record["output"])
        previous = latest_exact.get(key)
        if previous is not None:
            pruned.add((previous["message_index"], previous["call_index"]))
        latest_exact[key] = record

    families: Dict[tuple, List[Dict]] = {}
    for record in records:
        identity = (record["message_index"], record["call_index"])
        signature = _spam_signature(record)
        if identity not in pruned and signature is not None:
            families.setdefault(signature, []).append(record)
    for family in families.values():
        if len(family) < 6:
            continue
        for record in family[1:-1]:
            pruned.add((record["message_index"], record["call_index"]))

    rebuilt: List[Dict] = []
    for index, message in enumerate(work):
        if index in result_records:
            record = result_records[index]
            if (record["message_index"], record["call_index"]) in pruned:
                continue
        if isinstance(message, dict) and message.get("role") == "assistant" and message.get("tool_calls"):
            kept_calls = [
                call for call_index, call in enumerate(message["tool_calls"])
                if (index, call_index) not in pruned
            ]
            if len(kept_calls) != len(message["tool_calls"]):
                message = dict(message)
                if kept_calls:
                    message["tool_calls"] = kept_calls
                else:
                    message.pop("tool_calls", None)
                if not kept_calls and not _content_as_text(message.get("content")):
                    continue
        rebuilt.append(message)
    stats = {
        "pruned_calls": len(pruned),
        "pruned_results": sum(
            1 for index, record in result_records.items()
            if (record["message_index"], record["call_index"]) in pruned
        ),
    }
    return rebuilt, stats


def _is_compaction_summary_message(message: Dict) -> bool:
    metadata = message.get("metadata") if isinstance(message, dict) else None
    if isinstance(metadata, dict) and metadata.get("compacted"):
        return True
    content = _content_as_text(message.get("content")) if isinstance(message, dict) else ""
    return content.lstrip().startswith("[Conversation summary")


def _prepare_summary_source(
    older: List[Dict], prior_summaries: Optional[List[Dict]] = None,
) -> tuple[List[Dict], Dict[str, int]]:
    from src.tool_replay import replay_tool_events_as_native

    raw_source = list(prior_summaries or []) + list(older or [])
    source = copy.deepcopy([
        message.to_dict() if hasattr(message, "to_dict") else message
        for message in raw_source
    ])
    replay_tool_events_as_native(
        source, max_events_per_turn=200, max_chars_per_turn=0,
        respect_disabled_tools=False, prune_spam=False,
    )
    return prune_redundant_tool_noise(source)


def _summary_token_budget(source_tokens: int) -> int:
    return max(
        SUMMARY_MAX_TOKENS,
        min(SUMMARY_MAX_TOKENS_HARD, source_tokens // SUMMARY_REPLACE_FRACTION),
    )


_REQUIRED_SUMMARY_HEADINGS = (
    "User Goal", "What Was Done", "Current State", "Pending / Next Steps", "Key Context",
)


def _summary_validation_error(summary: str, source_text: str) -> str:
    if len(summary.strip()) < 40:
        return "summary is empty or too short to preserve state"
    for heading in _REQUIRED_SUMMARY_HEADINGS:
        pattern = rf"(?im)^\s{{0,3}}#{{1,6}}\s+(?:\d+[.)]\s*)?{re.escape(heading)}\s*:?\s*$"
        if not re.search(pattern, summary):
            return f"missing required heading: {heading}"
    compact_summary = re.sub(r"\s+", " ", summary).strip()
    compact_source = re.sub(r"\s+", " ", source_text).strip()
    if len(compact_summary) >= 200 and compact_summary in compact_source:
        return "summary copies the source instead of compacting it"
    return ""


@dataclass
class CompactionSummaryResult:
    text: str
    budget: int
    source_tokens: int
    pruned_calls: int = 0
    pruned_results: int = 0
    truncated: bool = False


async def generate_compaction_summary(
    older: List[Dict],
    *,
    endpoint_url: str,
    model: str,
    headers: Optional[Dict] = None,
    owner: Optional[str] = None,
    session=None,
    prior_summaries: Optional[List[Dict]] = None,
    compaction_count: Optional[int] = None,
) -> CompactionSummaryResult:
    """Shared prune-first, high-fidelity summarizer for auto/manual compaction."""
    prepared, prune_stats = _prepare_summary_source(older, prior_summaries)
    util_url, util_model, util_headers = resolve_endpoint(
        "utility", fallback_url=endpoint_url, fallback_model=model,
        fallback_headers=headers, owner=owner,
    )
    compact_url = util_url or endpoint_url
    compact_model = util_model or model
    compact_headers = util_headers if util_url else headers
    summary_context = get_context_length(compact_url, compact_model)
    input_budget_chars = int(summary_context * 0.55 / 0.3)
    convo_text = _build_convo_text(prepared, max_chars=input_budget_chars)
    source_tokens = estimate_tokens(prepared)
    budget = _summary_token_budget(source_tokens)
    if not convo_text.strip():
        return CompactionSummaryResult("", budget, 0, **prune_stats)

    prior_count = compaction_count
    if prior_count is None:
        prior_count = sum(1 for m in prepared if _is_compaction_summary_message(m))
    prompt = SELF_SUMMARY_SYSTEM_PROMPT.replace(
        "{count}", str(len(older)),
    ).replace("{n}", str(prior_count + 1)).replace("{budget}", str(budget))
    base_messages = [
        {"role": "system", "content": prompt},
        {"role": "user", "content": convo_text},
    ]

    async def _summarize(max_tokens: int, repair: bool):
        messages = base_messages
        if repair:
            messages = [dict(base_messages[0]), dict(base_messages[1])]
            messages[0]["content"] += (
                "\n\nThe previous answer failed validation. Return a genuine structured "
                "summary with every required heading; do not echo the transcript or tool output."
            )
        result = await llm_call_async(
            compact_url, compact_model, messages,
            temperature=0.2, max_tokens=max_tokens, headers=compact_headers,
            timeout=30,
            reasoning_effort=effort_for_call(compact_url, compact_model, owner, session),
            disable_thinking=True, return_finish_reason=True,
        )
        return result if isinstance(result, tuple) else (result, None)

    summary = ""
    finish_reason = None
    final_budget = budget
    repair_next = False
    for attempt in range(2):
        raw_summary, finish_reason = await _summarize(final_budget, repair=repair_next)
        summary = normalize_compaction_summary(raw_summary)
        if not summary:
            return CompactionSummaryResult("", final_budget, source_tokens, **prune_stats)
        validation_error = _summary_validation_error(summary, convo_text)
        truncated = finish_reason in ("length", "max_tokens")
        if attempt == 0 and truncated and final_budget < SUMMARY_MAX_TOKENS_HARD:
            final_budget = SUMMARY_MAX_TOKENS_HARD
            repair_next = False
            continue
        if attempt == 0 and validation_error:
            repair_next = True
            continue
        if validation_error:
            raise ValueError(f"Compaction summary rejected: {validation_error}")
        break

    truncated = finish_reason in ("length", "max_tokens")
    if truncated:
        summary = summary.rstrip() + (
            "\n\n[Summary truncated at max tokens — some details may be missing]"
        )
    return CompactionSummaryResult(
        summary, final_budget, source_tokens,
        pruned_calls=prune_stats["pruned_calls"],
        pruned_results=prune_stats["pruned_results"],
        truncated=truncated,
    )


def normalize_compaction_summary(summary: str) -> str:
    """Remove redundant leading title text before adding our wrapper.

    Merge repair (2026-10-23): upstream's think-blind duplicate of this
    function shadowed the fork's _strip_think_blocks variant (second def
    wins in Python), re-opening the reasoning leak the August regression
    tests guard against. Fork variant kept; duplicate deleted.
    """
    text = (summary or "").strip()
    text = _strip_think_blocks(text)
    text = re.sub(r"^(?:#{1,3}\s*)?Conversation Summary\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^\*\*Conversation Summary\*\*\s*", "", text, flags=re.IGNORECASE)
    return text.lstrip()


def _sanitize_tool_messages(msgs: List[Dict]) -> List[Dict]:
    """Drop orphaned `tool` messages and dangling assistant `tool_calls`.

    OpenAI's API requires every `role:"tool"` message to immediately
    follow an assistant message that carries `tool_calls` (or another
    tool message in the same batch). Front-trimming the history can cut
    the assistant `tool_calls` parent while keeping its tool responses,
    which triggers: "messages with role 'tool' must be a response to a
    preceding message with 'tool_calls'". This pass repairs that:
      - drops `tool` messages with no valid preceding tool_calls
      - drops assistant `tool_calls` messages whose tool responses were
        all trimmed away (some providers reject unanswered tool_calls)
    """
    # Pass 1: drop orphan tool messages.
    cleaned: List[Dict] = []
    in_batch = False  # are we right after an assistant tool_calls (or mid-batch)?
    for m in msgs:
        role = m.get("role")
        if role == "tool":
            if in_batch:
                cleaned.append(m)
            # else: orphan — drop
            continue
        if role == "assistant" and m.get("tool_calls"):
            in_batch = True
        else:
            in_batch = False
        cleaned.append(m)

    # Pass 2: drop assistant tool_calls messages that have NO following
    # tool response (dangling) — walk backwards so we know what follows.
    out: List[Dict] = []
    for i, m in enumerate(cleaned):
        if m.get("role") == "assistant" and m.get("tool_calls"):
            nxt = cleaned[i + 1] if i + 1 < len(cleaned) else None
            if not (nxt and nxt.get("role") == "tool"):
                # Dangling tool_calls — keep the message but strip the
                # tool_calls so it's a plain assistant turn (preserves any
                # text content the model produced alongside the calls).
                m = {k: v for k, v in m.items() if k != "tool_calls"}
                if not (m.get("content") or "").strip():
                    continue  # nothing left worth keeping
        out.append(m)
    return out


def _message_text_token_estimate(text: str) -> int:
    if not isinstance(text, str):
        return 4
    return estimate_text_tokens(text) + 4


def _truncate_text_to_token_budget(text: str, token_budget: int) -> str:
    """Trim a too-large current user message instead of dropping it entirely."""
    if token_budget <= 32:
        return "[Current user message omitted: it exceeded the model context window.]"

    if not isinstance(text, str):
        # This helper is typed/used as text downstream, so return an empty
        # string rather than the raw non-string (which would move the crash
        # into the caller that concatenates/measures the result).
        return ""
    if estimate_text_tokens(text) <= token_budget - 16:
        return text

    notice = (
        "\n\n[Notice: the pasted message was too large for this model's context "
        "window, so Odysseus kept the beginning and end.]"
    )
    # Binary replacement characters and dense scripts can approach one token
    # per character, while ASCII prose is closer to the historical 0.3 ratio.
    # Find the largest head/tail sample that fits the shared estimator instead
    # of guessing a character count from one language family.
    target = max(64, token_budget - estimate_text_tokens(notice) - 16)
    low, high = 1, len(text)
    best = 1
    while low <= high:
        keep_chars = (low + high) // 2
        head_len = max(1, int(keep_chars * 0.7))
        tail_len = max(0, keep_chars - head_len)
        sample = text[:head_len]
        if tail_len:
            sample += text[-tail_len:]
        if estimate_text_tokens(sample) <= target:
            best = keep_chars
            low = keep_chars + 1
        else:
            high = keep_chars - 1
    head_len = max(1, int(best * 0.7))
    tail_len = max(0, best - head_len)
    tail = text[-tail_len:].lstrip() if tail_len else ""
    return text[:head_len].rstrip() + notice + ("\n\n" + tail if tail else "")


def _truncate_tool_call_args(msg: Dict[str, Any], token_budget: int) -> Dict[str, Any]:
    """Shrink oversized assistant ``tool_calls`` arguments to fit ``token_budget``.

    A tool-only turn persists ``content=None`` with its whole payload in
    ``tool_calls[].function.arguments`` (e.g. a large create_document body), which
    the text-content truncation can't reach — so the message could stay over
    budget and the upstream call would 400. Replace each argument string that
    overflows its share of the budget with a small valid-JSON placeholder,
    preserving ``id``/``type``/``function.name`` so tool/result pairing and
    provider validation are unaffected. Returns msg unchanged when there is
    nothing oversized.
    """
    tool_calls = msg.get("tool_calls")
    if not isinstance(tool_calls, list) or not tool_calls:
        return msg
    # Budget left after whatever content survived (estimate_tokens counts tool
    # arguments too, so measure content alone here).
    content_tokens = estimate_tokens([{"role": msg.get("role", "assistant"), "content": msg.get("content")}])
    per_call = max(16, (max(0, token_budget - content_tokens)) // len(tool_calls))
    new_calls = []
    changed = False
    for tc in tool_calls:
        fn = tc.get("function") if isinstance(tc, dict) else None
        args = fn.get("arguments") if isinstance(fn, dict) else None
        if isinstance(args, str) and estimate_text_tokens(args) > per_call:
            new_fn = dict(fn)
            new_fn["arguments"] = json.dumps({"_truncated_for_context": len(args)})
            new_tc = dict(tc)
            new_tc["function"] = new_fn
            new_calls.append(new_tc)
            changed = True
        else:
            new_calls.append(tc)
    if not changed:
        return msg
    out = dict(msg)
    out["tool_calls"] = new_calls
    return out


def _truncate_message_to_token_budget(msg: Dict[str, Any], token_budget: int) -> Dict[str, Any]:
    """Return a copy of msg whose text content (and tool-call args) fit token_budget."""
    out = dict(msg)
    content = out.get("content", "")
    if isinstance(content, str):
        out["content"] = _truncate_text_to_token_budget(content, token_budget)
    elif isinstance(content, list):
        remaining = token_budget
        new_content = []
        for item in content:
            if not isinstance(item, dict) or item.get("type") != "text":
                new_content.append(item)
                continue
            text = item.get("text", "")
            truncated = _truncate_text_to_token_budget(text, remaining)
            cloned = dict(item)
            cloned["text"] = truncated
            new_content.append(cloned)
            remaining -= _message_text_token_estimate(truncated)
        out["content"] = new_content
    # A tool-only turn (content=None) carries its payload in tool_calls args,
    # which the branches above can't shrink — handle it so the message can fit.
    return _truncate_tool_call_args(out, token_budget)


def trim_for_context(messages: List[Dict], context_length: int, reserve_tokens: int = 512) -> List[Dict]:
    """Trim system messages to fit within context_length.

    For small-context models, progressively strips:
    1. RAG/memory system messages (keep preset system prompt)
    2. Older conversation turns
    Reserves space for the response.
    """
    budget = context_length - reserve_tokens
    used = estimate_tokens(messages)
    if used <= budget:
        return messages

    logger.info(f"Trimming messages: {used} tokens > {budget} budget (ctx={context_length})")

    # Separate system messages from conversation.
    # Messages marked _protected (e.g. active document) are never trimmed.
    system_msgs = []
    protected_msgs = []
    convo_msgs = []
    for msg in messages:
        if msg.get("_protected"):
            protected_msgs.append(msg)
        elif msg.get("role") == "system":
            system_msgs.append(msg)
        else:
            convo_msgs.append(msg)

    # Protected messages count toward budget but are never dropped
    protected_tokens = estimate_tokens(protected_msgs)
    budget -= protected_tokens

    # Priority: keep first system msg (preset prompt), drop others (memory, RAG, memo).
    # Exception: a research-spinoff primer (the seeded report that grounds a
    # "Discuss" chat) must never be dropped — it is the conversation's whole
    # knowledge base. Treat any system message carrying research_spinoff_from
    # metadata as essential alongside the leading system prompt.
    def _is_research_primer(m):
        return bool((m.get("metadata") or {}).get("research_spinoff_from"))

    def _is_compaction_summary(m):
        content = m.get("content")
        return isinstance(content, str) and content.lstrip().startswith(
            ("[Conversation summary", "Conversation Summary")
        )

    _primers = [m for m in system_msgs if _is_research_primer(m)]
    _summaries = [m for m in system_msgs if _is_compaction_summary(m)]
    _non_essential = [
        m for m in system_msgs
        if not _is_research_primer(m) and not _is_compaction_summary(m)
    ]
    # The base prompt and the conversation summary are the minimum state
    # needed to continue a task. Summaries used to be classified as ordinary
    # extra system context, so a large route prompt could trim them away right
    # after compaction and send the model the same lost-context request again.
    essential_system = (
        (_non_essential[:1] if _non_essential else [])
        + _primers
        + _summaries
    )
    extra_system = _non_essential[1:]

    # Try dropping extra system messages one by one (from the end)
    trimmed = essential_system + convo_msgs
    if estimate_tokens(trimmed) <= budget:
        # Dropping extras was enough — try adding back some
        result = list(essential_system)
        for msg in extra_system:
            candidate = result + [msg] + convo_msgs
            if estimate_tokens(candidate) <= budget:
                result.append(msg)
            else:
                break
        return _sanitize_tool_messages(result + protected_msgs + convo_msgs)

    # Still too big — truncate the first system message (but keep more than 500 chars)
    if essential_system:
        sys_text = essential_system[0].get("content", "")
        if len(sys_text) > 2000:
            truncated_system = dict(essential_system[0])
            truncated_system["content"] = sys_text[:2000] + "\n[System prompt truncated for context limits]"
            essential_system[0] = truncated_system
            trimmed = essential_system + convo_msgs
            if estimate_tokens(trimmed) <= budget:
                return _sanitize_tool_messages(essential_system + protected_msgs + convo_msgs)

    # Still too big — drop older conversation turns BUT always keep the latest
    # user turn. After a tool round the final message is usually an assistant
    # tool-call or a tool result, not the user's request; treating the last
    # message as "current" drops the real question and lets the model answer
    # stale context on the follow-up round.
    PROTECT_RECENT = 10
    def _is_direct_user_message(message: Dict) -> bool:
        # Qwen transports runtime corrections as user-role messages. Their
        # server-owned provenance must not make them replace the real request
        # as the protected tail's anchor. Never infer this from prompt wording.
        if message.get("role") != "user" or message.get("_harness_control"):
            return False
        metadata = message.get("metadata") or {}
        # Textual tool transports intentionally wrap external results as user
        # messages. They are context for the request, not a new request.
        return not (
            metadata.get("trusted") is False
            and bool(metadata.get("source"))
        )

    latest_user_idx = -1
    for idx in range(len(convo_msgs) - 1, -1, -1):
        if _is_direct_user_message(convo_msgs[idx]):
            latest_user_idx = idx
            break
    if latest_user_idx < 0:
        # Preserve the historical fallback for callers that only supply
        # synthetic context and no direct user turn.
        for idx in range(len(convo_msgs) - 1, -1, -1):
            if convo_msgs[idx].get("role") == "user":
                latest_user_idx = idx
                break
    if latest_user_idx >= 0:
        current_tail = convo_msgs[latest_user_idx:]
        prior_convo = convo_msgs[:latest_user_idx]
    else:
        current_tail = convo_msgs[-1:] if convo_msgs else []
        prior_convo = convo_msgs[:-1] if convo_msgs else []

    recent_prior_count = max(0, PROTECT_RECENT - len(current_tail))
    if len(prior_convo) > recent_prior_count:
        old_msgs = prior_convo[:-recent_prior_count] if recent_prior_count else prior_convo[:]
        recent_msgs = (prior_convo[-recent_prior_count:] if recent_prior_count else []) + current_tail
        while old_msgs and estimate_tokens(essential_system + old_msgs + recent_msgs) > budget:
            old_msgs.pop(0)
        convo_msgs = old_msgs + recent_msgs
    else:
        while prior_convo and estimate_tokens(essential_system + prior_convo + current_tail) > budget:
            prior_convo.pop(0)
        convo_msgs = prior_convo + current_tail

    # If the current request + tool tail is still too large, shrink that tail
    # instead of dropping the latest user turn. Native tool responses can be
    # huge (web search/fetch), and preserving a truncated source block is better
    # than sending the model a prompt with no active user request.
    if current_tail and estimate_tokens(essential_system + protected_msgs + convo_msgs) > budget:
        tail_start = len(convo_msgs) - len(current_tail)
        prefix = essential_system + protected_msgs + convo_msgs[:tail_start]
        available_for_tail = max(64 * len(current_tail), budget - estimate_tokens(prefix))
        per_tail_msg = max(64, available_for_tail // max(1, len(current_tail)))
        convo_msgs[tail_start:] = [
            _truncate_message_to_token_budget(msg, per_tail_msg)
            for msg in current_tail
        ]

    # Last ditch: if the tool tail still cannot fit, keep only the latest user
    # message (truncated if needed). Losing source output is bad; losing the user
    # request is worse and caused visibly crossed answers.
    if current_tail and estimate_tokens(essential_system + protected_msgs + convo_msgs) > budget:
        latest_user = next(
            (m for m in current_tail if _is_direct_user_message(m)),
            next((m for m in current_tail if m.get("role") == "user"), current_tail[0]),
        )
        prefix = essential_system + protected_msgs
        available_for_current = max(64, budget - estimate_tokens(prefix))
        convo_msgs = [_truncate_message_to_token_budget(latest_user, available_for_current)]

    result = _sanitize_tool_messages(essential_system + protected_msgs + convo_msgs)
    logger.info(f"Trimmed to {estimate_tokens(result)} tokens ({len(result)} messages)")
    return result


async def maybe_compact(
    session,
    endpoint_url: str,
    model: str,
    messages: List[Dict],
    headers: Optional[Dict] = None,
    force_threshold_tokens: Optional[int] = None,
    owner: Optional[str] = None,
    *,
    persist: bool = True,
    compaction_state: Optional[Dict[str, Any]] = None,
    deterministic: bool = False,
    context_length: Optional[int] = None,
) -> tuple:
    """Check context usage and compact if above threshold.


    ``context_length`` lets a caller that already resolved the turn's window
    supply it, so this helper does not query the endpoint a second time.

    With `force_threshold_tokens` set, compaction triggers at either the
    absolute accumulated count or the configured percentage, whichever comes
    first (used by the agent loop to bound a single multi-round request).


    Returns (messages, context_length, was_compacted).
    """
    if context_length is None:
        context_length = get_context_length(endpoint_url, model)
    used = estimate_tokens(messages)
    pct = (used / context_length) * 100 if context_length else 0
    threshold = auto_compact_threshold_percent()


    if force_threshold_tokens is not None and force_threshold_tokens > 0 and used >= force_threshold_tokens:
        logger.info(
            f"Context at {used} tokens — force-compacting (threshold={force_threshold_tokens})"
        )
    else:
        if pct < threshold:
            return messages, context_length, False
        logger.info(
            f"Context at {pct:.1f}% ({used}/{context_length} tokens) — compacting"
        )


    if deterministic:
        # Unattended workers must not compete with policy generation for the
        # same saturated endpoint just to summarize their own transcript. Trim
        # to 75% so the next tool round has useful headroom. This path is not
        # persisted into interactive history and preserves the active request
        # through trim_for_context's protected-tail rules.
        reserve_tokens = max(512, int(context_length * 0.25))
        compacted = trim_for_context(
            messages,
            context_length,
            reserve_tokens=reserve_tokens,
        )
        changed = compacted != messages
        if changed:
            logger.info(
                "Deterministically compacted: %s -> %s tokens (%s -> %s messages)",
                used,
                estimate_tokens(compacted),
                len(messages),
                len(compacted),
            )
        return compacted, context_length, changed

    # Split into system preface and conversation
    all_system_msgs = []
    convo_msgs = []
    for msg in messages:
        if msg.get("role") == "system":
            all_system_msgs.append(msg)
        else:
            convo_msgs.append(msg)

    prior_summaries = [m for m in all_system_msgs if _is_compaction_summary_message(m)]
    system_msgs = [m for m in all_system_msgs if not _is_compaction_summary_message(m)]

    if len(convo_msgs) < 4:
        return messages, context_length, False

    # Split conversation: summarize older half, keep recent half
    split_point = len(convo_msgs) // 2
    older = convo_msgs[:split_point]
    recent = convo_msgs[split_point:]

    try:
        summary_result = await generate_compaction_summary(
            older,
            endpoint_url=endpoint_url,
            model=model,
            headers=headers,
            owner=owner,
            session=session,
            prior_summaries=prior_summaries,
            compaction_count=len(prior_summaries),
        )
    except Exception as e:
        logger.error(f"Compaction summary failed: {e}")
        # Degrade gracefully: keep the conversation intact rather than
        # silently dropping the older half. was_compacted=False signals the
        # caller nothing was summarized; trim_for_context handles length.
        return messages, context_length, False
    summary = summary_result.text
    if not summary.strip() and summary_result.source_tokens > 0:
        logger.error(
            "Compaction summary empty — skipping compaction instead of "
            "persisting an empty summary",
        )
        return messages, context_length, False

    prune_stats = {
        "pruned_calls": summary_result.pruned_calls,
        "pruned_results": summary_result.pruned_results,
    }
    summary_msg = {
        "role": "system",
        "content": f"[Conversation summary — earlier messages were compacted]\n{summary}",
        "metadata": {"compacted": True, "summarized_count": len(older), **prune_stats},
    }

    compacted = system_msgs + ([summary_msg] if summary.strip() else []) + recent

    # Update session history to match. split_point is indexed against
    # convo_msgs, which mixes ephemeral preface injections (memory, RAG,
    # search context, date context) into the conversation — a raw
    # system_msg_count offset assumed the message list mirrored history and
    # shifted the slice, permanently dropping recent turns from the
    # persisted transcript (2026-08-08, see changelog). Map the split onto
    # session.history via _db_id matching; if the mapping can't be
    # established, leave history untouched rather than risk corrupting it.
    # Deferred routes (persist=False) record the plan in compaction_state
    # and apply it after the winning route commits — the mapping then runs
    # against the resolved session (it may be None at construction time).
    history_split = (
        _map_convo_split_to_history(session, messages, split_point)
        if session is not None else None
    )
    if compaction_state is not None:
        compaction_state.update({
            "split_point": split_point,
            "messages": messages,
            "history_split": history_split,
            "summary": summary,
            "prune_stats": prune_stats,
            "applied": False,
        })
    if persist:
        if history_split is not None:
            _update_session_history(session, history_split, summary, prune_stats=prune_stats)
            if compaction_state is not None:
                compaction_state["applied"] = True

    new_used = estimate_tokens(compacted)
    logger.info(
        f"Compacted: {used} -> {new_used} tokens "
        f"({len(older)} messages summarized, {len(recent)} kept; "
        f"{summary_result.pruned_calls} redundant tool calls pruned)"
    )

    return compacted, context_length, True


def _map_convo_split_to_history(session, messages, split_point):
    """Map a convo_msgs split index back to an index into session.history.

    `messages` = ephemeral preface (system prompts + user-role injections
    like search context / date context) + the persisted history, so the
    split computed on convo_msgs does not translate directly to
    session.history. History messages are matched by ``_db_id`` metadata
    (falling back to role+content for never-persisted messages) and
    counted in order across the summarized range; leading system messages
    in history (prior compaction summaries) fold into the summarized
    portion.

    Returns None when the mapping can't be established — the caller then
    leaves history untouched (safe) instead of corrupting it.
    """
    if not session or not getattr(session, "history", None):
        return None
    convo_msgs = [m for m in messages if m.get("role") != "system"]
    if split_point <= 0 or split_point >= len(convo_msgs):
        return None

    hist_msgs = [
        m for m in session.history
        if (m.metadata or {}).get("source") != "slash"
    ]
    if not hist_msgs:
        return None

    anchor_idx = next(
        (i for i, m in enumerate(hist_msgs) if m.role != "system"), None
    )
    if anchor_idx is None:
        return None
    anchor = hist_msgs[anchor_idx]

    def _same_message(hist_msg, convo_msg):
        hid = (hist_msg.metadata or {}).get("_db_id")
        cid = (convo_msg.get("metadata") or {}).get("_db_id")
        if hid and cid:
            return hid == cid
        return (
            hist_msg.role == convo_msg.get("role")
            and hist_msg.content == convo_msg.get("content")
        )

    # Locate the first history message inside convo_msgs
    start = None
    for i, cm in enumerate(convo_msgs):
        if _same_message(anchor, cm):
            start = i
            break
    if start is None:
        return None

    # Walk the summarized range, counting history messages it covers.
    # Ephemeral wedges (date context, etc.) don't match and don't advance.
    idx = anchor_idx
    count = 0
    for k in range(start, split_point):
        if idx >= len(hist_msgs):
            break
        if _same_message(hist_msgs[idx], convo_msgs[k]):
            count += 1
            idx += 1
    if count == 0:
        return None

    # Leading system messages (prior compaction summaries) are replaced by
    # this summary, so they count toward the summarized portion too.
    return anchor_idx + count


def _update_session_history(
    session, history_split: int, summary: str,
    *, prune_stats: Optional[Dict[str, int]] = None,
):
    """Replace the older portion of session.history with the summary.

    `history_split` is an index into session.history: everything before it
    is summarized away, everything from it on is kept verbatim. The
    summary is prepended so the transcript reads [summary, recent…] — the
    same layout as the manual compact path.
    """
    if not session or not hasattr(session, "history"):
        return
    if history_split <= 0 or history_split >= len(session.history):
        logger.warning(
            "Compaction: skipping history rewrite (history_split=%s, history_len=%s)",
            history_split, len(session.history),
        )
        return

    summary = normalize_compaction_summary(summary)
    metadata = {"compacted": True, "summarized_count": history_split}
    metadata.update(prune_stats or {})
    summary_msg = ChatMessage(
        role="system",
        content=f"[Conversation summary]\n{summary}",
        metadata=metadata,
    )
    new_history = ([summary_msg] if summary.strip() else []) + list(session.history[history_split:])
    if len(new_history) >= len(session.history):
        logger.warning(
            "Compaction: refusing non-shrinking history rewrite "
            "(history_split=%s, history_len=%s)",
            history_split, len(session.history),
        )
        return
    try:
        from core.models import get_session_manager_instance
        manager = get_session_manager_instance()
    except Exception:
        manager = None
    if manager and getattr(session, "id", None):
        if manager.replace_messages(session.id, new_history):
            return
    session.history = new_history


def apply_compaction_state(session, compaction_state: Optional[Dict[str, Any]]) -> bool:
    """Persist a route-specific compaction after that route commits output.

    Candidate prompts may be compacted speculatively while an explicit
    foreground fallback chain is being tried.  Persisting at construction time
    would let an unavailable route rewrite history before another route answers,
    so callers hold this small plan and apply only the winning route's plan.

    The plan stores the convo-index split plus the message list it was computed
    against; the convo-to-history mapping (2026-08-08) runs here against the
    resolved session — either eagerly recorded at construction time (session
    was available) or deferred to now (session was None during speculation).
    """
    state = compaction_state if isinstance(compaction_state, dict) else None
    if not state or state.get("applied"):
        return False
    summary = state.get("summary")
    split_point = state.get("split_point")
    if not isinstance(summary, str) or not isinstance(split_point, int):
        return False
    history_split = state.get("history_split")
    if not isinstance(history_split, int):
        messages = state.get("messages")
        if not isinstance(messages, list):
            return False
        history_split = _map_convo_split_to_history(session, messages, split_point)
        if history_split is None:
            logger.warning(
                "Compaction: deferred plan dropped — history mapping failed "
                "(split_point=%s, history_len=%s)",
                split_point, len(getattr(session, "history", []) or []),
            )
            return False
        state["history_split"] = history_split
    _update_session_history(
        session, history_split, summary,
        prune_stats=state.get("prune_stats"),
    )
    state["applied"] = True
    return True


def apply_compaction_state_for_session(
    session_id: Optional[str],
    compaction_state: Optional[Dict[str, Any]],
) -> bool:
    """Resolve an in-memory session and apply a deferred compaction plan."""
    if not session_id:
        return False
    try:
        from core.models import get_session_manager_instance

        manager = get_session_manager_instance()
        session = manager.get_session(session_id) if manager else None
    except Exception:
        session = None
    return apply_compaction_state(session, compaction_state) if session else False
