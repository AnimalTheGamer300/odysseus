# `src/subagent_sessions.py` — definitions & call sites

7 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_manager` — function, line 46
- **called from:**
- `src/subagent_sessions.py:75`
- `src/subagent_sessions.py:121`
- `tests/test_history_display_model_hydration.py:245`
- `tests/test_history_display_model_hydration.py:302`
- `tests/test_history_display_model_hydration.py:326`
- `tests/test_history_display_model_hydration.py:363`
- `tests/test_history_display_model_hydration.py:447`

## `_now_iso` — function, line 52
- **called from:**
- `services/memory/skill_format.py:414`
- `services/memory/skill_format.py:470`
- `src/subagent_sessions.py:85`
- `src/subagent_sessions.py:157`
- `tests/test_skill_format_timestamp.py:28`
- `tests/test_skill_format_timestamp.py:34`
- `tests/test_skill_format_timestamp.py:48`

## `begin_child_session` — function, line 56
- **called from:**
- `src/agent_tools/spawn_agent_tools.py:189`
- `tests/test_subagent_sessions.py:49`
- `tests/test_subagent_sessions.py:71`
- `tests/test_subagent_sessions.py:83`
- `tests/test_subagent_sessions.py:122`
- `tests/test_subagent_sessions.py:143`

## `finalize_child_session` — function, line 105
- **called from:**
- `src/agent_tools/spawn_agent_tools.py:280`
- `tests/test_subagent_sessions.py:87`
- `tests/test_subagent_sessions.py:126`

## `normalize_tool_event` — function, line 176
- **called from:**
- `src/agent_tools/spawn_agent_tools.py:256`
- `tests/test_subagent_sessions.py:162`

## `_child_summary` — function, line 195
- **called from:**
- `src/subagent_sessions.py:259`

## `get_subagent_panel` — function, line 229
- **called from:**
- `routes/session_routes.py:563`
- `tests/test_subagent_sessions.py:129`
- `tests/test_subagent_sessions.py:135`
- `tests/test_subagent_sessions.py:157`
- `tests/test_subagent_sessions.py:194`
- `tests/test_subagent_sessions.py:222`
