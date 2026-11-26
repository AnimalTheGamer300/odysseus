# `src/agent_loop.py` — definitions & call sites

641 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_local_media_discovery_call_allowed` — function, line 124
- **called from:**
- `src/agent_loop.py:33639`
- `tests/test_workspace_artifact_tool_floor.py:1695`
- `tests/test_workspace_artifact_tool_floor.py:1696`
- `tests/test_workspace_artifact_tool_floor.py:1697`
- `tests/test_workspace_artifact_tool_floor.py:1698`
- `tests/test_workspace_artifact_tool_floor.py:1701`
- `tests/test_workspace_artifact_tool_floor.py:1702`
- `tests/test_workspace_artifact_tool_floor.py:1705`
- `tests/test_workspace_artifact_tool_floor.py:1706`

## `_resolved_tool_call_id` — function, line 148
- **called from:**
- `src/agent_loop.py:32623`
- `tests/test_tool_event_call_ids.py:5`
- `tests/test_tool_event_call_ids.py:22`
- `tests/test_tool_event_call_ids.py:23`
- `tests/test_tool_event_call_ids.py:30`
- `tests/test_tool_event_call_ids.py:37`

## `_normalize_model_tool_surface` — function, line 184
- **called from:**
- `src/agent_loop.py:350`
- `src/agent_loop.py:398`
- `src/agent_loop.py:25733`
- `src/agent_loop.py:26762`
- `src/agent_loop.py:26791`

## `_route_thinking_policy` — function, line 189
- **called from:**
- `src/agent_loop.py:218`

## `_thinking_mode_for_route` — function, line 194
- **called from:**
- `src/agent_loop.py:22696`
- `src/agent_loop.py:25229`
- `tests/test_model_tool_modes.py:64`
- `tests/test_model_tool_modes.py:69`
- `tests/test_model_tool_modes.py:77`
- `tests/test_model_tool_modes.py:95`

## `_qwen_tool_router_output_budget` — function, line 228
- **called from:**
- `src/agent_loop.py:21993`
- `tests/test_minimal_native_tool_prompt.py:293`
- `tests/test_minimal_native_tool_prompt.py:294`

## `_allow_visual_tool_evidence_for_model` — function, line 238
- **called from:**
- `src/agent_loop.py:26380`
- `src/agent_loop.py:36861`
- `src/agent_loop.py:38071`
- `tests/test_minimal_native_tool_prompt.py:295`
- `tests/test_minimal_native_tool_prompt.py:298`
- `tests/test_minimal_native_tool_prompt.py:299`

## `_malformed_native_tool_recovery_instruction` — function, line 244
- **called from:**
- `tests/test_minimal_native_tool_prompt.py:302`

## `_looks_like_explicit_web_search_request` — function, line 257
- **called from:**
- `src/agent_loop.py:29339`
- `tests/test_minimal_native_tool_prompt.py:27`
- `tests/test_minimal_native_tool_prompt.py:34`

## `_repeated_artifact_mutation_can_finish` — function, line 284
- **called from:**
- `src/agent_loop.py:32556`
- `tests/test_minimal_native_tool_prompt.py:40`
- `tests/test_minimal_native_tool_prompt.py:44`
- `tests/test_minimal_native_tool_prompt.py:48`

## `_malformed_write_needs_body_handoff` — function, line 299
- **called from:**
- `src/agent_loop.py:28456`
- `tests/test_minimal_native_tool_prompt.py:55`
- `tests/test_minimal_native_tool_prompt.py:60`
- `tests/test_minimal_native_tool_prompt.py:65`

## `_post_finish_inspection_should_converge` — function, line 317
- **called from:**
- `src/agent_loop.py:36911`
- `tests/test_minimal_native_tool_prompt.py:81`
- `tests/test_minimal_native_tool_prompt.py:82`
- `tests/test_minimal_native_tool_prompt.py:85`

## `_parse_model_tool_modes` — function, line 338
- **called from:**
- `src/agent_loop.py:8805`
- `tests/test_model_tool_modes.py:28`

## `_model_id_tokens` — function, line 356
- **called from:**
- `src/agent_loop.py:375`
- `src/agent_loop.py:380`

## `_model_tool_mode_for_model` — function, line 361
- **called from:**
- `src/agent_loop.py:8806`

## `_apply_tool_surface_to_schemas` — function, line 394
- **called from:**
- `src/agent_loop.py:25803`
- `src/agent_loop.py:25874`
- `src/agent_loop.py:25908`
- `tests/test_model_tool_modes.py:50`
- `tests/test_model_tool_modes.py:58`

## `_contract_allows_early_completion` — function, line 407
- **called from:**
- `src/agent_loop.py:21998`
- `src/agent_loop.py:22078`
- `src/agent_loop.py:22180`
- `src/agent_loop.py:22288`
- `src/agent_loop.py:22464`
- `src/agent_loop.py:22505`
- `tests/test_contract_prompt_conversation.py:74`

## `_contract_prompt_domains` — function, line 418
- **called from:**
- `src/agent_loop.py:23368`
- `tests/test_contract_prompt_conversation.py:68`

## `_contract_allows_single_action_terminal` — function, line 428
- **called from:**
- `src/agent_loop.py:21711`
- `src/agent_loop.py:36671`
- `src/agent_loop.py:36710`
- `src/agent_loop.py:36721`
- `src/agent_loop.py:36732`
- `tests/test_contract_prompt_conversation.py:78`
- `tests/test_contract_prompt_conversation.py:79`
- `tests/test_contract_prompt_conversation.py:80`

## `_request_has_compound_actions` — function, line 433
- **called from:**
- `src/agent_loop.py:21712`
- `src/agent_loop.py:27302`
- `tests/test_tool_policy.py:1996`
- `tests/test_tool_policy.py:1999`
- `tests/test_tool_policy.py:2004`

## `_request_forbids_execution_retry` — function, line 460
- **called from:**
- `src/agent_loop.py:25589`
- `tests/test_contract_prompt_conversation.py:119`
- `tests/test_contract_prompt_conversation.py:123`

## `_contract_mutation_signature` — function, line 478
- **called from:**
- `src/agent_loop.py:32540`
- `src/agent_loop.py:33527`
- `src/agent_loop.py:34008`
- `tests/test_contract_prompt_conversation.py:86`
- `tests/test_contract_prompt_conversation.py:104`
- `tests/test_contract_prompt_conversation.py:109`

## `_has_accepted_contract_tool_call` — function, line 499
- **called from:**
- `src/agent_loop.py:29459`

## `_required_safe_read_operation` — function, line 506
- **called from:**
- `src/agent_loop.py:27305`
- `src/agent_loop.py:28548`
- `tests/test_required_read_operation.py:37`
- `tests/test_required_read_operation.py:38`
- `tests/test_required_read_operation.py:49`
- `tests/test_required_read_operation.py:64`
- `tests/test_required_read_operation.py:68`
- `tests/test_required_read_operation.py:69`
- `tests/test_required_read_operation.py:70`
- `tests/test_required_read_operation.py:73`
- `tests/test_required_read_operation.py:74`
- `tests/test_required_read_operation.py:84`
- `tests/test_required_read_operation.py:95`
- `tests/test_required_read_operation.py:99`
- `tests/test_required_read_operation.py:118`
- `tests/test_required_read_operation.py:137`
- `tests/test_required_read_operation.py:222`
- `tests/test_required_read_operation.py:224`
- `tests/test_required_read_operation.py:228`

## `field` — function, line 515
- **called from:**
- `routes/chat_helpers.py:456`
- `routes/chat_helpers.py:459`
- `routes/chat_helpers.py:469`
- `scripts/generate_env_reference.py:121`
- `scripts/ref_parity_audit.py:127`
- `services/memory/service.py:21`
- `services/memory/skill_format.py:373`
- `services/memory/skill_format.py:374`
- `services/memory/skill_format.py:375`
- `services/memory/skill_format.py:376`
- `services/memory/skill_format.py:384`
- `services/memory/skill_format.py:385`
- `services/memory/skill_format.py:386`
- `services/research/service.py:29`
- `services/research/service.py:30`
- `src/agent_loop.py:517`
- `src/agent_loop.py:517`
- `src/agent_loop.py:517`
- `src/agent_loop.py:517`
- `src/agent_runtime/context_resolution.py:96`
- `src/agent_runtime/effect_adapters.py:48`
- `src/agent_runtime/journal.py:27`
- `src/agent_runtime/journal.py:31`
- `src/agent_runtime/journal.py:66`
- `src/agent_runtime/journal.py:67`
- `src/agent_runtime/journal.py:72`
- `src/agent_runtime/journal.py:73`
- `src/agent_runtime/process_resources.py:247`
- `src/agent_trace.py:51`
- `src/browser_identity.py:199`
- `src/browser_lifecycle.py:246`
- `src/browser_lifecycle.py:247`
- `src/browser_lifecycle.py:343`
- `src/browser_lifecycle.py:344`
- `src/browser_lifecycle.py:350`
- `src/browser_lifecycle.py:351`
- `src/media_ingress.py:69`
- `src/media_ingress.py:81`
- `src/media_ingress.py:82`
- `src/memory_provider.py:21`
- `src/model_capabilities.py:479`
- `src/model_capability_readers/base.py:43`
- `src/tool_approvals.py:260`
- `src/tool_approvals.py:261`
- `src/tool_capabilities.py:1076`
- `src/tool_capabilities.py:1077`
- `src/tool_capabilities.py:1081`
- `src/tool_execution.py:100`
- `src/tool_policy.py:171`
- `src/turn_contract.py:2249`
- `src/web_recovery.py:8`
- `tests/run_focus.py:137`
- `static/js/document.js:16322`
- `static/js/editor/filters/effects.js:796`
- `static/js/editor/filters/effects.js:1031`
- `static/js/editor/panels/panels.js:177`
- `static/js/settings.js:1973`

## `_required_read_native_id` — function, line 541
- **called from:**
- `src/agent_loop.py:28559`

## `canonical_name` — function, line 544
- **called from:**
- `src/agent_loop.py:548`
- `src/agent_loop.py:548`

## `_required_read_summary` — function, line 560
- **called from:**
- `src/agent_loop.py:600`
- `tests/test_required_read_operation.py:100`
- `tests/test_required_read_operation.py:109`
- `tests/test_required_read_operation.py:112`

## `_dispatch_required_safe_read` — function (async), line 596
- **called from:**
- `src/agent_loop.py:28562`
- `tests/test_required_read_operation.py:119`

## `_tool_rejection_reason` — function, line 604
- **called from:**
- `src/agent_loop.py:33797`
- `tests/test_runtime_behavior_regressions.py:204`

## `_canonical_native_tool_name_for_offered` — function, line 689
- **called from:**
- `src/agent_loop.py:15696`

## `_native_tool_name_was_accepted` — function, line 707
- **called from:**
- `src/agent_loop.py:28417`
- `tests/test_tool_resolution_audit_aliases.py:7`
- `tests/test_tool_resolution_audit_aliases.py:8`
- `tests/test_tool_resolution_audit_aliases.py:9`
- `tests/test_tool_resolution_audit_aliases.py:13`

## `_normalize_native_alias_arguments` — function, line 727
- **called from:**
- `src/agent_loop.py:15700`

## `_redirect_local_html_inspection_call` — function, line 748
- **called from:**
- `src/agent_loop.py:15705`

## `_drop_legacy_email_alias_schemas_when_mcp_available` — function, line 773
- **called from:**
- `src/agent_loop.py:25873`
- `src/agent_loop.py:25907`

## `_is_qwen38_tool_router` — function, line 878
- **called from:**
- `src/agent_loop.py:211`
- `src/agent_loop.py:241`
- `src/agent_loop.py:14738`
- `src/agent_loop.py:21980`
- `src/agent_loop.py:22674`
- `src/agent_loop.py:23596`
- `src/agent_loop.py:23657`
- `src/agent_loop.py:25057`
- `src/agent_loop.py:25225`
- `src/agent_loop.py:37792`
- `src/agent_loop.py:37815`
- `tests/test_minimal_native_tool_prompt.py:277`
- `tests/test_minimal_native_tool_prompt.py:278`
- `tests/test_minimal_native_tool_prompt.py:279`
- `tests/test_minimal_native_tool_prompt.py:280`

## `_explicitly_avoids_web_lookup` — function, line 889
- **called from:**
- `src/agent_loop.py:1186`
- `src/agent_loop.py:9381`
- `src/agent_loop.py:21962`

## `_looks_like_explicit_plan_request` — function, line 899
- **called from:**
- `src/agent_loop.py:21935`
- `src/agent_loop.py:21938`
- `tests/test_agent_rounds_exhausted.py:888`
- `tests/test_agent_rounds_exhausted.py:891`
- `tests/test_tool_policy.py:145`

## `_schema_map` — function, line 921
- **called from:**
- `src/agent_loop.py:8517`

## `_schema_usage_sketch` — function, line 932
- **called from:**
- `src/agent_loop.py:1004`

## `_tool_one_liner` — function, line 947
- **called from:**
- `src/agent_loop.py:8516`

## `_schema_one_liner` — function, line 996
- **called from:**
- `src/agent_loop.py:8520`

## `_looks_like_explicit_browser_interaction` — function, line 1019
- **called from:**
- `src/agent_loop.py:1280`
- `src/agent_loop.py:8093`
- `src/agent_loop.py:9107`
- `src/agent_loop.py:9395`
- `src/agent_loop.py:11239`
- `src/agent_loop.py:11321`
- `src/agent_loop.py:23147`
- `src/agent_loop.py:23291`
- `src/agent_loop.py:23438`
- `src/agent_loop.py:23507`
- `src/agent_loop.py:23679`
- `src/agent_loop.py:23695`
- `src/agent_loop.py:23778`
- `src/agent_loop.py:23931`
- `tests/test_private_browser_tool.py:478`
- `tests/test_private_browser_tool.py:481`
- `tests/test_private_browser_tool.py:484`
- `tests/test_private_browser_tool.py:487`
- `tests/test_tool_policy.py:110`
- `tests/test_tool_policy.py:961`

## `_parse_explicit_private_browser_inspection` — function, line 1051
- **called from:**
- `src/agent_loop.py:9394`
- `src/agent_loop.py:28983`
- `tests/test_tool_policy.py:64`
- `tests/test_tool_policy.py:72`
- `tests/test_tool_policy.py:83`
- `tests/test_tool_policy.py:98`
- `tests/test_tool_policy.py:127`

## `_looks_like_map_browser_request` — function, line 1116
- **called from:**
- `src/agent_loop.py:8094`
- `src/agent_loop.py:21959`
- `src/agent_loop.py:23148`
- `tests/test_tool_policy.py:1064`

## `_looks_like_youtube_tool_turn` — function, line 1138
- **called from:**
- `src/agent_loop.py:1278`
- `src/agent_loop.py:7625`
- `src/agent_loop.py:8089`
- `src/agent_loop.py:21958`
- `tests/test_redos_core_parsers.py:435`

## `_explicitly_named_personal_tools` — function, line 1173
- **called from:**
- `src/agent_loop.py:23880`
- `tests/test_explicit_personal_tool_routing.py:6`
- `tests/test_explicit_personal_tool_routing.py:13`
- `tests/test_explicit_personal_tool_routing.py:14`

## `_qwen38_router_tool_names` — function, line 1183
- **called from:**
- `src/agent_loop.py:23658`
- `src/agent_loop.py:23703`
- `src/agent_loop.py:24078`
- `tests/test_agent_runtime_context.py:646`
- `tests/test_minimal_native_tool_prompt.py:557`
- `tests/test_minimal_native_tool_prompt.py:558`
- `tests/test_minimal_native_tool_prompt.py:559`
- `tests/test_minimal_native_tool_prompt.py:560`
- `tests/test_minimal_native_tool_prompt.py:561`
- `tests/test_minimal_native_tool_prompt.py:587`
- `tests/test_minimal_native_tool_prompt.py:588`
- `tests/test_tool_policy.py:1942`
- `tests/test_tool_policy.py:1950`
- `tests/test_tool_policy.py:1958`
- `tests/test_tool_policy.py:1966`
- `tests/test_tool_policy.py:1972`
- `tests/test_tool_policy.py:1980`
- `tests/test_tool_policy.py:2676`
- `tests/test_tool_policy.py:2677`
- `tests/test_tool_policy.py:2678`
- `tests/test_tool_policy.py:2679`
- `tests/test_tool_policy.py:2680`
- `tests/test_tool_policy.py:3183`

## `_parse_explicit_skill_request` — function, line 1289
- **called from:**
- `src/agent_loop.py:28970`
- `tests/test_minimal_native_tool_prompt.py:1143`
- `tests/test_minimal_native_tool_prompt.py:1154`
- `tests/test_minimal_native_tool_prompt.py:1157`
- `tests/test_minimal_native_tool_prompt.py:1160`
- `tests/test_minimal_native_tool_prompt.py:1163`
- `tests/test_minimal_native_tool_prompt.py:1164`
- `tests/test_tool_policy.py:207`
- `tests/test_tool_policy.py:208`
- `tests/test_tool_policy.py:209`
- `tests/test_tool_policy.py:2329`
- `tests/test_tool_policy.py:2344`

## `_parse_qwen_explicit_create_request` — function, line 1420
- **called from:**
- `src/agent_loop.py:27334`
- `src/agent_loop.py:29100`
- `tests/test_minimal_native_tool_prompt.py:1170`
- `tests/test_minimal_native_tool_prompt.py:1178`
- `tests/test_minimal_native_tool_prompt.py:1186`
- `tests/test_minimal_native_tool_prompt.py:1194`
- `tests/test_minimal_native_tool_prompt.py:1201`
- `tests/test_minimal_native_tool_prompt.py:1207`
- `tests/test_tool_policy.py:2198`
- `tests/test_tool_policy.py:2825`

## `_nth_weekday` — function, line 1600
- **called from:**
- `src/agent_loop.py:1610`
- `src/agent_loop.py:1616`

## `_parse_explicit_open_panel_request` — function, line 1659
- **called from:**
- `src/agent_loop.py:4902`
- `src/agent_loop.py:28967`
- `tests/test_redos_core_parsers.py:332`
- `tests/test_tool_policy.py:2266`
- `tests/test_tool_policy.py:2272`
- `tests/test_tool_policy.py:2273`
- `tests/test_tool_policy.py:2274`
- `tests/test_tool_policy.py:2275`
- `tests/test_tool_policy.py:2276`
- `tests/test_tool_policy.py:2280`
- `tests/test_tool_policy.py:2284`
- `tests/test_tool_policy.py:2288`
- `tests/test_tool_policy.py:2292`
- `tests/test_tool_policy.py:2431`
- `tests/test_tool_policy.py:2437`
- `tests/test_tool_policy.py:2441`
- `tests/test_tool_policy.py:2445`
- `tests/test_tool_policy.py:2449`
- `tests/test_tool_policy.py:2453`
- `tests/test_tool_policy.py:2457`

## `_parse_explicit_theme_change_request` — function, line 1794
- **called from:**
- `src/agent_loop.py:28985`
- `tests/test_tool_policy.py:2305`
- `tests/test_tool_policy.py:2310`

## `_calendar_open_panel_snapshot_command` — function, line 1818
- **called from:**
- `src/agent_loop.py:35579`

## `_inherit_calendar_open_range_from_tool_events` — function, line 1871
- **called from:**
- `src/agent_loop.py:34523`
- `tests/test_minimal_native_tool_prompt.py:938`

## `_fabricated_calendar_event_anchor_without_tool` — function, line 1923
- **called from:**
- `src/agent_loop.py:31518`
- `tests/test_tool_policy.py:2463`
- `tests/test_tool_policy.py:2467`

## `_calendar_anchor_was_already_persisted` — function, line 1934
- **called from:**
- `src/agent_loop.py:31521`
- `tests/test_minimal_native_tool_prompt.py:1061`
- `tests/test_minimal_native_tool_prompt.py:1064`

## `_calendar_expected_mutation_actions` — function, line 1950
- **called from:**
- `src/agent_loop.py:31520`
- `src/agent_loop.py:31525`
- `src/agent_loop.py:31998`
- `tests/test_tool_policy.py:2473`

## `_has_successful_calendar_action_evidence` — function, line 1963
- **called from:**
- `src/agent_loop.py:31523`
- `src/agent_loop.py:32002`
- `tests/test_tool_policy.py:2475`
- `tests/test_tool_policy.py:2485`

## `_has_calendar_mutation_then_verification` — function, line 1991
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_state_manager_expected_action` — function, line 2015
- **called from:**
- `src/agent_loop.py:31432`
- `tests/test_state_manager_intent_boundaries.py:11`
- `tests/test_state_manager_intent_boundaries.py:17`
- `tests/test_state_manager_intent_boundaries.py:23`

## `_actions` — function, line 2045
- **called from:**
- `src/agent_loop.py:2065`
- `src/agent_loop.py:2080`

## `_has_successful_state_manager_evidence` — function, line 2125
- **called from:**
- `src/agent_loop.py:29482`
- `src/agent_loop.py:31474`

## `_tool_block_action` — function, line 2171
- **called from:**
- `src/agent_loop.py:2191`
- `src/agent_loop.py:29485`
- `src/agent_loop.py:29495`

## `_memory_search_precedes_unrequested_list` — function, line 2184
- **called from:**
- `src/agent_loop.py:30098`
- `tests/test_tui_round_cap.py:425`
- `tests/test_tui_round_cap.py:426`

## `_drop_rejected_round_response` — function, line 2197
- **called from:**
- `src/agent_loop.py:28682`
- `src/agent_loop.py:30549`
- `src/agent_loop.py:30702`
- `src/agent_loop.py:30748`
- `src/agent_loop.py:30769`
- `src/agent_loop.py:30797`
- `src/agent_loop.py:30850`
- `src/agent_loop.py:30979`
- `src/agent_loop.py:31029`
- `src/agent_loop.py:31131`
- `src/agent_loop.py:31401`
- `src/agent_loop.py:31570`
- `src/agent_loop.py:31698`
- `src/agent_loop.py:32013`
- `tests/test_tool_policy.py:2500`

## `_calendar_lookup_requires_fresh_tool` — function, line 2211
- **called from:**
- `src/agent_loop.py:31485`
- `tests/test_tool_policy.py:2010`
- `tests/test_tool_policy.py:2249`
- `tests/test_tool_policy.py:2254`
- `tests/test_tool_policy.py:2259`
- `tests/test_tui_round_cap.py:407`

## `_looks_like_agent_reasoning_preamble` — function, line 2259
- **called from:**
- `src/agent_loop.py:30622`
- `src/agent_loop.py:30774`
- `src/agent_loop.py:36332`
- `src/agent_loop.py:36679`
- `src/agent_loop.py:37776`
- `src/agent_loop.py:38284`
- `src/agent_loop.py:38379`
- `tests/test_codeql_induced_redos.py:117`
- `tests/test_failed_tool_completion_preamble.py:18`
- `tests/test_failed_tool_completion_preamble.py:105`
- `tests/test_failed_tool_completion_preamble.py:117`
- `tests/test_failed_tool_completion_preamble.py:126`
- `tests/test_failed_tool_completion_preamble.py:138`
- `tests/test_failed_tool_completion_preamble.py:147`
- `tests/test_minimal_native_tool_prompt.py:731`
- `tests/test_redos_core_parsers.py:320`
- `tests/test_tool_policy.py:2017`
- `tests/test_tool_policy.py:2020`
- `tests/test_tool_policy.py:2023`
- `tests/test_tool_policy.py:2027`
- `tests/test_tool_policy.py:2030`
- `tests/test_tool_policy.py:2033`
- `tests/test_tool_policy.py:2036`
- `tests/test_tool_policy.py:2056`

## `_strip_trailing_done` — function, line 2355
- **called from:**
- `src/agent_loop.py:37918`
- `tests/test_redos_core_parsers.py:214`

## `_strip_trailing_answer_promise` — function, line 2362
- **called from:**
- `src/agent_loop.py:30744`
- `tests/test_tool_policy.py:2046`
- `tests/test_tool_policy.py:2053`

## `_parse_qwen_explicit_recurring_task_request` — function, line 2388
- **called from:**
- `src/agent_loop.py:28968`

## `_parse_explicit_task_state_request` — function, line 2470
- **called from:**
- `src/agent_loop.py:28969`
- `tests/test_tool_policy.py:2315`
- `tests/test_tool_policy.py:2324`

## `_hhmm` — function, line 2487
- **called from:**
- `src/agent_loop.py:2510`

## `_parse_explicit_memory_state_request` — function, line 2533
- **called from:**
- `src/agent_loop.py:28971`

## `_parse_explicit_memory_lookup_request` — function, line 2564
- **called from:**
- `src/agent_loop.py:22460`
- `src/agent_loop.py:28976`
- `tests/test_minimal_native_tool_prompt.py:438`
- `tests/test_tool_policy.py:223`
- `tests/test_tool_policy.py:2149`

## `_parse_qwen_explicit_note_delete` — function, line 2603
- **called from:**
- `src/agent_loop.py:25478`
- `src/agent_loop.py:26005`
- `tests/test_minimal_native_tool_prompt.py:1333`
- `tests/test_minimal_native_tool_prompt.py:1336`

## `_space_field_leaders` — function, line 2618
- **called from:**
- `src/agent_loop.py:2700`
- `src/agent_loop.py:2847`

## `_payload_fields` — function, line 2622
- **called from:**
- `src/agent_loop.py:2723`
- `src/agent_loop.py:4891`
- `tests/test_codeql_induced_redos.py:45`

## `tail` — function, line 2630
- **called from:**
- `src/text_scanning.py:232`
- `src/text_scanning.py:250`
- `static/js/galleryEditor.js:8383`
- `static/js/streamingRenderer.js:15`
- `static/js/streamingRenderer.js:34`

## `tail` — function, line 2653
- **called from:**
- `src/text_scanning.py:232`
- `src/text_scanning.py:250`
- `static/js/galleryEditor.js:8383`
- `static/js/streamingRenderer.js:15`
- `static/js/streamingRenderer.js:34`

## `tail` — function, line 2691
- **called from:**
- `src/text_scanning.py:232`
- `src/text_scanning.py:250`
- `static/js/galleryEditor.js:8383`
- `static/js/streamingRenderer.js:15`
- `static/js/streamingRenderer.js:34`

## `_captures_after_first_prefix` — function, line 2703
- **called from:**
- `src/agent_loop.py:2733`
- `src/agent_loop.py:3508`
- `src/agent_loop.py:4932`
- `src/agent_loop.py:5933`
- `src/agent_loop.py:11454`
- `src/agent_loop.py:11460`
- `tests/test_redos_core_parsers.py:630`

## `_parse_qwen_explicit_note_update` — function, line 2726
- **called from:**
- `src/agent_loop.py:25485`
- `src/agent_loop.py:26009`
- `src/agent_loop.py:26067`
- `src/agent_loop.py:26072`

## `_parse_qwen_explicit_note_search` — function, line 2743
- **called from:**
- `src/agent_loop.py:25480`

## `_parse_qwen_explicit_note_view` — function, line 2760
- **called from:**
- `src/agent_loop.py:25481`
- `tests/test_tui_round_cap.py:430`
- `tests/test_tui_round_cap.py:433`

## `_is_qwen_explicit_model_list_request` — function, line 2778
- **called from:**
- `src/agent_loop.py:2970`
- `src/agent_loop.py:29221`
- `tests/test_tool_policy.py:2787`
- `tests/test_tool_policy.py:2790`
- `tests/test_tool_policy.py:2793`
- `tests/test_tui_round_cap.py:934`
- `tests/test_tui_round_cap.py:936`

## `_is_qwen_explicit_endpoint_list_request` — function, line 2807
- **called from:**
- `src/agent_loop.py:2968`
- `src/agent_loop.py:29217`
- `tests/test_config_file_settings_routing.py:27`
- `tests/test_config_file_settings_routing.py:32`

## `_pipeline_request_parts` — function, line 2835
- **called from:**
- `src/agent_loop.py:2853`
- `tests/test_codeql_induced_redos.py:57`
- `tests/test_redos_core_parsers.py:632`

## `tail` — function, line 2844
- **called from:**
- `src/text_scanning.py:232`
- `src/text_scanning.py:250`
- `static/js/galleryEditor.js:8383`
- `static/js/streamingRenderer.js:15`
- `static/js/streamingRenderer.js:34`

## `_parse_explicit_pipeline_request` — function, line 2851
- **called from:**
- `src/agent_loop.py:2894`
- `tests/test_tool_policy.py:3330`

## `_parse_explicit_teacher_request` — function, line 2863
- **called from:**
- `src/agent_loop.py:28984`
- `tests/test_tool_policy.py:132`
- `tests/test_tool_policy.py:140`

## `_parse_qwen_explicit_admin_request` — function, line 2878
- **called from:**
- `src/agent_loop.py:27337`
- `src/agent_loop.py:28978`
- `tests/test_config_file_settings_routing.py:18`
- `tests/test_config_file_settings_routing.py:28`
- `tests/test_config_file_settings_routing.py:50`
- `tests/test_tool_policy.py:122`
- `tests/test_tool_policy.py:2105`
- `tests/test_tool_policy.py:2110`
- `tests/test_tool_policy.py:2117`
- `tests/test_tool_policy.py:2425`
- `tests/test_tool_policy.py:2683`
- `tests/test_tool_policy.py:2687`
- `tests/test_tool_policy.py:2691`
- `tests/test_tool_policy.py:2695`
- `tests/test_tool_policy.py:2729`
- `tests/test_tool_policy.py:2732`
- `tests/test_tool_policy.py:2782`
- `tests/test_tool_policy.py:2817`
- `tests/test_tool_policy.py:3256`
- `tests/test_tool_policy.py:3259`
- `tests/test_tool_policy.py:3264`
- `tests/test_tool_policy.py:3267`
- `tests/test_tool_policy.py:3288`
- `tests/test_tool_policy.py:3291`
- `tests/test_tool_policy.py:3294`
- `tests/test_tool_policy.py:3299`
- `tests/test_tool_policy.py:3304`
- `tests/test_tool_policy.py:3317`
- `tests/test_tool_policy.py:3322`

## `_looks_like_explicit_app_settings_request` — function, line 2987
- **called from:**
- `src/agent_loop.py:2951`
- `src/agent_loop.py:11303`

## `_recent_session_id_for_title` — function, line 3020
- **called from:**
- `src/agent_loop.py:3149`
- `src/agent_loop.py:3207`

## `_recent_cookbook_session_id` — function, line 3044
- **called from:**
- `src/agent_loop.py:3091`

## `_parse_explicit_cookbook_task_action` — function, line 3079
- **called from:**
- `src/agent_loop.py:27319`
- `tests/test_tool_policy.py:2769`
- `tests/test_tool_policy.py:2775`
- `tests/test_tool_policy.py:3283`

## `_parse_qwen_explicit_session_action` — function, line 3108
- **called from:**
- `src/agent_loop.py:27316`
- `src/agent_loop.py:28982`
- `tests/test_tool_policy.py:2708`
- `tests/test_tool_policy.py:2721`
- `tests/test_tool_policy.py:2934`
- `tests/test_tool_policy.py:2945`
- `tests/test_tool_policy.py:2949`

## `_parse_qwen_explicit_session_create` — function, line 3155
- **called from:**
- `src/agent_loop.py:27317`
- `src/agent_loop.py:28979`
- `tests/test_tool_policy.py:2955`

## `_parse_qwen_explicit_session_send` — function, line 3191
- **called from:**
- `src/agent_loop.py:27318`
- `tests/test_tool_policy.py:2744`

## `_session_find_query_capture` — function, line 3226
- **called from:**
- `tests/test_redos_core_parsers.py:634`

## `_parse_qwen_explicit_session_find` — function, line 3240
- **called from:**
- `tests/test_tool_policy.py:2963`
- `tests/test_tool_policy.py:2967`
- `tests/test_tool_policy.py:2973`

## `_parse_qwen_explicit_chat_transcript_search` — function, line 3249
- **called from:**
- `src/agent_loop.py:27106`
- `src/agent_loop.py:27335`
- `src/agent_loop.py:28980`
- `tests/test_tool_policy.py:2978`
- `tests/test_tool_policy.py:2984`

## `_parse_qwen_explicit_resolve_contact` — function, line 3267
- **called from:**
- `src/agent_loop.py:29112`
- `tests/test_tool_policy.py:2992`
- `tests/test_tool_policy.py:2996`

## `_has_successful_tool_evidence` — function, line 3287
- **called from:**
- `src/agent_loop.py:29465`
- `src/agent_loop.py:31157`
- `tests/test_tool_policy.py:3166`

## `_summary_for_preemptive_admin_session_tool` — function, line 3309
- **called from:**
- `src/agent_loop.py:27607`

## `_is_email_account_identity_request` — function, line 3364
- **called from:**
- `src/agent_loop.py:29016`
- `src/agent_loop.py:29151`
- `tests/test_tool_policy.py:2074`
- `tests/test_tool_policy.py:2075`
- `tests/test_tool_policy.py:2076`
- `tests/test_tool_policy.py:2077`
- `tests/test_tool_policy.py:2078`

## `_is_qwen_explicit_latest_email_request` — function, line 3392
- **called from:**
- `src/agent_loop.py:23198`
- `src/agent_loop.py:29210`
- `src/agent_loop.py:34847`
- `tests/test_tui_round_cap.py:941`
- `tests/test_tui_round_cap.py:943`

## `_is_explicit_latest_email_open_request` — function, line 3426
- **called from:**
- `src/agent_loop.py:23197`
- `src/agent_loop.py:29765`
- `src/agent_loop.py:34684`

## `_parse_qwen_explicit_email_search_request` — function, line 3452
- **called from:**
- `src/agent_loop.py:3571`
- `src/agent_loop.py:23200`
- `src/agent_loop.py:29111`
- `src/agent_loop.py:29752`
- `src/agent_loop.py:34683`

## `_parse_qwen_explicit_email_topic_bulk_action_request` — function, line 3488
- **called from:**
- `src/agent_loop.py:27299`
- `src/agent_loop.py:27308`
- `src/agent_loop.py:27464`
- `src/agent_loop.py:29065`
- `src/agent_loop.py:29108`
- `src/agent_loop.py:34646`
- `tests/test_agent_loop.py:110`

## `_parse_explicit_email_uid_action` — function, line 3522
- **called from:**
- `src/agent_loop.py:27320`
- `tests/test_tool_policy.py:2833`
- `tests/test_tool_policy.py:2843`
- `tests/test_tool_policy.py:2853`
- `tests/test_tool_policy.py:2859`
- `tests/test_tool_policy.py:2862`
- `tests/test_tool_policy.py:2868`

## `_parse_explicit_email_search_tool` — function, line 3570
- **called from:**
- `src/agent_loop.py:27333`
- `tests/test_tool_policy.py:2876`
- `tests/test_tool_policy.py:2887`

## `_parse_qwen_explicit_spam_scan_request` — function, line 3579
- **called from:**
- `src/agent_loop.py:23199`
- `src/agent_loop.py:29041`
- `src/agent_loop.py:29105`
- `src/agent_loop.py:29726`
- `tests/test_tool_policy.py:3411`
- `tests/test_tool_policy.py:3416`

## `_parse_qwen_explicit_unsubscribe_scan_request` — function, line 3602
- **called from:**
- `src/agent_loop.py:29035`
- `src/agent_loop.py:29103`
- `tests/test_tool_policy.py:3018`

## `_parse_qwen_explicit_unsubscribe_email_request` — function, line 3615
- **called from:**
- `src/agent_loop.py:29029`
- `src/agent_loop.py:29104`
- `tests/test_tool_policy.py:3025`
- `tests/test_tool_policy.py:3033`

## `_parse_qwen_explicit_download_attachment_request` — function, line 3633
- **called from:**
- `src/agent_loop.py:29023`
- `src/agent_loop.py:29102`
- `tests/test_tool_policy.py:3002`
- `tests/test_tool_policy.py:3009`

## `_parse_qwen_explicit_blocked_sender_list_request` — function, line 3654
- **called from:**
- `src/agent_loop.py:29109`

## `_parse_qwen_explicit_block_sender_request` — function, line 3667
- **called from:**
- `src/agent_loop.py:29053`
- `src/agent_loop.py:29106`
- `tests/test_tool_policy.py:3057`
- `tests/test_tool_policy.py:3065`

## `_parse_qwen_explicit_bulk_email_request` — function, line 3685
- **called from:**
- `src/agent_loop.py:29059`
- `src/agent_loop.py:29107`
- `tests/test_tool_policy.py:3038`
- `tests/test_tool_policy.py:3045`
- `tests/test_tool_policy.py:3052`

## `_parse_qwen_explicit_unblock_sender_request` — function, line 3716
- **called from:**
- `src/agent_loop.py:29110`

## `_email_relative_date_range` — function, line 3726
- **called from:**
- `src/agent_loop.py:3754`

## `_parse_qwen_explicit_email_date_list_request` — function, line 3748
- **called from:**
- `src/agent_loop.py:29204`
- `src/agent_loop.py:29739`

## `_looks_like_effectful_request` — function, line 3801
- **called from:**
- `src/agent_loop.py:3840`

## `_looks_like_tool_claim_narration` — function, line 3806
- **called from:**
- `src/agent_loop.py:31646`
- `src/agent_loop.py:38574`

## `_recent_user_request_is_effectful` — function, line 3815
- **called from:**
- `src/agent_loop.py:31645`
- `src/agent_loop.py:38573`

## `_looks_like_conclusion` — function, line 3868
- **called from:**
- `src/agent_loop.py:31649`

## `_tools_ran_in_history_since_last_user` — function, line 3884
- **called from:**
- `src/agent_loop.py:31650`

## `_qwen_no_tool_boundary_answer` — function, line 3901
- **called from:**
- `src/agent_loop.py:22285`
- `tests/test_tool_policy.py:2089`
- `tests/test_tool_policy.py:2092`
- `tests/test_tool_policy.py:2095`

## `_parse_qwen_explicit_calendar_delete` — function, line 4057
- **called from:**
- `src/agent_loop.py:25489`
- `src/agent_loop.py:33390`
- `tests/test_minimal_native_tool_prompt.py:1343`
- `tests/test_minimal_native_tool_prompt.py:1346`
- `tests/test_minimal_native_tool_prompt.py:1357`

## `_parse_qwen_explicit_calendar_move` — function, line 4091
- **called from:**
- `src/agent_loop.py:29114`
- `src/agent_loop.py:33326`

## `_parse_qwen_explicit_calendar_absence_verify` — function, line 4162
- **called from:**
- `src/agent_loop.py:25490`
- `tests/test_minimal_native_tool_prompt.py:1349`

## `_parse_qwen_explicit_memory_search` — function, line 4193
- **called from:**
- `src/agent_loop.py:25640`
- `tests/test_minimal_native_tool_prompt.py:1363`
- `tests/test_minimal_native_tool_prompt.py:1366`

## `_parse_qwen_explicit_memory_delete` — function, line 4209
- **called from:**
- `src/agent_loop.py:25641`
- `src/agent_loop.py:26016`
- `tests/test_minimal_native_tool_prompt.py:1371`

## `_qwen_memory_id_from_search_output` — function, line 4226
- **called from:**
- `src/agent_loop.py:26146`
- `src/agent_loop.py:36138`

## `_extract_memory_add_text_from_user` — function, line 4244
- **called from:**
- `src/agent_loop.py:28977`
- `src/agent_loop.py:33031`

## `_parse_qwen_explicit_document_request` — function, line 4263
- **called from:**
- `src/agent_loop.py:29101`
- `tests/test_minimal_native_tool_prompt.py:1377`
- `tests/test_minimal_native_tool_prompt.py:1383`
- `tests/test_tool_policy.py:2333`

## `_parse_qwen_document_absence_verify` — function, line 4295
- **called from:**
- `src/agent_loop.py:33140`

## `_parse_qwen_explicit_contact_request` — function, line 4320
- **called from:**
- `src/agent_loop.py:29113`
- `tests/test_minimal_native_tool_prompt.py:1389`

## `_compact_openai_tool_schema` — function, line 4368
- **called from:**
- `scripts/compare_compact_tool_inventory.py:36`
- `src/agent_loop.py:402`

## `scrub` — function, line 4369
- **called from:**
- `src/agent_loop.py:4375`
- `src/agent_loop.py:4378`
- `src/agent_loop.py:4381`

## `_model_request_capture_enabled` — function, line 4388
- **called from:**
- `src/agent_loop.py:27632`
- `tests/test_model_request_snapshot.py:6`
- `tests/test_model_request_snapshot.py:8`

## `_model_request_snapshot` — function, line 4397
- **called from:**
- `src/agent_loop.py:27644`
- `tests/test_model_request_snapshot.py:14`

## `_safe_runtime_value` — function, line 4424
- **called from:**
- `src/agent_loop.py:4436`
- `src/agent_loop.py:4439`
- `src/agent_loop.py:4443`
- `src/agent_loop.py:4450`
- `src/agent_loop.py:4453`
- `src/agent_loop.py:4467`
- `src/agent_loop.py:4484`
- `src/agent_loop.py:4494`
- `src/agent_loop.py:4496`
- `src/agent_loop.py:4510`
- `src/agent_loop.py:14797`
- `src/agent_loop.py:14799`

## `_client_runtime_context_message` — function, line 4430
- **called from:**
- `src/agent_loop.py:14780`
- `tests/test_agent_runtime_context.py:653`
- `tests/test_native_terminal_context.py:53`

## `_backend_runtime_context_message` — function, line 4506
- **called from:**
- `src/agent_loop.py:14777`

## `_workspace_agents_context_message` — function, line 4529
- **called from:**
- `src/agent_loop.py:14783`

## `_expand_browser_mcp_tools` — function, line 4565
- **called from:**
- `src/agent_loop.py:23320`

## `_should_hide_raw_browser_mcp` — function, line 4598
- **called from:**
- `src/agent_loop.py:4578`
- `src/agent_loop.py:4621`
- `src/agent_loop.py:4638`

## `_with_raw_browser_mcp_hidden` — function, line 4606
- **called from:**
- `src/agent_loop.py:14854`

## `_filter_raw_browser_mcp_schemas` — function, line 4634
- **called from:**
- `src/agent_loop.py:14861`

## `_looks_like_notes_list_request` — function, line 4646
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_note_list_summary_from_tool_output` — function, line 4656
- **called from:**
- `src/agent_loop.py:13886`
- `src/agent_loop.py:35011`
- `src/agent_loop.py:38374`
- `src/clean_agent_preview.py:1045`
- `tests/test_minimal_native_tool_prompt.py:844`
- `tests/test_minimal_native_tool_prompt.py:864`
- `tests/test_minimal_native_tool_prompt.py:880`

## `_note_title_id_pairs_from_tool_output` — function, line 4714
- **called from:**
- `src/agent_loop.py:4759`
- `src/agent_loop.py:34946`
- `tests/test_tool_policy.py:2643`

## `add_pair` — function, line 4721
- **called from:**
- `src/agent_loop.py:4733`
- `src/agent_loop.py:4737`
- `src/agent_loop.py:6525`
- `src/agent_loop.py:6529`

## `_linkify_note_titles_from_tool_events` — function, line 4741
- **called from:**
- `src/agent_loop.py:38461`
- `tests/test_minimal_native_tool_prompt.py:852`

## `_notes_expected_actions` — function, line 4788
- **called from:**
- `src/agent_loop.py:5069`
- `src/agent_loop.py:30909`
- `src/agent_loop.py:30965`
- `src/agent_loop.py:31167`
- `src/agent_loop.py:31499`
- `tests/test_tool_policy.py:2523`
- `tests/test_tool_policy.py:2547`

## `_split_note_items` — function, line 4805
- **called from:**
- `src/agent_loop.py:4939`
- `tests/test_redos_core_parsers.py:341`

## `_clean_notes_search_query` — function, line 4813
- **called from:**
- `src/agent_loop.py:4966`
- `src/agent_loop.py:5007`
- `src/agent_loop.py:32908`

## `_notes_general_definition_answer` — function, line 4821
- **called from:**
- `src/agent_loop.py:4909`
- `src/agent_loop.py:30840`

## `_is_personal_tool_definition_turn` — function, line 4856
- **called from:**
- `src/agent_loop.py:2568`
- `src/agent_loop.py:5894`
- `src/agent_loop.py:22451`
- `tests/test_tool_policy.py:2147`

## `_remaining_checklist_name` — function, line 4873
- **called from:**
- `src/agent_loop.py:4964`
- `tests/test_redos_core_parsers.py:636`

## `_parse_simple_notes_tool_request` — function, line 4895
- **called from:**
- `src/agent_loop.py:30838`
- `tests/test_tool_policy.py:2160`
- `tests/test_tool_policy.py:2570`
- `tests/test_tool_policy.py:2586`
- `tests/test_tool_policy.py:2600`
- `tests/test_tool_policy.py:2607`
- `tests/test_tool_policy.py:2614`
- `tests/test_tool_policy.py:2621`
- `tests/test_tool_policy.py:2628`
- `tests/test_tool_policy.py:3075`
- `tests/test_tool_policy.py:3137`

## `_notes_body_requested` — function, line 5031
- **called from:**
- `src/agent_loop.py:30929`
- `src/agent_loop.py:34943`
- `src/agent_loop.py:35029`

## `_notes_request_requires_fresh_tool` — function, line 5040
- **called from:**
- `src/agent_loop.py:30956`
- `src/agent_loop.py:31164`
- `src/agent_loop.py:31497`
- `tests/test_tool_policy.py:2506`
- `tests/test_tool_policy.py:2511`
- `tests/test_tool_policy.py:2516`
- `tests/test_tool_policy.py:3079`
- `tests/test_tool_policy.py:3138`

## `_has_successful_notes_action_evidence` — function, line 5072
- **called from:**
- `src/agent_loop.py:30963`
- `src/agent_loop.py:31165`
- `src/agent_loop.py:31497`
- `tests/test_tool_policy.py:2525`
- `tests/test_tool_policy.py:2535`
- `tests/test_tool_policy.py:2550`

## `_memory_list_summary_from_tool_output` — function, line 5110
- **called from:**
- `src/agent_loop.py:13894`
- `src/agent_loop.py:26208`
- `src/agent_loop.py:34189`
- `src/agent_loop.py:38392`
- `src/clean_agent_preview.py:1214`
- `tests/test_agent_search_dedupe.py:58`
- `tests/test_agent_search_dedupe.py:70`
- `tests/test_minimal_native_tool_prompt.py:703`
- `tests/test_skill_deeplink_static.py:62`

## `_document_list_summary_from_tool_output` — function, line 5177
- **called from:**
- `src/agent_loop.py:13900`
- `src/agent_loop.py:34230`
- `src/agent_loop.py:38415`
- `src/clean_agent_preview.py:1078`
- `tests/test_minimal_native_tool_prompt.py:632`
- `tests/test_minimal_native_tool_prompt.py:642`
- `tests/test_minimal_native_tool_prompt.py:643`

## `_document_read_summary_from_tool_output` — function, line 5216
- **called from:**
- `src/agent_loop.py:13902`
- `src/agent_loop.py:38422`
- `tests/test_minimal_native_tool_prompt.py:765`

## `_document_detail_requested` — function, line 5224
- **called from:**
- `src/agent_loop.py:34213`
- `tests/test_minimal_native_tool_prompt.py:754`
- `tests/test_minimal_native_tool_prompt.py:757`

## `_single_document_id_from_tool_output` — function, line 5237
- **called from:**
- `src/agent_loop.py:34214`
- `tests/test_minimal_native_tool_prompt.py:763`
- `tests/test_minimal_native_tool_prompt.py:764`

## `_session_link_from_row` — function, line 5248
- **called from:**
- `src/agent_loop.py:5297`
- `tests/test_redos_core_parsers.py:147`

## `_session_list_summary_from_tool_output` — function, line 5280
- **called from:**
- `src/agent_loop.py:3339`
- `src/agent_loop.py:13918`
- `tests/test_agent_search_dedupe.py:77`
- `tests/test_minimal_native_tool_prompt.py:673`
- `tests/test_redos_core_parsers.py:160`

## `_registry_list_summary_from_tool_output` — function, line 5317
- **called from:**
- `src/agent_loop.py:13896`
- `src/agent_loop.py:13922`
- `tests/test_minimal_native_tool_prompt.py:696`

## `_research_listing_row` — function, line 5336
- **called from:**
- `src/agent_loop.py:5370`
- `tests/test_redos_core_parsers.py:532`

## `_research_list_summary_from_tool_output` — function, line 5358
- **called from:**
- `src/agent_loop.py:13920`
- `tests/test_minimal_native_tool_prompt.py:656`

## `_skill_listing_row` — function, line 5390
- **called from:**
- `src/agent_loop.py:5459`
- `tests/test_redos_core_parsers.py:534`

## `_skills_list_summary_from_tool_output` — function, line 5438
- **called from:**
- `src/agent_loop.py:13926`
- `src/agent_loop.py:36199`
- `src/agent_loop.py:38399`
- `tests/test_minimal_native_tool_prompt.py:603`
- `tests/test_skill_deeplink_static.py:43`

## `_calendar_detail_requested` — function, line 5500
- **called from:**
- `src/agent_loop.py:27271`
- `src/agent_loop.py:35139`
- `src/agent_loop.py:38383`
- `tests/test_minimal_native_tool_prompt.py:784`

## `_calendar_listing_row` — function, line 5513
- **called from:**
- `src/agent_loop.py:5605`
- `tests/test_redos_core_parsers.py:536`

## `_calendar_list_summary_from_tool_output` — function, line 5552
- **called from:**
- `src/agent_loop.py:13890`
- `src/agent_loop.py:27269`
- `src/agent_loop.py:35145`
- `src/agent_loop.py:38381`
- `src/clean_agent_preview.py:1032`
- `tests/test_minimal_native_tool_prompt.py:785`
- `tests/test_minimal_native_tool_prompt.py:786`
- `tests/test_minimal_native_tool_prompt.py:806`

## `format_when` — function, line 5570
- **called from:**
- `src/agent_loop.py:5617`

## `time_label` — function, line 5593
- **called from:**
- `src/agent_loop.py:5598`
- `src/agent_loop.py:5598`
- `src/agent_loop.py:5600`
- `src/agent_loop.py:5600`

## `_ordinal_weekday_monthly_rrule_from_text` — function, line 5669
- **called from:**
- `src/agent_loop.py:1591`
- `src/agent_loop.py:5714`

## `_ambiguous_ordinal_weekday_of_week` — function, line 5686
- **called from:**
- `src/agent_loop.py:5724`

## `_normalize_calendar_ordinal_weekday_rrule` — function, line 5701
- **called from:**
- `src/agent_loop.py:33498`
- `tests/test_minimal_native_tool_prompt.py:1075`
- `tests/test_minimal_native_tool_prompt.py:1091`
- `tests/test_minimal_native_tool_prompt.py:1103`

## `_calendar_ordinal_week_ask_user_block` — function, line 5723
- **called from:**
- `src/agent_loop.py:33340`
- `tests/test_minimal_native_tool_prompt.py:1087`

## `_normalize_calendar_list_range_args` — function, line 5742
- **called from:**
- `src/agent_loop.py:33488`
- `tests/test_minimal_native_tool_prompt.py:1000`
- `tests/test_minimal_native_tool_prompt.py:1016`

## `_week_bounds` — function, line 5770
- **called from:**
- `src/agent_loop.py:5788`
- `src/agent_loop.py:5790`

## `_day_bounds` — function, line 5774
- **called from:**
- `src/agent_loop.py:5792`
- `src/agent_loop.py:5794`

## `_calendar_bounds_for_prompt` — function, line 5829
- **called from:**
- `src/agent_loop.py:5809`
- `src/agent_loop.py:5921`
- `tests/test_tool_policy.py:2141`
- `tests/test_tui_round_cap.py:367`

## `_parse_simple_calendar_tool_request` — function, line 5876
- **called from:**
- `src/agent_loop.py:29115`
- `tests/test_tool_policy.py:2122`
- `tests/test_tool_policy.py:2131`
- `tests/test_tool_policy.py:2140`
- `tests/test_tool_policy.py:2146`
- `tests/test_tool_policy.py:2148`
- `tests/test_tool_policy.py:2152`
- `tests/test_tool_policy.py:2176`
- `tests/test_tool_policy.py:2187`
- `tests/test_tui_round_cap.py:358`
- `tests/test_tui_round_cap.py:413`

## `_parse_ambiguous_calendar_date_ask_user` — function, line 5950
- **called from:**
- `src/agent_loop.py:27108`
- `src/agent_loop.py:29120`
- `tests/test_calendar_ordinal_date_guard.py:10`
- `tests/test_calendar_ordinal_date_guard.py:16`
- `tests/test_tool_policy.py:2210`

## `_normalize_calendar_create_relative_args` — function, line 6001
- **called from:**
- `src/agent_loop.py:33493`
- `tests/test_minimal_native_tool_prompt.py:1038`
- `tests/test_minimal_native_tool_prompt.py:1123`

## `_strip_iso_timezone` — function, line 6037
- **called from:**
- `src/agent_loop.py:6062`
- `src/agent_loop.py:6071`

## `_parse_iso` — function, line 6106
- **called from:**
- `src/agent_loop.py:6117`
- `src/agent_loop.py:6133`

## `_recover_manage_email_tool_block` — function, line 6148
- **called from:**
- `src/agent_loop.py:15737`
- `src/agent_loop.py:15745`
- `src/agent_loop.py:15834`

## `_collapse_repeated_email_singletons` — function, line 6213
- **called from:**
- `src/agent_loop.py:15764`
- `src/agent_loop.py:15849`

## `_email_list_summary_from_tool_output` — function, line 6270
- **called from:**
- `src/agent_loop.py:13936`
- `src/agent_loop.py:13945`
- `src/agent_loop.py:38427`
- `tests/test_native_tool_result_threading.py:21`

## `_single_email_uid_from_tool_output` — function, line 6377
- **called from:**
- `src/agent_loop.py:34674`

## `_visible_response_text` — function, line 6389
- **called from:**
- `src/agent_loop.py:2261`
- `src/agent_loop.py:17241`
- `src/agent_loop.py:17288`
- `src/agent_loop.py:29558`
- `src/agent_loop.py:29610`
- `src/agent_loop.py:29665`
- `src/agent_loop.py:29706`
- `src/agent_loop.py:29724`
- `src/agent_loop.py:29737`
- `src/agent_loop.py:29750`
- `src/agent_loop.py:29763`
- `src/agent_loop.py:30617`
- `src/agent_loop.py:30739`
- `src/agent_loop.py:37757`
- `src/agent_loop.py:37838`
- `src/agent_loop.py:37916`
- `src/agent_loop.py:38123`
- `src/agent_loop.py:38241`
- `src/agent_loop.py:38283`
- `src/agent_loop.py:38338`
- `src/agent_loop.py:38372`
- `src/agent_loop.py:38379`
- `src/agent_loop.py:38390`
- `src/agent_loop.py:38397`
- `src/agent_loop.py:38404`
- `src/agent_loop.py:38413`
- `src/agent_loop.py:38420`
- `src/agent_loop.py:38432`
- `src/agent_loop.py:38438`
- `src/agent_loop.py:38446`
- `src/agent_loop.py:38468`
- `tests/test_minimal_native_tool_prompt.py:432`

## `_format_email_summary_item` — function, line 6403
- **called from:**
- `src/agent_loop.py:6355`
- `src/agent_loop.py:6368`

## `_email_subject_uid_pairs_from_tool_output` — function, line 6424
- **called from:**
- `src/agent_loop.py:6478`

## `flush_current` — function, line 6432
- **called from:**
- `src/agent_loop.py:6444`
- `src/agent_loop.py:6449`
- `src/agent_loop.py:6456`

## `_linkify_email_titles_from_tool_events` — function, line 6460
- **called from:**
- `src/agent_loop.py:38462`

## `_calendar_title_uid_pairs_from_tool_event` — function, line 6508
- **called from:**
- `src/agent_loop.py:6534`
- `src/agent_loop.py:6553`

## `add_pair` — function, line 6512
- **called from:**
- `src/agent_loop.py:4733`
- `src/agent_loop.py:4737`
- `src/agent_loop.py:6525`
- `src/agent_loop.py:6529`

## `_single_calendar_uid_from_tool_event` — function, line 6533
- **called from:**
- `src/agent_loop.py:35559`

## `_linkify_calendar_titles_from_tool_events` — function, line 6542
- **called from:**
- `src/agent_loop.py:38463`
- `tests/test_minimal_native_tool_prompt.py:819`

## `_has_successful_calendar_list_evidence` — function, line 6581
- **called from:**
- `src/agent_loop.py:31151`
- `src/agent_loop.py:31491`

## `_has_successful_calendar_tool_evidence` — function, line 6606
- **called from:**
- `src/agent_loop.py:1970`

## `_friendly_email_date` — function, line 6618
- **called from:**
- `src/agent_loop.py:6682`

## `_strip_terminal_delimited_value` — function, line 6633
- **called from:**
- `src/agent_loop.py:6659`
- `src/agent_loop.py:6660`
- `src/agent_loop.py:6668`

## `_email_sender_name` — function, line 6655
- **called from:**
- `src/agent_loop.py:6679`
- `tests/test_redos_core_parsers.py:350`

## `_email_account_label` — function, line 6664
- **called from:**
- `src/agent_loop.py:6685`
- `tests/test_redos_core_parsers.py:351`

## `_format_email_attachment_summary_item` — function, line 6671
- **called from:**
- `src/agent_loop.py:6361`

## `_email_attachment_list_requested` — function, line 6699
- **called from:**
- `src/agent_loop.py:13938`
- `src/agent_loop.py:13947`
- `src/agent_loop.py:38429`

## `_email_read_summary_from_tool_output` — function, line 6704
- **called from:**
- `src/agent_loop.py:6828`
- `src/agent_loop.py:13952`
- `src/agent_loop.py:34777`
- `src/agent_loop.py:38440`

## `_email_attachment_summary_from_tool_output` — function, line 6774
- **called from:**
- `src/agent_loop.py:6949`
- `src/agent_loop.py:13954`
- `src/agent_loop.py:38445`

## `_email_read_summaries_from_tool_events` — function, line 6821
- **called from:**
- `src/agent_loop.py:38219`

## `_strip_horizontal_space_before_lf` — function, line 6834
- **called from:**
- `src/agent_loop.py:6861`
- `tests/test_redos_core_parsers.py:358`

## `_email_read_evidence_from_tool_output` — function, line 6849
- **called from:**
- `src/agent_loop.py:38165`
- `tests/test_email_fact_lookup_completion.py:72`

## `_is_terse_email_lookup_followup` — function, line 6868
- **called from:**
- `src/agent_loop.py:6881`
- `src/agent_loop.py:6890`
- `tests/test_redos_core_parsers.py:550`

## `_email_lookup_request_from_messages` — function, line 6878
- **called from:**
- `src/agent_loop.py:38151`
- `tests/test_email_fact_lookup_completion.py:37`

## `_email_fact_lookup_requested` — function, line 6895
- **called from:**
- `src/agent_loop.py:6933`
- `tests/test_email_fact_lookup_completion.py:43`
- `tests/test_email_fact_lookup_completion.py:44`
- `tests/test_email_fact_lookup_completion.py:45`
- `tests/test_email_fact_lookup_completion.py:46`

## `_email_lookup_needs_post_synthesis` — function, line 6928
- **called from:**
- `src/agent_loop.py:38158`
- `tests/test_email_fact_lookup_completion.py:55`
- `tests/test_email_fact_lookup_completion.py:58`

## `_email_attachment_summaries_from_tool_events` — function, line 6942
- **called from:**
- `src/agent_loop.py:38220`

## `_email_compact_summary_from_read_summaries` — function, line 6955
- **called from:**
- `src/agent_loop.py:38332`

## `_email_summary_requested` — function, line 7016
- **called from:**
- `src/agent_loop.py:7028`
- `src/agent_loop.py:35246`
- `src/agent_loop.py:38331`

## `_email_count_requested` — function, line 7020
- **called from:**
- `src/agent_loop.py:7028`
- `src/agent_loop.py:13928`
- `src/agent_loop.py:35246`

## `_email_direct_listing_requested` — function, line 7024
- **called from:**
- `src/agent_loop.py:13934`
- `src/agent_loop.py:13943`

## `_email_urgent_summary_from_read_summaries` — function, line 7040
- **called from:**
- `src/agent_loop.py:38328`

## `_email_accounts_summary_from_tool_output` — function, line 7103
- **called from:**
- `src/agent_loop.py:13950`

## `_web_fetch_summary_from_tool_output` — function, line 7139
- **called from:**
- `src/agent_loop.py:13964`

## `_load_mcp_disabled_map` — function, line 7168
- **called from:**
- `routes/chat_routes.py:3857`
- `src/agent_loop.py:21409`
- `src/agent_loop.py:22593`
- `src/agent_loop.py:24826`

## `_mentions_workspace_script` — function, line 7509
- **called from:**
- `src/agent_loop.py:7604`
- `src/agent_loop.py:7947`
- `src/agent_loop.py:24342`
- `tests/test_redos_core_parsers.py:258`

## `_mentions_pdf_url` — function, line 7518
- **called from:**
- `routes/chat_routes.py:359`
- `src/agent_loop.py:7622`
- `tests/test_redos_core_parsers.py:259`
- `tests/test_redos_residual_python.py:121`

## `_blocked_network_recovery_tools` — function, line 7524
- **called from:**
- `src/agent_loop.py:24898`
- `src/agent_loop.py:26707`
- `tests/test_network_guard_recovery_routing.py:17`
- `tests/test_network_guard_recovery_routing.py:40`
- `tests/test_network_guard_recovery_routing.py:57`
- `tests/test_network_guard_recovery_routing.py:93`
- `tests/test_network_guard_recovery_routing.py:99`

## `_compact_native_route_tools` — function, line 7567
- **called from:**
- `src/agent_loop.py:24799`
- `tests/test_multilingual_domain_routing.py:18`
- `tests/test_multilingual_domain_routing.py:35`
- `tests/test_multilingual_domain_routing.py:40`
- `tests/test_multilingual_domain_routing.py:55`
- `tests/test_tool_index_multilingual_literal_hints.py:36`
- `tests/test_tool_policy.py:2808`
- `tests/test_workspace_artifact_tool_floor.py:116`
- `tests/test_workspace_artifact_tool_floor.py:144`
- `tests/test_workspace_artifact_tool_floor.py:167`
- `tests/test_workspace_artifact_tool_floor.py:172`
- `tests/test_workspace_artifact_tool_floor.py:185`
- `tests/test_workspace_artifact_tool_floor.py:196`
- `tests/test_workspace_artifact_tool_floor.py:210`
- `tests/test_workspace_artifact_tool_floor.py:225`
- `tests/test_workspace_artifact_tool_floor.py:578`
- `tests/test_workspace_artifact_tool_floor.py:718`
- `tests/test_workspace_artifact_tool_floor.py:731`
- `tests/test_workspace_artifact_tool_floor.py:749`
- `tests/test_workspace_artifact_tool_floor.py:834`
- `tests/test_workspace_artifact_tool_floor.py:846`
- `tests/test_workspace_artifact_tool_floor.py:923`
- `tests/test_workspace_artifact_tool_floor.py:934`

## `_compact_native_artifact_tools` — function, line 7896
- **called from:**
- `src/agent_loop.py:8020`
- `src/agent_loop.py:24911`
- `src/agent_loop.py:26767`
- `tests/test_tool_routing_audit.py:97`
- `tests/test_workspace_artifact_tool_floor.py:768`
- `tests/test_workspace_artifact_tool_floor.py:792`
- `tests/test_workspace_artifact_tool_floor.py:808`
- `tests/test_workspace_artifact_tool_floor.py:821`

## `_compact_native_media_analysis_tools` — function, line 7966
- **called from:**
- `src/agent_loop.py:24918`
- `tests/test_tool_policy.py:3451`
- `tests/test_tool_policy.py:3464`

## `_compact_native_artifact_schemas` — function, line 8000
- **called from:**
- `src/agent_loop.py:25880`
- `tests/test_tool_policy.py:3499`
- `tests/test_tool_policy.py:3559`

## `_specialize_inspect_media_schema` — function, line 8039
- **called from:**
- `src/agent_loop.py:8031`
- `tests/test_tool_policy.py:3525`

## `_web_only_route_tools` — function, line 8087
- **called from:**
- `src/agent_loop.py:23917`
- `src/agent_loop.py:26634`

## `_workspace_tools_disabled_for_owner` — function, line 8131
- **called from:**
- `routes/chat_routes.py:3848`
- `src/agent_loop.py:8149`
- `src/agent_loop.py:8165`

## `_workspace_tools_disabled_for_request` — function, line 8139
- **called from:**
- `src/agent_loop.py:21742`
- `tests/test_tool_policy.py:190`
- `tests/test_tool_policy.py:193`
- `tests/test_tool_policy.py:197`

## `_strip_workspace_tools_for_sft` — function, line 8152
- **called from:**
- `src/agent_loop.py:23590`
- `src/agent_loop.py:23731`
- `src/agent_loop.py:23852`
- `src/agent_loop.py:23873`
- `tests/test_core_agent_tool_floor.py:44`
- `tests/test_tool_policy.py:182`
- `tests/test_workspace_artifact_tool_floor.py:338`

## `_domain_rules_for_tools` — function, line 8171
- **called from:**
- `src/agent_loop.py:8531`
- `tests/test_api_call_integration_routing.py:69`
- `tests/test_tool_rag_contacts_domain.py:63`

## `get_builtin_overrides` — function, line 8457
- **called from:**
- `routes/skills_routes.py:380`
- `routes/skills_routes.py:412`
- `scripts/dump_agent_prompt.py:500`
- `src/agent_loop.py:8473`
- `src/agent_loop.py:14820`
- `src/agent_loop.py:22999`

## `_section_text` — function, line 8470
- **called from:**
- `src/agent_loop.py:8516`

## `_compact_tool_line` — function, line 8478
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_assemble_prompt` — function, line 8502
- **called from:**
- `src/agent_loop.py:8536`
- `src/agent_loop.py:15598`
- `src/agent_loop.py:15608`
- `src/agent_loop.py:15612`
- `tests/test_spawn_agent.py:60`
- `tests/test_spawn_agent.py:64`
- `tests/test_tool_policy.py:201`

## `_native_tool_route_key` — function, line 8580
- **called from:**
- `src/agent_loop.py:8585`
- `src/agent_loop.py:8596`

## `_native_tools_temporarily_disabled` — function, line 8584
- **called from:**
- `src/agent_loop.py:24774`

## `_disable_native_tools_temporarily` — function, line 8595
- **called from:**
- `src/agent_loop.py:26972`

## `_is_ollama_openai_compat_url` — function, line 8599
- **called from:**
- `scripts/dump_agent_prompt.py:90`
- `scripts/dump_agent_prompt.py:329`
- `src/agent_loop.py:8732`
- `src/llm_core.py:3198`
- `src/llm_core.py:3477`
- `tests/test_llm_core_ollama_thinking.py:79`
- `tests/test_llm_core_ollama_thinking.py:82`
- `tests/test_llm_core_ollama_thinking.py:85`
- `tests/test_llm_core_ollama_thinking.py:88`
- `tests/test_llm_core_ollama_thinking.py:92`
- `tests/test_llm_core_ollama_thinking.py:96`
- `tests/test_llm_core_ollama_thinking.py:99`
- `tests/test_llm_core_ollama_thinking.py:102`
- `tests/test_llm_core_ollama_thinking.py:107`
- `tests/test_llm_core_ollama_thinking.py:110`
- `tests/test_llm_core_ollama_thinking.py:114`
- `tests/test_llm_core_ollama_thinking.py:117`
- `tests/test_llm_core_ollama_thinking.py:120`
- `tests/test_llm_core_ollama_thinking.py:123`
- `tests/test_llm_core_ollama_thinking.py:126`
- `tests/test_tool_support_heuristic.py:44`

## `_is_local_openai_compat_url` — function, line 8614
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_endpoint_lookup_keys` — function, line 8636
- **called from:**
- `scripts/dump_agent_prompt.py:77`
- `src/agent_loop.py:8682`
- `src/agent_loop.py:8774`
- `tests/test_tool_support_heuristic.py:171`
- `tests/test_tool_support_heuristic.py:177`

## `add` — function, line 8641
- **called from:**
- `companion/pairing.py:196`
- `core/database.py:554`
- `core/database.py:2269`
- `core/platform_compat.py:227`
- `core/session_manager.py:418`
- `core/session_manager.py:480`
- `core/session_manager.py:714`
- `core/session_manager.py:763`
- `core/session_manager.py:950`
- `mcp_servers/email_server.py:65`
- `mcp_servers/email_server.py:582`
- `mcp_servers/email_server.py:1027`
- `mcp_servers/email_server.py:1261`
- `mcp_servers/email_server.py:1345`
- `mcp_servers/email_server.py:2037`
- `mcp_servers/email_server.py:2224`
- `mcp_servers/email_server.py:2859`
- `mcp_servers/email_server.py:2905`
- `mcp_servers/email_server.py:2906`
- `mcp_servers/email_server.py:3075`
- `mcp_servers/email_server.py:3435`
- `mcp_servers/email_server.py:3441`
- `mcp_servers/email_server.py:3502`
- `mcp_servers/image_gen_server.py:144`
- `mcp_servers/memory_server.py:190`
- `mcp_servers/memory_server.py:219`
- `routes/api_token_routes.py:135`
- `routes/api_token_routes.py:179`
- `routes/backup_routes.py:105`
- `routes/backup_routes.py:176`
- `routes/backup_routes.py:178`
- `routes/backup_routes.py:179`
- `routes/calendar_routes.py:202`
- `routes/calendar_routes.py:330`
- `routes/calendar_routes.py:338`
- `routes/calendar_routes.py:760`
- `routes/calendar_routes.py:1390`
- `routes/calendar_routes.py:1545`
- `routes/calendar_routes.py:1612`
- `routes/calendar_routes.py:1713`
- `routes/chat_helpers.py:371`
- `routes/chat_routes.py:1745`
- `routes/chat_routes.py:3607`
- `routes/chat_routes.py:3708`
- `routes/chat_routes.py:3944`
- `routes/chatgpt_subscription_routes.py:91`
- `routes/chatgpt_subscription_routes.py:155`
- `routes/chatgpt_subscription_routes.py:185`
- `routes/compare/compare_routes.py:218`
- `routes/compare/compare_routes.py:313`
- `routes/contacts/contacts_routes.py:590`
- `routes/contacts/contacts_routes.py:718`
- `routes/cookbook_routes.py:1479`
- `routes/cookbook_routes.py:1837`
- `routes/cookbook_routes.py:2885`
- `routes/cookbook_routes.py:3694`
- `routes/cookbook_routes.py:3761`
- `routes/cookbook_routes.py:3877`
- `routes/cookbook_routes.py:3964`
- `routes/copilot_routes.py:77`
- … +2025 more (grep the name in repo)

## `_agent_route_tool_mode` — function, line 8660
- **called from:**
- `routes/chat_helpers.py:1520`
- `src/agent_loop.py:24749`
- `tests/test_model_tool_modes.py:118`
- `tests/test_model_tool_modes.py:121`
- `tests/test_tool_support_heuristic.py:224`
- `tests/test_tool_support_heuristic.py:229`

## `_configured_model_tool_surface_raw` — function, line 8747
- **called from:**
- `routes/chat_routes.py:3805`
- `src/agent_loop.py:8846`
- `src/agent_loop.py:21515`
- `src/agent_loop.py:21542`
- `src/agent_loop.py:21645`
- `src/agent_loop.py:21663`
- `src/agent_loop.py:24765`
- `src/clean_agent_preview.py:1458`
- `src/clean_agent_preview.py:1479`
- `src/clean_agent_preview.py:1526`
- `src/clean_agent_preview.py:1565`

## `_configured_model_tool_surface` — function, line 8837
- **called from:**
- `routes/chat_routes.py:3163`
- `src/agent_loop.py:24755`
- `tests/test_model_tool_modes.py:92`

## `_detect_admin_intent` — function, line 8849
- **called from:**
- `src/agent_loop.py:21926`
- `tests/test_agent_loop.py:399`
- `tests/test_agent_loop.py:402`
- `tests/test_agent_loop.py:405`
- `tests/test_agent_loop.py:408`
- `tests/test_agent_loop.py:411`
- `tests/test_agent_loop.py:414`
- `tests/test_agent_loop.py:417`
- `tests/test_agent_loop.py:420`
- `tests/test_agent_loop.py:423`
- `tests/test_agent_loop.py:426`
- `tests/test_agent_loop.py:429`
- `tests/test_agent_loop.py:432`
- `tests/test_agent_loop.py:435`
- `tests/test_agent_loop.py:440`
- `tests/test_agent_loop.py:443`
- `tests/test_agent_loop.py:446`
- `tests/test_agent_loop.py:449`
- `tests/test_agent_loop.py:454`
- `tests/test_agent_loop.py:457`
- `tests/test_agent_loop.py:464`
- `tests/test_agent_loop.py:470`
- `tests/test_agent_loop.py:479`

## `_extract_last_user_message` — function, line 8861
- **called from:**
- `src/agent_loop.py:8890`
- `src/agent_loop.py:10424`
- `src/agent_loop.py:11846`
- `src/agent_loop.py:13495`
- `src/agent_loop.py:13647`
- `src/agent_loop.py:13704`
- `src/agent_loop.py:14739`
- `src/agent_loop.py:15202`
- `src/agent_loop.py:15244`
- `src/agent_loop.py:21522`
- `src/agent_loop.py:21549`
- `src/agent_loop.py:21712`
- `src/agent_loop.py:21927`
- `src/agent_loop.py:32618`

## `_completion_verifier_request` — function, line 8875
- **called from:**
- `src/agent_loop.py:25358`
- `tests/test_completion_verifier_request.py:10`
- `tests/test_completion_verifier_request.py:19`

## `_message_content_text` — function, line 8893
- **called from:**
- `src/agent_loop.py:17709`
- `src/agent_loop.py:17737`
- `src/agent_loop.py:17875`
- `src/agent_loop.py:17899`
- `src/agent_loop.py:17922`
- `src/agent_loop.py:17958`
- `src/agent_loop.py:18057`
- `src/agent_loop.py:18142`
- `src/agent_loop.py:24623`
- `src/agent_loop.py:24703`
- `src/agent_loop.py:25021`

## `_user_turn_count` — function, line 8904
- **called from:**
- `src/agent_loop.py:22411`
- `tests/test_minimal_native_tool_prompt.py:425`

## `_insert_before_latest_user` — function, line 8921
- **called from:**
- `src/agent_loop.py:21923`
- `tests/test_agent_loop.py:169`
- `tests/test_agent_loop.py:188`

## `_uploaded_files_context_message` — function, line 8932
- **called from:**
- `src/agent_loop.py:21921`
- `tests/test_uploaded_file_read_routing.py:54`

## `_uploaded_file_read_only_turn` — function, line 8984
- **called from:**
- `src/agent_loop.py:21928`
- `tests/test_uploaded_file_read_routing.py:26`
- `tests/test_uploaded_file_read_routing.py:30`
- `tests/test_uploaded_file_read_routing.py:37`
- `tests/test_uploaded_file_read_routing.py:43`
- `tests/test_uploaded_file_read_routing.py:47`

## `_looks_like_workspace_coding_request` — function, line 9090
- **called from:**
- `routes/chat_routes.py:1209`
- `src/agent_loop.py:9246`
- `src/agent_loop.py:9295`
- `src/agent_loop.py:9433`
- `src/agent_loop.py:9604`
- `src/agent_loop.py:9742`
- `src/agent_loop.py:9851`
- `src/agent_loop.py:9854`
- `src/agent_loop.py:9877`
- `src/agent_loop.py:9879`
- `src/agent_loop.py:10111`
- `src/agent_loop.py:11204`
- `src/agent_loop.py:16747`
- `src/agent_loop.py:23168`
- `src/agent_loop.py:25621`
- `src/agent_loop.py:31183`
- `tests/test_tui_round_cap.py:519`

## `_looks_like_actionable_user_request` — function, line 9126
- **called from:**
- `src/agent_loop.py:31511`
- `tests/test_agent_rounds_exhausted.py:875`
- `tests/test_agent_rounds_exhausted.py:878`
- `tests/test_agent_rounds_exhausted.py:881`

## `_looks_like_unattended_clarification` — function, line 9137
- **called from:**
- `src/agent_loop.py:31388`
- `tests/test_failed_tool_completion_preamble.py:180`
- `tests/test_failed_tool_completion_preamble.py:181`
- `tests/test_failed_tool_completion_preamble.py:193`
- `tests/test_runtime_behavior_regressions.py:181`
- `tests/test_runtime_behavior_regressions.py:193`

## `_tui_read_only_inspection_turn` — function, line 9157
- **called from:**
- `src/agent_loop.py:23985`
- `tests/test_agent_rounds_exhausted.py:1425`
- `tests/test_agent_rounds_exhausted.py:1428`
- `tests/test_agent_rounds_exhausted.py:1431`

## `_looks_like_local_computer_request` — function, line 9184
- **called from:**
- `src/agent_loop.py:9283`
- `src/agent_loop.py:9579`
- `src/agent_loop.py:9661`
- `src/agent_loop.py:9702`
- `src/agent_loop.py:23171`
- `tests/test_tui_round_cap.py:196`

## `_is_explicit_local_network_request` — function, line 9195
- **called from:**
- `src/agent_loop.py:9405`
- `src/agent_loop.py:9562`
- `src/agent_loop.py:9575`
- `src/agent_loop.py:29240`
- `tests/test_client_tool_routing.py:60`
- `tests/test_client_tool_routing.py:63`
- `tests/test_client_tool_routing.py:66`

## `_looks_like_explicit_tui_personal_domain_request` — function, line 9239
- **called from:**
- `src/agent_loop.py:9559`
- `src/agent_loop.py:9572`
- `src/agent_loop.py:9738`
- `src/agent_loop.py:11210`
- `tests/test_tui_round_cap.py:852`
- `tests/test_tui_round_cap.py:868`
- `tests/test_tui_round_cap.py:878`
- `tests/test_tui_round_cap.py:897`
- `tests/test_tui_round_cap.py:907`
- `tests/test_tui_round_cap.py:958`

## `_looks_like_explicit_tui_app_or_external_request` — function, line 9249
- **called from:**
- `src/agent_loop.py:9561`
- `src/agent_loop.py:9574`
- `src/agent_loop.py:23172`
- `tests/test_tui_round_cap.py:788`
- `tests/test_tui_round_cap.py:920`
- `tests/test_tui_round_cap.py:948`

## `_is_host_bridge_failure_result` — function, line 9298
- **called from:**
- `src/agent_loop.py:26248`
- `src/agent_loop.py:34319`
- `tests/test_host_shell_polling.py:73`
- `tests/test_host_shell_polling.py:76`
- `tests/test_tui_round_cap.py:58`

## `_normalize_incomplete_shell_artifact_result` — function, line 9325
- **called from:**
- `src/agent_loop.py:34001`
- `tests/test_core_agent_tool_floor.py:69`
- `tests/test_core_agent_tool_floor.py:85`
- `tests/test_core_agent_tool_floor.py:88`

## `_host_bridge_failure_response` — function, line 9352
- **called from:**
- `src/agent_loop.py:26253`
- `src/agent_loop.py:26613`
- `src/agent_loop.py:30589`
- `tests/test_host_shell_polling.py:82`

## `_web_search_unavailable_for_turn` — function, line 9360
- **called from:**
- `src/agent_loop.py:23496`
- `tests/test_tool_policy.py:104`
- `tests/test_tool_policy.py:111`
- `tests/test_tool_policy.py:116`
- `tests/test_tui_round_cap.py:813`
- `tests/test_tui_round_cap.py:820`
- `tests/test_tui_round_cap.py:830`

## `_streamed_tool_markup_complete` — function, line 9436
- **called from:**
- `src/agent_loop.py:28265`
- `tests/test_streamed_tool_markup.py:11`
- `tests/test_streamed_tool_markup.py:12`

## `_streamed_tool_markup_starts` — function, line 9448
- **called from:**
- `src/agent_loop.py:9469`
- `src/agent_loop.py:28263`
- `src/agent_loop.py:28266`
- `tests/test_streamed_tool_markup.py:28`
- `tests/test_streamed_tool_markup.py:34`
- `tests/test_streamed_tool_markup.py:35`
- `tests/test_streamed_tool_markup.py:36`
- `tests/test_streamed_tool_markup.py:37`
- `tests/test_streamed_tool_markup.py:40`
- `tests/test_streamed_tool_markup.py:41`
- `tests/test_streamed_tool_markup.py:42`
- `tests/test_streamed_tool_markup.py:43`
- `tests/test_streamed_tool_markup.py:44`
- `tests/test_streamed_tool_markup.py:45`

## `_strip_incomplete_tool_markup_tail` — function, line 9464
- **called from:**
- `src/agent_loop.py:6399`
- `tests/test_streamed_tool_markup.py:29`

## `_tui_runtime_prefers_host_workspace` — function, line 9474
- **called from:**
- `src/agent_loop.py:9405`
- `src/agent_loop.py:9630`
- `src/agent_loop.py:14532`

## `_tui_host_bridge_is_usable` — function, line 9528
- **called from:**
- `src/agent_loop.py:9643`
- `src/agent_loop.py:15194`
- `src/agent_loop.py:21786`

## `_tui_turn_targets_local_workspace` — function, line 9545
- **called from:**
- `src/agent_loop.py:9407`
- `src/agent_loop.py:9630`
- `src/agent_loop.py:9710`
- `tests/test_agent_runtime_context.py:589`

## `_tui_local_workspace_turn` — function, line 9623
- **called from:**
- `src/agent_loop.py:9760`
- `src/agent_loop.py:23973`
- `src/agent_loop.py:23980`
- `src/agent_loop.py:25181`
- `src/agent_loop.py:25191`
- `src/agent_loop.py:25734`
- `src/agent_loop.py:29222`
- `src/agent_loop.py:29334`
- `tests/test_agent_runtime_context.py:502`
- `tests/test_tui_round_cap.py:656`
- `tests/test_tui_round_cap.py:789`
- `tests/test_tui_round_cap.py:797`
- `tests/test_tui_round_cap.py:853`
- `tests/test_tui_round_cap.py:869`
- `tests/test_tui_round_cap.py:879`
- `tests/test_tui_round_cap.py:888`
- `tests/test_tui_round_cap.py:898`
- `tests/test_tui_round_cap.py:908`
- `tests/test_tui_round_cap.py:921`
- `tests/test_tui_round_cap.py:949`
- `tests/test_tui_round_cap.py:959`

## `_tui_local_no_web_recovery_turn` — function, line 9637
- **called from:**
- `src/agent_loop.py:28359`
- `src/agent_loop.py:29782`

## `_tui_local_no_web_request_turn` — function, line 9665
- **called from:**
- `src/agent_loop.py:9764`

## `_tui_prebridge_local_workspace_request_turn` — function, line 9718
- **called from:**
- `src/agent_loop.py:9768`

## `_tui_local_tool_constrained_turn` — function, line 9754
- **called from:**
- `src/agent_loop.py:9799`
- `src/agent_loop.py:14741`
- `src/agent_loop.py:23961`
- `src/agent_loop.py:23988`

## `_should_use_workspace_toolset` — function, line 9775
- **called from:**
- `tests/test_workspace_domain_precedence.py:5`
- `tests/test_workspace_domain_precedence.py:13`
- `tests/test_workspace_domain_precedence.py:21`
- `tests/test_workspace_domain_precedence.py:29`

## `_route_tui_local_workspace_tools` — function, line 9792
- **called from:**
- `src/agent_loop.py:23584`
- `src/agent_loop.py:23725`
- `src/agent_loop.py:23762`
- `src/agent_loop.py:23967`
- `tests/test_agent_rounds_exhausted.py:1054`
- `tests/test_agent_runtime_context.py:473`
- `tests/test_agent_runtime_context.py:507`
- `tests/test_agent_runtime_context.py:530`
- `tests/test_agent_runtime_context.py:549`
- `tests/test_agent_runtime_context.py:566`
- `tests/test_tui_round_cap.py:615`
- `tests/test_tui_round_cap.py:634`
- `tests/test_tui_round_cap.py:661`
- `tests/test_tui_round_cap.py:670`
- `tests/test_tui_round_cap.py:680`
- `tests/test_tui_round_cap.py:691`
- `tests/test_tui_round_cap.py:703`
- `tests/test_tui_round_cap.py:714`
- `tests/test_tui_round_cap.py:734`
- `tests/test_tui_round_cap.py:751`
- `tests/test_tui_round_cap.py:768`
- `tests/test_tui_round_cap.py:858`
- `tests/test_tui_round_cap.py:964`

## `_tui_local_execution_allowlist` — function, line 9866
- **called from:**
- `src/agent_loop.py:9809`
- `src/agent_loop.py:10106`
- `src/agent_loop.py:28363`
- `src/agent_loop.py:29787`
- `tests/test_agent_runtime_context.py:597`

## `_failed_tool_round_limit` — function, line 9886
- **called from:**
- `src/agent_loop.py:37476`
- `tests/test_agent_runtime_context.py:11`
- `tests/test_agent_runtime_context.py:12`
- `tests/test_agent_runtime_context.py:13`
- `tests/test_agent_runtime_context.py:14`
- `tests/test_agent_runtime_context.py:18`

## `_tui_python_runner_setup` — function, line 9908
- **called from:**
- `src/agent_loop.py:9933`
- `src/agent_loop.py:10002`
- `tests/test_runtime_evidence_contract.py:538`

## `_tui_local_test_runner_command` — function, line 9914
- **called from:**
- `src/agent_loop.py:9961`
- `src/agent_loop.py:9977`
- `src/agent_loop.py:10031`
- `tests/test_runtime_evidence_contract.py:543`
- `tests/test_tui_round_cap.py:457`

## `_tui_explicit_full_test_request` — function, line 9941
- **called from:**
- `src/agent_loop.py:9978`
- `src/agent_loop.py:10030`
- `tests/test_tui_round_cap.py:489`
- `tests/test_tui_round_cap.py:490`

## `_tui_local_smoke_test_runner_command` — function, line 9959
- **called from:**
- `src/agent_loop.py:10032`
- `tests/test_tui_round_cap.py:477`

## `_tui_smoke_test_request` — function, line 9964
- **called from:**
- `tests/test_tui_round_cap.py:471`
- `tests/test_tui_round_cap.py:472`
- `tests/test_tui_round_cap.py:473`
- `tests/test_tui_round_cap.py:474`
- `tests/test_tui_round_cap.py:475`

## `_tui_local_test_runner_host_shell_content` — function, line 9975
- **called from:**
- `src/agent_loop.py:33272`
- `tests/test_tui_round_cap.py:485`
- `tests/test_tui_round_cap.py:486`
- `tests/test_tui_round_cap.py:487`

## `_tui_normalize_pytest_command` — function, line 9984
- **called from:**
- `src/agent_loop.py:33277`
- `tests/test_tui_round_cap.py:504`
- `tests/test_tui_round_cap.py:511`

## `_tui_local_fallback_shell_command` — function, line 10005
- **called from:**
- `src/agent_loop.py:10110`
- `src/agent_loop.py:10120`
- `src/agent_loop.py:25595`
- `src/agent_loop.py:29254`
- `src/agent_loop.py:29851`
- `src/agent_loop.py:29876`
- `src/agent_loop.py:29904`
- `src/agent_loop.py:29931`
- `src/agent_loop.py:29983`
- `src/agent_loop.py:30011`
- `src/agent_loop.py:33238`
- `src/agent_loop.py:33267`
- `src/agent_loop.py:33294`
- `tests/test_agent_runtime_context.py:607`
- `tests/test_agent_runtime_context.py:612`
- `tests/test_agent_runtime_context.py:618`
- `tests/test_tui_round_cap.py:220`
- `tests/test_tui_round_cap.py:226`
- `tests/test_tui_round_cap.py:445`
- `tests/test_tui_round_cap.py:514`
- `tests/test_tui_round_cap.py:525`
- `tests/test_tui_round_cap.py:571`

## `_tui_recover_invalid_local_tools` — function, line 10097
- **called from:**
- `src/agent_loop.py:29797`
- `tests/test_tui_round_cap.py:232`
- `tests/test_tui_round_cap.py:246`
- `tests/test_tui_round_cap.py:535`

## `_native_unattended_workspace_read_floor` — function, line 10129
- **called from:**
- `src/agent_loop.py:26657`
- `tests/test_native_unattended_workspace_floor.py:11`
- `tests/test_native_unattended_workspace_floor.py:22`
- `tests/test_native_unattended_workspace_floor.py:25`
- `tests/test_native_unattended_workspace_floor.py:35`
- `tests/test_native_unattended_workspace_floor.py:38`

## `_looks_like_malformed_tui_tool_call` — function, line 10160
- **called from:**
- `src/agent_loop.py:29871`
- `tests/test_tui_round_cap.py:268`
- `tests/test_tui_round_cap.py:271`
- `tests/test_tui_round_cap.py:274`

## `_tui_project_discovery_summary` — function, line 10174
- **called from:**
- `src/agent_loop.py:34146`
- `tests/test_tui_round_cap.py:582`

## `_tui_network_target_from_text` — function, line 10197
- **called from:**
- `src/agent_loop.py:10077`
- `src/agent_loop.py:34127`

## `_tui_network_summary` — function, line 10212
- **called from:**
- `src/agent_loop.py:34125`
- `tests/test_tui_round_cap.py:559`

## `_tui_normalize_network_host_command` — function, line 10236
- **called from:**
- `src/agent_loop.py:33216`
- `tests/test_tui_round_cap.py:200`
- `tests/test_tui_round_cap.py:213`

## `_tui_normalize_workspace_host_command` — function, line 10289
- **called from:**
- `src/agent_loop.py:33311`
- `tests/test_tui_round_cap.py:256`

## `_explicitly_references_missing_workspace` — function, line 10315
- **called from:**
- `src/agent_loop.py:9606`
- `src/agent_loop.py:22469`
- `tests/test_workspace_confine.py:446`

## `_local_computer_rules` — function, line 10343
- **called from:**
- `src/agent_loop.py:15216`

## `_workspace_coding_rules` — function, line 10358
- **called from:**
- `src/agent_loop.py:15207`
- `tests/test_tool_policy.py:3483`
- `tests/test_tui_round_cap.py:546`

## `_native_artifact_workspace_rules` — function, line 10387
- **called from:**
- `src/agent_loop.py:15197`
- `tests/test_tool_policy.py:3431`

## `_native_media_workspace_rules` — function, line 10399
- **called from:**
- `src/agent_loop.py:15205`
- `tests/test_tool_policy.py:3438`

## `_is_native_artifact_workspace_turn` — function, line 10413
- **called from:**
- `src/agent_loop.py:15196`
- `tests/test_tool_policy.py:3430`
- `tests/test_tool_policy.py:3482`

## `_strip_think_blocks` — function, line 10448
- **called from:**
- `src/agent_loop.py:565`
- `src/agent_loop.py:6391`
- `src/agent_loop.py:9140`
- `src/agent_loop.py:14479`
- `src/agent_loop.py:14493`
- `src/agent_loop.py:17214`
- `src/agent_loop.py:17875`
- `src/agent_loop.py:17922`
- `src/agent_loop.py:18142`
- `src/agent_loop.py:19425`
- `src/agent_loop.py:19446`
- `src/agent_loop.py:19464`
- `src/agent_loop.py:19480`
- `src/agent_loop.py:19491`
- `src/agent_loop.py:19883`
- `src/agent_loop.py:20278`
- `src/agent_loop.py:20681`
- `src/agent_loop.py:20690`
- `src/agent_loop.py:25687`
- `src/agent_loop.py:28656`
- `src/agent_loop.py:30464`
- `src/agent_loop.py:30567`
- `src/agent_loop.py:30576`
- `src/agent_loop.py:31253`
- `src/agent_loop.py:31385`
- `src/agent_loop.py:37387`
- `src/agent_loop.py:37758`
- `src/agent_loop.py:37839`
- `src/agent_loop.py:38206`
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

## `_is_explicit_continuation` — function, line 10529
- **called from:**
- `src/agent_loop.py:11123`
- `tests/test_redos_verdict_continuation.py:63`
- `tests/test_redos_verdict_continuation.py:70`

## `_is_action_continuation` — function, line 10534
- **called from:**
- `src/agent_loop.py:11008`
- `src/agent_loop.py:11126`
- `tests/test_agent_continuation_routing.py:20`

## `_is_self_contained_workspace_sequence` — function, line 10539
- **called from:**
- `src/agent_loop.py:11121`

## `_is_casual_low_signal` — function, line 10556
- **called from:**
- `routes/chat_helpers.py:1326`
- `src/agent_loop.py:10969`
- `src/agent_loop.py:11145`
- `src/agent_loop.py:12755`
- `src/agent_loop.py:17822`
- `src/agent_loop.py:22386`

## `_is_ambiguous_short_low_signal` — function, line 10572
- **called from:**
- `src/agent_loop.py:22385`
- `tests/test_boundary_tool_routing.py:66`
- `tests/test_boundary_tool_routing.py:67`
- `tests/test_boundary_tool_routing.py:68`
- `tests/test_minimal_native_tool_prompt.py:192`

## `_has_matching_skill_for_turn` — function, line 10597
- **called from:**
- `src/agent_loop.py:22401`

## `_extract_oversized_svg` — function, line 10647
- **called from:**
- `src/agent_loop.py:30693`
- `tests/test_builtin_skills.py:114`
- `tests/test_builtin_skills.py:115`

## `_boundary` — function, line 10658
- **called from:**
- `src/agent_loop.py:10663`
- `src/agent_loop.py:10672`
- `src/agent_loop.py:10681`

## `_should_use_direct_low_signal_path` — function, line 10701
- **called from:**
- `src/agent_loop.py:22429`
- `tests/test_minimal_native_tool_prompt.py:154`
- `tests/test_minimal_native_tool_prompt.py:155`
- `tests/test_minimal_native_tool_prompt.py:170`
- `tests/test_minimal_native_tool_prompt.py:186`

## `_is_contextual_retry_continuation` — function, line 10760
- **called from:**
- `src/agent_loop.py:11119`

## `_is_contextual_link_followup` — function, line 10775
- **called from:**
- `src/agent_loop.py:10841`
- `src/agent_loop.py:11120`
- `src/agent_loop.py:22390`
- `src/agent_loop.py:25103`
- `tests/test_minimal_native_tool_prompt.py:228`
- `tests/test_minimal_native_tool_prompt.py:248`
- `tests/test_minimal_native_tool_prompt.py:249`

## `_is_terse_link_request` — function, line 10825
- **called from:**
- `src/agent_loop.py:22389`
- `tests/test_minimal_native_tool_prompt.py:227`
- `tests/test_minimal_native_tool_prompt.py:247`
- `tests/test_redos_core_parsers.py:437`

## `_contextual_link_followup_topic` — function, line 10839
- **called from:**
- `src/agent_loop.py:25106`
- `tests/test_minimal_native_tool_prompt.py:229`

## `_assistant_requested_followup` — function, line 10868
- **called from:**
- `src/agent_loop.py:11129`

## `_domain_tools_from_previous_assistant_turn` — function, line 10954
- **called from:**
- `src/agent_loop.py:22322`
- `tests/test_tool_policy.py:1770`
- `tests/test_tool_policy.py:1802`
- `tests/test_tool_policy.py:1841`

## `_record` — function, line 10971
- **called from:**
- `src/agent_loop.py:10997`
- `src/agent_loop.py:10999`
- `src/agent_runtime/owned_resources.py:236`
- `src/agent_runtime/owned_resources.py:312`
- `src/agent_runtime/owned_resources.py:342`
- `src/agent_runtime/owned_resources.py:371`
- `src/model_capability_readers/llamacpp.py:306`
- `src/model_capability_readers/llamacpp.py:328`

## `_plain_content` — function, line 10984
- **called from:**
- `src/agent_loop.py:11004`

## `_has_explicit_local_path` — function, line 11102
- **called from:**
- `src/agent_loop.py:11144`
- `src/agent_loop.py:11221`

## `_classify_agent_request` — function, line 11110
- **called from:**
- `src/agent_loop.py:22321`
- `tests/test_agent_continuation_routing.py:18`
- `tests/test_agent_continuation_routing.py:33`
- `tests/test_agent_continuation_routing.py:42`
- `tests/test_agent_continuation_routing.py:50`
- `tests/test_agent_loop.py:152`
- `tests/test_api_call_integration_routing.py:52`
- `tests/test_api_call_integration_routing.py:58`
- `tests/test_api_call_integration_routing.py:76`
- `tests/test_bg_job_tools.py:183`
- `tests/test_bg_job_tools.py:196`
- `tests/test_boundary_tool_routing.py:7`
- `tests/test_boundary_tool_routing.py:58`
- `tests/test_config_file_settings_routing.py:38`
- `tests/test_config_file_settings_routing.py:54`
- `tests/test_config_file_settings_routing.py:62`
- `tests/test_implicit_notes_routing.py:11`
- `tests/test_implicit_notes_routing.py:17`
- `tests/test_local_fixture_domain_isolation.py:5`
- `tests/test_minimal_native_tool_prompt.py:200`
- `tests/test_minimal_native_tool_prompt.py:1246`
- `tests/test_minimal_native_tool_prompt.py:1290`
- `tests/test_multilingual_domain_routing.py:9`
- `tests/test_tool_policy.py:959`
- `tests/test_tool_policy.py:1957`
- `tests/test_tool_policy.py:2163`
- `tests/test_tool_policy.py:2313`
- `tests/test_tool_policy.py:2319`
- `tests/test_tool_policy.py:2341`
- `tests/test_tool_policy.py:2422`
- `tests/test_tool_policy.py:2562`
- `tests/test_tool_policy.py:3179`
- `tests/test_tool_rag_contacts_domain.py:26`

## `has` — function, line 11155
- **called from:**
- `src/agent_loop.py:11158`
- `src/agent_loop.py:11167`
- `src/agent_loop.py:11172`
- `src/agent_loop.py:11177`
- `src/agent_loop.py:11183`
- `src/agent_loop.py:11185`
- `src/agent_loop.py:11187`
- `src/agent_loop.py:11193`
- `src/agent_loop.py:11195`
- `src/agent_loop.py:11200`
- `src/agent_loop.py:11202`
- `src/agent_loop.py:11224`
- `src/agent_loop.py:11234`
- `src/agent_loop.py:11245`
- `src/agent_loop.py:11251`
- `src/agent_loop.py:11253`
- `src/agent_loop.py:11255`
- `src/agent_loop.py:11257`
- `src/agent_loop.py:11270`
- `src/agent_loop.py:11284`
- `src/agent_loop.py:11297`
- `src/agent_loop.py:11298`
- `src/agent_loop.py:11299`
- `src/agent_loop.py:11302`
- `src/agent_loop.py:11308`
- `src/agent_loop.py:11316`
- `src/agent_loop.py:11324`
- `static/app.js:3206`
- `static/app.js:3238`
- `static/js/admin.js:328`
- `static/js/admin.js:596`
- `static/js/admin.js:753`
- `static/js/admin.js:833`
- `static/js/admin.js:984`
- `static/js/admin.js:985`
- `static/js/admin.js:1073`
- `static/js/admin.js:1129`
- `static/js/admin.js:1631`
- `static/js/admin.js:1691`
- `static/js/admin.js:1692`
- `static/js/admin.js:2863`
- `static/js/admin.js:2884`
- `static/js/admin.js:3419`
- `static/js/assistant.js:167`
- `static/js/backgroundToolJobs.js:16`
- `static/js/backgroundToolJobs.js:60`
- `static/js/backgroundToolJobs.js:92`
- `static/js/calendar.js:1079`
- `static/js/calendar.js:1091`
- `static/js/calendar.js:1092`
- `static/js/calendar.js:1099`
- `static/js/calendar.js:1124`
- `static/js/calendar.js:1131`
- `static/js/calendar.js:1132`
- `static/js/calendar.js:1195`
- `static/js/calendar.js:2186`
- `static/js/calendar.js:2190`
- `static/js/calendar.js:2939`
- `static/js/calendar.js:2941`
- `static/js/calendar.js:2941`
- … +454 more (grep the name in repo)

## `_looks_like_explicit_notes_only_turn` — function, line 11337
- **called from:**
- `src/agent_loop.py:22376`
- `tests/test_implicit_notes_routing.py:12`
- `tests/test_implicit_notes_routing.py:18`
- `tests/test_minimal_native_tool_prompt.py:117`
- `tests/test_minimal_native_tool_prompt.py:123`
- `tests/test_minimal_native_tool_prompt.py:126`

## `_looks_like_implicit_notes_turn` — function, line 11351
- **called from:**
- `src/agent_loop.py:5058`
- `src/agent_loop.py:11175`
- `src/agent_loop.py:13585`
- `tests/test_implicit_notes_routing.py:10`
- `tests/test_implicit_notes_routing.py:23`

## `_clean_file_edit_value` — function, line 11368
- **called from:**
- `src/agent_loop.py:11398`
- `src/agent_loop.py:11399`
- `src/agent_loop.py:11400`
- `src/agent_loop.py:11431`
- `src/agent_loop.py:11467`
- `src/agent_loop.py:11468`
- `src/agent_loop.py:16804`
- `src/agent_loop.py:16816`
- `src/agent_loop.py:16849`

## `_parse_exact_file_replacement` — function, line 11376
- **called from:**
- `src/agent_loop.py:11409`
- `src/agent_loop.py:22493`

## `_looks_like_exact_file_replacement` — function, line 11408
- **called from:**
- `scripts/eval_exact_file_routing.py:113`
- `src/agent_loop.py:11306`
- `tests/test_exact_file_edit_routing.py:23`
- `tests/test_exact_file_edit_routing.py:46`

## `_parse_inspection_file_replacement` — function, line 11412
- **called from:**
- `src/agent_loop.py:22494`
- `tests/test_exact_file_edit_routing.py:75`
- `tests/test_exact_file_edit_routing.py:79`
- `tests/test_exact_file_edit_routing.py:85`

## `_reconcile_inspection_edit_with_read` — function, line 11474
- **called from:**
- `src/agent_loop.py:37360`
- `tests/test_exact_file_edit_routing.py:102`
- `tests/test_exact_file_edit_routing.py:121`

## `_minimal_native_tool_prompt` — function, line 11507
- **called from:**
- `tests/test_boundary_tool_routing.py:72`
- `tests/test_boundary_tool_routing.py:78`
- `tests/test_minimal_native_tool_prompt.py:91`
- `tests/test_minimal_native_tool_prompt.py:101`
- `tests/test_minimal_native_tool_prompt.py:108`

## `_turn_targets_active_document` — function, line 11554
- **called from:**
- `src/agent_loop.py:22412`
- `tests/test_agent_loop.py:68`
- `tests/test_agent_loop.py:82`
- `tests/test_agent_loop.py:88`

## `_active_document_mutation_requires_tool` — function, line 11635
- **called from:**
- `src/agent_loop.py:22414`

## `_has_successful_active_document_mutation` — function, line 11657
- **called from:**
- `src/agent_loop.py:31452`

## `_is_email_document_obj` — function, line 11669
- **called from:**
- `src/agent_loop.py:6199`
- `src/agent_loop.py:11648`
- `src/agent_loop.py:22072`
- `src/agent_loop.py:22163`
- `src/agent_loop.py:22182`
- `src/agent_loop.py:22419`
- `src/agent_loop.py:29123`
- `src/agent_loop.py:34882`

## `_minimal_saved_memory_message` — function, line 11681
- **called from:**
- `src/agent_loop.py:13545`
- `src/agent_loop.py:13658`
- `src/agent_loop.py:13716`

## `_resolved_tool_event_name` — function, line 11727
- **called from:**
- `src/agent_loop.py:1889`
- `src/agent_loop.py:1974`
- `src/agent_loop.py:1999`
- `src/agent_loop.py:2136`
- `src/agent_loop.py:2190`
- `src/agent_loop.py:4748`
- `src/agent_loop.py:5091`
- `src/agent_loop.py:6467`
- `src/agent_loop.py:6549`
- `src/agent_loop.py:6586`
- `src/agent_loop.py:6611`
- `src/agent_loop.py:6824`
- `src/agent_loop.py:6936`
- `src/agent_loop.py:6945`
- `src/agent_loop.py:11038`
- `src/agent_loop.py:11784`
- `src/agent_loop.py:11791`
- `src/agent_loop.py:11826`
- `src/agent_loop.py:11936`
- `src/agent_loop.py:11960`
- `src/agent_loop.py:12117`
- `src/agent_loop.py:12195`
- `src/agent_loop.py:12221`
- `src/agent_loop.py:12225`
- `src/agent_loop.py:12227`
- `src/agent_loop.py:12241`
- `src/agent_loop.py:12365`
- `src/agent_loop.py:12464`
- `src/agent_loop.py:12549`
- `src/agent_loop.py:12663`
- `src/agent_loop.py:12691`
- `src/agent_loop.py:12978`
- `src/agent_loop.py:13027`
- `src/agent_loop.py:13858`
- `src/agent_loop.py:14091`
- `src/agent_loop.py:17706`
- `src/agent_loop.py:17735`
- `src/agent_loop.py:19370`
- `src/agent_loop.py:28001`
- `src/agent_loop.py:29388`
- `src/agent_loop.py:31717`
- `src/agent_loop.py:32202`
- `src/agent_loop.py:34815`
- `src/agent_loop.py:35184`
- `src/agent_loop.py:35415`
- `src/agent_loop.py:35496`
- `src/agent_loop.py:36615`
- `src/agent_loop.py:36633`
- `src/agent_loop.py:37874`
- `src/agent_loop.py:37883`
- `src/agent_loop.py:38155`
- `src/agent_loop.py:38228`
- `src/agent_loop.py:38344`

## `_minimal_recent_notes_tool_context_message` — function, line 11739
- **called from:**
- `src/agent_loop.py:13662`
- `src/agent_loop.py:13720`
- `src/agent_loop.py:15221`
- `src/agent_loop.py:23620`
- `tests/test_minimal_native_tool_prompt.py:918`
- `tests/test_minimal_native_tool_prompt.py:1322`

## `_calendar_event_context_lines` — function, line 11790
- **called from:**
- `src/agent_loop.py:11839`

## `_has_recent_email_tool_context` — function, line 11915
- **called from:**
- `src/agent_loop.py:12752`
- `src/agent_loop.py:15220`

## `_latest_email_reference_from_recent_tool_context` — function, line 11946
- **called from:**
- `src/agent_loop.py:12082`
- `src/agent_loop.py:29532`
- `src/agent_loop.py:29614`
- `src/agent_loop.py:29709`

## `_recent_mentioned_email_reference` — function, line 11985
- **called from:**
- `src/agent_loop.py:29668`

## `_split_before_assistant_prompt` — function, line 12036
- **called from:**
- `src/agent_loop.py:12062`
- `tests/test_redos_core_parsers.py:355`

## `_suggested_reply_from_recent_assistant` — function, line 12049
- **called from:**
- `src/agent_loop.py:12079`

## `_reply_draft_confirmation_block_from_recent_context` — function, line 12075
- **called from:**
- `src/agent_loop.py:29373`

## `_email_account_selector_from_label` — function, line 12095
- **called from:**
- `src/agent_loop.py:12152`

## `_recent_spam_candidates_from_tool_context` — function, line 12103
- **called from:**
- `src/agent_loop.py:12279`
- `src/agent_loop.py:29045`

## `_contextual_spam_confirmation_action` — function, line 12163
- **called from:**
- `src/agent_loop.py:12274`
- `src/agent_loop.py:29409`
- `tests/test_tool_policy.py:3375`

## `_email_bulk_or_block_tool_succeeded` — function, line 12189
- **called from:**
- `src/agent_loop.py:12277`
- `src/agent_loop.py:29410`

## `_email_bulk_or_block_tool_attempted` — function, line 12212
- **called from:**
- `src/agent_loop.py:12277`

## `_tool_block_matches_event_args` — function, line 12224
- **called from:**
- `src/agent_loop.py:29395`
- `tests/test_tool_policy.py:3579`

## `_spam_action_success_summary` — function, line 12238
- **called from:**
- `src/agent_loop.py:29430`

## `_contextual_spam_confirmation_blocks` — function, line 12268
- **called from:**
- `src/agent_loop.py:29352`
- `tests/test_tool_policy.py:3376`
- `tests/test_tool_policy.py:3395`
- `tests/test_tool_policy.py:3404`

## `_looks_like_other_email_attachment_followup` — function, line 12344
- **called from:**
- `src/agent_loop.py:29508`

## `_recent_downloaded_attachment_uids` — function, line 12354
- **called from:**
- `src/agent_loop.py:12535`

## `_email_rows_from_list_output` — function, line 12376
- **called from:**
- `src/agent_loop.py:12411`
- `src/agent_loop.py:12466`
- `src/agent_loop.py:12551`

## `_email_bulk_blocks_from_search_output` — function, line 12404
- **called from:**
- `src/agent_loop.py:27481`
- `src/agent_loop.py:34654`
- `tests/test_agent_loop.py:138`

## `_named_email_row_from_recent_list_context` — function, line 12435
- **called from:**
- `src/agent_loop.py:12487`
- `src/agent_loop.py:29562`
- `src/agent_loop.py:29685`

## `_named_email_reference_from_recent_list_context` — function, line 12486
- **called from:**
- `src/agent_loop.py:29692`

## `_attachment_content_requested` — function, line 12496
- **called from:**
- `src/agent_loop.py:29689`

## `_email_read_and_attachment_blocks_from_row` — function, line 12506
- **called from:**
- `src/agent_loop.py:29690`

## `_alternate_email_attachment_blocks_from_recent_context` — function, line 12533
- **called from:**
- `src/agent_loop.py:29509`

## `_looks_like_email_body_followup` — function, line 12588
- **called from:**
- `src/agent_loop.py:29667`
- `src/agent_loop.py:29708`

## `_contextual_email_action_request` — function, line 12602
- **called from:**
- `src/agent_loop.py:12634`
- `src/agent_loop.py:12643`
- `src/agent_loop.py:29612`

## `_inherited_contextual_email_action_request` — function, line 12629
- **called from:**
- `src/agent_loop.py:29560`

## `_email_action_tool_succeeded` — function, line 12649
- **called from:**
- `src/agent_loop.py:29561`
- `src/agent_loop.py:29613`

## `_email_state_bulk_terminal_summary` — function, line 12687
- **called from:**
- `src/agent_loop.py:38221`

## `_looks_like_contextual_email_followup` — function, line 12751
- **called from:**
- `src/agent_loop.py:22362`

## `_recent_odysseus_anchor_refs` — function, line 12776
- **called from:**
- `src/agent_loop.py:2241`
- `src/agent_loop.py:2543`
- `src/agent_loop.py:5901`
- `src/agent_loop.py:13622`
- `src/agent_loop.py:29439`
- `src/agent_loop.py:32940`
- `src/agent_loop.py:32975`
- `src/agent_loop.py:33043`
- `src/agent_loop.py:33097`
- `src/agent_loop.py:33202`
- `src/agent_loop.py:33442`
- `src/agent_loop.py:33468`
- `tests/test_minimal_native_tool_prompt.py:1427`

## `_numbered_row_parenthesized_ids` — function, line 12853
- **called from:**
- `src/agent_loop.py:12992`
- `tests/test_redos_core_parsers.py:413`

## `_ordinal_collection_mutation_target` — function, line 12925
- **called from:**
- `src/agent_loop.py:33073`
- `src/agent_loop.py:33362`
- `tests/test_native_tool_result_threading.py:76`
- `tests/test_native_tool_result_threading.py:92`

## `_recent_odysseus_note_title` — function, line 13000
- **called from:**
- `src/agent_loop.py:32942`

## `_looks_like_recent_reference` — function, line 13045
- **called from:**
- `src/agent_loop.py:32922`
- `src/agent_loop.py:32972`
- `src/agent_loop.py:33040`
- `src/agent_loop.py:33094`
- `src/agent_loop.py:33199`
- `src/agent_loop.py:33438`
- `src/agent_loop.py:33465`

## `_user_named_explicit_title` — function, line 13060
- **called from:**
- `src/agent_loop.py:32924`
- `src/agent_loop.py:32973`
- `src/agent_loop.py:33095`
- `src/agent_loop.py:33440`
- `src/agent_loop.py:33466`

## `_extract_followup_content_update` — function, line 13064
- **called from:**
- `src/agent_loop.py:2548`
- `src/agent_loop.py:6202`
- `src/agent_loop.py:13116`
- `src/agent_loop.py:13276`
- `src/agent_loop.py:22071`
- `src/agent_loop.py:22161`
- `src/agent_loop.py:29122`
- `src/agent_loop.py:32943`
- `src/agent_loop.py:32981`
- `src/agent_loop.py:33048`
- `tests/test_tool_policy.py:216`

## `_active_email_reader_reply_body` — function, line 13096
- **called from:**
- `src/agent_loop.py:21994`
- `src/agent_loop.py:29141`

## `_email_reply_draft_requested` — function, line 13130
- **called from:**
- `src/agent_loop.py:11648`
- `src/agent_loop.py:13156`
- `src/agent_loop.py:29531`
- `src/agent_loop.py:34755`
- `src/agent_loop.py:35160`

## `_email_reply_suggestion_requested` — function, line 13146
- **called from:**
- `src/agent_loop.py:35160`
- `src/agent_loop.py:35165`

## `_email_send_requested` — function, line 13154
- **called from:**
- `src/agent_loop.py:34685`
- `src/agent_loop.py:34707`
- `src/agent_loop.py:34792`

## `_email_immediate_send_requested` — function, line 13168
- **called from:**
- `src/agent_loop.py:3535`
- `src/agent_loop.py:32799`
- `src/agent_loop.py:32814`
- `src/agent_loop.py:32827`
- `src/agent_loop.py:32844`
- `src/agent_loop.py:34710`
- `src/agent_loop.py:34715`
- `src/agent_loop.py:34738`
- `tests/test_tool_policy.py:2892`
- `tests/test_tool_policy.py:2893`
- `tests/test_tool_policy.py:2894`
- `tests/test_tool_policy.py:2895`
- `tests/test_tool_policy.py:2900`

## `_email_draft_review_requested` — function, line 13180
- **called from:**
- `src/agent_loop.py:32815`
- `src/agent_loop.py:32845`
- `tests/test_tool_policy.py:2901`

## `_email_mutation_forbidden` — function, line 13202
- **called from:**
- `src/agent_loop.py:32497`
- `src/agent_loop.py:33567`
- `tests/test_tool_policy.py:2915`
- `tests/test_tool_policy.py:2917`
- `tests/test_tool_policy.py:2918`
- `tests/test_tool_policy.py:2919`
- `tests/test_tool_policy.py:2923`
- `tests/test_tool_policy.py:2927`

## `_send_recipient_name_from_request` — function, line 13246
- **called from:**
- `src/agent_loop.py:34793`

## `_contact_lookup_did_not_resolve_email` — function, line 13262
- **called from:**
- `src/agent_loop.py:34794`

## `_email_reply_body_from_request` — function, line 13275
- **called from:**
- `src/agent_loop.py:29538`
- `src/agent_loop.py:34746`
- `src/agent_loop.py:34769`

## `_is_generic_email_reply_body` — function, line 13284
- **called from:**
- `src/agent_loop.py:33249`

## `_contextual_summary_fragment` — function, line 13297
- **called from:**
- `src/agent_loop.py:13372`
- `tests/test_redos_core_parsers.py:446`
- `tests/test_redos_core_parsers.py:486`

## `_contextual_email_subject` — function, line 13314
- **called from:**
- `src/agent_loop.py:13369`
- `tests/test_codeql_induced_redos.py:82`

## `_contextual_reply_body_from_recent_email_context` — function, line 13346
- **called from:**
- `src/agent_loop.py:33250`

## `_clean_fragment` — function, line 13360
- **called from:**
- `src/agent_loop.py:13367`
- `src/agent_loop.py:13371`
- `src/agent_loop.py:13374`

## `_email_uid_from_read_context` — function, line 13391
- **called from:**
- `src/agent_loop.py:34721`
- `src/agent_loop.py:34756`

## `_email_folder_from_read_context` — function, line 13405
- **called from:**
- `src/agent_loop.py:34745`
- `src/agent_loop.py:34767`

## `_build_active_email_draft_reply_content` — function, line 13415
- **called from:**
- `src/agent_loop.py:6205`
- `src/agent_loop.py:22087`
- `src/agent_loop.py:29134`

## `_extract_followup_location_update` — function, line 13434
- **called from:**
- `src/agent_loop.py:33444`
- `src/agent_loop.py:33473`

## `_extract_followup_prompt_update` — function, line 13441
- **called from:**
- `src/agent_loop.py:33049`
- `src/agent_loop.py:33108`

## `_compact_email_draft_context` — function, line 13454
- **called from:**
- `src/agent_loop.py:14927`

## `_minimal_odysseus_doc_messages` — function, line 13489
- **called from:**
- `src/agent_loop.py:25059`
- `tests/test_external_context_tool_gate.py:557`

## `_looks_like_notes_turn` — function, line 13577
- **called from:**
- `src/agent_loop.py:23617`

## `_looks_like_notes_calendar_followup` — function, line 13588
- **called from:**
- `src/agent_loop.py:23619`

## `_contextual_calendar_action_request` — function, line 13597
- **called from:**
- `src/agent_loop.py:29438`
- `src/agent_loop.py:35558`
- `tests/test_minimal_native_tool_prompt.py:1135`
- `tests/test_minimal_native_tool_prompt.py:1136`
- `tests/test_minimal_native_tool_prompt.py:1137`

## `_calendar_context_owns_ambiguous_mutation` — function, line 13608
- **called from:**
- `src/agent_loop.py:31439`
- `tests/test_tui_round_cap.py:380`
- `tests/test_tui_round_cap.py:393`

## `_looks_like_explicit_email_action_turn` — function, line 13631
- **called from:**
- `src/agent_loop.py:12757`
- `src/agent_loop.py:22361`

## `_minimal_odysseus_notes_messages` — function, line 13641
- **called from:**
- `src/agent_loop.py:25066`

## `_minimal_datetime_context_message` — function, line 13672
- **called from:**
- `src/agent_loop.py:13665`
- `src/agent_loop.py:13723`

## `_looks_like_memory_identity_turn` — function, line 13688
- **called from:**
- `src/agent_loop.py:22320`
- `src/agent_loop.py:22647`
- `src/agent_loop.py:22682`
- `src/agent_loop.py:25097`

## `_minimal_odysseus_general_messages` — function, line 13702
- **called from:**
- `src/agent_loop.py:22645`
- `src/agent_loop.py:22680`
- `src/agent_loop.py:25095`

## `_strip_doc_model_artifacts` — function, line 13739
- **called from:**
- `src/agent_loop.py:14267`
- `src/agent_loop.py:27963`
- `src/agent_loop.py:28248`

## `_normalize_ody_qwen_text_artifacts` — function, line 13778
- **called from:**
- `src/agent_loop.py:30740`
- `src/agent_loop.py:35182`
- `src/agent_loop.py:37922`
- `tests/test_minimal_native_tool_prompt.py:535`
- `tests/test_tool_policy.py:232`
- `tests/test_tool_policy.py:233`
- `tests/test_tui_round_cap.py:553`

## `_looks_like_ody_qwen_leaked_tool_text` — function, line 13826
- **called from:**
- `src/agent_loop.py:30623`
- `src/agent_loop.py:36680`
- `tests/test_redos_core_parsers.py:310`
- `tests/test_tool_policy.py:236`

## `_contains_email_draft_headers` — function, line 13844
- **called from:**
- `src/agent_loop.py:13913`
- `tests/test_redos_core_parsers.py:537`

## `_ody_qwen_terminal_tool_summary` — function, line 13856
- **called from:**
- `src/agent_loop.py:582`
- `src/agent_loop.py:17278`
- `src/agent_loop.py:17284`
- `src/agent_loop.py:26412`
- `src/agent_loop.py:27585`
- `src/agent_loop.py:35128`
- `src/agent_loop.py:36212`
- `src/agent_loop.py:36237`
- `src/agent_loop.py:36794`
- `src/agent_loop.py:38316`
- `tests/test_minimal_native_tool_prompt.py:447`
- `tests/test_minimal_native_tool_prompt.py:685`
- `tests/test_minimal_native_tool_prompt.py:728`
- `tests/test_minimal_native_tool_prompt.py:739`
- `tests/test_minimal_native_tool_prompt.py:990`
- `tests/test_tool_policy.py:2071`
- `tests/test_tool_policy.py:2402`
- `tests/test_tool_policy.py:3145`
- `tests/test_tui_round_cap.py:437`
- `tests/test_tui_round_cap.py:596`
- `tests/test_tui_round_cap.py:605`

## `_tui_verified_coding_summary` — function, line 14086
- **called from:**
- `src/agent_loop.py:14127`
- `src/agent_loop.py:36609`
- `tests/test_minimal_native_tool_prompt.py:492`

## `_tui_coding_failure_summary` — function, line 14124
- **called from:**
- `src/agent_loop.py:28006`
- `tests/test_minimal_native_tool_prompt.py:518`

## `_looks_like_destructive_request` — function, line 14146
- **called from:**
- `src/agent_loop.py:37931`
- `tests/test_redos_core_parsers.py:436`

## `_looks_like_success_claim` — function, line 14168
- **called from:**
- `src/agent_loop.py:37932`

## `_latest_email_action_needs_followup` — function, line 14172
- **called from:**
- `src/agent_loop.py:36757`

## `_parse_qwen_task_mutation_request` — function, line 14192
- **called from:**
- `src/agent_loop.py:35067`
- `tests/test_minimal_native_tool_prompt.py:570`
- `tests/test_minimal_native_tool_prompt.py:571`
- `tests/test_minimal_native_tool_prompt.py:572`
- `tests/test_minimal_native_tool_prompt.py:573`

## `_single_task_id_from_manage_tasks_list` — function, line 14204
- **called from:**
- `src/agent_loop.py:35068`
- `tests/test_minimal_native_tool_prompt.py:575`
- `tests/test_minimal_native_tool_prompt.py:579`

## `_normalize_truncated_document_tool_fences` — function, line 14231
- **called from:**
- `src/agent_loop.py:14266`

## `_normalize_stream_document_fences` — function, line 14258
- **called from:**
- `src/agent_loop.py:28351`
- `tests/test_odysseus_doc_fence_normalization.py:8`
- `tests/test_odysseus_doc_fence_normalization.py:23`
- `tests/test_odysseus_doc_fence_normalization.py:33`

## `repl` — function, line 14270
- **called from:**
- `src/text_helpers.py:111`

## `_document_stream_events` — function, line 14294
- **called from:**
- `src/agent_loop.py:26154`
- `src/agent_loop.py:34405`
- `tests/test_external_context_tool_gate.py:1533`

## `_recent_context_for_retrieval` — function, line 14327
- **called from:**
- `src/agent_loop.py:10771`
- `src/agent_loop.py:11133`
- `src/agent_loop.py:22337`
- `src/agent_loop.py:22356`
- `src/agent_loop.py:22370`
- `tests/test_tool_output_prompt_injection.py:89`

## `_strip_agent_injected_messages` — function, line 14356
- **called from:**
- `src/agent_loop.py:24924`
- `tests/test_user_time.py:245`

## `_prepend_agent_directive` — function, line 14371
- **called from:**
- `src/agent_loop.py:25056`
- `src/agent_loop.py:25107`
- `src/agent_loop.py:25112`
- `src/agent_loop.py:25117`
- `src/agent_loop.py:25133`
- `src/agent_loop.py:25142`
- `src/agent_loop.py:25154`
- `src/agent_loop.py:25163`
- `src/agent_loop.py:25190`
- `src/agent_loop.py:25196`
- `src/agent_loop.py:25198`
- `src/agent_loop.py:25200`
- `src/agent_loop.py:25202`
- `src/agent_loop.py:25204`
- `src/agent_loop.py:25206`

## `_tui_runtime_directive` — function, line 14386
- **called from:**
- `src/agent_loop.py:25188`
- `tests/test_agent_runtime_context.py:320`
- `tests/test_agent_runtime_context.py:330`

## `_tui_read_only_inspection_directive` — function, line 14416
- **called from:**
- `src/agent_loop.py:25198`
- `tests/test_agent_rounds_exhausted.py:1436`

## `_tui_local_network_directive` — function, line 14428
- **called from:**
- `src/agent_loop.py:25200`
- `tests/test_agent_rounds_exhausted.py:1439`

## `_tui_local_workspace_directive` — function, line 14442
- **called from:**
- `src/agent_loop.py:25196`
- `tests/test_agent_rounds_exhausted.py:1443`

## `_substantive_answer_after_failed_tools` — function, line 14467
- **called from:**
- `src/agent_loop.py:36530`
- `tests/test_agent_rounds_exhausted.py:1517`
- `tests/test_agent_rounds_exhausted.py:1523`
- `tests/test_agent_rounds_exhausted.py:1524`
- `tests/test_failed_tool_completion_preamble.py:17`
- `tests/test_failed_tool_completion_preamble.py:38`
- `tests/test_failed_tool_completion_preamble.py:48`
- `tests/test_failed_tool_completion_preamble.py:62`
- `tests/test_failed_tool_completion_preamble.py:74`
- `tests/test_failed_tool_completion_preamble.py:86`
- `tests/test_failed_tool_completion_preamble.py:104`

## `_is_tool_preamble` — function, line 14491
- **called from:**
- `src/agent_loop.py:14483`
- `src/agent_loop.py:17923`
- `src/agent_loop.py:18143`
- `src/agent_loop.py:19476`
- `src/agent_loop.py:19483`
- `src/agent_loop.py:30773`
- `src/agent_loop.py:38081`
- `tests/test_agent_search_dedupe.py:42`
- `tests/test_agent_search_dedupe.py:43`
- `tests/test_agent_search_dedupe.py:44`
- `tests/test_failed_tool_completion_preamble.py:14`
- `tests/test_failed_tool_completion_preamble.py:22`
- `tests/test_failed_tool_completion_preamble.py:34`
- `tests/test_failed_tool_completion_preamble.py:47`
- `tests/test_failed_tool_completion_preamble.py:58`
- `tests/test_failed_tool_completion_preamble.py:71`
- `tests/test_failed_tool_completion_preamble.py:83`
- `tests/test_failed_tool_completion_preamble.py:92`
- `tests/test_failed_tool_completion_preamble.py:101`
- `tests/test_failed_tool_completion_preamble.py:114`
- `tests/test_failed_tool_completion_preamble.py:137`
- `tests/test_tool_policy.py:2081`
- `tests/test_tool_policy.py:2084`

## `_tui_broad_host_read_reason` — function, line 14525
- **called from:**
- `src/agent_loop.py:33580`
- `tests/test_agent_rounds_exhausted.py:1465`
- `tests/test_agent_rounds_exhausted.py:1479`
- `tests/test_agent_rounds_exhausted.py:1484`
- `tests/test_agent_rounds_exhausted.py:1489`
- `tests/test_agent_rounds_exhausted.py:1494`

## `_tui_host_command_text` — function, line 14555
- **called from:**
- `src/agent_loop.py:10255`
- `src/agent_loop.py:14047`
- `src/agent_loop.py:14537`
- `src/agent_loop.py:14581`
- `src/agent_loop.py:15876`
- `src/agent_loop.py:20056`
- `src/agent_loop.py:32719`
- `src/agent_loop.py:33232`
- `src/agent_loop.py:33260`
- `src/agent_loop.py:36013`

## `_tui_bounded_host_read_command` — function, line 14573
- **called from:**
- `src/agent_loop.py:33587`
- `tests/test_agent_rounds_exhausted.py:1459`
- `tests/test_agent_rounds_exhausted.py:1502`
- `tests/test_agent_rounds_exhausted.py:1505`
- `tests/test_agent_rounds_exhausted.py:1511`
- `tests/test_agent_rounds_exhausted.py:1512`

## `_is_odysseus_qwen_model` — function, line 14621
- **called from:**
- `src/agent_loop.py:21979`
- `src/agent_loop.py:22452`
- `src/agent_loop.py:22673`
- `src/agent_loop.py:23598`
- `src/agent_loop.py:24946`
- `src/agent_loop.py:26952`
- `src/agent_loop.py:36846`

## `_is_odysseus_qwen_native` — function, line 14628
- **called from:**
- `tests/test_qwen_native_model_family.py:20`
- `tests/test_qwen_native_model_family.py:37`

## `_is_deepseek_flash_vision_model` — function, line 14634
- **called from:**
- `src/agent_loop.py:26888`
- `tests/test_agent_evidence_loop.py:52`
- `tests/test_agent_evidence_loop.py:53`
- `tests/test_agent_evidence_loop.py:54`
- `tests/test_agent_evidence_loop.py:55`

## `_deepseek_flash_visual_continuation` — function, line 14640
- **called from:**
- `src/agent_loop.py:26889`
- `tests/test_agent_evidence_loop.py:41`
- `tests/test_agent_evidence_loop.py:46`

## `_ody_qwen_temperature_cap` — function, line 14704
- **called from:**
- `src/agent_loop.py:21987`
- `src/agent_loop.py:22692`
- `src/agent_loop.py:26951`

## `_build_system_prompt` — function, line 14717
- **called from:**
- `scripts/dump_agent_prompt.py:153`
- `src/agent_loop.py:24987`
- `tests/test_agent_runtime_context.py:679`
- `tests/test_agent_runtime_context.py:1250`
- `tests/test_contract_prompt_conversation.py:33`
- `tests/test_contract_prompt_conversation.py:48`
- `tests/test_contract_prompt_conversation.py:61`
- `tests/test_minimal_native_tool_prompt.py:471`
- `tests/test_private_browser_tool.py:450`
- `tests/test_prompt_injection_audit.py:82`
- `tests/test_prompt_injection_audit.py:102`
- `tests/test_prompt_injection_audit.py:123`
- `tests/test_prompt_injection_audit.py:151`
- `tests/test_prompt_injection_audit.py:170`
- `tests/test_prompt_injection_audit.py:189`
- `tests/test_prompt_injection_audit.py:216`
- `tests/test_prompt_injection_audit.py:236`
- `tests/test_prompt_injection_audit.py:255`
- `tests/test_skill_index_prompt_injection.py:123`
- `tests/test_skill_index_prompt_injection.py:152`
- `tests/test_skill_index_prompt_injection.py:186`
- `tests/test_skill_index_prompt_injection.py:190`
- `tests/test_tool_policy.py:1694`
- `tests/test_user_time.py:198`
- `tests/test_user_time.py:236`
- `tests/test_workspace_confine.py:472`

## `_active_skill_is_eligible` — function, line 15306
- **called from:**
- `src/agent_loop.py:15321`

## `_build_base_prompt` — function, line 15554
- **called from:**
- `src/agent_loop.py:14829`
- `src/agent_loop.py:14837`

## `_resolve_tool_blocks` — function, line 15666
- **called from:**
- `src/agent_loop.py:28370`
- `tests/test_agent_rounds_exhausted.py:897`
- `tests/test_agent_rounds_exhausted.py:911`
- `tests/test_fenced_example_not_executed_for_native_models.py:194`
- `tests/test_fenced_example_not_executed_for_native_models.py:201`
- `tests/test_fenced_example_not_executed_for_native_models.py:212`
- `tests/test_fenced_example_not_executed_for_native_models.py:259`
- `tests/test_fenced_example_not_executed_for_native_models.py:300`
- `tests/test_fenced_example_not_executed_for_native_models.py:315`
- `tests/test_fenced_example_not_executed_for_native_models.py:333`
- `tests/test_fenced_example_not_executed_for_native_models.py:340`
- `tests/test_fenced_example_not_executed_for_native_models.py:355`
- `tests/test_fenced_example_not_executed_for_native_models.py:484`
- `tests/test_fenced_example_not_executed_for_native_models.py:497`
- `tests/test_fenced_example_not_executed_for_native_models.py:516`
- `tests/test_fenced_example_not_executed_for_native_models.py:531`
- `tests/test_fenced_example_not_executed_for_native_models.py:555`
- `tests/test_fenced_example_not_executed_for_native_models.py:575`
- `tests/test_fenced_example_not_executed_for_native_models.py:592`
- `tests/test_fenced_example_not_executed_for_native_models.py:605`
- `tests/test_fenced_example_not_executed_for_native_models.py:628`
- `tests/test_native_tool_result_threading.py:102`

## `_tool_block_content_key` — function, line 15683
- **called from:**
- `src/agent_loop.py:15750`

## `_recover_shell_wrapped_file_tool` — function, line 15871
- **called from:**
- `src/agent_loop.py:28772`
- `tests/test_agent_evidence_loop.py:744`
- `tests/test_agent_evidence_loop.py:753`
- `tests/test_agent_evidence_loop.py:762`
- `tests/test_agent_evidence_loop.py:782`

## `_recover_adjacent_fenced_write_file` — function, line 15941
- **called from:**
- `src/agent_loop.py:28609`
- `tests/test_agent_evidence_loop.py:786`
- `tests/test_agent_evidence_loop.py:806`
- `tests/test_agent_evidence_loop.py:824`

## `_recover_fenced_media_shell_command` — function, line 15985
- **called from:**
- `src/agent_loop.py:28614`
- `tests/test_agent_evidence_loop.py:838`
- `tests/test_agent_evidence_loop.py:853`
- `tests/test_agent_evidence_loop.py:862`

## `_normalize_required_artifact_write_paths` — function, line 16024
- **called from:**
- `src/agent_loop.py:28784`
- `tests/test_agent_rounds_exhausted.py:3452`

## `_artifact_lock_key` — function, line 16081
- **called from:**
- `src/agent_loop.py:16086`
- `src/agent_loop.py:16087`
- `src/agent_loop.py:16130`
- `src/agent_loop.py:16145`
- `src/agent_loop.py:16198`

## `_metric_lock_matches` — function, line 16085
- **called from:**
- `src/agent_loop.py:16192`
- `src/agent_loop.py:16210`

## `_resolved_value_locks_from_tool_events` — function, line 16097
- **called from:**
- `src/agent_loop.py:16179`
- `src/agent_loop.py:37050`

## `_normalize_csv_write_body_from_resolved_tool_evidence` — function, line 16173
- **called from:**
- `src/agent_loop.py:16064`
- `src/agent_loop.py:16070`

## `_append_tool_results` — function, line 16227
- **called from:**
- `src/agent_loop.py:26364`
- `src/agent_loop.py:36836`
- `src/agent_loop.py:38062`
- `tests/test_agent_external_tool_schemas.py:287`
- `tests/test_agent_external_tool_schemas.py:305`
- `tests/test_agent_loop.py:627`
- `tests/test_agent_loop.py:643`
- `tests/test_agent_loop.py:651`
- `tests/test_agent_loop.py:660`
- `tests/test_agent_loop.py:685`
- `tests/test_agent_loop.py:698`
- `tests/test_approved_replay_message_shape.py:27`
- `tests/test_external_context_tool_gate.py:525`
- `tests/test_external_context_tool_gate.py:822`
- `tests/test_inspect_media_tool.py:1986`
- `tests/test_inspect_media_tool.py:2015`
- `tests/test_inspect_media_tool.py:2062`
- `tests/test_inspect_media_tool.py:2080`
- `tests/test_inspect_media_tool.py:2089`
- `tests/test_inspect_media_tool.py:2098`
- `tests/test_inspect_media_tool.py:2122`
- `tests/test_llm_core_sanitize_tool_calls.py:48`
- `tests/test_native_tool_result_threading.py:112`
- `tests/test_temporal_grounding_stamps.py:75`
- `tests/test_temporal_grounding_stamps.py:130`
- `tests/test_temporal_grounding_stamps.py:167`
- `tests/test_tool_output_prompt_injection.py:49`
- `tests/test_tool_output_prompt_injection.py:79`
- `tests/test_tool_output_prompt_injection.py:106`

## `_compact_web_search_tool_text_for_model` — function, line 16518
- **called from:**
- `src/agent_loop.py:36111`
- `src/agent_loop.py:38042`

## `_compute_final_metrics` — function, line 16556
- **called from:**
- `src/agent_loop.py:28591`
- `src/agent_loop.py:38544`
- `tests/test_agent_loop.py:509`
- `tests/test_agent_loop.py:516`
- `tests/test_agent_loop.py:526`
- `tests/test_agent_loop.py:533`
- `tests/test_agent_loop.py:537`
- `tests/test_agent_loop.py:544`
- `tests/test_agent_loop.py:551`
- `tests/test_agent_loop.py:556`
- `tests/test_agent_loop.py:564`
- `tests/test_agent_loop.py:568`
- `tests/test_agent_loop.py:572`
- `tests/test_agent_loop.py:576`
- `tests/test_agent_loop.py:580`
- `tests/test_agent_loop.py:596`
- `tests/test_agent_loop.py:606`
- `tests/test_chat_metrics.py:198`
- `tests/test_cost_tracking.py:98`

## `_usage_bucket` — function, line 16666
- **called from:**
- `src/agent_loop.py:22621`
- `src/agent_loop.py:22709`
- `src/agent_loop.py:22923`
- `src/agent_loop.py:27087`
- `src/agent_loop.py:28505`
- `src/agent_loop.py:30637`
- `src/agent_loop.py:32388`

## `_usage_bucket_summary` — function, line 16698
- **called from:**
- `src/agent_loop.py:22620`
- `src/agent_loop.py:22749`
- `src/agent_loop.py:22955`
- `src/agent_loop.py:27984`
- `src/agent_loop.py:38606`

## `_request_authorizes_workspace_mutation_completion` — function, line 16727
- **called from:**
- `src/agent_loop.py:25573`
- `tests/test_failed_tool_completion_preamble.py:156`
- `tests/test_failed_tool_completion_preamble.py:165`

## `_requested_post_edit_verification` — function, line 16751
- **called from:**
- `src/agent_loop.py:25591`
- `tests/test_agent_evidence_loop.py:879`
- `tests/test_agent_evidence_loop.py:896`

## `_requested_artifact_readback` — function, line 16773
- **called from:**
- `src/agent_loop.py:25592`
- `tests/test_agent_evidence_loop.py:897`

## `_parse_explicit_file_creation` — function, line 16787
- **called from:**
- `src/agent_loop.py:25571`
- `tests/test_agent_runtime_context.py:624`

## `_first_explicit_workspace_file` — function, line 16811
- **called from:**
- `src/agent_loop.py:32996`
- `src/agent_loop.py:36387`
- `tests/test_agent_runtime_context.py:630`

## `_read_file_block_path` — function, line 16819
- **called from:**
- `src/agent_loop.py:16839`
- `tests/test_review_20260919_fixes.py:91`
- `tests/test_review_20260919_fixes.py:94`
- `tests/test_review_20260919_fixes.py:97`

## `_read_file_targets_artifact` — function, line 16831
- **called from:**
- `src/agent_loop.py:36087`
- `tests/test_review_20260919_fixes.py:103`
- `tests/test_review_20260919_fixes.py:104`
- `tests/test_review_20260919_fixes.py:105`
- `tests/test_review_20260919_fixes.py:108`

## `_explicit_workspace_files` — function, line 16845
- **called from:**
- `src/agent_loop.py:7591`
- `src/agent_loop.py:7600`
- `src/agent_loop.py:7660`
- `src/agent_loop.py:7695`
- `src/agent_loop.py:7715`
- `src/agent_loop.py:7862`
- `src/agent_loop.py:7875`
- `src/agent_loop.py:10426`
- `src/agent_loop.py:17142`
- `src/agent_loop.py:24298`
- `src/agent_loop.py:25373`
- `src/agent_loop.py:25625`
- `tests/test_workspace_artifact_tool_floor.py:1068`

## `_explicit_local_media_files` — function, line 16868
- **called from:**
- `src/agent_loop.py:16889`
- `tests/test_workspace_artifact_tool_floor.py:513`
- `tests/test_workspace_artifact_tool_floor.py:516`
- `tests/test_workspace_artifact_tool_floor.py:519`

## `_explicit_local_media_inputs` — function, line 16882
- **called from:**
- `src/agent_loop.py:7647`
- `src/agent_loop.py:7650`
- `src/agent_loop.py:7852`
- `src/agent_loop.py:7855`
- `src/agent_loop.py:16939`
- `src/agent_loop.py:20328`
- `tests/test_workspace_artifact_tool_floor.py:520`
- `tests/test_workspace_artifact_tool_floor.py:523`

## `_runtime_local_media_inputs` — function, line 16906
- **called from:**
- `src/agent_loop.py:16940`
- `tests/test_workspace_artifact_tool_floor.py:533`
- `tests/test_workspace_artifact_tool_floor.py:539`

## `_native_local_media_inputs` — function, line 16934
- **called from:**
- `src/agent_loop.py:15201`
- `src/agent_loop.py:23566`
- `src/agent_loop.py:23802`
- `src/agent_loop.py:23807`
- `src/agent_loop.py:23905`
- `src/agent_loop.py:24413`
- `src/agent_loop.py:24859`
- `src/agent_loop.py:24864`
- `src/agent_loop.py:24907`
- `src/agent_loop.py:26502`
- `src/agent_loop.py:31284`
- `src/agent_loop.py:31750`
- `src/agent_loop.py:32225`
- `tests/test_workspace_artifact_tool_floor.py:536`

## `_direct_source_media_extraction_requested` — function, line 16946
- **called from:**
- `src/agent_loop.py:20268`
- `src/agent_loop.py:24418`
- `tests/test_workspace_artifact_tool_floor.py:1007`
- `tests/test_workspace_artifact_tool_floor.py:1011`
- `tests/test_workspace_artifact_tool_floor.py:1015`
- `tests/test_workspace_artifact_tool_floor.py:1019`
- `tests/test_workspace_artifact_tool_floor.py:1023`

## `_visible_media_caption_requested` — function, line 16995
- **called from:**
- `src/agent_loop.py:24426`
- `tests/test_workspace_artifact_tool_floor.py:1027`
- `tests/test_workspace_artifact_tool_floor.py:1030`
- `tests/test_workspace_artifact_tool_floor.py:1033`

## `_visual_text_extraction_requested` — function, line 17011
- **called from:**
- `src/agent_loop.py:7985`
- `src/agent_loop.py:23811`
- `src/agent_loop.py:24433`
- `src/agent_loop.py:24868`
- `tests/test_workspace_artifact_tool_floor.py:1039`
- `tests/test_workspace_artifact_tool_floor.py:1042`
- `tests/test_workspace_artifact_tool_floor.py:1045`
- `tests/test_workspace_artifact_tool_floor.py:1046`
- `tests/test_workspace_artifact_tool_floor.py:1049`

## `_local_media_needs_web_lookup` — function, line 17030
- **called from:**
- `src/agent_loop.py:7678`
- `src/agent_loop.py:7943`
- `src/agent_loop.py:7993`
- `src/agent_loop.py:20504`
- `src/agent_loop.py:20651`
- `src/agent_loop.py:23837`
- `src/agent_loop.py:24471`
- `src/agent_loop.py:24881`
- `tests/test_workspace_artifact_tool_floor.py:548`
- `tests/test_workspace_artifact_tool_floor.py:549`
- `tests/test_workspace_artifact_tool_floor.py:550`
- `tests/test_workspace_artifact_tool_floor.py:554`
- `tests/test_workspace_artifact_tool_floor.py:557`
- `tests/test_workspace_artifact_tool_floor.py:560`
- `tests/test_workspace_artifact_tool_floor.py:563`
- `tests/test_workspace_artifact_tool_floor.py:564`
- `tests/test_workspace_artifact_tool_floor.py:567`
- `tests/test_workspace_artifact_tool_floor.py:570`

## `_local_media_needs_browser_render` — function, line 17080
- **called from:**
- `routes/chat_routes.py:2819`
- `src/agent_loop.py:7670`
- `src/agent_loop.py:7927`
- `src/agent_loop.py:7995`
- `src/agent_loop.py:20356`
- `src/agent_loop.py:20913`
- `src/agent_loop.py:21081`
- `src/agent_loop.py:23827`
- `src/agent_loop.py:24446`
- `src/agent_loop.py:24889`
- `tests/test_workspace_artifact_tool_floor.py:595`
- `tests/test_workspace_artifact_tool_floor.py:599`
- `tests/test_workspace_artifact_tool_floor.py:602`

## `_existing_workspace_files` — function, line 17101
- **called from:**
- `src/agent_loop.py:25624`
- `tests/test_agent_runtime_context.py:639`
- `tests/test_existing_workspace_files_confinement.py:10`
- `tests/test_existing_workspace_files_confinement.py:22`
- `tests/test_existing_workspace_files_confinement.py:36`
- `tests/test_existing_workspace_files_confinement.py:50`
- `tests/test_existing_workspace_files_confinement.py:67`
- `tests/test_existing_workspace_files_confinement.py:79`

## `_requested_verification_command` — function, line 17123
- **called from:**
- `src/agent_loop.py:16756`
- `src/agent_loop.py:25593`
- `tests/test_agent_evidence_loop.py:876`
- `tests/test_agent_evidence_loop.py:887`

## `_build_actions_snapshot` — function, line 17157
- **called from:**
- `src/agent_loop.py:31351`

## `_run_verifier_subagent` — function (async), line 17175
- **called from:**
- `src/agent_loop.py:31349`

## `_empty_response_fallback` — function, line 17225
- **called from:**
- `src/agent_loop.py:37907`
- `tests/test_llm_core_reasoning_content_fallback.py:201`
- `tests/test_llm_core_reasoning_content_fallback.py:217`
- `tests/test_tui_round_cap.py:280`
- `tests/test_tui_round_cap.py:296`
- `tests/test_tui_round_cap.py:308`
- `tests/test_tui_round_cap.py:329`

## `build_active_plan_note` — function, line 17316
- **called from:**
- `scripts/dump_agent_prompt.py:197`
- `src/agent_loop.py:25204`
- `tests/test_plan_mode.py:98`
- `tests/test_plan_mode.py:103`
- `tests/test_plan_mode.py:104`

## `_tool_approval_gate_bypassed` — function, line 17341
- **called from:**
- `src/agent_loop.py:21783`
- `tests/test_tool_approvals.py:515`
- `tests/test_tool_approvals.py:527`
- `tests/test_tool_approvals.py:536`

## `_tool_result_signature` — function, line 17356
- **called from:**
- `src/agent_loop.py:37383`
- `tests/test_tool_result_signature.py:24`
- `tests/test_tool_result_signature.py:27`
- `tests/test_tool_result_signature.py:34`
- `tests/test_tool_result_signature.py:37`
- `tests/test_tool_result_signature.py:44`
- `tests/test_tool_result_signature.py:47`

## `_tool_call_signature` — function, line 17388
- **called from:**
- `src/agent_loop.py:32250`
- `src/agent_loop.py:32631`
- `src/agent_loop.py:33520`

## `_web_fetch_pagination_signature` — function, line 17424
- **called from:**
- `src/agent_loop.py:37396`
- `tests/test_agent_rounds_exhausted.py:3506`
- `tests/test_agent_rounds_exhausted.py:3513`

## `_web_search_meaningful_words` — function, line 17508
- **called from:**
- `src/agent_loop.py:17588`
- `src/agent_loop.py:17589`
- `src/agent_loop.py:17615`
- `src/agent_loop.py:17631`
- `src/agent_loop.py:18006`
- `src/agent_loop.py:18165`
- `src/agent_loop.py:18166`
- `src/agent_loop.py:18210`
- `src/agent_loop.py:18211`
- `src/agent_loop.py:18230`
- `src/agent_loop.py:18231`
- `src/agent_loop.py:18270`
- `src/agent_loop.py:18271`
- `src/agent_loop.py:18735`
- `src/agent_loop.py:18736`
- `src/agent_loop.py:18961`
- `src/agent_loop.py:19118`
- `src/agent_loop.py:19148`
- `src/agent_loop.py:19553`

## `_strip_web_search_conversation_prefix` — function, line 17518
- **called from:**
- `src/agent_loop.py:18693`

## `_web_search_query_from_user_text` — function, line 17528
- **called from:**
- `src/agent_loop.py:17587`
- `src/agent_loop.py:18132`
- `src/agent_loop.py:18751`
- `src/agent_loop.py:18772`
- `src/agent_loop.py:18776`
- `src/agent_loop.py:18780`
- `src/agent_loop.py:18784`
- `src/agent_loop.py:18788`
- `src/agent_loop.py:18798`
- `src/agent_loop.py:18899`
- `src/agent_loop.py:19055`
- `src/agent_loop.py:37968`
- `tests/test_tool_policy.py:432`

## `_web_search_query_drops_user_terms` — function, line 17584
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_web_search_query_has_topic` — function, line 17614
- **called from:**
- `src/agent_loop.py:17750`
- `src/agent_loop.py:17940`

## `_web_search_query_is_actionable` — function, line 17618
- **called from:**
- `src/agent_loop.py:18757`
- `src/agent_loop.py:18779`
- `src/agent_loop.py:37951`

## `_web_fetch_failure_needs_private_browser` — function, line 17634
- **called from:**
- `src/agent_loop.py:34077`

## `_private_browser_blocked_by_bot_check` — function, line 17652
- **called from:**
- `src/agent_loop.py:34089`
- `src/agent_loop.py:34279`

## `_should_retry_empty_search_in_browser` — function, line 17669
- **called from:**
- `src/agent_loop.py:34249`
- `tests/test_weather_search_recovery.py:153`
- `tests/test_weather_search_recovery.py:154`
- `tests/test_weather_search_recovery.py:155`
- `tests/test_weather_search_recovery.py:156`
- `tests/test_weather_search_recovery.py:159`

## `_has_recent_web_tool_context` — function, line 17683
- **called from:**
- `src/agent_loop.py:17819`

## `_has_recent_private_browser_context` — function, line 17715
- **called from:**
- `src/agent_loop.py:21951`

## `_is_generic_web_search_followup` — function, line 17742
- **called from:**
- `src/agent_loop.py:17629`
- `src/agent_loop.py:17809`
- `src/agent_loop.py:17941`
- `src/agent_loop.py:17962`
- `src/agent_loop.py:17965`
- `src/agent_loop.py:18082`
- `src/agent_loop.py:18771`

## `_is_contextual_web_search_followup` — function, line 17800
- **called from:**
- `src/agent_loop.py:17835`
- `src/agent_loop.py:17949`
- `src/agent_loop.py:17977`
- `src/agent_loop.py:18045`

## `_looks_like_contextual_web_resource_followup` — function, line 17814
- **called from:**
- `src/agent_loop.py:21949`

## `_looks_like_contextual_web_tool_followup` — function, line 17818
- **called from:**
- `src/agent_loop.py:21950`

## `_looks_like_contextual_weather_status_followup` — function, line 17848
- **called from:**
- `src/agent_loop.py:17907`
- `src/agent_loop.py:21948`
- `tests/test_tool_policy.py:653`
- `tests/test_weather_search_recovery.py:118`

## `_weather_tool_relevant` — function, line 17889
- **called from:**
- `src/agent_loop.py:23863`
- `tests/test_weather_search_recovery.py:98`
- `tests/test_weather_search_recovery.py:99`
- `tests/test_weather_search_recovery.py:100`
- `tests/test_weather_search_recovery.py:103`
- `tests/test_weather_search_recovery.py:104`
- `tests/test_weather_search_recovery.py:105`
- `tests/test_weather_search_recovery.py:106`
- `tests/test_weather_search_recovery.py:107`
- `tests/test_weather_search_recovery.py:119`
- `tests/test_weather_search_recovery.py:120`

## `_web_search_assistant_context_text` — function, line 17911
- **called from:**
- `src/agent_loop.py:17968`
- `src/agent_loop.py:18085`
- `tests/test_tool_policy.py:395`

## `_web_search_topic_text` — function, line 17947
- **called from:**
- `src/agent_loop.py:21957`
- `tests/test_agent_loop.py:199`
- `tests/test_agent_loop.py:216`

## `_looks_like_contextual_public_web_followup` — function, line 17974
- **called from:**
- `src/agent_loop.py:21969`
- `tests/test_tool_policy.py:426`

## `_web_search_context_anchor_words` — function, line 17990
- **called from:**
- `src/agent_loop.py:18012`
- `src/agent_loop.py:18096`
- `src/agent_loop.py:18734`
- `src/agent_loop.py:18960`

## `_web_search_context_candidate_score` — function, line 18011
- **called from:**
- `src/agent_loop.py:18075`

## `_contextual_public_web_topic_text` — function, line 18039
- **called from:**
- `src/agent_loop.py:21952`
- `tests/test_tool_policy.py:363`
- `tests/test_tool_policy.py:381`
- `tests/test_tool_policy.py:418`

## `_web_search_contextual_query_prefix` — function, line 18091
- **called from:**
- `src/agent_loop.py:18745`
- `src/agent_loop.py:18750`

## `_web_followup_context_directive` — function, line 18121
- **called from:**
- `src/agent_loop.py:25135`
- `tests/test_tool_policy.py:364`

## `_web_search_query_low_relevance` — function, line 18164
- **called from:**
- `src/agent_loop.py:18783`

## `_web_search_query_supplies_visual_entity` — function, line 18194
- **called from:**
- `src/agent_loop.py:18234`
- `src/agent_loop.py:18743`

## `_web_search_query_missing_context_anchor` — function, line 18221
- **called from:**
- `src/agent_loop.py:18748`
- `src/agent_loop.py:37966`

## `_web_search_query_has_unasked_source_terms` — function, line 18260
- **called from:**
- `src/agent_loop.py:18787`

## `_private_browser_product_query` — function, line 18279
- **called from:**
- `src/agent_loop.py:35819`
- `tests/test_native_tool_result_threading.py:28`
- `tests/test_native_tool_result_threading.py:31`
- `tests/test_native_tool_result_threading.py:34`
- `tests/test_redos_core_parsers.py:462`

## `_private_browser_uses_unrequested_placeholder` — function, line 18312
- **called from:**
- `src/agent_loop.py:33918`
- `tests/test_native_tool_result_threading.py:42`
- `tests/test_native_tool_result_threading.py:45`
- `tests/test_native_tool_result_threading.py:60`

## `_should_emit_buffered_qwen_round` — function, line 18351
- **called from:**
- `src/agent_loop.py:30825`
- `tests/test_minimal_native_tool_prompt.py:310`
- `tests/test_minimal_native_tool_prompt.py:316`
- `tests/test_minimal_native_tool_prompt.py:322`

## `_incremental_qwen_visible_text` — function, line 18387
- **called from:**
- `src/agent_loop.py:28298`
- `tests/test_minimal_native_tool_prompt.py:334`
- `tests/test_minimal_native_tool_prompt.py:335`
- `tests/test_minimal_native_tool_prompt.py:338`
- `tests/test_minimal_native_tool_prompt.py:346`
- `tests/test_minimal_native_tool_prompt.py:347`

## `_private_browser_product_catalog_ready` — function, line 18417
- **called from:**
- `src/agent_loop.py:35776`
- `tests/test_minimal_native_tool_prompt.py:360`
- `tests/test_minimal_native_tool_prompt.py:361`

## `_private_browser_open_needs_snapshot` — function, line 18438
- **called from:**
- `src/agent_loop.py:35717`
- `tests/test_minimal_native_tool_prompt.py:395`
- `tests/test_minimal_native_tool_prompt.py:396`
- `tests/test_minimal_native_tool_prompt.py:399`

## `_private_browser_product_submit_needs_snapshot` — function, line 18446
- **called from:**
- `src/agent_loop.py:35743`
- `tests/test_minimal_native_tool_prompt.py:405`
- `tests/test_minimal_native_tool_prompt.py:408`
- `tests/test_minimal_native_tool_prompt.py:411`

## `_web_search_needs_official_product_evidence` — function, line 18462
- **called from:**
- `src/agent_loop.py:18791`

## `_web_search_query_from_block` — function, line 18486
- **called from:**
- `src/agent_loop.py:18689`
- `src/agent_loop.py:27812`
- `src/agent_loop.py:30317`
- `src/agent_loop.py:33935`
- `src/agent_loop.py:34254`
- `src/agent_loop.py:34286`
- `src/agent_loop.py:37950`
- `src/agent_loop.py:37962`
- `tests/test_agent_loop.py:229`
- `tests/test_agent_loop.py:240`
- `tests/test_agent_loop.py:273`
- `tests/test_agent_loop.py:285`
- `tests/test_agent_loop.py:331`
- `tests/test_agent_loop.py:382`
- `tests/test_agent_search_dedupe.py:33`
- `tests/test_agent_search_dedupe.py:36`
- `tests/test_tool_policy.py:1180`

## `_normalize_native_tool_shell_wrapper` — function, line 18499
- **called from:**
- `src/agent_loop.py:32677`
- `tests/test_workspace_artifact_tool_floor.py:2322`
- `tests/test_workspace_artifact_tool_floor.py:2328`

## `_normalize_pdf_extract_source_url` — function, line 18530
- **called from:**
- `src/agent_loop.py:32685`
- `tests/test_workspace_artifact_tool_floor.py:368`
- `tests/test_workspace_artifact_tool_floor.py:391`
- `tests/test_workspace_artifact_tool_floor.py:410`

## `_normalize_pdf_extract_query_entities` — function, line 18589
- **called from:**
- `src/agent_loop.py:32693`
- `tests/test_workspace_artifact_tool_floor.py:430`

## `_normalize_local_pdf_inspection_query` — function, line 18649
- **called from:**
- `src/agent_loop.py:32701`
- `tests/test_workspace_artifact_tool_floor.py:450`
- `tests/test_workspace_artifact_tool_floor.py:471`

## `_normalize_web_search_block_query` — function, line 18673
- **called from:**
- `src/agent_loop.py:18964`
- `src/agent_loop.py:27808`
- `src/agent_loop.py:30313`
- `src/agent_loop.py:32752`
- `src/agent_loop.py:32772`
- `src/agent_loop.py:32789`
- `src/agent_loop.py:37957`
- `tests/test_agent_loop.py:224`
- `tests/test_agent_loop.py:235`
- `tests/test_agent_loop.py:249`
- `tests/test_agent_loop.py:267`
- `tests/test_agent_loop.py:279`
- `tests/test_agent_loop.py:294`
- `tests/test_agent_loop.py:323`
- `tests/test_agent_loop.py:340`
- `tests/test_agent_loop.py:358`
- `tests/test_agent_loop.py:376`
- `tests/test_tool_policy.py:241`
- `tests/test_tool_policy.py:249`
- `tests/test_tool_policy.py:340`
- `tests/test_tool_policy.py:439`

## `_browser_search_navigation_to_web_search` — function, line 18843
- **called from:**
- `src/agent_loop.py:15770`
- `src/agent_loop.py:15854`

## `_contextual_browser_opens_to_web_search` — function, line 18910
- **called from:**
- `src/agent_loop.py:32729`
- `tests/test_tool_policy.py:259`
- `tests/test_tool_policy.py:289`
- `tests/test_tool_policy.py:304`

## `_web_search_queries_overlap` — function, line 18971
- **called from:**
- `src/agent_loop.py:30318`
- `src/agent_loop.py:37972`
- `tests/test_agent_search_dedupe.py:12`
- `tests/test_agent_search_dedupe.py:19`
- `tests/test_agent_search_dedupe.py:26`

## `words` — function, line 18978
- **called from:**
- `scripts/pr_blocker_audit.py:362`
- `scripts/pr_blocker_audit.py:381`
- `scripts/pr_blocker_audit.py:584`
- `src/agent_loop.py:18984`
- `src/agent_loop.py:18985`
- `static/js/editor/look-recipes.js:30`

## `_web_search_is_coordinate_query` — function, line 19041
- **called from:**
- `src/agent_loop.py:18794`
- `src/agent_loop.py:19050`
- `src/agent_loop.py:19110`

## `_web_search_coordinate_answer_from_text` — function, line 19049
- **called from:**
- `src/agent_loop.py:19111`
- `src/agent_loop.py:19547`
- `src/agent_loop.py:19794`

## `_web_search_output_has_answer_evidence` — function, line 19080
- **called from:**
- `src/agent_loop.py:19244`
- `src/agent_loop.py:37234`
- `tests/test_tool_policy.py:2350`
- `tests/test_tool_policy.py:2356`
- `tests/test_tool_policy.py:2365`
- `tests/test_tool_policy.py:2375`

## `_web_search_fuel_euro_conversion_answer` — function, line 19134
- **called from:**
- `src/agent_loop.py:19233`
- `src/agent_loop.py:27869`

## `_web_search_answer_from_evidence` — function, line 19231
- **called from:**
- `src/agent_loop.py:27794`
- `src/agent_loop.py:27941`
- `src/agent_loop.py:28010`
- `src/agent_loop.py:38137`

## `_official_website_answer_from_search` — function, line 19252
- **called from:**
- `src/agent_loop.py:34292`
- `tests/test_agent_loop.py:312`
- `tests/test_agent_loop.py:315`

## `_tool_routing_audit_payload` — function, line 19299
- **called from:**
- `src/agent_loop.py:26776`
- `tests/test_tool_routing_audit.py:8`
- `tests/test_tool_routing_audit.py:32`
- `tests/test_tool_routing_audit.py:49`
- `tests/test_tool_routing_audit.py:61`
- `tests/test_tool_routing_audit.py:77`
- `tests/test_tool_routing_audit.py:106`

## `_names` — function, line 19315
- **called from:**
- `src/agent_loop.py:19320`
- `src/agent_loop.py:19321`
- `src/agent_loop.py:19322`
- `src/agent_loop.py:19323`
- `src/agent_loop.py:19324`
- `tests/test_harmony_tool_aliasing.py:38`
- `tests/test_harmony_tool_aliasing.py:45`
- `tests/test_harmony_tool_aliasing.py:52`
- `tests/test_search_query_unicode_names.py:18`
- `tests/test_search_query_unicode_names.py:19`
- `tests/test_search_query_unicode_names.py:20`
- `tests/test_search_query_unicode_names.py:24`
- `tests/test_search_query_unicode_names.py:25`
- `tests/test_search_query_unicode_names.py:29`
- `tests/test_search_query_unicode_names.py:30`
- `tests/test_search_query_unicode_names.py:31`
- `tests/test_skill_index_local_model_gating.py:65`
- `tests/test_skill_index_local_model_gating.py:75`
- `tests/test_skill_index_local_model_gating.py:77`
- `tests/test_skill_index_local_model_gating.py:78`
- `tests/test_skill_index_local_model_gating.py:87`
- `tests/test_skill_index_local_model_gating.py:88`
- `tests/test_skill_index_local_model_gating.py:98`
- `tests/test_skill_index_toolset_gating.py:73`
- `tests/test_skill_index_toolset_gating.py:74`
- `tests/test_skill_index_toolset_gating.py:84`
- `tests/test_skill_index_toolset_gating.py:85`
- `tests/test_skill_index_toolset_gating.py:87`
- `tests/test_skill_index_toolset_gating.py:99`
- `tests/test_skill_index_toolset_gating.py:100`
- `tests/test_skill_index_toolset_gating.py:101`
- `tests/test_skill_index_toolset_gating.py:111`
- `tests/test_skill_index_toolset_gating.py:120`
- `tests/test_skill_index_toolset_gating.py:132`
- `tests/test_skill_index_toolset_gating.py:150`
- `tests/test_skill_rename_collision.py:35`
- `tests/test_skill_rename_collision.py:43`
- `tests/test_skill_rename_collision.py:50`
- `tests/test_skill_rename_collision.py:83`

## `_unoffered_web_search_should_synthesize` — function, line 19360
- **called from:**
- `src/agent_loop.py:28428`
- `tests/test_tool_routing_audit.py:127`
- `tests/test_tool_routing_audit.py:132`
- `tests/test_tool_routing_audit.py:137`

## `_web_search_safety_touch_hygiene_postprocess` — function, line 19376
- **called from:**
- `src/agent_loop.py:27792`
- `src/agent_loop.py:27939`
- `src/agent_loop.py:28008`
- `src/agent_loop.py:38451`

## `_web_search_requested_unit_postprocess` — function, line 19397
- **called from:**
- `src/agent_loop.py:27946`
- `src/agent_loop.py:38455`

## `_looks_like_web_source_dump` — function, line 19412
- **called from:**
- `src/agent_loop.py:17923`
- `src/agent_loop.py:18143`
- `src/agent_loop.py:19483`
- `src/agent_loop.py:19494`
- `src/agent_loop.py:38079`

## `_looks_like_web_retry_preamble` — function, line 19423
- **called from:**
- `src/agent_loop.py:19476`
- `src/agent_loop.py:28817`
- `src/agent_loop.py:37936`
- `tests/test_tool_policy.py:447`
- `tests/test_tool_policy.py:448`
- `tests/test_tool_policy.py:449`

## `_web_model_reports_insufficient_evidence` — function, line 19444
- **called from:**
- `src/agent_loop.py:31685`
- `tests/test_tool_policy.py:2391`
- `tests/test_tool_policy.py:2394`
- `tests/test_tool_policy.py:2397`

## `_looks_like_web_preamble_only_response` — function, line 19462
- **called from:**
- `src/agent_loop.py:38082`

## `_substantive_web_model_answer` — function, line 19479
- **called from:**
- `src/agent_loop.py:19467`
- `src/agent_loop.py:19496`
- `src/agent_loop.py:19500`

## `_web_search_terminal_summary_should_replace` — function, line 19490
- **called from:**
- `src/agent_loop.py:35190`
- `src/agent_loop.py:38320`

## `_web_search_result_snippets` — function, line 19504
- **called from:**
- `src/agent_loop.py:19098`
- `src/agent_loop.py:19804`

## `_web_search_snippets_are_low_signal` — function, line 19524
- **called from:**
- `src/agent_loop.py:19805`

## `_web_search_snippet_synthesis` — function, line 19544
- **called from:**
- `src/agent_loop.py:19806`

## `score_hit` — function, line 19556
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_web_search_fetched_content_chunks` — function, line 19673
- **called from:**
- `src/agent_loop.py:19800`
- `src/agent_loop.py:19809`

## `_web_search_fetched_content_synthesis` — function, line 19738
- **called from:**
- `src/agent_loop.py:19798`
- `src/agent_loop.py:19807`

## `_public_question_misrouted_to_memory` — function, line 19775
- **called from:**
- `src/agent_loop.py:32784`

## `_compact_web_search_terminal_summary` — function, line 19790
- **called from:**
- `src/agent_loop.py:19236`

## `_status_only_shell_command` — function, line 19854
- **called from:**
- `tests/test_agent_rounds_exhausted.py:861`
- `tests/test_agent_rounds_exhausted.py:862`
- `tests/test_agent_rounds_exhausted.py:863`
- `tests/test_agent_rounds_exhausted.py:864`

## `_false_unavailable_tool_claim` — function, line 19879
- **called from:**
- `src/agent_loop.py:31431`
- `tests/test_tool_policy.py:2662`
- `tests/test_tool_policy.py:2670`

## `_read_only_shell_command` — function, line 19954
- **called from:**
- `src/agent_loop.py:14046`
- `src/agent_loop.py:35654`
- `tests/test_agent_rounds_exhausted.py:868`
- `tests/test_agent_rounds_exhausted.py:869`
- `tests/test_agent_rounds_exhausted.py:870`
- `tests/test_agent_rounds_exhausted.py:871`
- `tests/test_redos_core_parsers.py:370`

## `_workspace_mutation_tool_block` — function, line 19981
- **called from:**
- `src/agent_loop.py:20045`
- `src/agent_loop.py:20062`
- `src/agent_loop.py:20234`
- `src/agent_loop.py:20895`
- `src/agent_loop.py:21041`
- `src/agent_loop.py:31722`
- `src/agent_loop.py:31786`
- `src/agent_loop.py:31949`
- `src/agent_loop.py:31990`
- `src/agent_loop.py:32122`
- `src/agent_loop.py:34012`
- `src/agent_loop.py:35861`
- `src/agent_loop.py:35897`
- `src/agent_loop.py:35937`
- `src/agent_loop.py:37115`
- `src/agent_loop.py:37426`
- `src/agent_loop.py:37436`
- `tests/test_media_export_mutation_classification.py:18`
- `tests/test_media_export_mutation_classification.py:27`

## `_failed_workspace_mutation_attempts` — function, line 20037
- **called from:**
- `src/agent_loop.py:37415`
- `tests/test_agent_evidence_loop.py:122`

## `_workspace_pre_mutation_verification_block` — function, line 20050
- **called from:**
- `src/agent_loop.py:32062`
- `tests/test_tui_round_cap.py:88`
- `tests/test_tui_round_cap.py:91`
- `tests/test_tui_round_cap.py:94`
- `tests/test_tui_round_cap.py:97`

## `_workspace_mutation_signature` — function, line 20059
- **called from:**
- `src/agent_loop.py:20085`
- `src/agent_loop.py:32539`
- `tests/test_tool_policy.py:3548`

## `_record_successful_workspace_mutation` — function, line 20076
- **called from:**
- `src/agent_loop.py:34014`
- `tests/test_tool_policy.py:3545`
- `tests/test_tool_policy.py:3549`

## `_workspace_file_mutation_paths` — function, line 20092
- **called from:**
- `src/agent_loop.py:35866`
- `src/agent_loop.py:35902`
- `tests/test_workspace_artifact_tool_floor.py:255`
- `tests/test_workspace_artifact_tool_floor.py:256`
- `tests/test_workspace_artifact_tool_floor.py:275`
- `tests/test_workspace_artifact_tool_floor.py:313`

## `_evidenced_workspace_mutation_paths` — function, line 20122
- **called from:**
- `src/agent_loop.py:35867`
- `src/agent_loop.py:35903`
- `tests/test_workspace_artifact_tool_floor.py:293`
- `tests/test_workspace_artifact_tool_floor.py:298`

## `_workspace_inspection_tool_block` — function, line 20142
- **called from:**
- `src/agent_loop.py:20204`
- `src/agent_loop.py:31948`
- `src/agent_loop.py:32005`
- `src/agent_loop.py:32125`
- `src/agent_loop.py:34035`
- `tests/test_workspace_artifact_tool_floor.py:667`
- `tests/test_workspace_artifact_tool_floor.py:671`
- `tests/test_workspace_artifact_tool_floor.py:688`
- `tests/test_workspace_artifact_tool_floor.py:689`
- `tests/test_workspace_artifact_tool_floor.py:690`
- `tests/test_workspace_artifact_tool_floor.py:1295`

## `_personal_read_only_tool_block` — function, line 20180
- **called from:**
- `src/agent_loop.py:32006`

## `_read_only_repeat_limit` — function, line 20201
- **called from:**
- `src/agent_loop.py:20227`
- `tests/test_workspace_artifact_tool_floor.py:691`
- `tests/test_workspace_artifact_tool_floor.py:692`
- `tests/test_workspace_artifact_tool_floor.py:693`

## `_redundant_read_should_block` — function, line 20219
- **called from:**
- `src/agent_loop.py:32639`
- `tests/test_workspace_artifact_tool_floor.py:702`
- `tests/test_workspace_artifact_tool_floor.py:703`
- `tests/test_workspace_artifact_tool_floor.py:704`

## `_artifact_recovery_messages` — function, line 20238
- **called from:**
- `src/agent_loop.py:28463`
- `src/agent_loop.py:28712`
- `src/agent_loop.py:31574`
- `src/agent_loop.py:31840`
- `src/agent_loop.py:31910`
- `src/agent_loop.py:31964`
- `src/agent_loop.py:32273`
- `src/agent_loop.py:32319`
- `src/agent_loop.py:36546`
- `src/agent_loop.py:37079`
- `src/agent_loop.py:37137`
- `src/agent_loop.py:37195`
- `src/agent_loop.py:37566`
- `tests/test_workspace_artifact_tool_floor.py:623`
- `tests/test_workspace_artifact_tool_floor.py:1087`
- `tests/test_workspace_artifact_tool_floor.py:1156`
- `tests/test_workspace_artifact_tool_floor.py:1404`
- `tests/test_workspace_artifact_tool_floor.py:1551`
- `tests/test_workspace_artifact_tool_floor.py:1564`

## `_artifact_unoffered_recovery_exhausted` — function, line 20449
- **called from:**
- `src/agent_loop.py:28718`
- `src/agent_loop.py:32265`
- `tests/test_workspace_artifact_tool_floor.py:22`
- `tests/test_workspace_artifact_tool_floor.py:23`
- `tests/test_workspace_artifact_tool_floor.py:24`
- `tests/test_workspace_artifact_tool_floor.py:25`

## `_artifact_source_evidence_ready` — function, line 20455
- **called from:**
- `src/agent_loop.py:31808`
- `src/agent_loop.py:35973`
- `tests/test_workspace_artifact_tool_floor.py:1301`
- `tests/test_workspace_artifact_tool_floor.py:1305`
- `tests/test_workspace_artifact_tool_floor.py:1327`
- `tests/test_workspace_artifact_tool_floor.py:1598`
- `tests/test_workspace_artifact_tool_floor.py:1616`

## `_tokens` — function, line 20496
- **called from:**
- `services/skills/publication.py:55`
- `services/skills/publication.py:55`
- `src/agent_loop.py:20503`
- `src/agent_loop.py:20521`
- `tests/test_process_lifecycle.py:319`
- `tests/test_process_lifecycle.py:325`
- `tests/test_process_lifecycle.py:330`
- `tests/test_process_lifecycle.py:339`

## `_artifact_has_current_inspection` — function, line 20541
- **called from:**
- `src/agent_loop.py:27761`
- `src/agent_loop.py:36916`
- `src/agent_loop.py:36951`
- `src/agent_loop.py:36992`
- `tests/test_agent_evidence_loop.py:496`
- `tests/test_agent_evidence_loop.py:499`
- `tests/test_agent_evidence_loop.py:502`

## `_artifact_acquisition_recovery_messages` — function, line 20599
- **called from:**
- `src/agent_loop.py:31880`
- `src/agent_loop.py:37069`
- `tests/test_workspace_artifact_tool_floor.py:1328`

## `_artifact_body_from_synthesis` — function, line 20678
- **called from:**
- `src/agent_loop.py:28502`
- `src/agent_loop.py:28661`
- `src/agent_loop.py:32385`
- `tests/test_agent_rounds_exhausted.py:2419`
- `tests/test_agent_rounds_exhausted.py:2420`
- `tests/test_agent_rounds_exhausted.py:2432`

## `_artifact_body_matches_target` — function, line 20705
- **called from:**
- `src/agent_loop.py:28520`
- `src/agent_loop.py:28669`
- `src/agent_loop.py:32404`
- `tests/test_agent_rounds_exhausted.py:2433`
- `tests/test_agent_rounds_exhausted.py:2434`
- `tests/test_agent_rounds_exhausted.py:2441`
- `tests/test_agent_rounds_exhausted.py:2442`

## `_binary_artifact_path` — function, line 20739
- **called from:**
- `src/agent_loop.py:313`
- `src/agent_loop.py:20315`
- `src/agent_loop.py:20319`
- `src/agent_loop.py:20355`
- `src/agent_loop.py:20769`
- `src/agent_loop.py:20780`
- `src/agent_loop.py:20791`
- `src/agent_loop.py:21006`
- `src/agent_loop.py:28623`
- `src/agent_loop.py:28666`
- `src/agent_loop.py:31288`
- `src/agent_loop.py:32348`
- `tests/test_workspace_artifact_tool_floor.py:477`
- `tests/test_workspace_artifact_tool_floor.py:478`
- `tests/test_workspace_artifact_tool_floor.py:479`
- `tests/test_workspace_artifact_tool_floor.py:480`

## `_artifact_mutation_surface_for_missing` — function, line 20744
- **called from:**
- `src/agent_loop.py:26504`
- `tests/test_workspace_artifact_tool_floor.py:614`
- `tests/test_workspace_artifact_tool_floor.py:619`
- `tests/test_workspace_artifact_tool_floor.py:996`
- `tests/test_workspace_artifact_tool_floor.py:1080`
- `tests/test_workspace_artifact_tool_floor.py:1110`
- `tests/test_workspace_artifact_tool_floor.py:1205`
- `tests/test_workspace_artifact_tool_floor.py:1214`
- `tests/test_workspace_artifact_tool_floor.py:1226`
- `tests/test_workspace_artifact_tool_floor.py:1235`

## `_artifact_recovery_capability_floor` — function, line 20827
- **called from:**
- `src/agent_loop.py:26522`
- `tests/test_workspace_artifact_tool_floor.py:1247`
- `tests/test_workspace_artifact_tool_floor.py:1256`

## `_force_answer_keeps_artifact_tools` — function, line 20849
- **called from:**
- `src/agent_loop.py:25747`
- `src/agent_loop.py:30434`
- `tests/test_workspace_artifact_tool_floor.py:2351`
- `tests/test_workspace_artifact_tool_floor.py:2357`
- `tests/test_workspace_artifact_tool_floor.py:2363`
- `tests/test_workspace_artifact_tool_floor.py:2369`
- `tests/test_workspace_artifact_tool_floor.py:2377`

## `_artifact_calls_are_verification_only` — function, line 20885
- **called from:**
- `src/agent_loop.py:30495`
- `src/agent_loop.py:36915`
- `tests/test_workspace_artifact_tool_floor.py:38`
- `tests/test_workspace_artifact_tool_floor.py:39`
- `tests/test_workspace_artifact_tool_floor.py:40`
- `tests/test_workspace_artifact_tool_floor.py:41`

## `_post_correction_verification_available` — function, line 20899
- **called from:**
- `src/agent_loop.py:25757`
- `src/agent_loop.py:30444`
- `tests/test_workspace_artifact_tool_floor.py:54`
- `tests/test_workspace_artifact_tool_floor.py:57`
- `tests/test_workspace_artifact_tool_floor.py:60`
- `tests/test_workspace_artifact_tool_floor.py:63`

## `_artifact_browser_render_required` — function, line 20907
- **called from:**
- `src/agent_loop.py:26507`
- `src/agent_loop.py:26524`
- `src/agent_loop.py:35957`
- `tests/test_workspace_artifact_tool_floor.py:137`
- `tests/test_workspace_artifact_tool_floor.py:138`

## `_completed_artifact_acquisition_tools_to_remove` — function, line 20916
- **called from:**
- `src/agent_loop.py:35956`
- `tests/test_workspace_artifact_tool_floor.py:130`
- `tests/test_workspace_artifact_tool_floor.py:131`

## `_artifact_mutation_route_surface` — function, line 20933
- **called from:**
- `src/agent_loop.py:26528`
- `tests/test_agent_rounds_exhausted.py:1811`
- `tests/test_agent_rounds_exhausted.py:1821`

## `_request_scoped_allowed_tool_names` — function, line 20956
- **called from:**
- `src/agent_loop.py:32449`
- `tests/test_agent_rounds_exhausted.py:1838`
- `tests/test_agent_rounds_exhausted.py:1841`
- `tests/test_runtime_behavior_regressions.py:226`
- `tests/test_runtime_behavior_regressions.py:239`

## `_empty_action_tool_hint` — function, line 20978
- **called from:**
- `src/agent_loop.py:31197`
- `tests/test_agent_rounds_exhausted.py:944`

## `_source_media_text_companion_recovery_tools` — function, line 20997
- **called from:**
- `src/agent_loop.py:26688`
- `src/agent_loop.py:26694`
- `tests/test_workspace_artifact_tool_floor.py:1117`
- `tests/test_workspace_artifact_tool_floor.py:1121`
- `tests/test_workspace_artifact_tool_floor.py:1125`

## `_bounded_local_media_inspection_blocks` — function, line 21011
- **called from:**
- `src/agent_loop.py:21058`
- `src/agent_loop.py:32221`

## `_bounded_local_pdf_inspection_blocks` — function, line 21049
- **called from:**
- `tests/test_workspace_artifact_tool_floor.py:1267`
- `tests/test_workspace_artifact_tool_floor.py:1274`
- `tests/test_workspace_artifact_tool_floor.py:1281`

## `_browser_render_recovery_blocks` — function, line 21066
- **called from:**
- `src/agent_loop.py:32143`
- `tests/test_workspace_artifact_tool_floor.py:642`

## `_svg_render_recovery_blocks` — function, line 21138
- **called from:**
- `src/agent_loop.py:32163`
- `tests/test_workspace_artifact_tool_floor.py:319`

## `_artifact_synthesis_messages` — function, line 21208
- **called from:**
- `src/agent_loop.py:28468`
- `src/agent_loop.py:32355`
- `tests/test_agent_rounds_exhausted.py:2446`

## `_artifact_generator_execution_block` — function, line 21237
- **called from:**
- `src/agent_loop.py:32326`
- `tests/test_workspace_artifact_tool_floor.py:1430`
- `tests/test_workspace_artifact_tool_floor.py:1470`
- `tests/test_workspace_artifact_tool_floor.py:1473`
- `tests/test_workspace_artifact_tool_floor.py:1476`
- `tests/test_workspace_artifact_tool_floor.py:1504`
- `tests/test_workspace_artifact_tool_floor.py:1518`

## `_mutated_script` — function, line 21257
- **called from:**
- `src/agent_loop.py:21287`
- `src/agent_loop.py:21300`

## `_failed_artifact_generator_repair_reads` — function, line 21321
- **called from:**
- `src/agent_loop.py:32129`
- `tests/test_workspace_artifact_tool_floor.py:1535`
- `tests/test_workspace_artifact_tool_floor.py:1543`

## `_enforce_caller_disabled_tool_policy` — function, line 21363
- **called from:**
- `src/agent_loop.py:24178`
- `tests/test_core_agent_tool_floor.py:19`

## `_apply_spec_decision_to_contract` — function, line 21399
- **called from:**
- `src/agent_loop.py:21523`
- `src/agent_loop.py:21550`

## `_denied` — function, line 21432
- **called from:**
- `src/agent_loop.py:21438`
- `src/agent_loop.py:21440`

## `_spec_router_contract` — function, line 21495
- **called from:**
- `tests/test_spec_contract_security.py:34`
- `tests/test_spec_route_policy_conflict.py:53`
- `tests/test_spec_route_policy_conflict.py:155`
- `tests/test_spec_route_policy_conflict.py:178`

## `_spec_router_contract_async` — function (async), line 21529
- **called from:**
- `src/agent_loop.py:21650`

## `stream_agent_loop` — function (async), line 21567
- decorator: `with_request_authority`
- decorator: `with_turn_contract`
- decorator: `with_teacher_takeover`
- **called from:**
- `routes/chat_routes.py:861`
- `routes/chat_routes.py:865`
- `scripts/eval_exact_file_routing.py:90`
- `scripts/eval_odysseus_everyday_live_hard.py:259`
- `scripts/eval_odysseus_live_hard_examples.py:271`
- `services/skills/agent_runner.py:59`
- `services/skills/agent_runner.py:209`
- `src/agent_tools/spawn_agent_tools.py:195`
- `src/bg_monitor.py:72`
- `src/task_scheduler.py:2078`
- `src/teacher_escalation.py:708`
- `tests/test_agent_evidence_loop.py:96`
- `tests/test_agent_external_tool_schemas.py:35`
- `tests/test_agent_external_tool_schemas.py:95`
- `tests/test_agent_external_tool_schemas.py:149`
- `tests/test_agent_external_tool_schemas.py:365`
- `tests/test_agent_external_tool_schemas.py:442`
- `tests/test_agent_rounds_exhausted.py:76`
- `tests/test_agent_rounds_exhausted.py:135`
- `tests/test_agent_rounds_exhausted.py:176`
- `tests/test_agent_rounds_exhausted.py:252`
- `tests/test_agent_rounds_exhausted.py:331`
- `tests/test_agent_rounds_exhausted.py:394`
- `tests/test_agent_rounds_exhausted.py:449`
- `tests/test_agent_rounds_exhausted.py:510`
- `tests/test_agent_rounds_exhausted.py:568`
- `tests/test_agent_rounds_exhausted.py:624`
- `tests/test_agent_rounds_exhausted.py:671`
- `tests/test_agent_rounds_exhausted.py:731`
- `tests/test_agent_rounds_exhausted.py:783`
- `tests/test_agent_rounds_exhausted.py:826`
- `tests/test_agent_rounds_exhausted.py:931`
- `tests/test_agent_rounds_exhausted.py:1000`
- `tests/test_agent_rounds_exhausted.py:1070`
- `tests/test_agent_rounds_exhausted.py:1142`
- `tests/test_agent_rounds_exhausted.py:1214`
- `tests/test_agent_rounds_exhausted.py:1316`
- `tests/test_agent_rounds_exhausted.py:1402`
- `tests/test_agent_rounds_exhausted.py:1553`
- `tests/test_agent_rounds_exhausted.py:1597`
- `tests/test_agent_rounds_exhausted.py:1640`
- `tests/test_agent_rounds_exhausted.py:1714`
- `tests/test_agent_rounds_exhausted.py:1785`
- `tests/test_agent_rounds_exhausted.py:1864`
- `tests/test_agent_rounds_exhausted.py:1932`
- `tests/test_agent_rounds_exhausted.py:2036`
- `tests/test_agent_rounds_exhausted.py:2095`
- `tests/test_agent_rounds_exhausted.py:2135`
- `tests/test_agent_rounds_exhausted.py:2182`
- `tests/test_agent_rounds_exhausted.py:2233`
- `tests/test_agent_rounds_exhausted.py:2273`
- `tests/test_agent_rounds_exhausted.py:2319`
- `tests/test_agent_rounds_exhausted.py:2371`
- `tests/test_agent_rounds_exhausted.py:2492`
- `tests/test_agent_rounds_exhausted.py:2542`
- `tests/test_agent_rounds_exhausted.py:2640`
- `tests/test_agent_rounds_exhausted.py:2737`
- `tests/test_agent_rounds_exhausted.py:2830`
- `tests/test_agent_rounds_exhausted.py:2950`
- `tests/test_agent_rounds_exhausted.py:3070`
- … +130 more (grep the name in repo)

## `_direct_candidate_request` — function, line 22672
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_direct_terminal_event` — function, line 22705
- **called from:**
- `src/agent_loop.py:22881`
- `src/agent_loop.py:22897`
- `src/agent_loop.py:22910`

## `_route_finetune_modes` — function, line 23595
- **called from:**
- `src/agent_loop.py:23740`
- `src/agent_loop.py:23862`
- `src/agent_loop.py:24747`

## `_route_relevant_tools` — function, line 23651
- **called from:**
- `src/agent_loop.py:23872`
- `src/agent_loop.py:24748`

## `_trim_route_request_messages` — function, line 24532
- **called from:**
- `src/agent_loop.py:25309`
- `src/agent_loop.py:26882`
- `src/agent_loop.py:26986`
- `src/agent_loop.py:27635`
- `src/agent_loop.py:28119`

## `_without_protection` — function, line 24535
- **called from:**
- `src/agent_loop.py:24575`
- `src/agent_loop.py:24677`
- `src/agent_loop.py:24684`

## `_build_route_request_state` — function (async), line 24686
- **called from:**
- `src/agent_loop.py:25291`
- `src/agent_loop.py:26871`
- `src/agent_loop.py:26976`
- `src/agent_loop.py:28112`

## `_is_direct_conversation_message` — function, line 25253
- **called from:**
- `src/agent_loop.py:25265`
- `src/agent_loop.py:25269`
- `src/agent_loop.py:25275`

## `_looks_like_unfinished_action_promise` — function, line 25677
- **called from:**
- `src/agent_loop.py:30463`
- `src/agent_loop.py:30570`
- `src/agent_loop.py:30621`
- `src/agent_loop.py:31254`

## `_filter_route_tool_schemas` — function, line 25718
- **called from:**
- `src/agent_loop.py:25788`
- `src/agent_loop.py:25811`
- `src/agent_loop.py:25901`
- `src/agent_loop.py:25909`

## `_tool_schemas_for_route` — function, line 25729
- **called from:**
- `src/agent_loop.py:26742`
- `src/agent_loop.py:26907`

## `_push_approved_progress` — function (async), line 25943
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_run_approved_tool` — function (async), line 25946
- **called from:**
- `src/agent_loop.py:25963`

## `_runtime_candidate` — function, line 26827
- **called from:**
- `src/agent_loop.py:26838`
- `src/agent_loop.py:26842`
- `src/agent_loop.py:26843`

## `_candidate_request` — function (async), line 26863
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_candidate_capability_recovery` — function (async), line 26960
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_apply_candidate_compaction` — function, line 27029
- **called from:**
- `src/agent_loop.py:28044`
- `src/agent_loop.py:28165`
- `src/agent_loop.py:28175`
- `src/agent_loop.py:28198`

## `_finalize_round_usage` — function, line 27063
- **called from:**
- `src/agent_loop.py:27147`
- `src/agent_loop.py:27282`
- `src/agent_loop.py:27601`
- `src/agent_loop.py:27618`
- `src/agent_loop.py:27775`
- `src/agent_loop.py:27791`
- `src/agent_loop.py:27807`
- `src/agent_loop.py:27953`
- `src/agent_loop.py:28349`

## `_push_progress` — function (async), line 33913
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_run_tool` — function (async), line 33916
- **called from:**
- `src/agent_loop.py:33970`

## `_calendar_time_label` — function, line 35427
- **called from:**
- `src/agent_loop.py:35460`
- `src/agent_loop.py:35467`
