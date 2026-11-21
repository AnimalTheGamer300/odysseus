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
- `src/llm_core.py:4625`
- `src/llm_core.py:4699`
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
- `src/context_compactor.py:1100`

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
- `src/context_compactor.py:735`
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
- `src/context_compactor.py:657`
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

## `_spam_signature` — function, line 466
- **called from:**
- `src/context_compactor.py:536`

## `prune_redundant_tool_noise` — function, line 478
- **called from:**
- `src/context_compactor.py:596`
- `tests/test_compaction_fidelity.py:76`
- `tests/test_compaction_fidelity.py:92`
- `tests/test_compaction_fidelity.py:102`

## `_is_compaction_summary_message` — function, line 575
- **called from:**
- `src/context_compactor.py:300`
- `src/context_compactor.py:665`
- `src/context_compactor.py:1147`
- `src/context_compactor.py:1148`
- `tests/test_compaction_fidelity.py:237`

## `_prepare_summary_source` — function, line 583
- **called from:**
- `src/context_compactor.py:647`

## `_summary_token_budget` — function, line 599
- **called from:**
- `src/context_compactor.py:659`

## `_summary_validation_error` — function, line 611
- **called from:**
- `src/context_compactor.py:700`

## `CompactionSummaryResult` — class, line 626
- decorator: `dataclass`
- **called from:**
- `src/context_compactor.py:661`
- `src/context_compactor.py:699`
- `src/context_compactor.py:718`
- `tests/test_compaction_fidelity.py:203`
- `tests/test_compaction_fidelity.py:232`

## `generate_compaction_summary` — function (async), line 635
- **called from:**
- `routes/history/history_routes.py:1521`
- `routes/session_routes.py:1363`
- `src/context_compactor.py:1159`
- `tests/test_compaction_fidelity.py:139`
- `tests/test_compaction_fidelity.py:166`

## `_summarize` — function (async), line 674
- **called from:**
- `src/context_compactor.py:696`
- `tests/cli/test_research_cli_preview.py:23`
- `tests/test_background_tool_jobs.py:188`

## `normalize_compaction_summary` — function, line 726
- **called from:**
- `src/context_compactor.py:697`
- `src/context_compactor.py:1327`
- `tests/test_context_compactor.py:346`

## `_sanitize_tool_messages` — function, line 741
- **called from:**
- `src/context_compactor.py:974`
- `src/context_compactor.py:985`
- `src/context_compactor.py:1064`

## `_message_text_token_estimate` — function, line 787
- **called from:**
- `src/context_compactor.py:893`
- `tests/test_context_compactor_nonstring.py:11`
- `tests/test_context_compactor_nonstring.py:12`
- `tests/test_context_compactor_nonstring.py:23`

## `_truncate_text_to_token_budget` — function, line 793
- **called from:**
- `src/context_compactor.py:880`
- `src/context_compactor.py:889`
- `tests/test_context_compactor_nonstring.py:18`
- `tests/test_context_compactor_nonstring.py:19`
- `tests/test_context_compactor_nonstring.py:24`

## `_truncate_tool_call_args` — function, line 835
- **called from:**
- `src/context_compactor.py:897`

## `_truncate_message_to_token_budget` — function, line 875
- **called from:**
- `src/context_compactor.py:1048`
- `src/context_compactor.py:1062`
- `tests/test_compact_truncate_tool_call_args.py:43`
- `tests/test_compact_truncate_tool_call_args.py:56`
- `tests/test_compact_truncate_tool_call_args.py:61`

## `trim_for_context` — function, line 900
- **called from:**
- `routes/chat_helpers.py:1578`
- `routes/chat_routes.py:1410`
- `src/agent_loop.py:24652`
- `src/clean_agent_preview.py:5546`
- `src/context_compactor.py:1122`
- `src/llm_core.py:4636`
- `src/llm_core.py:4717`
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

## `_is_research_primer` — function, line 937
- **called from:**
- `src/context_compactor.py:946`
- `src/context_compactor.py:950`

## `_is_compaction_summary` — function, line 940
- **called from:**
- `src/context_compactor.py:947`
- `src/context_compactor.py:950`

## `_is_direct_user_message` — function, line 993
- **called from:**
- `src/context_compactor.py:1009`
- `src/context_compactor.py:1057`

## `maybe_compact` — function (async), line 1069
- **called from:**
- `routes/chat_helpers.py:1571`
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

## `_map_convo_split_to_history` — function, line 1235
- **called from:**
- `src/context_compactor.py:1207`
- `src/context_compactor.py:1379`

## `_same_message` — function, line 1270
- **called from:**
- `src/context_compactor.py:1283`
- `src/context_compactor.py:1296`

## `_update_session_history` — function, line 1307
- **called from:**
- `src/context_compactor.py:1221`
- `src/context_compactor.py:1388`

## `apply_compaction_state` — function, line 1354
- **called from:**
- `routes/chat_routes.py:2597`
- `routes/chat_routes.py:4526`
- `src/agent_loop.py:27072`
- `src/context_compactor.py:1410`
- `tests/test_context_compactor.py:765`
- `tests/test_context_compactor.py:767`

## `apply_compaction_state_for_session` — function, line 1396
- **called from:**
- `src/agent_loop.py:27076`
