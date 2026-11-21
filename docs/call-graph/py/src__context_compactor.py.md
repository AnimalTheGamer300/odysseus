# `src/context_compactor.py` — definitions & call sites

37 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_content_as_text` — function, line 26
- **called from:**
- `src/context_compactor.py:114`
- `src/context_compactor.py:292`
- `src/context_compactor.py:507`
- `src/context_compactor.py:562`
- `src/context_compactor.py:579`
- `tests/test_context_compactor.py:275`
- `tests/test_context_compactor.py:280`
- `tests/test_context_compactor.py:287`
- `tests/test_context_compactor.py:290`

## `prune_multimodal_images` — function, line 48
- **called from:**
- `src/clean_agent_preview.py:6302`
- `src/llm_core.py:4640`
- `src/llm_core.py:4714`
- `tests/test_context_compactor.py:308`

## `_image_turn_label` — function, line 101
- **called from:**
- `src/context_compactor.py:159`

## `keep_recent_image_turns` — function, line 121
- **called from:**
- `src/clean_agent_preview.py:6303`
- `tests/test_vision_inline.py:130`
- `tests/test_vision_inline.py:150`
- `tests/test_vision_inline.py:158`
- `tests/test_vision_inline.py:168`

## `auto_compact_threshold_percent` — function, line 193
- **called from:**
- `routes/history/history_routes.py:1216`
- `routes/history/history_routes.py:1649`
- `routes/history/history_routes.py:1650`
- `src/context_compactor.py:1101`

## `mid_message_compact_trigger_tokens` — function, line 202
- **called from:**
- `src/agent_loop.py:26636`

## `_strip_think_blocks` — function, line 245
- **called from:**
- `src/agent_loop.py:565`
- `src/agent_loop.py:6405`
- `src/agent_loop.py:9154`
- `src/agent_loop.py:14493`
- `src/agent_loop.py:14507`
- `src/agent_loop.py:17254`
- `src/agent_loop.py:17915`
- `src/agent_loop.py:17962`
- `src/agent_loop.py:18182`
- `src/agent_loop.py:19465`
- `src/agent_loop.py:19486`
- `src/agent_loop.py:19504`
- `src/agent_loop.py:19520`
- `src/agent_loop.py:19531`
- `src/agent_loop.py:19923`
- `src/agent_loop.py:20318`
- `src/agent_loop.py:20721`
- `src/agent_loop.py:20730`
- `src/agent_loop.py:25727`
- `src/agent_loop.py:28696`
- `src/agent_loop.py:30504`
- `src/agent_loop.py:30607`
- `src/agent_loop.py:30616`
- `src/agent_loop.py:31293`
- `src/agent_loop.py:31425`
- `src/agent_loop.py:37427`
- `src/agent_loop.py:37798`
- `src/agent_loop.py:37879`
- `src/agent_loop.py:38246`
- `src/context_compactor.py:736`
- `tests/test_context_compactor.py:321`
- `tests/test_context_compactor.py:328`
- `tests/test_context_compactor.py:334`
- `tests/test_context_compactor.py:337`
- `tests/test_context_compactor.py:338`
- `tests/test_redos_think_blocks.py:60`
- `tests/test_redos_think_blocks.py:64`
- `tests/test_redos_think_blocks.py:65`
- `tests/test_redos_think_blocks.py:75`
- `tests/test_redos_think_blocks.py:85`

## `_message_excerpt` — function, line 258
- **called from:**
- `src/context_compactor.py:303`
- `src/context_compactor.py:318`
- `tests/test_context_compactor.py:353`
- `tests/test_context_compactor.py:357`
- `tests/test_context_compactor.py:364`
- `tests/test_context_compactor.py:365`

## `_build_convo_text` — function, line 279
- **called from:**
- `src/context_compactor.py:658`
- `tests/test_compaction_fidelity.py:77`
- `tests/test_context_compactor.py:374`
- `tests/test_context_compactor.py:382`

## `_tool_call_parts` — function, line 350
- **called from:**
- `src/context_compactor.py:453`
- `src/context_compactor.py:502`

## `_read_only_shell_for_compaction` — function, line 369
- **called from:**
- `src/context_compactor.py:463`
- `tests/test_compaction_fidelity.py:105`
- `tests/test_compaction_fidelity.py:115`

## `_read_only_tool_call` — function, line 452
- **called from:**
- `src/context_compactor.py:317`
- `src/context_compactor.py:508`
- `src/tool_replay.py:247`

## `_spam_signature` — function, line 466
- **called from:**
- `src/context_compactor.py:536`

## `prune_redundant_tool_noise` — function, line 478
- **called from:**
- `src/context_compactor.py:597`
- `src/tool_replay.py:274`
- `tests/test_compaction_fidelity.py:76`
- `tests/test_compaction_fidelity.py:92`
- `tests/test_compaction_fidelity.py:102`

## `_is_compaction_summary_message` — function, line 575
- **called from:**
- `src/context_compactor.py:300`
- `src/context_compactor.py:666`
- `src/context_compactor.py:1148`
- `src/context_compactor.py:1149`
- `tests/test_compaction_fidelity.py:237`

## `_prepare_summary_source` — function, line 583
- **called from:**
- `src/context_compactor.py:648`

## `_summary_token_budget` — function, line 600
- **called from:**
- `src/context_compactor.py:660`

## `_summary_validation_error` — function, line 612
- **called from:**
- `src/context_compactor.py:701`

## `CompactionSummaryResult` — class, line 627
- decorator: `dataclass`
- **called from:**
- `src/context_compactor.py:662`
- `src/context_compactor.py:700`
- `src/context_compactor.py:719`
- `tests/test_compaction_fidelity.py:203`
- `tests/test_compaction_fidelity.py:232`

## `generate_compaction_summary` — function (async), line 636
- **called from:**
- `routes/history/history_routes.py:1521`
- `routes/session_routes.py:1363`
- `src/context_compactor.py:1160`
- `tests/test_compaction_fidelity.py:139`
- `tests/test_compaction_fidelity.py:166`

## `_summarize` — function (async), line 675
- **called from:**
- `src/context_compactor.py:697`
- `tests/cli/test_research_cli_preview.py:23`
- `tests/test_background_tool_jobs.py:188`

## `normalize_compaction_summary` — function, line 727
- **called from:**
- `src/context_compactor.py:698`
- `src/context_compactor.py:1328`
- `tests/test_context_compactor.py:346`

## `_sanitize_tool_messages` — function, line 742
- **called from:**
- `src/context_compactor.py:975`
- `src/context_compactor.py:986`
- `src/context_compactor.py:1065`

## `_message_text_token_estimate` — function, line 788
- **called from:**
- `src/context_compactor.py:894`
- `tests/test_context_compactor_nonstring.py:11`
- `tests/test_context_compactor_nonstring.py:12`
- `tests/test_context_compactor_nonstring.py:23`

## `_truncate_text_to_token_budget` — function, line 794
- **called from:**
- `src/context_compactor.py:881`
- `src/context_compactor.py:890`
- `tests/test_context_compactor_nonstring.py:18`
- `tests/test_context_compactor_nonstring.py:19`
- `tests/test_context_compactor_nonstring.py:24`

## `_truncate_tool_call_args` — function, line 836
- **called from:**
- `src/context_compactor.py:898`

## `_truncate_message_to_token_budget` — function, line 876
- **called from:**
- `src/context_compactor.py:1049`
- `src/context_compactor.py:1063`
- `tests/test_compact_truncate_tool_call_args.py:43`
- `tests/test_compact_truncate_tool_call_args.py:56`
- `tests/test_compact_truncate_tool_call_args.py:61`

## `trim_for_context` — function, line 901
- **called from:**
- `routes/chat_helpers.py:1573`
- `routes/chat_routes.py:1410`
- `src/agent_loop.py:24652`
- `src/clean_agent_preview.py:5546`
- `src/context_compactor.py:1123`
- `src/llm_core.py:4651`
- `src/llm_core.py:4732`
- `tests/test_context_compactor.py:98`
- `tests/test_context_compactor.py:123`
- `tests/test_context_compactor.py:141`
- `tests/test_context_compactor.py:157`
- `tests/test_context_compactor.py:171`
- `tests/test_context_compactor.py:186`
- `tests/test_context_compactor.py:218`
- `tests/test_context_compactor.py:252`
- `tests/test_context_compactor.py:268`
- `tests/test_context_compactor.py:831`
- `tests/test_context_compactor.py:836`
- `tests/test_context_compactor.py:844`

## `_is_research_primer` — function, line 938
- **called from:**
- `src/context_compactor.py:947`
- `src/context_compactor.py:951`

## `_is_compaction_summary` — function, line 941
- **called from:**
- `src/context_compactor.py:948`
- `src/context_compactor.py:951`

## `_is_direct_user_message` — function, line 994
- **called from:**
- `src/context_compactor.py:1010`
- `src/context_compactor.py:1058`

## `maybe_compact` — function (async), line 1070
- **called from:**
- `routes/chat_helpers.py:1566`
- `routes/chat_routes.py:1398`
- `src/agent_loop.py:24770`
- `src/agent_loop.py:26630`
- `tests/test_compaction_fidelity.py:197`
- `tests/test_compaction_fidelity.py:206`
- `tests/test_compaction_fidelity.py:235`
- `tests/test_compaction_fidelity.py:262`
- `tests/test_compaction_summary_failure.py:55`
- `tests/test_context_compactor.py:418`
- `tests/test_context_compactor.py:517`
- `tests/test_context_compactor.py:615`
- `tests/test_context_compactor.py:738`
- `tests/test_context_compactor.py:794`

## `_map_convo_split_to_history` — function, line 1236
- **called from:**
- `src/context_compactor.py:1208`
- `src/context_compactor.py:1380`

## `_same_message` — function, line 1271
- **called from:**
- `src/context_compactor.py:1284`
- `src/context_compactor.py:1297`

## `_update_session_history` — function, line 1308
- **called from:**
- `src/context_compactor.py:1222`
- `src/context_compactor.py:1389`

## `apply_compaction_state` — function, line 1355
- **called from:**
- `routes/chat_routes.py:2597`
- `routes/chat_routes.py:4526`
- `src/agent_loop.py:27072`
- `src/context_compactor.py:1411`
- `tests/test_context_compactor.py:765`
- `tests/test_context_compactor.py:767`

## `apply_compaction_state_for_session` — function, line 1397
- **called from:**
- `src/agent_loop.py:27076`
