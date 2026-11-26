# `src/tool_replay.py` — definitions & call sites

15 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_format_output` — function, line 62
- **called from:**
- `src/tool_replay.py:81`
- `src/tool_replay.py:128`
- `src/tool_replay.py:222`
- `tests/test_tool_replay.py:70`

## `_format_event` — function, line 76
- **called from:**
- `src/tool_replay.py:130`

## `collect_prior_tool_event_groups` — function, line 93
- **called from:**
- `src/tool_replay.py:117`

## `prior_tool_outputs_context_message` — function, line 111
- **called from:**
- `routes/chat_helpers.py:1544`
- `tests/test_tool_replay.py:21`
- `tests/test_tool_replay.py:22`
- `tests/test_tool_replay.py:23`
- `tests/test_tool_replay.py:36`
- `tests/test_tool_replay.py:56`
- `tests/test_tool_replay.py:64`
- `tests/test_tool_replay.py:87`
- `tests/test_tool_replay.py:98`
- `tests/test_tool_replay.py:106`

## `_stable_call_id` — function, line 166
- **called from:**
- `src/tool_replay.py:216`

## `_native_args_for_event` — function, line 177
- **called from:**
- `src/tool_replay.py:220`

## `_event_round` — function, line 202
- **called from:**
- `src/tool_replay.py:235`

## `_event_failed` — function, line 209
- **called from:**
- `src/tool_replay.py:223`
- `src/tool_replay.py:243`

## `_native_pair` — function, line 213
- **called from:**
- `src/tool_replay.py:383`

## `_read_only_pair` — function, line 242
- **called from:**
- `src/tool_replay.py:304`

## `_prune_pairs_by_round` — function, line 254
- **called from:**
- `src/tool_replay.py:301`

## `_select_replay_pairs` — function, line 290
- **called from:**
- `src/tool_replay.py:382`

## `replay_tool_events_as_native` — function, line 324
- **called from:**
- `routes/chat_helpers.py:1531`
- `src/context_compactor.py:593`
- `tests/test_native_replay_hygiene.py:43`
- `tests/test_native_replay_hygiene.py:64`
- `tests/test_native_replay_hygiene.py:78`
- `tests/test_native_replay_hygiene.py:97`
- `tests/test_native_replay_hygiene.py:117`
- `tests/test_native_replay_hygiene.py:118`
- `tests/test_native_replay_hygiene.py:121`
- `tests/test_native_replay_hygiene.py:137`
- `tests/test_temporal_grounding_stamps.py:119`

## `inject_continue_separator` — function, line 458
- **called from:**
- `routes/chat_helpers.py:1590`

## `build_continue_separator_event` — function, line 501
- **called from:**
- `routes/chat_routes.py:1546`
