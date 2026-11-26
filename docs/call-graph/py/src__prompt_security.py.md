# `src/prompt_security.py` — definitions & call sites

3 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_escape_guard_markers` — function, line 44
- **called from:**
- `src/prompt_security.py:70`
- `src/prompt_security.py:91`
- `tests/test_prompt_security.py:28`
- `tests/test_prompt_security.py:32`
- `tests/test_prompt_security.py:37`
- `tests/test_prompt_security.py:46`

## `_sanitize_label` — function, line 58
- **called from:**
- `src/prompt_security.py:89`
- `tests/test_prompt_security.py:54`
- `tests/test_prompt_security.py:61`
- `tests/test_prompt_security.py:68`
- `tests/test_prompt_security.py:74`
- `tests/test_prompt_security.py:80`
- `tests/test_prompt_security.py:86`

## `untrusted_context_message` — function, line 74
- **called from:**
- `routes/chat_helpers.py:1438`
- `routes/chat_helpers.py:1451`
- `routes/chat_helpers.py:1459`
- `routes/chat_routes.py:113`
- `routes/chat_routes.py:2542`
- `routes/chat_routes.py:5671`
- `services/skills/job_coordinator.py:85`
- `services/skills/prompts.py:36`
- `src/agent_loop.py:4503`
- `src/agent_loop.py:4526`
- `src/agent_loop.py:4562`
- `src/agent_loop.py:8961`
- `src/agent_loop.py:11715`
- `src/agent_loop.py:11870`
- `src/agent_loop.py:13561`
- `src/agent_loop.py:15032`
- `src/agent_loop.py:15115`
- `src/agent_loop.py:15185`
- `src/agent_loop.py:15390`
- `src/agent_loop.py:15405`
- `src/agent_loop.py:15444`
- `src/agent_loop.py:16473`
- `src/agent_loop.py:16509`
- `src/agent_loop.py:20289`
- `src/agent_loop.py:20312`
- `src/agent_loop.py:20649`
- `src/background_tool_jobs.py:25`
- `src/bg_monitor.py:43`
- `src/chat_processor.py:332`
- `src/chat_processor.py:356`
- `src/chat_processor.py:373`
- `src/chat_processor.py:425`
- `src/chat_processor.py:490`
- `src/chat_processor.py:516`
- `src/chat_processor.py:546`
- `src/chat_processor.py:572`
- `src/clean_agent_preview.py:4133`
- `src/clean_agent_preview.py:4316`
- `src/clean_agent_preview.py:4368`
- `src/clean_agent_preview.py:8740`
- `src/deep_research.py:1346`
- `src/email_task_intent.py:91`
- `tests/test_compact_memory_context.py:8`
- `tests/test_compact_memory_context.py:28`
- `tests/test_email_task_intent.py:104`
- `tests/test_external_context_tool_gate.py:505`
- `tests/test_external_context_tool_gate.py:518`
- `tests/test_external_context_tool_gate.py:519`
- `tests/test_external_context_tool_gate.py:535`
- `tests/test_external_context_tool_gate.py:1058`
- `tests/test_external_context_tool_gate.py:1131`
- `tests/test_external_context_tool_gate.py:1182`
- `tests/test_external_context_tool_gate.py:1229`
- `tests/test_external_context_tool_gate.py:1284`
- `tests/test_external_context_tool_gate.py:1343`
- `tests/test_external_context_tool_gate.py:1408`
- `tests/test_external_context_tool_gate.py:1462`
- `tests/test_minimal_native_tool_prompt.py:421`
- `tests/test_prompt_security.py:96`
- `tests/test_prompt_security.py:108`
- … +10 more (grep the name in repo)
