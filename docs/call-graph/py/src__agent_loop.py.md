# `src/agent_loop.py` — definitions & call sites

642 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_local_media_discovery_call_allowed` — function, line 124
- **called from:**
- `src/agent_loop.py:33679`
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
- `src/agent_loop.py:32663`
- `tests/test_tool_event_call_ids.py:5`
- `tests/test_tool_event_call_ids.py:22`
- `tests/test_tool_event_call_ids.py:23`
- `tests/test_tool_event_call_ids.py:30`
- `tests/test_tool_event_call_ids.py:37`

## `_normalize_model_tool_surface` — function, line 184
- **called from:**
- `src/agent_loop.py:350`
- `src/agent_loop.py:398`
- `src/agent_loop.py:25773`
- `src/agent_loop.py:26802`
- `src/agent_loop.py:26831`

## `_route_thinking_policy` — function, line 189
- **called from:**
- `src/agent_loop.py:218`

## `_thinking_mode_for_route` — function, line 194
- **called from:**
- `src/agent_loop.py:22736`
- `src/agent_loop.py:25269`
- `tests/test_model_tool_modes.py:64`
- `tests/test_model_tool_modes.py:69`
- `tests/test_model_tool_modes.py:77`
- `tests/test_model_tool_modes.py:95`

## `_qwen_tool_router_output_budget` — function, line 228
- **called from:**
- `src/agent_loop.py:22033`
- `tests/test_minimal_native_tool_prompt.py:293`
- `tests/test_minimal_native_tool_prompt.py:294`

## `_allow_visual_tool_evidence_for_model` — function, line 238
- **called from:**
- `src/agent_loop.py:26420`
- `src/agent_loop.py:36901`
- `src/agent_loop.py:38111`
- `tests/test_minimal_native_tool_prompt.py:295`
- `tests/test_minimal_native_tool_prompt.py:298`
- `tests/test_minimal_native_tool_prompt.py:299`

## `_malformed_native_tool_recovery_instruction` — function, line 244
- **called from:**
- `tests/test_minimal_native_tool_prompt.py:302`

## `_looks_like_explicit_web_search_request` — function, line 257
- **called from:**
- `src/agent_loop.py:29379`
- `tests/test_minimal_native_tool_prompt.py:27`
- `tests/test_minimal_native_tool_prompt.py:34`

## `_repeated_artifact_mutation_can_finish` — function, line 284
- **called from:**
- `src/agent_loop.py:32596`
- `tests/test_minimal_native_tool_prompt.py:40`
- `tests/test_minimal_native_tool_prompt.py:44`
- `tests/test_minimal_native_tool_prompt.py:48`

## `_malformed_write_needs_body_handoff` — function, line 299
- **called from:**
- `src/agent_loop.py:28496`
- `tests/test_minimal_native_tool_prompt.py:55`
- `tests/test_minimal_native_tool_prompt.py:60`
- `tests/test_minimal_native_tool_prompt.py:65`

## `_post_finish_inspection_should_converge` — function, line 317
- **called from:**
- `src/agent_loop.py:36951`
- `tests/test_minimal_native_tool_prompt.py:81`
- `tests/test_minimal_native_tool_prompt.py:82`
- `tests/test_minimal_native_tool_prompt.py:85`

## `_parse_model_tool_modes` — function, line 338
- **called from:**
- `src/agent_loop.py:8819`
- `tests/test_model_tool_modes.py:28`

## `_model_id_tokens` — function, line 356
- **called from:**
- `src/agent_loop.py:375`
- `src/agent_loop.py:380`

## `_model_tool_mode_for_model` — function, line 361
- **called from:**
- `src/agent_loop.py:8820`

## `_apply_tool_surface_to_schemas` — function, line 394
- **called from:**
- `src/agent_loop.py:25843`
- `src/agent_loop.py:25914`
- `src/agent_loop.py:25948`
- `tests/test_model_tool_modes.py:50`
- `tests/test_model_tool_modes.py:58`

## `_contract_allows_early_completion` — function, line 407
- **called from:**
- `src/agent_loop.py:22038`
- `src/agent_loop.py:22118`
- `src/agent_loop.py:22220`
- `src/agent_loop.py:22328`
- `src/agent_loop.py:22504`
- `src/agent_loop.py:22545`
- `tests/test_contract_prompt_conversation.py:74`

## `_contract_prompt_domains` — function, line 418
- **called from:**
- `src/agent_loop.py:23408`
- `tests/test_contract_prompt_conversation.py:68`

## `_contract_allows_single_action_terminal` — function, line 428
- **called from:**
- `src/agent_loop.py:21751`
- `src/agent_loop.py:36711`
- `src/agent_loop.py:36750`
- `src/agent_loop.py:36761`
- `src/agent_loop.py:36772`
- `tests/test_contract_prompt_conversation.py:78`
- `tests/test_contract_prompt_conversation.py:79`
- `tests/test_contract_prompt_conversation.py:80`

## `_request_has_compound_actions` — function, line 433
- **called from:**
- `src/agent_loop.py:21752`
- `src/agent_loop.py:27342`
- `tests/test_tool_policy.py:1996`
- `tests/test_tool_policy.py:1999`
- `tests/test_tool_policy.py:2004`

## `_request_forbids_execution_retry` — function, line 460
- **called from:**
- `src/agent_loop.py:25629`
- `tests/test_contract_prompt_conversation.py:119`
- `tests/test_contract_prompt_conversation.py:123`

## `_contract_mutation_signature` — function, line 478
- **called from:**
- `src/agent_loop.py:32580`
- `src/agent_loop.py:33567`
- `src/agent_loop.py:34048`
- `tests/test_contract_prompt_conversation.py:86`
- `tests/test_contract_prompt_conversation.py:104`
- `tests/test_contract_prompt_conversation.py:109`

## `_has_accepted_contract_tool_call` — function, line 499
- **called from:**
- `src/agent_loop.py:29499`

## `_required_safe_read_operation` — function, line 506
- **called from:**
- `src/agent_loop.py:27345`
- `src/agent_loop.py:28588`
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
- `src/agent_loop.py:28599`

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
- `src/agent_loop.py:28602`
- `tests/test_required_read_operation.py:119`

## `_tool_rejection_reason` — function, line 604
- **called from:**
- `src/agent_loop.py:33837`
- `tests/test_runtime_behavior_regressions.py:204`

## `_canonical_native_tool_name_for_offered` — function, line 689
- **called from:**
- `src/agent_loop.py:15710`

## `_native_tool_name_was_accepted` — function, line 707
- **called from:**
- `src/agent_loop.py:28457`
- `tests/test_tool_resolution_audit_aliases.py:7`
- `tests/test_tool_resolution_audit_aliases.py:8`
- `tests/test_tool_resolution_audit_aliases.py:9`
- `tests/test_tool_resolution_audit_aliases.py:13`

## `_normalize_native_alias_arguments` — function, line 727
- **called from:**
- `src/agent_loop.py:15714`

## `_redirect_local_html_inspection_call` — function, line 748
- **called from:**
- `src/agent_loop.py:15719`

## `_drop_legacy_email_alias_schemas_when_mcp_available` — function, line 773
- **called from:**
- `src/agent_loop.py:25913`
- `src/agent_loop.py:25947`

## `_is_qwen38_tool_router` — function, line 878
- **called from:**
- `src/agent_loop.py:211`
- `src/agent_loop.py:241`
- `src/agent_loop.py:14752`
- `src/agent_loop.py:22020`
- `src/agent_loop.py:22714`
- `src/agent_loop.py:23636`
- `src/agent_loop.py:23697`
- `src/agent_loop.py:25097`
- `src/agent_loop.py:25265`
- `src/agent_loop.py:37832`
- `src/agent_loop.py:37855`
- `tests/test_minimal_native_tool_prompt.py:277`
- `tests/test_minimal_native_tool_prompt.py:278`
- `tests/test_minimal_native_tool_prompt.py:279`
- `tests/test_minimal_native_tool_prompt.py:280`

## `_explicitly_avoids_web_lookup` — function, line 889
- **called from:**
- `src/agent_loop.py:1186`
- `src/agent_loop.py:9395`
- `src/agent_loop.py:22002`

## `_looks_like_explicit_plan_request` — function, line 899
- **called from:**
- `src/agent_loop.py:21975`
- `src/agent_loop.py:21978`
- `tests/test_agent_rounds_exhausted.py:888`
- `tests/test_agent_rounds_exhausted.py:891`
- `tests/test_tool_policy.py:145`

## `_schema_map` — function, line 921
- **called from:**
- `src/agent_loop.py:8531`

## `_schema_usage_sketch` — function, line 932
- **called from:**
- `src/agent_loop.py:1004`

## `_tool_one_liner` — function, line 947
- **called from:**
- `src/agent_loop.py:8530`

## `_schema_one_liner` — function, line 996
- **called from:**
- `src/agent_loop.py:8534`

## `_looks_like_explicit_browser_interaction` — function, line 1019
- **called from:**
- `src/agent_loop.py:1280`
- `src/agent_loop.py:8107`
- `src/agent_loop.py:9121`
- `src/agent_loop.py:9409`
- `src/agent_loop.py:11253`
- `src/agent_loop.py:11335`
- `src/agent_loop.py:23187`
- `src/agent_loop.py:23331`
- `src/agent_loop.py:23478`
- `src/agent_loop.py:23547`
- `src/agent_loop.py:23719`
- `src/agent_loop.py:23735`
- `src/agent_loop.py:23818`
- `src/agent_loop.py:23971`
- `tests/test_private_browser_tool.py:478`
- `tests/test_private_browser_tool.py:481`
- `tests/test_private_browser_tool.py:484`
- `tests/test_private_browser_tool.py:487`
- `tests/test_tool_policy.py:110`
- `tests/test_tool_policy.py:961`

## `_parse_explicit_private_browser_inspection` — function, line 1051
- **called from:**
- `src/agent_loop.py:9408`
- `src/agent_loop.py:29023`
- `tests/test_tool_policy.py:64`
- `tests/test_tool_policy.py:72`
- `tests/test_tool_policy.py:83`
- `tests/test_tool_policy.py:98`
- `tests/test_tool_policy.py:127`

## `_looks_like_map_browser_request` — function, line 1116
- **called from:**
- `src/agent_loop.py:8108`
- `src/agent_loop.py:21999`
- `src/agent_loop.py:23188`
- `tests/test_tool_policy.py:1064`

## `_looks_like_youtube_tool_turn` — function, line 1138
- **called from:**
- `src/agent_loop.py:1278`
- `src/agent_loop.py:7639`
- `src/agent_loop.py:8103`
- `src/agent_loop.py:21998`
- `tests/test_redos_core_parsers.py:435`

## `_explicitly_named_personal_tools` — function, line 1173
- **called from:**
- `src/agent_loop.py:23920`
- `tests/test_explicit_personal_tool_routing.py:6`
- `tests/test_explicit_personal_tool_routing.py:13`
- `tests/test_explicit_personal_tool_routing.py:14`

## `_qwen38_router_tool_names` — function, line 1183
- **called from:**
- `src/agent_loop.py:23698`
- `src/agent_loop.py:23743`
- `src/agent_loop.py:24118`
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
- `src/agent_loop.py:29010`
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
- `src/agent_loop.py:27374`
- `src/agent_loop.py:29140`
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
- `src/agent_loop.py:4916`
- `src/agent_loop.py:29007`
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
- `src/agent_loop.py:29025`
- `tests/test_tool_policy.py:2305`
- `tests/test_tool_policy.py:2310`

## `_calendar_open_panel_snapshot_command` — function, line 1818
- **called from:**
- `src/agent_loop.py:35619`

## `_inherit_calendar_open_range_from_tool_events` — function, line 1871
- **called from:**
- `src/agent_loop.py:34563`
- `tests/test_minimal_native_tool_prompt.py:938`

## `_fabricated_calendar_event_anchor_without_tool` — function, line 1923
- **called from:**
- `src/agent_loop.py:31558`
- `tests/test_tool_policy.py:2463`
- `tests/test_tool_policy.py:2467`

## `_calendar_anchor_was_already_persisted` — function, line 1934
- **called from:**
- `src/agent_loop.py:31561`
- `tests/test_minimal_native_tool_prompt.py:1061`
- `tests/test_minimal_native_tool_prompt.py:1064`

## `_calendar_expected_mutation_actions` — function, line 1950
- **called from:**
- `src/agent_loop.py:31560`
- `src/agent_loop.py:31565`
- `src/agent_loop.py:32038`
- `tests/test_tool_policy.py:2473`

## `_has_successful_calendar_action_evidence` — function, line 1963
- **called from:**
- `src/agent_loop.py:31563`
- `src/agent_loop.py:32042`
- `tests/test_tool_policy.py:2475`
- `tests/test_tool_policy.py:2485`

## `_has_calendar_mutation_then_verification` — function, line 1991
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_state_manager_expected_action` — function, line 2015
- **called from:**
- `src/agent_loop.py:31472`
- `tests/test_state_manager_intent_boundaries.py:11`
- `tests/test_state_manager_intent_boundaries.py:17`
- `tests/test_state_manager_intent_boundaries.py:23`

## `_actions` — function, line 2045
- **called from:**
- `src/agent_loop.py:2065`
- `src/agent_loop.py:2080`

## `_has_successful_state_manager_evidence` — function, line 2125
- **called from:**
- `src/agent_loop.py:29522`
- `src/agent_loop.py:31514`

## `_tool_block_action` — function, line 2171
- **called from:**
- `src/agent_loop.py:2191`
- `src/agent_loop.py:29525`
- `src/agent_loop.py:29535`

## `_memory_search_precedes_unrequested_list` — function, line 2184
- **called from:**
- `src/agent_loop.py:30138`
- `tests/test_tui_round_cap.py:425`
- `tests/test_tui_round_cap.py:426`

## `_drop_rejected_round_response` — function, line 2197
- **called from:**
- `src/agent_loop.py:28722`
- `src/agent_loop.py:30589`
- `src/agent_loop.py:30742`
- `src/agent_loop.py:30788`
- `src/agent_loop.py:30809`
- `src/agent_loop.py:30837`
- `src/agent_loop.py:30890`
- `src/agent_loop.py:31019`
- `src/agent_loop.py:31069`
- `src/agent_loop.py:31171`
- `src/agent_loop.py:31441`
- `src/agent_loop.py:31610`
- `src/agent_loop.py:31738`
- `src/agent_loop.py:32053`
- `tests/test_tool_policy.py:2500`

## `_calendar_lookup_requires_fresh_tool` — function, line 2211
- **called from:**
- `src/agent_loop.py:31525`
- `tests/test_tool_policy.py:2010`
- `tests/test_tool_policy.py:2249`
- `tests/test_tool_policy.py:2254`
- `tests/test_tool_policy.py:2259`
- `tests/test_tui_round_cap.py:407`

## `_looks_like_agent_reasoning_preamble` — function, line 2259
- **called from:**
- `src/agent_loop.py:30662`
- `src/agent_loop.py:30814`
- `src/agent_loop.py:36372`
- `src/agent_loop.py:36719`
- `src/agent_loop.py:37816`
- `src/agent_loop.py:38324`
- `src/agent_loop.py:38419`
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
- `src/agent_loop.py:37958`
- `tests/test_redos_core_parsers.py:214`

## `_strip_trailing_answer_promise` — function, line 2362
- **called from:**
- `src/agent_loop.py:30784`
- `tests/test_tool_policy.py:2046`
- `tests/test_tool_policy.py:2053`

## `_parse_qwen_explicit_recurring_task_request` — function, line 2388
- **called from:**
- `src/agent_loop.py:29008`

## `_parse_explicit_task_state_request` — function, line 2470
- **called from:**
- `src/agent_loop.py:29009`
- `tests/test_tool_policy.py:2315`
- `tests/test_tool_policy.py:2324`

## `_hhmm` — function, line 2487
- **called from:**
- `src/agent_loop.py:2510`

## `_parse_explicit_memory_state_request` — function, line 2533
- **called from:**
- `src/agent_loop.py:29011`

## `_parse_explicit_memory_lookup_request` — function, line 2564
- **called from:**
- `src/agent_loop.py:22500`
- `src/agent_loop.py:29016`
- `tests/test_minimal_native_tool_prompt.py:438`
- `tests/test_tool_policy.py:223`
- `tests/test_tool_policy.py:2149`

## `_parse_qwen_explicit_note_delete` — function, line 2603
- **called from:**
- `src/agent_loop.py:25518`
- `src/agent_loop.py:26045`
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
- `src/agent_loop.py:4946`
- `src/agent_loop.py:5947`
- `src/agent_loop.py:11468`
- `src/agent_loop.py:11474`
- `tests/test_redos_core_parsers.py:630`

## `_parse_qwen_explicit_note_update` — function, line 2726
- **called from:**
- `src/agent_loop.py:25525`
- `src/agent_loop.py:26049`
- `src/agent_loop.py:26107`
- `src/agent_loop.py:26112`

## `_parse_qwen_explicit_note_search` — function, line 2743
- **called from:**
- `src/agent_loop.py:25520`

## `_parse_qwen_explicit_note_view` — function, line 2760
- **called from:**
- `src/agent_loop.py:25521`
- `tests/test_tui_round_cap.py:430`
- `tests/test_tui_round_cap.py:433`

## `_is_qwen_explicit_model_list_request` — function, line 2778
- **called from:**
- `src/agent_loop.py:2970`
- `src/agent_loop.py:29261`
- `tests/test_tool_policy.py:2787`
- `tests/test_tool_policy.py:2790`
- `tests/test_tool_policy.py:2793`
- `tests/test_tui_round_cap.py:934`
- `tests/test_tui_round_cap.py:936`

## `_is_qwen_explicit_endpoint_list_request` — function, line 2807
- **called from:**
- `src/agent_loop.py:2968`
- `src/agent_loop.py:29257`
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
- `src/agent_loop.py:29024`
- `tests/test_tool_policy.py:132`
- `tests/test_tool_policy.py:140`

## `_parse_qwen_explicit_admin_request` — function, line 2878
- **called from:**
- `src/agent_loop.py:27377`
- `src/agent_loop.py:29018`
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
- `src/agent_loop.py:11317`

## `_recent_session_id_for_title` — function, line 3020
- **called from:**
- `src/agent_loop.py:3149`
- `src/agent_loop.py:3207`

## `_recent_cookbook_session_id` — function, line 3044
- **called from:**
- `src/agent_loop.py:3091`

## `_parse_explicit_cookbook_task_action` — function, line 3079
- **called from:**
- `src/agent_loop.py:27359`
- `tests/test_tool_policy.py:2769`
- `tests/test_tool_policy.py:2775`
- `tests/test_tool_policy.py:3283`

## `_parse_qwen_explicit_session_action` — function, line 3108
- **called from:**
- `src/agent_loop.py:27356`
- `src/agent_loop.py:29022`
- `tests/test_tool_policy.py:2708`
- `tests/test_tool_policy.py:2721`
- `tests/test_tool_policy.py:2934`
- `tests/test_tool_policy.py:2945`
- `tests/test_tool_policy.py:2949`

## `_parse_qwen_explicit_session_create` — function, line 3155
- **called from:**
- `src/agent_loop.py:27357`
- `src/agent_loop.py:29019`
- `tests/test_tool_policy.py:2955`

## `_parse_qwen_explicit_session_send` — function, line 3191
- **called from:**
- `src/agent_loop.py:27358`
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
- `src/agent_loop.py:27146`
- `src/agent_loop.py:27375`
- `src/agent_loop.py:29020`
- `tests/test_tool_policy.py:2978`
- `tests/test_tool_policy.py:2984`

## `_parse_qwen_explicit_resolve_contact` — function, line 3267
- **called from:**
- `src/agent_loop.py:29152`
- `tests/test_tool_policy.py:2992`
- `tests/test_tool_policy.py:2996`

## `_has_successful_tool_evidence` — function, line 3287
- **called from:**
- `src/agent_loop.py:29505`
- `src/agent_loop.py:31197`
- `tests/test_tool_policy.py:3166`

## `_summary_for_preemptive_admin_session_tool` — function, line 3309
- **called from:**
- `src/agent_loop.py:27647`

## `_is_email_account_identity_request` — function, line 3364
- **called from:**
- `src/agent_loop.py:29056`
- `src/agent_loop.py:29191`
- `tests/test_tool_policy.py:2074`
- `tests/test_tool_policy.py:2075`
- `tests/test_tool_policy.py:2076`
- `tests/test_tool_policy.py:2077`
- `tests/test_tool_policy.py:2078`

## `_is_qwen_explicit_latest_email_request` — function, line 3392
- **called from:**
- `src/agent_loop.py:23238`
- `src/agent_loop.py:29250`
- `src/agent_loop.py:34887`
- `tests/test_tui_round_cap.py:941`
- `tests/test_tui_round_cap.py:943`

## `_is_explicit_latest_email_open_request` — function, line 3426
- **called from:**
- `src/agent_loop.py:23237`
- `src/agent_loop.py:29805`
- `src/agent_loop.py:34724`

## `_parse_qwen_explicit_email_search_request` — function, line 3452
- **called from:**
- `src/agent_loop.py:3571`
- `src/agent_loop.py:23240`
- `src/agent_loop.py:29151`
- `src/agent_loop.py:29792`
- `src/agent_loop.py:34723`

## `_parse_qwen_explicit_email_topic_bulk_action_request` — function, line 3488
- **called from:**
- `src/agent_loop.py:27339`
- `src/agent_loop.py:27348`
- `src/agent_loop.py:27504`
- `src/agent_loop.py:29105`
- `src/agent_loop.py:29148`
- `src/agent_loop.py:34686`
- `tests/test_agent_loop.py:110`

## `_parse_explicit_email_uid_action` — function, line 3522
- **called from:**
- `src/agent_loop.py:27360`
- `tests/test_tool_policy.py:2833`
- `tests/test_tool_policy.py:2843`
- `tests/test_tool_policy.py:2853`
- `tests/test_tool_policy.py:2859`
- `tests/test_tool_policy.py:2862`
- `tests/test_tool_policy.py:2868`

## `_parse_explicit_email_search_tool` — function, line 3570
- **called from:**
- `src/agent_loop.py:27373`
- `tests/test_tool_policy.py:2876`
- `tests/test_tool_policy.py:2887`

## `_parse_qwen_explicit_spam_scan_request` — function, line 3579
- **called from:**
- `src/agent_loop.py:23239`
- `src/agent_loop.py:29081`
- `src/agent_loop.py:29145`
- `src/agent_loop.py:29766`
- `tests/test_tool_policy.py:3411`
- `tests/test_tool_policy.py:3416`

## `_parse_qwen_explicit_unsubscribe_scan_request` — function, line 3602
- **called from:**
- `src/agent_loop.py:29075`
- `src/agent_loop.py:29143`
- `tests/test_tool_policy.py:3018`

## `_parse_qwen_explicit_unsubscribe_email_request` — function, line 3615
- **called from:**
- `src/agent_loop.py:29069`
- `src/agent_loop.py:29144`
- `tests/test_tool_policy.py:3025`
- `tests/test_tool_policy.py:3033`

## `_parse_qwen_explicit_download_attachment_request` — function, line 3633
- **called from:**
- `src/agent_loop.py:29063`
- `src/agent_loop.py:29142`
- `tests/test_tool_policy.py:3002`
- `tests/test_tool_policy.py:3009`

## `_parse_qwen_explicit_blocked_sender_list_request` — function, line 3654
- **called from:**
- `src/agent_loop.py:29149`

## `_parse_qwen_explicit_block_sender_request` — function, line 3667
- **called from:**
- `src/agent_loop.py:29093`
- `src/agent_loop.py:29146`
- `tests/test_tool_policy.py:3057`
- `tests/test_tool_policy.py:3065`

## `_parse_qwen_explicit_bulk_email_request` — function, line 3685
- **called from:**
- `src/agent_loop.py:29099`
- `src/agent_loop.py:29147`
- `tests/test_tool_policy.py:3038`
- `tests/test_tool_policy.py:3045`
- `tests/test_tool_policy.py:3052`

## `_parse_qwen_explicit_unblock_sender_request` — function, line 3716
- **called from:**
- `src/agent_loop.py:29150`

## `_email_relative_date_range` — function, line 3726
- **called from:**
- `src/agent_loop.py:3754`

## `_parse_qwen_explicit_email_date_list_request` — function, line 3748
- **called from:**
- `src/agent_loop.py:29244`
- `src/agent_loop.py:29779`

## `_looks_like_effectful_request` — function, line 3801
- **called from:**
- `src/agent_loop.py:3840`

## `_looks_like_tool_claim_narration` — function, line 3806
- **called from:**
- `src/agent_loop.py:31686`
- `src/agent_loop.py:38614`

## `_recent_user_request_is_effectful` — function, line 3815
- **called from:**
- `src/agent_loop.py:31685`
- `src/agent_loop.py:38613`

## `_looks_like_conclusion` — function, line 3868
- **called from:**
- `src/agent_loop.py:31689`

## `_tools_ran_in_history_since_last_user` — function, line 3884
- **called from:**
- `src/agent_loop.py:31690`

## `_qwen_no_tool_boundary_answer` — function, line 3901
- **called from:**
- `src/agent_loop.py:22325`
- `tests/test_tool_policy.py:2089`
- `tests/test_tool_policy.py:2092`
- `tests/test_tool_policy.py:2095`

## `_parse_qwen_explicit_calendar_delete` — function, line 4057
- **called from:**
- `src/agent_loop.py:25529`
- `src/agent_loop.py:33430`
- `tests/test_minimal_native_tool_prompt.py:1343`
- `tests/test_minimal_native_tool_prompt.py:1346`
- `tests/test_minimal_native_tool_prompt.py:1357`

## `_parse_qwen_explicit_calendar_move` — function, line 4091
- **called from:**
- `src/agent_loop.py:29154`
- `src/agent_loop.py:33366`

## `_parse_qwen_explicit_calendar_absence_verify` — function, line 4162
- **called from:**
- `src/agent_loop.py:25530`
- `tests/test_minimal_native_tool_prompt.py:1349`

## `_parse_qwen_explicit_memory_search` — function, line 4193
- **called from:**
- `src/agent_loop.py:25680`
- `tests/test_minimal_native_tool_prompt.py:1363`
- `tests/test_minimal_native_tool_prompt.py:1366`

## `_parse_qwen_explicit_memory_delete` — function, line 4209
- **called from:**
- `src/agent_loop.py:25681`
- `src/agent_loop.py:26056`
- `tests/test_minimal_native_tool_prompt.py:1371`

## `_qwen_memory_id_from_search_output` — function, line 4226
- **called from:**
- `src/agent_loop.py:26186`
- `src/agent_loop.py:36178`

## `_extract_memory_add_text_from_user` — function, line 4244
- **called from:**
- `src/agent_loop.py:29017`
- `src/agent_loop.py:33071`

## `_parse_qwen_explicit_document_request` — function, line 4263
- **called from:**
- `src/agent_loop.py:29141`
- `tests/test_minimal_native_tool_prompt.py:1377`
- `tests/test_minimal_native_tool_prompt.py:1383`
- `tests/test_tool_policy.py:2333`

## `_parse_qwen_document_absence_verify` — function, line 4295
- **called from:**
- `src/agent_loop.py:33180`

## `_parse_qwen_explicit_contact_request` — function, line 4320
- **called from:**
- `src/agent_loop.py:29153`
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
- `src/agent_loop.py:27672`
- `tests/test_model_request_snapshot.py:6`
- `tests/test_model_request_snapshot.py:8`

## `_model_request_snapshot` — function, line 4397
- **called from:**
- `src/agent_loop.py:27684`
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
- `src/agent_loop.py:14811`
- `src/agent_loop.py:14813`

## `_client_runtime_context_message` — function, line 4430
- **called from:**
- `src/agent_loop.py:14794`
- `tests/test_agent_runtime_context.py:653`
- `tests/test_native_terminal_context.py:53`

## `_backend_runtime_context_message` — function, line 4506
- **called from:**
- `src/agent_loop.py:14791`

## `_workspace_agents_context_message` — function, line 4529
- **called from:**
- `src/agent_loop.py:14797`

## `_expand_browser_mcp_tools` — function, line 4565
- **called from:**
- `src/agent_loop.py:23360`

## `_should_hide_raw_browser_mcp` — function, line 4598
- **called from:**
- `src/agent_loop.py:4578`
- `src/agent_loop.py:4621`
- `src/agent_loop.py:4638`

## `_with_raw_browser_mcp_hidden` — function, line 4606
- **called from:**
- `src/agent_loop.py:14868`

## `_filter_raw_browser_mcp_schemas` — function, line 4634
- **called from:**
- `src/agent_loop.py:14875`

## `_looks_like_notes_list_request` — function, line 4646
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_note_list_summary_from_tool_output` — function, line 4656
- **called from:**
- `src/agent_loop.py:13900`
- `src/agent_loop.py:35051`
- `src/agent_loop.py:38414`
- `src/clean_agent_preview.py:1045`
- `tests/test_minimal_native_tool_prompt.py:844`
- `tests/test_minimal_native_tool_prompt.py:864`
- `tests/test_minimal_native_tool_prompt.py:880`

## `_note_title_id_pairs_from_tool_output` — function, line 4714
- **called from:**
- `src/agent_loop.py:4759`
- `src/agent_loop.py:34986`
- `tests/test_tool_policy.py:2643`

## `add_pair` — function, line 4721
- **called from:**
- `src/agent_loop.py:4733`
- `src/agent_loop.py:4737`
- `src/agent_loop.py:6539`
- `src/agent_loop.py:6543`

## `_linkify_note_titles_from_tool_events` — function, line 4741
- **called from:**
- `src/agent_loop.py:38501`
- `tests/test_minimal_native_tool_prompt.py:852`

## `_notes_expected_actions` — function, line 4788
- **called from:**
- `src/agent_loop.py:5083`
- `src/agent_loop.py:30949`
- `src/agent_loop.py:31005`
- `src/agent_loop.py:31207`
- `src/agent_loop.py:31539`
- `tests/test_tool_policy.py:2523`
- `tests/test_tool_policy.py:2547`

## `_split_note_items` — function, line 4805
- **called from:**
- `src/agent_loop.py:4953`
- `tests/test_redos_core_parsers.py:341`

## `_clean_notes_search_query` — function, line 4813
- **called from:**
- `src/agent_loop.py:4980`
- `src/agent_loop.py:5021`
- `src/agent_loop.py:32948`

## `_notes_general_definition_answer` — function, line 4821
- **called from:**
- `src/agent_loop.py:4923`
- `src/agent_loop.py:30880`

## `_is_personal_tool_definition_turn` — function, line 4856
- **called from:**
- `src/agent_loop.py:2568`
- `src/agent_loop.py:5908`
- `src/agent_loop.py:22491`
- `tests/test_tool_policy.py:2147`

## `_remaining_checklist_name` — function, line 4873
- **called from:**
- `src/agent_loop.py:4978`
- `tests/test_redos_core_parsers.py:636`

## `_inject_datetime_tool_call` — function, line 4895
- **called from:**
- `src/agent_loop.py:16387`

## `_parse_simple_notes_tool_request` — function, line 4909
- **called from:**
- `src/agent_loop.py:30878`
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

## `_notes_body_requested` — function, line 5045
- **called from:**
- `src/agent_loop.py:30969`
- `src/agent_loop.py:34983`
- `src/agent_loop.py:35069`

## `_notes_request_requires_fresh_tool` — function, line 5054
- **called from:**
- `src/agent_loop.py:30996`
- `src/agent_loop.py:31204`
- `src/agent_loop.py:31537`
- `tests/test_tool_policy.py:2506`
- `tests/test_tool_policy.py:2511`
- `tests/test_tool_policy.py:2516`
- `tests/test_tool_policy.py:3079`
- `tests/test_tool_policy.py:3138`

## `_has_successful_notes_action_evidence` — function, line 5086
- **called from:**
- `src/agent_loop.py:31003`
- `src/agent_loop.py:31205`
- `src/agent_loop.py:31537`
- `tests/test_tool_policy.py:2525`
- `tests/test_tool_policy.py:2535`
- `tests/test_tool_policy.py:2550`

## `_memory_list_summary_from_tool_output` — function, line 5124
- **called from:**
- `src/agent_loop.py:13908`
- `src/agent_loop.py:26248`
- `src/agent_loop.py:34229`
- `src/agent_loop.py:38432`
- `src/clean_agent_preview.py:1214`
- `tests/test_agent_search_dedupe.py:58`
- `tests/test_agent_search_dedupe.py:70`
- `tests/test_minimal_native_tool_prompt.py:703`
- `tests/test_skill_deeplink_static.py:62`

## `_document_list_summary_from_tool_output` — function, line 5191
- **called from:**
- `src/agent_loop.py:13914`
- `src/agent_loop.py:34270`
- `src/agent_loop.py:38455`
- `src/clean_agent_preview.py:1078`
- `tests/test_minimal_native_tool_prompt.py:632`
- `tests/test_minimal_native_tool_prompt.py:642`
- `tests/test_minimal_native_tool_prompt.py:643`

## `_document_read_summary_from_tool_output` — function, line 5230
- **called from:**
- `src/agent_loop.py:13916`
- `src/agent_loop.py:38462`
- `tests/test_minimal_native_tool_prompt.py:765`

## `_document_detail_requested` — function, line 5238
- **called from:**
- `src/agent_loop.py:34253`
- `tests/test_minimal_native_tool_prompt.py:754`
- `tests/test_minimal_native_tool_prompt.py:757`

## `_single_document_id_from_tool_output` — function, line 5251
- **called from:**
- `src/agent_loop.py:34254`
- `tests/test_minimal_native_tool_prompt.py:763`
- `tests/test_minimal_native_tool_prompt.py:764`

## `_session_link_from_row` — function, line 5262
- **called from:**
- `src/agent_loop.py:5311`
- `tests/test_redos_core_parsers.py:147`

## `_session_list_summary_from_tool_output` — function, line 5294
- **called from:**
- `src/agent_loop.py:3339`
- `src/agent_loop.py:13932`
- `tests/test_agent_search_dedupe.py:77`
- `tests/test_minimal_native_tool_prompt.py:673`
- `tests/test_redos_core_parsers.py:160`

## `_registry_list_summary_from_tool_output` — function, line 5331
- **called from:**
- `src/agent_loop.py:13910`
- `src/agent_loop.py:13936`
- `tests/test_minimal_native_tool_prompt.py:696`

## `_research_listing_row` — function, line 5350
- **called from:**
- `src/agent_loop.py:5384`
- `tests/test_redos_core_parsers.py:532`

## `_research_list_summary_from_tool_output` — function, line 5372
- **called from:**
- `src/agent_loop.py:13934`
- `tests/test_minimal_native_tool_prompt.py:656`

## `_skill_listing_row` — function, line 5404
- **called from:**
- `src/agent_loop.py:5473`
- `tests/test_redos_core_parsers.py:534`

## `_skills_list_summary_from_tool_output` — function, line 5452
- **called from:**
- `src/agent_loop.py:13940`
- `src/agent_loop.py:36239`
- `src/agent_loop.py:38439`
- `tests/test_minimal_native_tool_prompt.py:603`
- `tests/test_skill_deeplink_static.py:43`

## `_calendar_detail_requested` — function, line 5514
- **called from:**
- `src/agent_loop.py:27311`
- `src/agent_loop.py:35179`
- `src/agent_loop.py:38423`
- `tests/test_minimal_native_tool_prompt.py:784`

## `_calendar_listing_row` — function, line 5527
- **called from:**
- `src/agent_loop.py:5619`
- `tests/test_redos_core_parsers.py:536`

## `_calendar_list_summary_from_tool_output` — function, line 5566
- **called from:**
- `src/agent_loop.py:13904`
- `src/agent_loop.py:27309`
- `src/agent_loop.py:35185`
- `src/agent_loop.py:38421`
- `src/clean_agent_preview.py:1032`
- `tests/test_minimal_native_tool_prompt.py:785`
- `tests/test_minimal_native_tool_prompt.py:786`
- `tests/test_minimal_native_tool_prompt.py:806`

## `format_when` — function, line 5584
- **called from:**
- `src/agent_loop.py:5631`

## `time_label` — function, line 5607
- **called from:**
- `src/agent_loop.py:5612`
- `src/agent_loop.py:5612`
- `src/agent_loop.py:5614`
- `src/agent_loop.py:5614`

## `_ordinal_weekday_monthly_rrule_from_text` — function, line 5683
- **called from:**
- `src/agent_loop.py:1591`
- `src/agent_loop.py:5728`

## `_ambiguous_ordinal_weekday_of_week` — function, line 5700
- **called from:**
- `src/agent_loop.py:5738`

## `_normalize_calendar_ordinal_weekday_rrule` — function, line 5715
- **called from:**
- `src/agent_loop.py:33538`
- `tests/test_minimal_native_tool_prompt.py:1075`
- `tests/test_minimal_native_tool_prompt.py:1091`
- `tests/test_minimal_native_tool_prompt.py:1103`

## `_calendar_ordinal_week_ask_user_block` — function, line 5737
- **called from:**
- `src/agent_loop.py:33380`
- `tests/test_minimal_native_tool_prompt.py:1087`

## `_normalize_calendar_list_range_args` — function, line 5756
- **called from:**
- `src/agent_loop.py:33528`
- `tests/test_minimal_native_tool_prompt.py:1000`
- `tests/test_minimal_native_tool_prompt.py:1016`

## `_week_bounds` — function, line 5784
- **called from:**
- `src/agent_loop.py:5802`
- `src/agent_loop.py:5804`

## `_day_bounds` — function, line 5788
- **called from:**
- `src/agent_loop.py:5806`
- `src/agent_loop.py:5808`

## `_calendar_bounds_for_prompt` — function, line 5843
- **called from:**
- `src/agent_loop.py:5823`
- `src/agent_loop.py:5935`
- `tests/test_tool_policy.py:2141`
- `tests/test_tui_round_cap.py:367`

## `_parse_simple_calendar_tool_request` — function, line 5890
- **called from:**
- `src/agent_loop.py:29155`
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

## `_parse_ambiguous_calendar_date_ask_user` — function, line 5964
- **called from:**
- `src/agent_loop.py:27148`
- `src/agent_loop.py:29160`
- `tests/test_calendar_ordinal_date_guard.py:10`
- `tests/test_calendar_ordinal_date_guard.py:16`
- `tests/test_tool_policy.py:2210`

## `_normalize_calendar_create_relative_args` — function, line 6015
- **called from:**
- `src/agent_loop.py:33533`
- `tests/test_minimal_native_tool_prompt.py:1038`
- `tests/test_minimal_native_tool_prompt.py:1123`

## `_strip_iso_timezone` — function, line 6051
- **called from:**
- `src/agent_loop.py:6076`
- `src/agent_loop.py:6085`

## `_parse_iso` — function, line 6120
- **called from:**
- `src/agent_loop.py:6131`
- `src/agent_loop.py:6147`

## `_recover_manage_email_tool_block` — function, line 6162
- **called from:**
- `src/agent_loop.py:15751`
- `src/agent_loop.py:15759`
- `src/agent_loop.py:15848`

## `_collapse_repeated_email_singletons` — function, line 6227
- **called from:**
- `src/agent_loop.py:15778`
- `src/agent_loop.py:15863`

## `_email_list_summary_from_tool_output` — function, line 6284
- **called from:**
- `src/agent_loop.py:13950`
- `src/agent_loop.py:13959`
- `src/agent_loop.py:38467`
- `tests/test_native_tool_result_threading.py:21`

## `_single_email_uid_from_tool_output` — function, line 6391
- **called from:**
- `src/agent_loop.py:34714`

## `_visible_response_text` — function, line 6403
- **called from:**
- `src/agent_loop.py:2261`
- `src/agent_loop.py:17281`
- `src/agent_loop.py:17328`
- `src/agent_loop.py:29598`
- `src/agent_loop.py:29650`
- `src/agent_loop.py:29705`
- `src/agent_loop.py:29746`
- `src/agent_loop.py:29764`
- `src/agent_loop.py:29777`
- `src/agent_loop.py:29790`
- `src/agent_loop.py:29803`
- `src/agent_loop.py:30657`
- `src/agent_loop.py:30779`
- `src/agent_loop.py:37797`
- `src/agent_loop.py:37878`
- `src/agent_loop.py:37956`
- `src/agent_loop.py:38163`
- `src/agent_loop.py:38281`
- `src/agent_loop.py:38323`
- `src/agent_loop.py:38378`
- `src/agent_loop.py:38412`
- `src/agent_loop.py:38419`
- `src/agent_loop.py:38430`
- `src/agent_loop.py:38437`
- `src/agent_loop.py:38444`
- `src/agent_loop.py:38453`
- `src/agent_loop.py:38460`
- `src/agent_loop.py:38472`
- `src/agent_loop.py:38478`
- `src/agent_loop.py:38486`
- `src/agent_loop.py:38508`
- `tests/test_minimal_native_tool_prompt.py:432`

## `_format_email_summary_item` — function, line 6417
- **called from:**
- `src/agent_loop.py:6369`
- `src/agent_loop.py:6382`

## `_email_subject_uid_pairs_from_tool_output` — function, line 6438
- **called from:**
- `src/agent_loop.py:6492`

## `flush_current` — function, line 6446
- **called from:**
- `src/agent_loop.py:6458`
- `src/agent_loop.py:6463`
- `src/agent_loop.py:6470`

## `_linkify_email_titles_from_tool_events` — function, line 6474
- **called from:**
- `src/agent_loop.py:38502`

## `_calendar_title_uid_pairs_from_tool_event` — function, line 6522
- **called from:**
- `src/agent_loop.py:6548`
- `src/agent_loop.py:6567`

## `add_pair` — function, line 6526
- **called from:**
- `src/agent_loop.py:4733`
- `src/agent_loop.py:4737`
- `src/agent_loop.py:6539`
- `src/agent_loop.py:6543`

## `_single_calendar_uid_from_tool_event` — function, line 6547
- **called from:**
- `src/agent_loop.py:35599`

## `_linkify_calendar_titles_from_tool_events` — function, line 6556
- **called from:**
- `src/agent_loop.py:38503`
- `tests/test_minimal_native_tool_prompt.py:819`

## `_has_successful_calendar_list_evidence` — function, line 6595
- **called from:**
- `src/agent_loop.py:31191`
- `src/agent_loop.py:31531`

## `_has_successful_calendar_tool_evidence` — function, line 6620
- **called from:**
- `src/agent_loop.py:1970`

## `_friendly_email_date` — function, line 6632
- **called from:**
- `src/agent_loop.py:6696`

## `_strip_terminal_delimited_value` — function, line 6647
- **called from:**
- `src/agent_loop.py:6673`
- `src/agent_loop.py:6674`
- `src/agent_loop.py:6682`

## `_email_sender_name` — function, line 6669
- **called from:**
- `src/agent_loop.py:6693`
- `tests/test_redos_core_parsers.py:350`

## `_email_account_label` — function, line 6678
- **called from:**
- `src/agent_loop.py:6699`
- `tests/test_redos_core_parsers.py:351`

## `_format_email_attachment_summary_item` — function, line 6685
- **called from:**
- `src/agent_loop.py:6375`

## `_email_attachment_list_requested` — function, line 6713
- **called from:**
- `src/agent_loop.py:13952`
- `src/agent_loop.py:13961`
- `src/agent_loop.py:38469`

## `_email_read_summary_from_tool_output` — function, line 6718
- **called from:**
- `src/agent_loop.py:6842`
- `src/agent_loop.py:13966`
- `src/agent_loop.py:34817`
- `src/agent_loop.py:38480`

## `_email_attachment_summary_from_tool_output` — function, line 6788
- **called from:**
- `src/agent_loop.py:6963`
- `src/agent_loop.py:13968`
- `src/agent_loop.py:38485`

## `_email_read_summaries_from_tool_events` — function, line 6835
- **called from:**
- `src/agent_loop.py:38259`

## `_strip_horizontal_space_before_lf` — function, line 6848
- **called from:**
- `src/agent_loop.py:6875`
- `tests/test_redos_core_parsers.py:358`

## `_email_read_evidence_from_tool_output` — function, line 6863
- **called from:**
- `src/agent_loop.py:38205`
- `tests/test_email_fact_lookup_completion.py:72`

## `_is_terse_email_lookup_followup` — function, line 6882
- **called from:**
- `src/agent_loop.py:6895`
- `src/agent_loop.py:6904`
- `tests/test_redos_core_parsers.py:550`

## `_email_lookup_request_from_messages` — function, line 6892
- **called from:**
- `src/agent_loop.py:38191`
- `tests/test_email_fact_lookup_completion.py:37`

## `_email_fact_lookup_requested` — function, line 6909
- **called from:**
- `src/agent_loop.py:6947`
- `tests/test_email_fact_lookup_completion.py:43`
- `tests/test_email_fact_lookup_completion.py:44`
- `tests/test_email_fact_lookup_completion.py:45`
- `tests/test_email_fact_lookup_completion.py:46`

## `_email_lookup_needs_post_synthesis` — function, line 6942
- **called from:**
- `src/agent_loop.py:38198`
- `tests/test_email_fact_lookup_completion.py:55`
- `tests/test_email_fact_lookup_completion.py:58`

## `_email_attachment_summaries_from_tool_events` — function, line 6956
- **called from:**
- `src/agent_loop.py:38260`

## `_email_compact_summary_from_read_summaries` — function, line 6969
- **called from:**
- `src/agent_loop.py:38372`

## `_email_summary_requested` — function, line 7030
- **called from:**
- `src/agent_loop.py:7042`
- `src/agent_loop.py:35286`
- `src/agent_loop.py:38371`

## `_email_count_requested` — function, line 7034
- **called from:**
- `src/agent_loop.py:7042`
- `src/agent_loop.py:13942`
- `src/agent_loop.py:35286`

## `_email_direct_listing_requested` — function, line 7038
- **called from:**
- `src/agent_loop.py:13948`
- `src/agent_loop.py:13957`

## `_email_urgent_summary_from_read_summaries` — function, line 7054
- **called from:**
- `src/agent_loop.py:38368`

## `_email_accounts_summary_from_tool_output` — function, line 7117
- **called from:**
- `src/agent_loop.py:13964`

## `_web_fetch_summary_from_tool_output` — function, line 7153
- **called from:**
- `src/agent_loop.py:13978`

## `_load_mcp_disabled_map` — function, line 7182
- **called from:**
- `routes/chat_routes.py:3857`
- `src/agent_loop.py:21449`
- `src/agent_loop.py:22633`
- `src/agent_loop.py:24866`

## `_mentions_workspace_script` — function, line 7523
- **called from:**
- `src/agent_loop.py:7618`
- `src/agent_loop.py:7961`
- `src/agent_loop.py:24382`
- `tests/test_redos_core_parsers.py:258`

## `_mentions_pdf_url` — function, line 7532
- **called from:**
- `routes/chat_routes.py:359`
- `src/agent_loop.py:7636`
- `tests/test_redos_core_parsers.py:259`
- `tests/test_redos_residual_python.py:121`

## `_blocked_network_recovery_tools` — function, line 7538
- **called from:**
- `src/agent_loop.py:24938`
- `src/agent_loop.py:26747`
- `tests/test_network_guard_recovery_routing.py:17`
- `tests/test_network_guard_recovery_routing.py:40`
- `tests/test_network_guard_recovery_routing.py:57`
- `tests/test_network_guard_recovery_routing.py:93`
- `tests/test_network_guard_recovery_routing.py:99`

## `_compact_native_route_tools` — function, line 7581
- **called from:**
- `src/agent_loop.py:24839`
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

## `_compact_native_artifact_tools` — function, line 7910
- **called from:**
- `src/agent_loop.py:8034`
- `src/agent_loop.py:24951`
- `src/agent_loop.py:26807`
- `tests/test_tool_routing_audit.py:97`
- `tests/test_workspace_artifact_tool_floor.py:768`
- `tests/test_workspace_artifact_tool_floor.py:792`
- `tests/test_workspace_artifact_tool_floor.py:808`
- `tests/test_workspace_artifact_tool_floor.py:821`

## `_compact_native_media_analysis_tools` — function, line 7980
- **called from:**
- `src/agent_loop.py:24958`
- `tests/test_tool_policy.py:3451`
- `tests/test_tool_policy.py:3464`

## `_compact_native_artifact_schemas` — function, line 8014
- **called from:**
- `src/agent_loop.py:25920`
- `tests/test_tool_policy.py:3499`
- `tests/test_tool_policy.py:3559`

## `_specialize_inspect_media_schema` — function, line 8053
- **called from:**
- `src/agent_loop.py:8045`
- `tests/test_tool_policy.py:3525`

## `_web_only_route_tools` — function, line 8101
- **called from:**
- `src/agent_loop.py:23957`
- `src/agent_loop.py:26674`

## `_workspace_tools_disabled_for_owner` — function, line 8145
- **called from:**
- `routes/chat_routes.py:3848`
- `src/agent_loop.py:8163`
- `src/agent_loop.py:8179`

## `_workspace_tools_disabled_for_request` — function, line 8153
- **called from:**
- `src/agent_loop.py:21782`
- `tests/test_tool_policy.py:190`
- `tests/test_tool_policy.py:193`
- `tests/test_tool_policy.py:197`

## `_strip_workspace_tools_for_sft` — function, line 8166
- **called from:**
- `src/agent_loop.py:23630`
- `src/agent_loop.py:23771`
- `src/agent_loop.py:23892`
- `src/agent_loop.py:23913`
- `tests/test_core_agent_tool_floor.py:44`
- `tests/test_tool_policy.py:182`
- `tests/test_workspace_artifact_tool_floor.py:338`

## `_domain_rules_for_tools` — function, line 8185
- **called from:**
- `src/agent_loop.py:8545`
- `tests/test_api_call_integration_routing.py:69`
- `tests/test_tool_rag_contacts_domain.py:63`

## `get_builtin_overrides` — function, line 8471
- **called from:**
- `routes/skills_routes.py:380`
- `routes/skills_routes.py:412`
- `scripts/dump_agent_prompt.py:500`
- `src/agent_loop.py:8487`
- `src/agent_loop.py:14834`
- `src/agent_loop.py:23039`

## `_section_text` — function, line 8484
- **called from:**
- `src/agent_loop.py:8530`

## `_compact_tool_line` — function, line 8492
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_assemble_prompt` — function, line 8516
- **called from:**
- `src/agent_loop.py:8550`
- `src/agent_loop.py:15612`
- `src/agent_loop.py:15622`
- `src/agent_loop.py:15626`
- `tests/test_spawn_agent.py:60`
- `tests/test_spawn_agent.py:64`
- `tests/test_tool_policy.py:201`

## `_native_tool_route_key` — function, line 8594
- **called from:**
- `src/agent_loop.py:8599`
- `src/agent_loop.py:8610`

## `_native_tools_temporarily_disabled` — function, line 8598
- **called from:**
- `src/agent_loop.py:24814`

## `_disable_native_tools_temporarily` — function, line 8609
- **called from:**
- `src/agent_loop.py:27012`

## `_is_ollama_openai_compat_url` — function, line 8613
- **called from:**
- `scripts/dump_agent_prompt.py:90`
- `scripts/dump_agent_prompt.py:329`
- `src/agent_loop.py:8746`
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

## `_is_local_openai_compat_url` — function, line 8628
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_endpoint_lookup_keys` — function, line 8650
- **called from:**
- `scripts/dump_agent_prompt.py:77`
- `src/agent_loop.py:8696`
- `src/agent_loop.py:8788`
- `tests/test_tool_support_heuristic.py:171`
- `tests/test_tool_support_heuristic.py:177`

## `add` — function, line 8655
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

## `_agent_route_tool_mode` — function, line 8674
- **called from:**
- `routes/chat_helpers.py:1520`
- `src/agent_loop.py:24789`
- `tests/test_model_tool_modes.py:118`
- `tests/test_model_tool_modes.py:121`
- `tests/test_tool_support_heuristic.py:224`
- `tests/test_tool_support_heuristic.py:229`

## `_configured_model_tool_surface_raw` — function, line 8761
- **called from:**
- `routes/chat_routes.py:3805`
- `src/agent_loop.py:8860`
- `src/agent_loop.py:21555`
- `src/agent_loop.py:21582`
- `src/agent_loop.py:21685`
- `src/agent_loop.py:21703`
- `src/agent_loop.py:24805`
- `src/clean_agent_preview.py:1458`
- `src/clean_agent_preview.py:1479`
- `src/clean_agent_preview.py:1526`
- `src/clean_agent_preview.py:1565`

## `_configured_model_tool_surface` — function, line 8851
- **called from:**
- `routes/chat_routes.py:3163`
- `src/agent_loop.py:24795`
- `tests/test_model_tool_modes.py:92`

## `_detect_admin_intent` — function, line 8863
- **called from:**
- `src/agent_loop.py:21966`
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

## `_extract_last_user_message` — function, line 8875
- **called from:**
- `src/agent_loop.py:8904`
- `src/agent_loop.py:10438`
- `src/agent_loop.py:11860`
- `src/agent_loop.py:13509`
- `src/agent_loop.py:13661`
- `src/agent_loop.py:13718`
- `src/agent_loop.py:14753`
- `src/agent_loop.py:15216`
- `src/agent_loop.py:15258`
- `src/agent_loop.py:21562`
- `src/agent_loop.py:21589`
- `src/agent_loop.py:21752`
- `src/agent_loop.py:21967`
- `src/agent_loop.py:32658`

## `_completion_verifier_request` — function, line 8889
- **called from:**
- `src/agent_loop.py:25398`
- `tests/test_completion_verifier_request.py:10`
- `tests/test_completion_verifier_request.py:19`

## `_message_content_text` — function, line 8907
- **called from:**
- `src/agent_loop.py:17749`
- `src/agent_loop.py:17777`
- `src/agent_loop.py:17915`
- `src/agent_loop.py:17939`
- `src/agent_loop.py:17962`
- `src/agent_loop.py:17998`
- `src/agent_loop.py:18097`
- `src/agent_loop.py:18182`
- `src/agent_loop.py:24663`
- `src/agent_loop.py:24743`
- `src/agent_loop.py:25061`

## `_user_turn_count` — function, line 8918
- **called from:**
- `src/agent_loop.py:22451`
- `tests/test_minimal_native_tool_prompt.py:425`

## `_insert_before_latest_user` — function, line 8935
- **called from:**
- `src/agent_loop.py:21963`
- `tests/test_agent_loop.py:169`
- `tests/test_agent_loop.py:188`

## `_uploaded_files_context_message` — function, line 8946
- **called from:**
- `src/agent_loop.py:21961`
- `tests/test_uploaded_file_read_routing.py:54`

## `_uploaded_file_read_only_turn` — function, line 8998
- **called from:**
- `src/agent_loop.py:21968`
- `tests/test_uploaded_file_read_routing.py:26`
- `tests/test_uploaded_file_read_routing.py:30`
- `tests/test_uploaded_file_read_routing.py:37`
- `tests/test_uploaded_file_read_routing.py:43`
- `tests/test_uploaded_file_read_routing.py:47`

## `_looks_like_workspace_coding_request` — function, line 9104
- **called from:**
- `routes/chat_routes.py:1209`
- `src/agent_loop.py:9260`
- `src/agent_loop.py:9309`
- `src/agent_loop.py:9447`
- `src/agent_loop.py:9618`
- `src/agent_loop.py:9756`
- `src/agent_loop.py:9865`
- `src/agent_loop.py:9868`
- `src/agent_loop.py:9891`
- `src/agent_loop.py:9893`
- `src/agent_loop.py:10125`
- `src/agent_loop.py:11218`
- `src/agent_loop.py:16787`
- `src/agent_loop.py:23208`
- `src/agent_loop.py:25661`
- `src/agent_loop.py:31223`
- `tests/test_tui_round_cap.py:519`

## `_looks_like_actionable_user_request` — function, line 9140
- **called from:**
- `src/agent_loop.py:31551`
- `tests/test_agent_rounds_exhausted.py:875`
- `tests/test_agent_rounds_exhausted.py:878`
- `tests/test_agent_rounds_exhausted.py:881`

## `_looks_like_unattended_clarification` — function, line 9151
- **called from:**
- `src/agent_loop.py:31428`
- `tests/test_failed_tool_completion_preamble.py:180`
- `tests/test_failed_tool_completion_preamble.py:181`
- `tests/test_failed_tool_completion_preamble.py:193`
- `tests/test_runtime_behavior_regressions.py:181`
- `tests/test_runtime_behavior_regressions.py:193`

## `_tui_read_only_inspection_turn` — function, line 9171
- **called from:**
- `src/agent_loop.py:24025`
- `tests/test_agent_rounds_exhausted.py:1425`
- `tests/test_agent_rounds_exhausted.py:1428`
- `tests/test_agent_rounds_exhausted.py:1431`

## `_looks_like_local_computer_request` — function, line 9198
- **called from:**
- `src/agent_loop.py:9297`
- `src/agent_loop.py:9593`
- `src/agent_loop.py:9675`
- `src/agent_loop.py:9716`
- `src/agent_loop.py:23211`
- `tests/test_tui_round_cap.py:196`

## `_is_explicit_local_network_request` — function, line 9209
- **called from:**
- `src/agent_loop.py:9419`
- `src/agent_loop.py:9576`
- `src/agent_loop.py:9589`
- `src/agent_loop.py:29280`
- `tests/test_client_tool_routing.py:60`
- `tests/test_client_tool_routing.py:63`
- `tests/test_client_tool_routing.py:66`

## `_looks_like_explicit_tui_personal_domain_request` — function, line 9253
- **called from:**
- `src/agent_loop.py:9573`
- `src/agent_loop.py:9586`
- `src/agent_loop.py:9752`
- `src/agent_loop.py:11224`
- `tests/test_tui_round_cap.py:852`
- `tests/test_tui_round_cap.py:868`
- `tests/test_tui_round_cap.py:878`
- `tests/test_tui_round_cap.py:897`
- `tests/test_tui_round_cap.py:907`
- `tests/test_tui_round_cap.py:958`

## `_looks_like_explicit_tui_app_or_external_request` — function, line 9263
- **called from:**
- `src/agent_loop.py:9575`
- `src/agent_loop.py:9588`
- `src/agent_loop.py:23212`
- `tests/test_tui_round_cap.py:788`
- `tests/test_tui_round_cap.py:920`
- `tests/test_tui_round_cap.py:948`

## `_is_host_bridge_failure_result` — function, line 9312
- **called from:**
- `src/agent_loop.py:26288`
- `src/agent_loop.py:34359`
- `tests/test_host_shell_polling.py:73`
- `tests/test_host_shell_polling.py:76`
- `tests/test_tui_round_cap.py:58`

## `_normalize_incomplete_shell_artifact_result` — function, line 9339
- **called from:**
- `src/agent_loop.py:34041`
- `tests/test_core_agent_tool_floor.py:69`
- `tests/test_core_agent_tool_floor.py:85`
- `tests/test_core_agent_tool_floor.py:88`

## `_host_bridge_failure_response` — function, line 9366
- **called from:**
- `src/agent_loop.py:26293`
- `src/agent_loop.py:26653`
- `src/agent_loop.py:30629`
- `tests/test_host_shell_polling.py:82`

## `_web_search_unavailable_for_turn` — function, line 9374
- **called from:**
- `src/agent_loop.py:23536`
- `tests/test_tool_policy.py:104`
- `tests/test_tool_policy.py:111`
- `tests/test_tool_policy.py:116`
- `tests/test_tui_round_cap.py:813`
- `tests/test_tui_round_cap.py:820`
- `tests/test_tui_round_cap.py:830`

## `_streamed_tool_markup_complete` — function, line 9450
- **called from:**
- `src/agent_loop.py:28305`
- `tests/test_streamed_tool_markup.py:11`
- `tests/test_streamed_tool_markup.py:12`

## `_streamed_tool_markup_starts` — function, line 9462
- **called from:**
- `src/agent_loop.py:9483`
- `src/agent_loop.py:28303`
- `src/agent_loop.py:28306`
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

## `_strip_incomplete_tool_markup_tail` — function, line 9478
- **called from:**
- `src/agent_loop.py:6413`
- `tests/test_streamed_tool_markup.py:29`

## `_tui_runtime_prefers_host_workspace` — function, line 9488
- **called from:**
- `src/agent_loop.py:9419`
- `src/agent_loop.py:9644`
- `src/agent_loop.py:14546`

## `_tui_host_bridge_is_usable` — function, line 9542
- **called from:**
- `src/agent_loop.py:9657`
- `src/agent_loop.py:15208`
- `src/agent_loop.py:21826`

## `_tui_turn_targets_local_workspace` — function, line 9559
- **called from:**
- `src/agent_loop.py:9421`
- `src/agent_loop.py:9644`
- `src/agent_loop.py:9724`
- `tests/test_agent_runtime_context.py:589`

## `_tui_local_workspace_turn` — function, line 9637
- **called from:**
- `src/agent_loop.py:9774`
- `src/agent_loop.py:24013`
- `src/agent_loop.py:24020`
- `src/agent_loop.py:25221`
- `src/agent_loop.py:25231`
- `src/agent_loop.py:25774`
- `src/agent_loop.py:29262`
- `src/agent_loop.py:29374`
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

## `_tui_local_no_web_recovery_turn` — function, line 9651
- **called from:**
- `src/agent_loop.py:28399`
- `src/agent_loop.py:29822`

## `_tui_local_no_web_request_turn` — function, line 9679
- **called from:**
- `src/agent_loop.py:9778`

## `_tui_prebridge_local_workspace_request_turn` — function, line 9732
- **called from:**
- `src/agent_loop.py:9782`

## `_tui_local_tool_constrained_turn` — function, line 9768
- **called from:**
- `src/agent_loop.py:9813`
- `src/agent_loop.py:14755`
- `src/agent_loop.py:24001`
- `src/agent_loop.py:24028`

## `_should_use_workspace_toolset` — function, line 9789
- **called from:**
- `tests/test_workspace_domain_precedence.py:5`
- `tests/test_workspace_domain_precedence.py:13`
- `tests/test_workspace_domain_precedence.py:21`
- `tests/test_workspace_domain_precedence.py:29`

## `_route_tui_local_workspace_tools` — function, line 9806
- **called from:**
- `src/agent_loop.py:23624`
- `src/agent_loop.py:23765`
- `src/agent_loop.py:23802`
- `src/agent_loop.py:24007`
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

## `_tui_local_execution_allowlist` — function, line 9880
- **called from:**
- `src/agent_loop.py:9823`
- `src/agent_loop.py:10120`
- `src/agent_loop.py:28403`
- `src/agent_loop.py:29827`
- `tests/test_agent_runtime_context.py:597`

## `_failed_tool_round_limit` — function, line 9900
- **called from:**
- `src/agent_loop.py:37516`
- `tests/test_agent_runtime_context.py:11`
- `tests/test_agent_runtime_context.py:12`
- `tests/test_agent_runtime_context.py:13`
- `tests/test_agent_runtime_context.py:14`
- `tests/test_agent_runtime_context.py:18`

## `_tui_python_runner_setup` — function, line 9922
- **called from:**
- `src/agent_loop.py:9947`
- `src/agent_loop.py:10016`
- `tests/test_runtime_evidence_contract.py:538`

## `_tui_local_test_runner_command` — function, line 9928
- **called from:**
- `src/agent_loop.py:9975`
- `src/agent_loop.py:9991`
- `src/agent_loop.py:10045`
- `tests/test_runtime_evidence_contract.py:543`
- `tests/test_tui_round_cap.py:457`

## `_tui_explicit_full_test_request` — function, line 9955
- **called from:**
- `src/agent_loop.py:9992`
- `src/agent_loop.py:10044`
- `tests/test_tui_round_cap.py:489`
- `tests/test_tui_round_cap.py:490`

## `_tui_local_smoke_test_runner_command` — function, line 9973
- **called from:**
- `src/agent_loop.py:10046`
- `tests/test_tui_round_cap.py:477`

## `_tui_smoke_test_request` — function, line 9978
- **called from:**
- `tests/test_tui_round_cap.py:471`
- `tests/test_tui_round_cap.py:472`
- `tests/test_tui_round_cap.py:473`
- `tests/test_tui_round_cap.py:474`
- `tests/test_tui_round_cap.py:475`

## `_tui_local_test_runner_host_shell_content` — function, line 9989
- **called from:**
- `src/agent_loop.py:33312`
- `tests/test_tui_round_cap.py:485`
- `tests/test_tui_round_cap.py:486`
- `tests/test_tui_round_cap.py:487`

## `_tui_normalize_pytest_command` — function, line 9998
- **called from:**
- `src/agent_loop.py:33317`
- `tests/test_tui_round_cap.py:504`
- `tests/test_tui_round_cap.py:511`

## `_tui_local_fallback_shell_command` — function, line 10019
- **called from:**
- `src/agent_loop.py:10124`
- `src/agent_loop.py:10134`
- `src/agent_loop.py:25635`
- `src/agent_loop.py:29294`
- `src/agent_loop.py:29891`
- `src/agent_loop.py:29916`
- `src/agent_loop.py:29944`
- `src/agent_loop.py:29971`
- `src/agent_loop.py:30023`
- `src/agent_loop.py:30051`
- `src/agent_loop.py:33278`
- `src/agent_loop.py:33307`
- `src/agent_loop.py:33334`
- `tests/test_agent_runtime_context.py:607`
- `tests/test_agent_runtime_context.py:612`
- `tests/test_agent_runtime_context.py:618`
- `tests/test_tui_round_cap.py:220`
- `tests/test_tui_round_cap.py:226`
- `tests/test_tui_round_cap.py:445`
- `tests/test_tui_round_cap.py:514`
- `tests/test_tui_round_cap.py:525`
- `tests/test_tui_round_cap.py:571`

## `_tui_recover_invalid_local_tools` — function, line 10111
- **called from:**
- `src/agent_loop.py:29837`
- `tests/test_tui_round_cap.py:232`
- `tests/test_tui_round_cap.py:246`
- `tests/test_tui_round_cap.py:535`

## `_native_unattended_workspace_read_floor` — function, line 10143
- **called from:**
- `src/agent_loop.py:26697`
- `tests/test_native_unattended_workspace_floor.py:11`
- `tests/test_native_unattended_workspace_floor.py:22`
- `tests/test_native_unattended_workspace_floor.py:25`
- `tests/test_native_unattended_workspace_floor.py:35`
- `tests/test_native_unattended_workspace_floor.py:38`

## `_looks_like_malformed_tui_tool_call` — function, line 10174
- **called from:**
- `src/agent_loop.py:29911`
- `tests/test_tui_round_cap.py:268`
- `tests/test_tui_round_cap.py:271`
- `tests/test_tui_round_cap.py:274`

## `_tui_project_discovery_summary` — function, line 10188
- **called from:**
- `src/agent_loop.py:34186`
- `tests/test_tui_round_cap.py:582`

## `_tui_network_target_from_text` — function, line 10211
- **called from:**
- `src/agent_loop.py:10091`
- `src/agent_loop.py:34167`

## `_tui_network_summary` — function, line 10226
- **called from:**
- `src/agent_loop.py:34165`
- `tests/test_tui_round_cap.py:559`

## `_tui_normalize_network_host_command` — function, line 10250
- **called from:**
- `src/agent_loop.py:33256`
- `tests/test_tui_round_cap.py:200`
- `tests/test_tui_round_cap.py:213`

## `_tui_normalize_workspace_host_command` — function, line 10303
- **called from:**
- `src/agent_loop.py:33351`
- `tests/test_tui_round_cap.py:256`

## `_explicitly_references_missing_workspace` — function, line 10329
- **called from:**
- `src/agent_loop.py:9620`
- `src/agent_loop.py:22509`
- `tests/test_workspace_confine.py:446`

## `_local_computer_rules` — function, line 10357
- **called from:**
- `src/agent_loop.py:15230`

## `_workspace_coding_rules` — function, line 10372
- **called from:**
- `src/agent_loop.py:15221`
- `tests/test_tool_policy.py:3483`
- `tests/test_tui_round_cap.py:546`

## `_native_artifact_workspace_rules` — function, line 10401
- **called from:**
- `src/agent_loop.py:15211`
- `tests/test_tool_policy.py:3431`

## `_native_media_workspace_rules` — function, line 10413
- **called from:**
- `src/agent_loop.py:15219`
- `tests/test_tool_policy.py:3438`

## `_is_native_artifact_workspace_turn` — function, line 10427
- **called from:**
- `src/agent_loop.py:15210`
- `tests/test_tool_policy.py:3430`
- `tests/test_tool_policy.py:3482`

## `_strip_think_blocks` — function, line 10462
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

## `_is_explicit_continuation` — function, line 10543
- **called from:**
- `src/agent_loop.py:11137`
- `tests/test_redos_verdict_continuation.py:63`
- `tests/test_redos_verdict_continuation.py:70`

## `_is_action_continuation` — function, line 10548
- **called from:**
- `src/agent_loop.py:11022`
- `src/agent_loop.py:11140`
- `tests/test_agent_continuation_routing.py:20`

## `_is_self_contained_workspace_sequence` — function, line 10553
- **called from:**
- `src/agent_loop.py:11135`

## `_is_casual_low_signal` — function, line 10570
- **called from:**
- `routes/chat_helpers.py:1326`
- `src/agent_loop.py:10983`
- `src/agent_loop.py:11159`
- `src/agent_loop.py:12769`
- `src/agent_loop.py:17862`
- `src/agent_loop.py:22426`

## `_is_ambiguous_short_low_signal` — function, line 10586
- **called from:**
- `src/agent_loop.py:22425`
- `tests/test_boundary_tool_routing.py:66`
- `tests/test_boundary_tool_routing.py:67`
- `tests/test_boundary_tool_routing.py:68`
- `tests/test_minimal_native_tool_prompt.py:192`

## `_has_matching_skill_for_turn` — function, line 10611
- **called from:**
- `src/agent_loop.py:22441`

## `_extract_oversized_svg` — function, line 10661
- **called from:**
- `src/agent_loop.py:30733`
- `tests/test_builtin_skills.py:114`
- `tests/test_builtin_skills.py:115`

## `_boundary` — function, line 10672
- **called from:**
- `src/agent_loop.py:10677`
- `src/agent_loop.py:10686`
- `src/agent_loop.py:10695`

## `_should_use_direct_low_signal_path` — function, line 10715
- **called from:**
- `src/agent_loop.py:22469`
- `tests/test_minimal_native_tool_prompt.py:154`
- `tests/test_minimal_native_tool_prompt.py:155`
- `tests/test_minimal_native_tool_prompt.py:170`
- `tests/test_minimal_native_tool_prompt.py:186`

## `_is_contextual_retry_continuation` — function, line 10774
- **called from:**
- `src/agent_loop.py:11133`

## `_is_contextual_link_followup` — function, line 10789
- **called from:**
- `src/agent_loop.py:10855`
- `src/agent_loop.py:11134`
- `src/agent_loop.py:22430`
- `src/agent_loop.py:25143`
- `tests/test_minimal_native_tool_prompt.py:228`
- `tests/test_minimal_native_tool_prompt.py:248`
- `tests/test_minimal_native_tool_prompt.py:249`

## `_is_terse_link_request` — function, line 10839
- **called from:**
- `src/agent_loop.py:22429`
- `tests/test_minimal_native_tool_prompt.py:227`
- `tests/test_minimal_native_tool_prompt.py:247`
- `tests/test_redos_core_parsers.py:437`

## `_contextual_link_followup_topic` — function, line 10853
- **called from:**
- `src/agent_loop.py:25146`
- `tests/test_minimal_native_tool_prompt.py:229`

## `_assistant_requested_followup` — function, line 10882
- **called from:**
- `src/agent_loop.py:11143`

## `_domain_tools_from_previous_assistant_turn` — function, line 10968
- **called from:**
- `src/agent_loop.py:22362`
- `tests/test_tool_policy.py:1770`
- `tests/test_tool_policy.py:1802`
- `tests/test_tool_policy.py:1841`

## `_record` — function, line 10985
- **called from:**
- `src/agent_loop.py:11011`
- `src/agent_loop.py:11013`
- `src/agent_runtime/owned_resources.py:236`
- `src/agent_runtime/owned_resources.py:312`
- `src/agent_runtime/owned_resources.py:342`
- `src/agent_runtime/owned_resources.py:371`
- `src/model_capability_readers/llamacpp.py:306`
- `src/model_capability_readers/llamacpp.py:328`

## `_plain_content` — function, line 10998
- **called from:**
- `src/agent_loop.py:11018`

## `_has_explicit_local_path` — function, line 11116
- **called from:**
- `src/agent_loop.py:11158`
- `src/agent_loop.py:11235`

## `_classify_agent_request` — function, line 11124
- **called from:**
- `src/agent_loop.py:22361`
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

## `has` — function, line 11169
- **called from:**
- `src/agent_loop.py:11172`
- `src/agent_loop.py:11181`
- `src/agent_loop.py:11186`
- `src/agent_loop.py:11191`
- `src/agent_loop.py:11197`
- `src/agent_loop.py:11199`
- `src/agent_loop.py:11201`
- `src/agent_loop.py:11207`
- `src/agent_loop.py:11209`
- `src/agent_loop.py:11214`
- `src/agent_loop.py:11216`
- `src/agent_loop.py:11238`
- `src/agent_loop.py:11248`
- `src/agent_loop.py:11259`
- `src/agent_loop.py:11265`
- `src/agent_loop.py:11267`
- `src/agent_loop.py:11269`
- `src/agent_loop.py:11271`
- `src/agent_loop.py:11284`
- `src/agent_loop.py:11298`
- `src/agent_loop.py:11311`
- `src/agent_loop.py:11312`
- `src/agent_loop.py:11313`
- `src/agent_loop.py:11316`
- `src/agent_loop.py:11322`
- `src/agent_loop.py:11330`
- `src/agent_loop.py:11338`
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

## `_looks_like_explicit_notes_only_turn` — function, line 11351
- **called from:**
- `src/agent_loop.py:22416`
- `tests/test_implicit_notes_routing.py:12`
- `tests/test_implicit_notes_routing.py:18`
- `tests/test_minimal_native_tool_prompt.py:117`
- `tests/test_minimal_native_tool_prompt.py:123`
- `tests/test_minimal_native_tool_prompt.py:126`

## `_looks_like_implicit_notes_turn` — function, line 11365
- **called from:**
- `src/agent_loop.py:5072`
- `src/agent_loop.py:11189`
- `src/agent_loop.py:13599`
- `tests/test_implicit_notes_routing.py:10`
- `tests/test_implicit_notes_routing.py:23`

## `_clean_file_edit_value` — function, line 11382
- **called from:**
- `src/agent_loop.py:11412`
- `src/agent_loop.py:11413`
- `src/agent_loop.py:11414`
- `src/agent_loop.py:11445`
- `src/agent_loop.py:11481`
- `src/agent_loop.py:11482`
- `src/agent_loop.py:16844`
- `src/agent_loop.py:16856`
- `src/agent_loop.py:16889`

## `_parse_exact_file_replacement` — function, line 11390
- **called from:**
- `src/agent_loop.py:11423`
- `src/agent_loop.py:22533`

## `_looks_like_exact_file_replacement` — function, line 11422
- **called from:**
- `scripts/eval_exact_file_routing.py:113`
- `src/agent_loop.py:11320`
- `tests/test_exact_file_edit_routing.py:23`
- `tests/test_exact_file_edit_routing.py:46`

## `_parse_inspection_file_replacement` — function, line 11426
- **called from:**
- `src/agent_loop.py:22534`
- `tests/test_exact_file_edit_routing.py:75`
- `tests/test_exact_file_edit_routing.py:79`
- `tests/test_exact_file_edit_routing.py:85`

## `_reconcile_inspection_edit_with_read` — function, line 11488
- **called from:**
- `src/agent_loop.py:37400`
- `tests/test_exact_file_edit_routing.py:102`
- `tests/test_exact_file_edit_routing.py:121`

## `_minimal_native_tool_prompt` — function, line 11521
- **called from:**
- `tests/test_boundary_tool_routing.py:72`
- `tests/test_boundary_tool_routing.py:78`
- `tests/test_minimal_native_tool_prompt.py:91`
- `tests/test_minimal_native_tool_prompt.py:101`
- `tests/test_minimal_native_tool_prompt.py:108`

## `_turn_targets_active_document` — function, line 11568
- **called from:**
- `src/agent_loop.py:22452`
- `tests/test_agent_loop.py:68`
- `tests/test_agent_loop.py:82`
- `tests/test_agent_loop.py:88`

## `_active_document_mutation_requires_tool` — function, line 11649
- **called from:**
- `src/agent_loop.py:22454`

## `_has_successful_active_document_mutation` — function, line 11671
- **called from:**
- `src/agent_loop.py:31492`

## `_is_email_document_obj` — function, line 11683
- **called from:**
- `src/agent_loop.py:6213`
- `src/agent_loop.py:11662`
- `src/agent_loop.py:22112`
- `src/agent_loop.py:22203`
- `src/agent_loop.py:22222`
- `src/agent_loop.py:22459`
- `src/agent_loop.py:29163`
- `src/agent_loop.py:34922`

## `_minimal_saved_memory_message` — function, line 11695
- **called from:**
- `src/agent_loop.py:13559`
- `src/agent_loop.py:13672`
- `src/agent_loop.py:13730`

## `_resolved_tool_event_name` — function, line 11741
- **called from:**
- `src/agent_loop.py:1889`
- `src/agent_loop.py:1974`
- `src/agent_loop.py:1999`
- `src/agent_loop.py:2136`
- `src/agent_loop.py:2190`
- `src/agent_loop.py:4748`
- `src/agent_loop.py:5105`
- `src/agent_loop.py:6481`
- `src/agent_loop.py:6563`
- `src/agent_loop.py:6600`
- `src/agent_loop.py:6625`
- `src/agent_loop.py:6838`
- `src/agent_loop.py:6950`
- `src/agent_loop.py:6959`
- `src/agent_loop.py:11052`
- `src/agent_loop.py:11798`
- `src/agent_loop.py:11805`
- `src/agent_loop.py:11840`
- `src/agent_loop.py:11950`
- `src/agent_loop.py:11974`
- `src/agent_loop.py:12131`
- `src/agent_loop.py:12209`
- `src/agent_loop.py:12235`
- `src/agent_loop.py:12239`
- `src/agent_loop.py:12241`
- `src/agent_loop.py:12255`
- `src/agent_loop.py:12379`
- `src/agent_loop.py:12478`
- `src/agent_loop.py:12563`
- `src/agent_loop.py:12677`
- `src/agent_loop.py:12705`
- `src/agent_loop.py:12992`
- `src/agent_loop.py:13041`
- `src/agent_loop.py:13872`
- `src/agent_loop.py:14105`
- `src/agent_loop.py:17746`
- `src/agent_loop.py:17775`
- `src/agent_loop.py:19410`
- `src/agent_loop.py:28041`
- `src/agent_loop.py:29428`
- `src/agent_loop.py:31757`
- `src/agent_loop.py:32242`
- `src/agent_loop.py:34855`
- `src/agent_loop.py:35224`
- `src/agent_loop.py:35455`
- `src/agent_loop.py:35536`
- `src/agent_loop.py:36655`
- `src/agent_loop.py:36673`
- `src/agent_loop.py:37914`
- `src/agent_loop.py:37923`
- `src/agent_loop.py:38195`
- `src/agent_loop.py:38268`
- `src/agent_loop.py:38384`

## `_minimal_recent_notes_tool_context_message` — function, line 11753
- **called from:**
- `src/agent_loop.py:13676`
- `src/agent_loop.py:13734`
- `src/agent_loop.py:15235`
- `src/agent_loop.py:23660`
- `tests/test_minimal_native_tool_prompt.py:918`
- `tests/test_minimal_native_tool_prompt.py:1322`

## `_calendar_event_context_lines` — function, line 11804
- **called from:**
- `src/agent_loop.py:11853`

## `_has_recent_email_tool_context` — function, line 11929
- **called from:**
- `src/agent_loop.py:12766`
- `src/agent_loop.py:15234`

## `_latest_email_reference_from_recent_tool_context` — function, line 11960
- **called from:**
- `src/agent_loop.py:12096`
- `src/agent_loop.py:29572`
- `src/agent_loop.py:29654`
- `src/agent_loop.py:29749`

## `_recent_mentioned_email_reference` — function, line 11999
- **called from:**
- `src/agent_loop.py:29708`

## `_split_before_assistant_prompt` — function, line 12050
- **called from:**
- `src/agent_loop.py:12076`
- `tests/test_redos_core_parsers.py:355`

## `_suggested_reply_from_recent_assistant` — function, line 12063
- **called from:**
- `src/agent_loop.py:12093`

## `_reply_draft_confirmation_block_from_recent_context` — function, line 12089
- **called from:**
- `src/agent_loop.py:29413`

## `_email_account_selector_from_label` — function, line 12109
- **called from:**
- `src/agent_loop.py:12166`

## `_recent_spam_candidates_from_tool_context` — function, line 12117
- **called from:**
- `src/agent_loop.py:12293`
- `src/agent_loop.py:29085`

## `_contextual_spam_confirmation_action` — function, line 12177
- **called from:**
- `src/agent_loop.py:12288`
- `src/agent_loop.py:29449`
- `tests/test_tool_policy.py:3375`

## `_email_bulk_or_block_tool_succeeded` — function, line 12203
- **called from:**
- `src/agent_loop.py:12291`
- `src/agent_loop.py:29450`

## `_email_bulk_or_block_tool_attempted` — function, line 12226
- **called from:**
- `src/agent_loop.py:12291`

## `_tool_block_matches_event_args` — function, line 12238
- **called from:**
- `src/agent_loop.py:29435`
- `tests/test_tool_policy.py:3579`

## `_spam_action_success_summary` — function, line 12252
- **called from:**
- `src/agent_loop.py:29470`

## `_contextual_spam_confirmation_blocks` — function, line 12282
- **called from:**
- `src/agent_loop.py:29392`
- `tests/test_tool_policy.py:3376`
- `tests/test_tool_policy.py:3395`
- `tests/test_tool_policy.py:3404`

## `_looks_like_other_email_attachment_followup` — function, line 12358
- **called from:**
- `src/agent_loop.py:29548`

## `_recent_downloaded_attachment_uids` — function, line 12368
- **called from:**
- `src/agent_loop.py:12549`

## `_email_rows_from_list_output` — function, line 12390
- **called from:**
- `src/agent_loop.py:12425`
- `src/agent_loop.py:12480`
- `src/agent_loop.py:12565`

## `_email_bulk_blocks_from_search_output` — function, line 12418
- **called from:**
- `src/agent_loop.py:27521`
- `src/agent_loop.py:34694`
- `tests/test_agent_loop.py:138`

## `_named_email_row_from_recent_list_context` — function, line 12449
- **called from:**
- `src/agent_loop.py:12501`
- `src/agent_loop.py:29602`
- `src/agent_loop.py:29725`

## `_named_email_reference_from_recent_list_context` — function, line 12500
- **called from:**
- `src/agent_loop.py:29732`

## `_attachment_content_requested` — function, line 12510
- **called from:**
- `src/agent_loop.py:29729`

## `_email_read_and_attachment_blocks_from_row` — function, line 12520
- **called from:**
- `src/agent_loop.py:29730`

## `_alternate_email_attachment_blocks_from_recent_context` — function, line 12547
- **called from:**
- `src/agent_loop.py:29549`

## `_looks_like_email_body_followup` — function, line 12602
- **called from:**
- `src/agent_loop.py:29707`
- `src/agent_loop.py:29748`

## `_contextual_email_action_request` — function, line 12616
- **called from:**
- `src/agent_loop.py:12648`
- `src/agent_loop.py:12657`
- `src/agent_loop.py:29652`

## `_inherited_contextual_email_action_request` — function, line 12643
- **called from:**
- `src/agent_loop.py:29600`

## `_email_action_tool_succeeded` — function, line 12663
- **called from:**
- `src/agent_loop.py:29601`
- `src/agent_loop.py:29653`

## `_email_state_bulk_terminal_summary` — function, line 12701
- **called from:**
- `src/agent_loop.py:38261`

## `_looks_like_contextual_email_followup` — function, line 12765
- **called from:**
- `src/agent_loop.py:22402`

## `_recent_odysseus_anchor_refs` — function, line 12790
- **called from:**
- `src/agent_loop.py:2241`
- `src/agent_loop.py:2543`
- `src/agent_loop.py:5915`
- `src/agent_loop.py:13636`
- `src/agent_loop.py:29479`
- `src/agent_loop.py:32980`
- `src/agent_loop.py:33015`
- `src/agent_loop.py:33083`
- `src/agent_loop.py:33137`
- `src/agent_loop.py:33242`
- `src/agent_loop.py:33482`
- `src/agent_loop.py:33508`
- `tests/test_minimal_native_tool_prompt.py:1427`

## `_numbered_row_parenthesized_ids` — function, line 12867
- **called from:**
- `src/agent_loop.py:13006`
- `tests/test_redos_core_parsers.py:413`

## `_ordinal_collection_mutation_target` — function, line 12939
- **called from:**
- `src/agent_loop.py:33113`
- `src/agent_loop.py:33402`
- `tests/test_native_tool_result_threading.py:76`
- `tests/test_native_tool_result_threading.py:92`

## `_recent_odysseus_note_title` — function, line 13014
- **called from:**
- `src/agent_loop.py:32982`

## `_looks_like_recent_reference` — function, line 13059
- **called from:**
- `src/agent_loop.py:32962`
- `src/agent_loop.py:33012`
- `src/agent_loop.py:33080`
- `src/agent_loop.py:33134`
- `src/agent_loop.py:33239`
- `src/agent_loop.py:33478`
- `src/agent_loop.py:33505`

## `_user_named_explicit_title` — function, line 13074
- **called from:**
- `src/agent_loop.py:32964`
- `src/agent_loop.py:33013`
- `src/agent_loop.py:33135`
- `src/agent_loop.py:33480`
- `src/agent_loop.py:33506`

## `_extract_followup_content_update` — function, line 13078
- **called from:**
- `src/agent_loop.py:2548`
- `src/agent_loop.py:6216`
- `src/agent_loop.py:13130`
- `src/agent_loop.py:13290`
- `src/agent_loop.py:22111`
- `src/agent_loop.py:22201`
- `src/agent_loop.py:29162`
- `src/agent_loop.py:32983`
- `src/agent_loop.py:33021`
- `src/agent_loop.py:33088`
- `tests/test_tool_policy.py:216`

## `_active_email_reader_reply_body` — function, line 13110
- **called from:**
- `src/agent_loop.py:22034`
- `src/agent_loop.py:29181`

## `_email_reply_draft_requested` — function, line 13144
- **called from:**
- `src/agent_loop.py:11662`
- `src/agent_loop.py:13170`
- `src/agent_loop.py:29571`
- `src/agent_loop.py:34795`
- `src/agent_loop.py:35200`

## `_email_reply_suggestion_requested` — function, line 13160
- **called from:**
- `src/agent_loop.py:35200`
- `src/agent_loop.py:35205`

## `_email_send_requested` — function, line 13168
- **called from:**
- `src/agent_loop.py:34725`
- `src/agent_loop.py:34747`
- `src/agent_loop.py:34832`

## `_email_immediate_send_requested` — function, line 13182
- **called from:**
- `src/agent_loop.py:3535`
- `src/agent_loop.py:32839`
- `src/agent_loop.py:32854`
- `src/agent_loop.py:32867`
- `src/agent_loop.py:32884`
- `src/agent_loop.py:34750`
- `src/agent_loop.py:34755`
- `src/agent_loop.py:34778`
- `tests/test_tool_policy.py:2892`
- `tests/test_tool_policy.py:2893`
- `tests/test_tool_policy.py:2894`
- `tests/test_tool_policy.py:2895`
- `tests/test_tool_policy.py:2900`

## `_email_draft_review_requested` — function, line 13194
- **called from:**
- `src/agent_loop.py:32855`
- `src/agent_loop.py:32885`
- `tests/test_tool_policy.py:2901`

## `_email_mutation_forbidden` — function, line 13216
- **called from:**
- `src/agent_loop.py:32537`
- `src/agent_loop.py:33607`
- `tests/test_tool_policy.py:2915`
- `tests/test_tool_policy.py:2917`
- `tests/test_tool_policy.py:2918`
- `tests/test_tool_policy.py:2919`
- `tests/test_tool_policy.py:2923`
- `tests/test_tool_policy.py:2927`

## `_send_recipient_name_from_request` — function, line 13260
- **called from:**
- `src/agent_loop.py:34833`

## `_contact_lookup_did_not_resolve_email` — function, line 13276
- **called from:**
- `src/agent_loop.py:34834`

## `_email_reply_body_from_request` — function, line 13289
- **called from:**
- `src/agent_loop.py:29578`
- `src/agent_loop.py:34786`
- `src/agent_loop.py:34809`

## `_is_generic_email_reply_body` — function, line 13298
- **called from:**
- `src/agent_loop.py:33289`

## `_contextual_summary_fragment` — function, line 13311
- **called from:**
- `src/agent_loop.py:13386`
- `tests/test_redos_core_parsers.py:446`
- `tests/test_redos_core_parsers.py:486`

## `_contextual_email_subject` — function, line 13328
- **called from:**
- `src/agent_loop.py:13383`
- `tests/test_codeql_induced_redos.py:82`

## `_contextual_reply_body_from_recent_email_context` — function, line 13360
- **called from:**
- `src/agent_loop.py:33290`

## `_clean_fragment` — function, line 13374
- **called from:**
- `src/agent_loop.py:13381`
- `src/agent_loop.py:13385`
- `src/agent_loop.py:13388`

## `_email_uid_from_read_context` — function, line 13405
- **called from:**
- `src/agent_loop.py:34761`
- `src/agent_loop.py:34796`

## `_email_folder_from_read_context` — function, line 13419
- **called from:**
- `src/agent_loop.py:34785`
- `src/agent_loop.py:34807`

## `_build_active_email_draft_reply_content` — function, line 13429
- **called from:**
- `src/agent_loop.py:6219`
- `src/agent_loop.py:22127`
- `src/agent_loop.py:29174`

## `_extract_followup_location_update` — function, line 13448
- **called from:**
- `src/agent_loop.py:33484`
- `src/agent_loop.py:33513`

## `_extract_followup_prompt_update` — function, line 13455
- **called from:**
- `src/agent_loop.py:33089`
- `src/agent_loop.py:33148`

## `_compact_email_draft_context` — function, line 13468
- **called from:**
- `src/agent_loop.py:14941`

## `_minimal_odysseus_doc_messages` — function, line 13503
- **called from:**
- `src/agent_loop.py:25099`
- `tests/test_external_context_tool_gate.py:557`

## `_looks_like_notes_turn` — function, line 13591
- **called from:**
- `src/agent_loop.py:23657`

## `_looks_like_notes_calendar_followup` — function, line 13602
- **called from:**
- `src/agent_loop.py:23659`

## `_contextual_calendar_action_request` — function, line 13611
- **called from:**
- `src/agent_loop.py:29478`
- `src/agent_loop.py:35598`
- `tests/test_minimal_native_tool_prompt.py:1135`
- `tests/test_minimal_native_tool_prompt.py:1136`
- `tests/test_minimal_native_tool_prompt.py:1137`

## `_calendar_context_owns_ambiguous_mutation` — function, line 13622
- **called from:**
- `src/agent_loop.py:31479`
- `tests/test_tui_round_cap.py:380`
- `tests/test_tui_round_cap.py:393`

## `_looks_like_explicit_email_action_turn` — function, line 13645
- **called from:**
- `src/agent_loop.py:12771`
- `src/agent_loop.py:22401`

## `_minimal_odysseus_notes_messages` — function, line 13655
- **called from:**
- `src/agent_loop.py:25106`

## `_minimal_datetime_context_message` — function, line 13686
- **called from:**
- `src/agent_loop.py:13679`
- `src/agent_loop.py:13737`

## `_looks_like_memory_identity_turn` — function, line 13702
- **called from:**
- `src/agent_loop.py:22360`
- `src/agent_loop.py:22687`
- `src/agent_loop.py:22722`
- `src/agent_loop.py:25137`

## `_minimal_odysseus_general_messages` — function, line 13716
- **called from:**
- `src/agent_loop.py:22685`
- `src/agent_loop.py:22720`
- `src/agent_loop.py:25135`

## `_strip_doc_model_artifacts` — function, line 13753
- **called from:**
- `src/agent_loop.py:14281`
- `src/agent_loop.py:28003`
- `src/agent_loop.py:28288`

## `_normalize_ody_qwen_text_artifacts` — function, line 13792
- **called from:**
- `src/agent_loop.py:30780`
- `src/agent_loop.py:35222`
- `src/agent_loop.py:37962`
- `tests/test_minimal_native_tool_prompt.py:535`
- `tests/test_tool_policy.py:232`
- `tests/test_tool_policy.py:233`
- `tests/test_tui_round_cap.py:553`

## `_looks_like_ody_qwen_leaked_tool_text` — function, line 13840
- **called from:**
- `src/agent_loop.py:30663`
- `src/agent_loop.py:36720`
- `tests/test_redos_core_parsers.py:310`
- `tests/test_tool_policy.py:236`

## `_contains_email_draft_headers` — function, line 13858
- **called from:**
- `src/agent_loop.py:13927`
- `tests/test_redos_core_parsers.py:537`

## `_ody_qwen_terminal_tool_summary` — function, line 13870
- **called from:**
- `src/agent_loop.py:582`
- `src/agent_loop.py:17318`
- `src/agent_loop.py:17324`
- `src/agent_loop.py:26452`
- `src/agent_loop.py:27625`
- `src/agent_loop.py:35168`
- `src/agent_loop.py:36252`
- `src/agent_loop.py:36277`
- `src/agent_loop.py:36834`
- `src/agent_loop.py:38356`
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

## `_tui_verified_coding_summary` — function, line 14100
- **called from:**
- `src/agent_loop.py:14141`
- `src/agent_loop.py:36649`
- `tests/test_minimal_native_tool_prompt.py:492`

## `_tui_coding_failure_summary` — function, line 14138
- **called from:**
- `src/agent_loop.py:28046`
- `tests/test_minimal_native_tool_prompt.py:518`

## `_looks_like_destructive_request` — function, line 14160
- **called from:**
- `src/agent_loop.py:37971`
- `tests/test_redos_core_parsers.py:436`

## `_looks_like_success_claim` — function, line 14182
- **called from:**
- `src/agent_loop.py:37972`

## `_latest_email_action_needs_followup` — function, line 14186
- **called from:**
- `src/agent_loop.py:36797`

## `_parse_qwen_task_mutation_request` — function, line 14206
- **called from:**
- `src/agent_loop.py:35107`
- `tests/test_minimal_native_tool_prompt.py:570`
- `tests/test_minimal_native_tool_prompt.py:571`
- `tests/test_minimal_native_tool_prompt.py:572`
- `tests/test_minimal_native_tool_prompt.py:573`

## `_single_task_id_from_manage_tasks_list` — function, line 14218
- **called from:**
- `src/agent_loop.py:35108`
- `tests/test_minimal_native_tool_prompt.py:575`
- `tests/test_minimal_native_tool_prompt.py:579`

## `_normalize_truncated_document_tool_fences` — function, line 14245
- **called from:**
- `src/agent_loop.py:14280`

## `_normalize_stream_document_fences` — function, line 14272
- **called from:**
- `src/agent_loop.py:28391`
- `tests/test_odysseus_doc_fence_normalization.py:8`
- `tests/test_odysseus_doc_fence_normalization.py:23`
- `tests/test_odysseus_doc_fence_normalization.py:33`

## `repl` — function, line 14284
- **called from:**
- `src/text_helpers.py:111`

## `_document_stream_events` — function, line 14308
- **called from:**
- `src/agent_loop.py:26194`
- `src/agent_loop.py:34445`
- `tests/test_external_context_tool_gate.py:1533`

## `_recent_context_for_retrieval` — function, line 14341
- **called from:**
- `src/agent_loop.py:10785`
- `src/agent_loop.py:11147`
- `src/agent_loop.py:22377`
- `src/agent_loop.py:22396`
- `src/agent_loop.py:22410`
- `tests/test_tool_output_prompt_injection.py:89`

## `_strip_agent_injected_messages` — function, line 14370
- **called from:**
- `src/agent_loop.py:24964`
- `tests/test_user_time.py:245`

## `_prepend_agent_directive` — function, line 14385
- **called from:**
- `src/agent_loop.py:25096`
- `src/agent_loop.py:25147`
- `src/agent_loop.py:25152`
- `src/agent_loop.py:25157`
- `src/agent_loop.py:25173`
- `src/agent_loop.py:25182`
- `src/agent_loop.py:25194`
- `src/agent_loop.py:25203`
- `src/agent_loop.py:25230`
- `src/agent_loop.py:25236`
- `src/agent_loop.py:25238`
- `src/agent_loop.py:25240`
- `src/agent_loop.py:25242`
- `src/agent_loop.py:25244`
- `src/agent_loop.py:25246`

## `_tui_runtime_directive` — function, line 14400
- **called from:**
- `src/agent_loop.py:25228`
- `tests/test_agent_runtime_context.py:320`
- `tests/test_agent_runtime_context.py:330`

## `_tui_read_only_inspection_directive` — function, line 14430
- **called from:**
- `src/agent_loop.py:25238`
- `tests/test_agent_rounds_exhausted.py:1436`

## `_tui_local_network_directive` — function, line 14442
- **called from:**
- `src/agent_loop.py:25240`
- `tests/test_agent_rounds_exhausted.py:1439`

## `_tui_local_workspace_directive` — function, line 14456
- **called from:**
- `src/agent_loop.py:25236`
- `tests/test_agent_rounds_exhausted.py:1443`

## `_substantive_answer_after_failed_tools` — function, line 14481
- **called from:**
- `src/agent_loop.py:36570`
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

## `_is_tool_preamble` — function, line 14505
- **called from:**
- `src/agent_loop.py:14497`
- `src/agent_loop.py:17963`
- `src/agent_loop.py:18183`
- `src/agent_loop.py:19516`
- `src/agent_loop.py:19523`
- `src/agent_loop.py:30813`
- `src/agent_loop.py:38121`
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

## `_tui_broad_host_read_reason` — function, line 14539
- **called from:**
- `src/agent_loop.py:33620`
- `tests/test_agent_rounds_exhausted.py:1465`
- `tests/test_agent_rounds_exhausted.py:1479`
- `tests/test_agent_rounds_exhausted.py:1484`
- `tests/test_agent_rounds_exhausted.py:1489`
- `tests/test_agent_rounds_exhausted.py:1494`

## `_tui_host_command_text` — function, line 14569
- **called from:**
- `src/agent_loop.py:10269`
- `src/agent_loop.py:14061`
- `src/agent_loop.py:14551`
- `src/agent_loop.py:14595`
- `src/agent_loop.py:15890`
- `src/agent_loop.py:20096`
- `src/agent_loop.py:32759`
- `src/agent_loop.py:33272`
- `src/agent_loop.py:33300`
- `src/agent_loop.py:36053`

## `_tui_bounded_host_read_command` — function, line 14587
- **called from:**
- `src/agent_loop.py:33627`
- `tests/test_agent_rounds_exhausted.py:1459`
- `tests/test_agent_rounds_exhausted.py:1502`
- `tests/test_agent_rounds_exhausted.py:1505`
- `tests/test_agent_rounds_exhausted.py:1511`
- `tests/test_agent_rounds_exhausted.py:1512`

## `_is_odysseus_qwen_model` — function, line 14635
- **called from:**
- `src/agent_loop.py:22019`
- `src/agent_loop.py:22492`
- `src/agent_loop.py:22713`
- `src/agent_loop.py:23638`
- `src/agent_loop.py:24986`
- `src/agent_loop.py:26992`
- `src/agent_loop.py:36886`

## `_is_odysseus_qwen_native` — function, line 14642
- **called from:**
- `tests/test_qwen_native_model_family.py:20`
- `tests/test_qwen_native_model_family.py:37`

## `_is_deepseek_flash_vision_model` — function, line 14648
- **called from:**
- `src/agent_loop.py:26928`
- `tests/test_agent_evidence_loop.py:52`
- `tests/test_agent_evidence_loop.py:53`
- `tests/test_agent_evidence_loop.py:54`
- `tests/test_agent_evidence_loop.py:55`

## `_deepseek_flash_visual_continuation` — function, line 14654
- **called from:**
- `src/agent_loop.py:26929`
- `tests/test_agent_evidence_loop.py:41`
- `tests/test_agent_evidence_loop.py:46`

## `_ody_qwen_temperature_cap` — function, line 14718
- **called from:**
- `src/agent_loop.py:22027`
- `src/agent_loop.py:22732`
- `src/agent_loop.py:26991`

## `_build_system_prompt` — function, line 14731
- **called from:**
- `scripts/dump_agent_prompt.py:153`
- `src/agent_loop.py:25027`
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

## `_active_skill_is_eligible` — function, line 15320
- **called from:**
- `src/agent_loop.py:15335`

## `_build_base_prompt` — function, line 15568
- **called from:**
- `src/agent_loop.py:14843`
- `src/agent_loop.py:14851`

## `_resolve_tool_blocks` — function, line 15680
- **called from:**
- `src/agent_loop.py:28410`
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

## `_tool_block_content_key` — function, line 15697
- **called from:**
- `src/agent_loop.py:15764`

## `_recover_shell_wrapped_file_tool` — function, line 15885
- **called from:**
- `src/agent_loop.py:28812`
- `tests/test_agent_evidence_loop.py:744`
- `tests/test_agent_evidence_loop.py:753`
- `tests/test_agent_evidence_loop.py:762`
- `tests/test_agent_evidence_loop.py:782`

## `_recover_adjacent_fenced_write_file` — function, line 15955
- **called from:**
- `src/agent_loop.py:28649`
- `tests/test_agent_evidence_loop.py:786`
- `tests/test_agent_evidence_loop.py:806`
- `tests/test_agent_evidence_loop.py:824`

## `_recover_fenced_media_shell_command` — function, line 15999
- **called from:**
- `src/agent_loop.py:28654`
- `tests/test_agent_evidence_loop.py:838`
- `tests/test_agent_evidence_loop.py:853`
- `tests/test_agent_evidence_loop.py:862`

## `_normalize_required_artifact_write_paths` — function, line 16038
- **called from:**
- `src/agent_loop.py:28824`
- `tests/test_agent_rounds_exhausted.py:3452`

## `_artifact_lock_key` — function, line 16095
- **called from:**
- `src/agent_loop.py:16100`
- `src/agent_loop.py:16101`
- `src/agent_loop.py:16144`
- `src/agent_loop.py:16159`
- `src/agent_loop.py:16212`

## `_metric_lock_matches` — function, line 16099
- **called from:**
- `src/agent_loop.py:16206`
- `src/agent_loop.py:16224`

## `_resolved_value_locks_from_tool_events` — function, line 16111
- **called from:**
- `src/agent_loop.py:16193`
- `src/agent_loop.py:37090`

## `_normalize_csv_write_body_from_resolved_tool_evidence` — function, line 16187
- **called from:**
- `src/agent_loop.py:16078`
- `src/agent_loop.py:16084`

## `_append_tool_results` — function, line 16241
- **called from:**
- `src/agent_loop.py:26404`
- `src/agent_loop.py:36876`
- `src/agent_loop.py:38102`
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
- `tests/test_temporal_grounding_stamps.py:178`
- `tests/test_tool_output_prompt_injection.py:49`
- `tests/test_tool_output_prompt_injection.py:79`
- `tests/test_tool_output_prompt_injection.py:106`

## `_compact_web_search_tool_text_for_model` — function, line 16558
- **called from:**
- `src/agent_loop.py:36151`
- `src/agent_loop.py:38082`

## `_compute_final_metrics` — function, line 16596
- **called from:**
- `src/agent_loop.py:28631`
- `src/agent_loop.py:38584`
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

## `_usage_bucket` — function, line 16706
- **called from:**
- `src/agent_loop.py:22661`
- `src/agent_loop.py:22749`
- `src/agent_loop.py:22963`
- `src/agent_loop.py:27127`
- `src/agent_loop.py:28545`
- `src/agent_loop.py:30677`
- `src/agent_loop.py:32428`

## `_usage_bucket_summary` — function, line 16738
- **called from:**
- `src/agent_loop.py:22660`
- `src/agent_loop.py:22789`
- `src/agent_loop.py:22995`
- `src/agent_loop.py:28024`
- `src/agent_loop.py:38646`

## `_request_authorizes_workspace_mutation_completion` — function, line 16767
- **called from:**
- `src/agent_loop.py:25613`
- `tests/test_failed_tool_completion_preamble.py:156`
- `tests/test_failed_tool_completion_preamble.py:165`

## `_requested_post_edit_verification` — function, line 16791
- **called from:**
- `src/agent_loop.py:25631`
- `tests/test_agent_evidence_loop.py:879`
- `tests/test_agent_evidence_loop.py:896`

## `_requested_artifact_readback` — function, line 16813
- **called from:**
- `src/agent_loop.py:25632`
- `tests/test_agent_evidence_loop.py:897`

## `_parse_explicit_file_creation` — function, line 16827
- **called from:**
- `src/agent_loop.py:25611`
- `tests/test_agent_runtime_context.py:624`

## `_first_explicit_workspace_file` — function, line 16851
- **called from:**
- `src/agent_loop.py:33036`
- `src/agent_loop.py:36427`
- `tests/test_agent_runtime_context.py:630`

## `_read_file_block_path` — function, line 16859
- **called from:**
- `src/agent_loop.py:16879`
- `tests/test_review_20260919_fixes.py:91`
- `tests/test_review_20260919_fixes.py:94`
- `tests/test_review_20260919_fixes.py:97`

## `_read_file_targets_artifact` — function, line 16871
- **called from:**
- `src/agent_loop.py:36127`
- `tests/test_review_20260919_fixes.py:103`
- `tests/test_review_20260919_fixes.py:104`
- `tests/test_review_20260919_fixes.py:105`
- `tests/test_review_20260919_fixes.py:108`

## `_explicit_workspace_files` — function, line 16885
- **called from:**
- `src/agent_loop.py:7605`
- `src/agent_loop.py:7614`
- `src/agent_loop.py:7674`
- `src/agent_loop.py:7709`
- `src/agent_loop.py:7729`
- `src/agent_loop.py:7876`
- `src/agent_loop.py:7889`
- `src/agent_loop.py:10440`
- `src/agent_loop.py:17182`
- `src/agent_loop.py:24338`
- `src/agent_loop.py:25413`
- `src/agent_loop.py:25665`
- `tests/test_workspace_artifact_tool_floor.py:1068`

## `_explicit_local_media_files` — function, line 16908
- **called from:**
- `src/agent_loop.py:16929`
- `tests/test_workspace_artifact_tool_floor.py:513`
- `tests/test_workspace_artifact_tool_floor.py:516`
- `tests/test_workspace_artifact_tool_floor.py:519`

## `_explicit_local_media_inputs` — function, line 16922
- **called from:**
- `src/agent_loop.py:7661`
- `src/agent_loop.py:7664`
- `src/agent_loop.py:7866`
- `src/agent_loop.py:7869`
- `src/agent_loop.py:16979`
- `src/agent_loop.py:20368`
- `tests/test_workspace_artifact_tool_floor.py:520`
- `tests/test_workspace_artifact_tool_floor.py:523`

## `_runtime_local_media_inputs` — function, line 16946
- **called from:**
- `src/agent_loop.py:16980`
- `tests/test_workspace_artifact_tool_floor.py:533`
- `tests/test_workspace_artifact_tool_floor.py:539`

## `_native_local_media_inputs` — function, line 16974
- **called from:**
- `src/agent_loop.py:15215`
- `src/agent_loop.py:23606`
- `src/agent_loop.py:23842`
- `src/agent_loop.py:23847`
- `src/agent_loop.py:23945`
- `src/agent_loop.py:24453`
- `src/agent_loop.py:24899`
- `src/agent_loop.py:24904`
- `src/agent_loop.py:24947`
- `src/agent_loop.py:26542`
- `src/agent_loop.py:31324`
- `src/agent_loop.py:31790`
- `src/agent_loop.py:32265`
- `tests/test_workspace_artifact_tool_floor.py:536`

## `_direct_source_media_extraction_requested` — function, line 16986
- **called from:**
- `src/agent_loop.py:20308`
- `src/agent_loop.py:24458`
- `tests/test_workspace_artifact_tool_floor.py:1007`
- `tests/test_workspace_artifact_tool_floor.py:1011`
- `tests/test_workspace_artifact_tool_floor.py:1015`
- `tests/test_workspace_artifact_tool_floor.py:1019`
- `tests/test_workspace_artifact_tool_floor.py:1023`

## `_visible_media_caption_requested` — function, line 17035
- **called from:**
- `src/agent_loop.py:24466`
- `tests/test_workspace_artifact_tool_floor.py:1027`
- `tests/test_workspace_artifact_tool_floor.py:1030`
- `tests/test_workspace_artifact_tool_floor.py:1033`

## `_visual_text_extraction_requested` — function, line 17051
- **called from:**
- `src/agent_loop.py:7999`
- `src/agent_loop.py:23851`
- `src/agent_loop.py:24473`
- `src/agent_loop.py:24908`
- `tests/test_workspace_artifact_tool_floor.py:1039`
- `tests/test_workspace_artifact_tool_floor.py:1042`
- `tests/test_workspace_artifact_tool_floor.py:1045`
- `tests/test_workspace_artifact_tool_floor.py:1046`
- `tests/test_workspace_artifact_tool_floor.py:1049`

## `_local_media_needs_web_lookup` — function, line 17070
- **called from:**
- `src/agent_loop.py:7692`
- `src/agent_loop.py:7957`
- `src/agent_loop.py:8007`
- `src/agent_loop.py:20544`
- `src/agent_loop.py:20691`
- `src/agent_loop.py:23877`
- `src/agent_loop.py:24511`
- `src/agent_loop.py:24921`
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

## `_local_media_needs_browser_render` — function, line 17120
- **called from:**
- `routes/chat_routes.py:2819`
- `src/agent_loop.py:7684`
- `src/agent_loop.py:7941`
- `src/agent_loop.py:8009`
- `src/agent_loop.py:20396`
- `src/agent_loop.py:20953`
- `src/agent_loop.py:21121`
- `src/agent_loop.py:23867`
- `src/agent_loop.py:24486`
- `src/agent_loop.py:24929`
- `tests/test_workspace_artifact_tool_floor.py:595`
- `tests/test_workspace_artifact_tool_floor.py:599`
- `tests/test_workspace_artifact_tool_floor.py:602`

## `_existing_workspace_files` — function, line 17141
- **called from:**
- `src/agent_loop.py:25664`
- `tests/test_agent_runtime_context.py:639`
- `tests/test_existing_workspace_files_confinement.py:10`
- `tests/test_existing_workspace_files_confinement.py:22`
- `tests/test_existing_workspace_files_confinement.py:36`
- `tests/test_existing_workspace_files_confinement.py:50`
- `tests/test_existing_workspace_files_confinement.py:67`
- `tests/test_existing_workspace_files_confinement.py:79`

## `_requested_verification_command` — function, line 17163
- **called from:**
- `src/agent_loop.py:16796`
- `src/agent_loop.py:25633`
- `tests/test_agent_evidence_loop.py:876`
- `tests/test_agent_evidence_loop.py:887`

## `_build_actions_snapshot` — function, line 17197
- **called from:**
- `src/agent_loop.py:31391`

## `_run_verifier_subagent` — function (async), line 17215
- **called from:**
- `src/agent_loop.py:31389`

## `_empty_response_fallback` — function, line 17265
- **called from:**
- `src/agent_loop.py:37947`
- `tests/test_llm_core_reasoning_content_fallback.py:201`
- `tests/test_llm_core_reasoning_content_fallback.py:217`
- `tests/test_tui_round_cap.py:280`
- `tests/test_tui_round_cap.py:296`
- `tests/test_tui_round_cap.py:308`
- `tests/test_tui_round_cap.py:329`

## `build_active_plan_note` — function, line 17356
- **called from:**
- `scripts/dump_agent_prompt.py:197`
- `src/agent_loop.py:25244`
- `tests/test_plan_mode.py:98`
- `tests/test_plan_mode.py:103`
- `tests/test_plan_mode.py:104`

## `_tool_approval_gate_bypassed` — function, line 17381
- **called from:**
- `src/agent_loop.py:21823`
- `tests/test_tool_approvals.py:515`
- `tests/test_tool_approvals.py:527`
- `tests/test_tool_approvals.py:536`

## `_tool_result_signature` — function, line 17396
- **called from:**
- `src/agent_loop.py:37423`
- `tests/test_tool_result_signature.py:24`
- `tests/test_tool_result_signature.py:27`
- `tests/test_tool_result_signature.py:34`
- `tests/test_tool_result_signature.py:37`
- `tests/test_tool_result_signature.py:44`
- `tests/test_tool_result_signature.py:47`

## `_tool_call_signature` — function, line 17428
- **called from:**
- `src/agent_loop.py:32290`
- `src/agent_loop.py:32671`
- `src/agent_loop.py:33560`

## `_web_fetch_pagination_signature` — function, line 17464
- **called from:**
- `src/agent_loop.py:37436`
- `tests/test_agent_rounds_exhausted.py:3506`
- `tests/test_agent_rounds_exhausted.py:3513`

## `_web_search_meaningful_words` — function, line 17548
- **called from:**
- `src/agent_loop.py:17628`
- `src/agent_loop.py:17629`
- `src/agent_loop.py:17655`
- `src/agent_loop.py:17671`
- `src/agent_loop.py:18046`
- `src/agent_loop.py:18205`
- `src/agent_loop.py:18206`
- `src/agent_loop.py:18250`
- `src/agent_loop.py:18251`
- `src/agent_loop.py:18270`
- `src/agent_loop.py:18271`
- `src/agent_loop.py:18310`
- `src/agent_loop.py:18311`
- `src/agent_loop.py:18775`
- `src/agent_loop.py:18776`
- `src/agent_loop.py:19001`
- `src/agent_loop.py:19158`
- `src/agent_loop.py:19188`
- `src/agent_loop.py:19593`

## `_strip_web_search_conversation_prefix` — function, line 17558
- **called from:**
- `src/agent_loop.py:18733`

## `_web_search_query_from_user_text` — function, line 17568
- **called from:**
- `src/agent_loop.py:17627`
- `src/agent_loop.py:18172`
- `src/agent_loop.py:18791`
- `src/agent_loop.py:18812`
- `src/agent_loop.py:18816`
- `src/agent_loop.py:18820`
- `src/agent_loop.py:18824`
- `src/agent_loop.py:18828`
- `src/agent_loop.py:18838`
- `src/agent_loop.py:18939`
- `src/agent_loop.py:19095`
- `src/agent_loop.py:38008`
- `tests/test_tool_policy.py:432`

## `_web_search_query_drops_user_terms` — function, line 17624
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_web_search_query_has_topic` — function, line 17654
- **called from:**
- `src/agent_loop.py:17790`
- `src/agent_loop.py:17980`

## `_web_search_query_is_actionable` — function, line 17658
- **called from:**
- `src/agent_loop.py:18797`
- `src/agent_loop.py:18819`
- `src/agent_loop.py:37991`

## `_web_fetch_failure_needs_private_browser` — function, line 17674
- **called from:**
- `src/agent_loop.py:34117`

## `_private_browser_blocked_by_bot_check` — function, line 17692
- **called from:**
- `src/agent_loop.py:34129`
- `src/agent_loop.py:34319`

## `_should_retry_empty_search_in_browser` — function, line 17709
- **called from:**
- `src/agent_loop.py:34289`
- `tests/test_weather_search_recovery.py:153`
- `tests/test_weather_search_recovery.py:154`
- `tests/test_weather_search_recovery.py:155`
- `tests/test_weather_search_recovery.py:156`
- `tests/test_weather_search_recovery.py:159`

## `_has_recent_web_tool_context` — function, line 17723
- **called from:**
- `src/agent_loop.py:17859`

## `_has_recent_private_browser_context` — function, line 17755
- **called from:**
- `src/agent_loop.py:21991`

## `_is_generic_web_search_followup` — function, line 17782
- **called from:**
- `src/agent_loop.py:17669`
- `src/agent_loop.py:17849`
- `src/agent_loop.py:17981`
- `src/agent_loop.py:18002`
- `src/agent_loop.py:18005`
- `src/agent_loop.py:18122`
- `src/agent_loop.py:18811`

## `_is_contextual_web_search_followup` — function, line 17840
- **called from:**
- `src/agent_loop.py:17875`
- `src/agent_loop.py:17989`
- `src/agent_loop.py:18017`
- `src/agent_loop.py:18085`

## `_looks_like_contextual_web_resource_followup` — function, line 17854
- **called from:**
- `src/agent_loop.py:21989`

## `_looks_like_contextual_web_tool_followup` — function, line 17858
- **called from:**
- `src/agent_loop.py:21990`

## `_looks_like_contextual_weather_status_followup` — function, line 17888
- **called from:**
- `src/agent_loop.py:17947`
- `src/agent_loop.py:21988`
- `tests/test_tool_policy.py:653`
- `tests/test_weather_search_recovery.py:118`

## `_weather_tool_relevant` — function, line 17929
- **called from:**
- `src/agent_loop.py:23903`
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

## `_web_search_assistant_context_text` — function, line 17951
- **called from:**
- `src/agent_loop.py:18008`
- `src/agent_loop.py:18125`
- `tests/test_tool_policy.py:395`

## `_web_search_topic_text` — function, line 17987
- **called from:**
- `src/agent_loop.py:21997`
- `tests/test_agent_loop.py:199`
- `tests/test_agent_loop.py:216`

## `_looks_like_contextual_public_web_followup` — function, line 18014
- **called from:**
- `src/agent_loop.py:22009`
- `tests/test_tool_policy.py:426`

## `_web_search_context_anchor_words` — function, line 18030
- **called from:**
- `src/agent_loop.py:18052`
- `src/agent_loop.py:18136`
- `src/agent_loop.py:18774`
- `src/agent_loop.py:19000`

## `_web_search_context_candidate_score` — function, line 18051
- **called from:**
- `src/agent_loop.py:18115`

## `_contextual_public_web_topic_text` — function, line 18079
- **called from:**
- `src/agent_loop.py:21992`
- `tests/test_tool_policy.py:363`
- `tests/test_tool_policy.py:381`
- `tests/test_tool_policy.py:418`

## `_web_search_contextual_query_prefix` — function, line 18131
- **called from:**
- `src/agent_loop.py:18785`
- `src/agent_loop.py:18790`

## `_web_followup_context_directive` — function, line 18161
- **called from:**
- `src/agent_loop.py:25175`
- `tests/test_tool_policy.py:364`

## `_web_search_query_low_relevance` — function, line 18204
- **called from:**
- `src/agent_loop.py:18823`

## `_web_search_query_supplies_visual_entity` — function, line 18234
- **called from:**
- `src/agent_loop.py:18274`
- `src/agent_loop.py:18783`

## `_web_search_query_missing_context_anchor` — function, line 18261
- **called from:**
- `src/agent_loop.py:18788`
- `src/agent_loop.py:38006`

## `_web_search_query_has_unasked_source_terms` — function, line 18300
- **called from:**
- `src/agent_loop.py:18827`

## `_private_browser_product_query` — function, line 18319
- **called from:**
- `src/agent_loop.py:35859`
- `tests/test_native_tool_result_threading.py:28`
- `tests/test_native_tool_result_threading.py:31`
- `tests/test_native_tool_result_threading.py:34`
- `tests/test_redos_core_parsers.py:462`

## `_private_browser_uses_unrequested_placeholder` — function, line 18352
- **called from:**
- `src/agent_loop.py:33958`
- `tests/test_native_tool_result_threading.py:42`
- `tests/test_native_tool_result_threading.py:45`
- `tests/test_native_tool_result_threading.py:60`

## `_should_emit_buffered_qwen_round` — function, line 18391
- **called from:**
- `src/agent_loop.py:30865`
- `tests/test_minimal_native_tool_prompt.py:310`
- `tests/test_minimal_native_tool_prompt.py:316`
- `tests/test_minimal_native_tool_prompt.py:322`

## `_incremental_qwen_visible_text` — function, line 18427
- **called from:**
- `src/agent_loop.py:28338`
- `tests/test_minimal_native_tool_prompt.py:334`
- `tests/test_minimal_native_tool_prompt.py:335`
- `tests/test_minimal_native_tool_prompt.py:338`
- `tests/test_minimal_native_tool_prompt.py:346`
- `tests/test_minimal_native_tool_prompt.py:347`

## `_private_browser_product_catalog_ready` — function, line 18457
- **called from:**
- `src/agent_loop.py:35816`
- `tests/test_minimal_native_tool_prompt.py:360`
- `tests/test_minimal_native_tool_prompt.py:361`

## `_private_browser_open_needs_snapshot` — function, line 18478
- **called from:**
- `src/agent_loop.py:35757`
- `tests/test_minimal_native_tool_prompt.py:395`
- `tests/test_minimal_native_tool_prompt.py:396`
- `tests/test_minimal_native_tool_prompt.py:399`

## `_private_browser_product_submit_needs_snapshot` — function, line 18486
- **called from:**
- `src/agent_loop.py:35783`
- `tests/test_minimal_native_tool_prompt.py:405`
- `tests/test_minimal_native_tool_prompt.py:408`
- `tests/test_minimal_native_tool_prompt.py:411`

## `_web_search_needs_official_product_evidence` — function, line 18502
- **called from:**
- `src/agent_loop.py:18831`

## `_web_search_query_from_block` — function, line 18526
- **called from:**
- `src/agent_loop.py:18729`
- `src/agent_loop.py:27852`
- `src/agent_loop.py:30357`
- `src/agent_loop.py:33975`
- `src/agent_loop.py:34294`
- `src/agent_loop.py:34326`
- `src/agent_loop.py:37990`
- `src/agent_loop.py:38002`
- `tests/test_agent_loop.py:229`
- `tests/test_agent_loop.py:240`
- `tests/test_agent_loop.py:273`
- `tests/test_agent_loop.py:285`
- `tests/test_agent_loop.py:331`
- `tests/test_agent_loop.py:382`
- `tests/test_agent_search_dedupe.py:33`
- `tests/test_agent_search_dedupe.py:36`
- `tests/test_tool_policy.py:1180`

## `_normalize_native_tool_shell_wrapper` — function, line 18539
- **called from:**
- `src/agent_loop.py:32717`
- `tests/test_workspace_artifact_tool_floor.py:2322`
- `tests/test_workspace_artifact_tool_floor.py:2328`

## `_normalize_pdf_extract_source_url` — function, line 18570
- **called from:**
- `src/agent_loop.py:32725`
- `tests/test_workspace_artifact_tool_floor.py:368`
- `tests/test_workspace_artifact_tool_floor.py:391`
- `tests/test_workspace_artifact_tool_floor.py:410`

## `_normalize_pdf_extract_query_entities` — function, line 18629
- **called from:**
- `src/agent_loop.py:32733`
- `tests/test_workspace_artifact_tool_floor.py:430`

## `_normalize_local_pdf_inspection_query` — function, line 18689
- **called from:**
- `src/agent_loop.py:32741`
- `tests/test_workspace_artifact_tool_floor.py:450`
- `tests/test_workspace_artifact_tool_floor.py:471`

## `_normalize_web_search_block_query` — function, line 18713
- **called from:**
- `src/agent_loop.py:19004`
- `src/agent_loop.py:27848`
- `src/agent_loop.py:30353`
- `src/agent_loop.py:32792`
- `src/agent_loop.py:32812`
- `src/agent_loop.py:32829`
- `src/agent_loop.py:37997`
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

## `_browser_search_navigation_to_web_search` — function, line 18883
- **called from:**
- `src/agent_loop.py:15784`
- `src/agent_loop.py:15868`

## `_contextual_browser_opens_to_web_search` — function, line 18950
- **called from:**
- `src/agent_loop.py:32769`
- `tests/test_tool_policy.py:259`
- `tests/test_tool_policy.py:289`
- `tests/test_tool_policy.py:304`

## `_web_search_queries_overlap` — function, line 19011
- **called from:**
- `src/agent_loop.py:30358`
- `src/agent_loop.py:38012`
- `tests/test_agent_search_dedupe.py:12`
- `tests/test_agent_search_dedupe.py:19`
- `tests/test_agent_search_dedupe.py:26`

## `words` — function, line 19018
- **called from:**
- `scripts/pr_blocker_audit.py:362`
- `scripts/pr_blocker_audit.py:381`
- `scripts/pr_blocker_audit.py:584`
- `src/agent_loop.py:19024`
- `src/agent_loop.py:19025`
- `static/js/editor/look-recipes.js:30`

## `_web_search_is_coordinate_query` — function, line 19081
- **called from:**
- `src/agent_loop.py:18834`
- `src/agent_loop.py:19090`
- `src/agent_loop.py:19150`

## `_web_search_coordinate_answer_from_text` — function, line 19089
- **called from:**
- `src/agent_loop.py:19151`
- `src/agent_loop.py:19587`
- `src/agent_loop.py:19834`

## `_web_search_output_has_answer_evidence` — function, line 19120
- **called from:**
- `src/agent_loop.py:19284`
- `src/agent_loop.py:37274`
- `tests/test_tool_policy.py:2350`
- `tests/test_tool_policy.py:2356`
- `tests/test_tool_policy.py:2365`
- `tests/test_tool_policy.py:2375`

## `_web_search_fuel_euro_conversion_answer` — function, line 19174
- **called from:**
- `src/agent_loop.py:19273`
- `src/agent_loop.py:27909`

## `_web_search_answer_from_evidence` — function, line 19271
- **called from:**
- `src/agent_loop.py:27834`
- `src/agent_loop.py:27981`
- `src/agent_loop.py:28050`
- `src/agent_loop.py:38177`

## `_official_website_answer_from_search` — function, line 19292
- **called from:**
- `src/agent_loop.py:34332`
- `tests/test_agent_loop.py:312`
- `tests/test_agent_loop.py:315`

## `_tool_routing_audit_payload` — function, line 19339
- **called from:**
- `src/agent_loop.py:26816`
- `tests/test_tool_routing_audit.py:8`
- `tests/test_tool_routing_audit.py:32`
- `tests/test_tool_routing_audit.py:49`
- `tests/test_tool_routing_audit.py:61`
- `tests/test_tool_routing_audit.py:77`
- `tests/test_tool_routing_audit.py:106`

## `_names` — function, line 19355
- **called from:**
- `src/agent_loop.py:19360`
- `src/agent_loop.py:19361`
- `src/agent_loop.py:19362`
- `src/agent_loop.py:19363`
- `src/agent_loop.py:19364`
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

## `_unoffered_web_search_should_synthesize` — function, line 19400
- **called from:**
- `src/agent_loop.py:28468`
- `tests/test_tool_routing_audit.py:127`
- `tests/test_tool_routing_audit.py:132`
- `tests/test_tool_routing_audit.py:137`

## `_web_search_safety_touch_hygiene_postprocess` — function, line 19416
- **called from:**
- `src/agent_loop.py:27832`
- `src/agent_loop.py:27979`
- `src/agent_loop.py:28048`
- `src/agent_loop.py:38491`

## `_web_search_requested_unit_postprocess` — function, line 19437
- **called from:**
- `src/agent_loop.py:27986`
- `src/agent_loop.py:38495`

## `_looks_like_web_source_dump` — function, line 19452
- **called from:**
- `src/agent_loop.py:17963`
- `src/agent_loop.py:18183`
- `src/agent_loop.py:19523`
- `src/agent_loop.py:19534`
- `src/agent_loop.py:38119`

## `_looks_like_web_retry_preamble` — function, line 19463
- **called from:**
- `src/agent_loop.py:19516`
- `src/agent_loop.py:28857`
- `src/agent_loop.py:37976`
- `tests/test_tool_policy.py:447`
- `tests/test_tool_policy.py:448`
- `tests/test_tool_policy.py:449`

## `_web_model_reports_insufficient_evidence` — function, line 19484
- **called from:**
- `src/agent_loop.py:31725`
- `tests/test_tool_policy.py:2391`
- `tests/test_tool_policy.py:2394`
- `tests/test_tool_policy.py:2397`

## `_looks_like_web_preamble_only_response` — function, line 19502
- **called from:**
- `src/agent_loop.py:38122`

## `_substantive_web_model_answer` — function, line 19519
- **called from:**
- `src/agent_loop.py:19507`
- `src/agent_loop.py:19536`
- `src/agent_loop.py:19540`

## `_web_search_terminal_summary_should_replace` — function, line 19530
- **called from:**
- `src/agent_loop.py:35230`
- `src/agent_loop.py:38360`

## `_web_search_result_snippets` — function, line 19544
- **called from:**
- `src/agent_loop.py:19138`
- `src/agent_loop.py:19844`

## `_web_search_snippets_are_low_signal` — function, line 19564
- **called from:**
- `src/agent_loop.py:19845`

## `_web_search_snippet_synthesis` — function, line 19584
- **called from:**
- `src/agent_loop.py:19846`

## `score_hit` — function, line 19596
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_web_search_fetched_content_chunks` — function, line 19713
- **called from:**
- `src/agent_loop.py:19840`
- `src/agent_loop.py:19849`

## `_web_search_fetched_content_synthesis` — function, line 19778
- **called from:**
- `src/agent_loop.py:19838`
- `src/agent_loop.py:19847`

## `_public_question_misrouted_to_memory` — function, line 19815
- **called from:**
- `src/agent_loop.py:32824`

## `_compact_web_search_terminal_summary` — function, line 19830
- **called from:**
- `src/agent_loop.py:19276`

## `_status_only_shell_command` — function, line 19894
- **called from:**
- `tests/test_agent_rounds_exhausted.py:861`
- `tests/test_agent_rounds_exhausted.py:862`
- `tests/test_agent_rounds_exhausted.py:863`
- `tests/test_agent_rounds_exhausted.py:864`

## `_false_unavailable_tool_claim` — function, line 19919
- **called from:**
- `src/agent_loop.py:31471`
- `tests/test_tool_policy.py:2662`
- `tests/test_tool_policy.py:2670`

## `_read_only_shell_command` — function, line 19994
- **called from:**
- `src/agent_loop.py:14060`
- `src/agent_loop.py:35694`
- `tests/test_agent_rounds_exhausted.py:868`
- `tests/test_agent_rounds_exhausted.py:869`
- `tests/test_agent_rounds_exhausted.py:870`
- `tests/test_agent_rounds_exhausted.py:871`
- `tests/test_redos_core_parsers.py:370`

## `_workspace_mutation_tool_block` — function, line 20021
- **called from:**
- `src/agent_loop.py:20085`
- `src/agent_loop.py:20102`
- `src/agent_loop.py:20274`
- `src/agent_loop.py:20935`
- `src/agent_loop.py:21081`
- `src/agent_loop.py:31762`
- `src/agent_loop.py:31826`
- `src/agent_loop.py:31989`
- `src/agent_loop.py:32030`
- `src/agent_loop.py:32162`
- `src/agent_loop.py:34052`
- `src/agent_loop.py:35901`
- `src/agent_loop.py:35937`
- `src/agent_loop.py:35977`
- `src/agent_loop.py:37155`
- `src/agent_loop.py:37466`
- `src/agent_loop.py:37476`
- `tests/test_media_export_mutation_classification.py:18`
- `tests/test_media_export_mutation_classification.py:27`

## `_failed_workspace_mutation_attempts` — function, line 20077
- **called from:**
- `src/agent_loop.py:37455`
- `tests/test_agent_evidence_loop.py:122`

## `_workspace_pre_mutation_verification_block` — function, line 20090
- **called from:**
- `src/agent_loop.py:32102`
- `tests/test_tui_round_cap.py:88`
- `tests/test_tui_round_cap.py:91`
- `tests/test_tui_round_cap.py:94`
- `tests/test_tui_round_cap.py:97`

## `_workspace_mutation_signature` — function, line 20099
- **called from:**
- `src/agent_loop.py:20125`
- `src/agent_loop.py:32579`
- `tests/test_tool_policy.py:3548`

## `_record_successful_workspace_mutation` — function, line 20116
- **called from:**
- `src/agent_loop.py:34054`
- `tests/test_tool_policy.py:3545`
- `tests/test_tool_policy.py:3549`

## `_workspace_file_mutation_paths` — function, line 20132
- **called from:**
- `src/agent_loop.py:35906`
- `src/agent_loop.py:35942`
- `tests/test_workspace_artifact_tool_floor.py:255`
- `tests/test_workspace_artifact_tool_floor.py:256`
- `tests/test_workspace_artifact_tool_floor.py:275`
- `tests/test_workspace_artifact_tool_floor.py:313`

## `_evidenced_workspace_mutation_paths` — function, line 20162
- **called from:**
- `src/agent_loop.py:35907`
- `src/agent_loop.py:35943`
- `tests/test_workspace_artifact_tool_floor.py:293`
- `tests/test_workspace_artifact_tool_floor.py:298`

## `_workspace_inspection_tool_block` — function, line 20182
- **called from:**
- `src/agent_loop.py:20244`
- `src/agent_loop.py:31988`
- `src/agent_loop.py:32045`
- `src/agent_loop.py:32165`
- `src/agent_loop.py:34075`
- `tests/test_workspace_artifact_tool_floor.py:667`
- `tests/test_workspace_artifact_tool_floor.py:671`
- `tests/test_workspace_artifact_tool_floor.py:688`
- `tests/test_workspace_artifact_tool_floor.py:689`
- `tests/test_workspace_artifact_tool_floor.py:690`
- `tests/test_workspace_artifact_tool_floor.py:1295`

## `_personal_read_only_tool_block` — function, line 20220
- **called from:**
- `src/agent_loop.py:32046`

## `_read_only_repeat_limit` — function, line 20241
- **called from:**
- `src/agent_loop.py:20267`
- `tests/test_workspace_artifact_tool_floor.py:691`
- `tests/test_workspace_artifact_tool_floor.py:692`
- `tests/test_workspace_artifact_tool_floor.py:693`

## `_redundant_read_should_block` — function, line 20259
- **called from:**
- `src/agent_loop.py:32679`
- `tests/test_workspace_artifact_tool_floor.py:702`
- `tests/test_workspace_artifact_tool_floor.py:703`
- `tests/test_workspace_artifact_tool_floor.py:704`

## `_artifact_recovery_messages` — function, line 20278
- **called from:**
- `src/agent_loop.py:28503`
- `src/agent_loop.py:28752`
- `src/agent_loop.py:31614`
- `src/agent_loop.py:31880`
- `src/agent_loop.py:31950`
- `src/agent_loop.py:32004`
- `src/agent_loop.py:32313`
- `src/agent_loop.py:32359`
- `src/agent_loop.py:36586`
- `src/agent_loop.py:37119`
- `src/agent_loop.py:37177`
- `src/agent_loop.py:37235`
- `src/agent_loop.py:37606`
- `tests/test_workspace_artifact_tool_floor.py:623`
- `tests/test_workspace_artifact_tool_floor.py:1087`
- `tests/test_workspace_artifact_tool_floor.py:1156`
- `tests/test_workspace_artifact_tool_floor.py:1404`
- `tests/test_workspace_artifact_tool_floor.py:1551`
- `tests/test_workspace_artifact_tool_floor.py:1564`

## `_artifact_unoffered_recovery_exhausted` — function, line 20489
- **called from:**
- `src/agent_loop.py:28758`
- `src/agent_loop.py:32305`
- `tests/test_workspace_artifact_tool_floor.py:22`
- `tests/test_workspace_artifact_tool_floor.py:23`
- `tests/test_workspace_artifact_tool_floor.py:24`
- `tests/test_workspace_artifact_tool_floor.py:25`

## `_artifact_source_evidence_ready` — function, line 20495
- **called from:**
- `src/agent_loop.py:31848`
- `src/agent_loop.py:36013`
- `tests/test_workspace_artifact_tool_floor.py:1301`
- `tests/test_workspace_artifact_tool_floor.py:1305`
- `tests/test_workspace_artifact_tool_floor.py:1327`
- `tests/test_workspace_artifact_tool_floor.py:1598`
- `tests/test_workspace_artifact_tool_floor.py:1616`

## `_tokens` — function, line 20536
- **called from:**
- `services/skills/publication.py:55`
- `services/skills/publication.py:55`
- `src/agent_loop.py:20543`
- `src/agent_loop.py:20561`
- `tests/test_process_lifecycle.py:319`
- `tests/test_process_lifecycle.py:325`
- `tests/test_process_lifecycle.py:330`
- `tests/test_process_lifecycle.py:339`

## `_artifact_has_current_inspection` — function, line 20581
- **called from:**
- `src/agent_loop.py:27801`
- `src/agent_loop.py:36956`
- `src/agent_loop.py:36991`
- `src/agent_loop.py:37032`
- `tests/test_agent_evidence_loop.py:496`
- `tests/test_agent_evidence_loop.py:499`
- `tests/test_agent_evidence_loop.py:502`

## `_artifact_acquisition_recovery_messages` — function, line 20639
- **called from:**
- `src/agent_loop.py:31920`
- `src/agent_loop.py:37109`
- `tests/test_workspace_artifact_tool_floor.py:1328`

## `_artifact_body_from_synthesis` — function, line 20718
- **called from:**
- `src/agent_loop.py:28542`
- `src/agent_loop.py:28701`
- `src/agent_loop.py:32425`
- `tests/test_agent_rounds_exhausted.py:2419`
- `tests/test_agent_rounds_exhausted.py:2420`
- `tests/test_agent_rounds_exhausted.py:2432`

## `_artifact_body_matches_target` — function, line 20745
- **called from:**
- `src/agent_loop.py:28560`
- `src/agent_loop.py:28709`
- `src/agent_loop.py:32444`
- `tests/test_agent_rounds_exhausted.py:2433`
- `tests/test_agent_rounds_exhausted.py:2434`
- `tests/test_agent_rounds_exhausted.py:2441`
- `tests/test_agent_rounds_exhausted.py:2442`

## `_binary_artifact_path` — function, line 20779
- **called from:**
- `src/agent_loop.py:313`
- `src/agent_loop.py:20355`
- `src/agent_loop.py:20359`
- `src/agent_loop.py:20395`
- `src/agent_loop.py:20809`
- `src/agent_loop.py:20820`
- `src/agent_loop.py:20831`
- `src/agent_loop.py:21046`
- `src/agent_loop.py:28663`
- `src/agent_loop.py:28706`
- `src/agent_loop.py:31328`
- `src/agent_loop.py:32388`
- `tests/test_workspace_artifact_tool_floor.py:477`
- `tests/test_workspace_artifact_tool_floor.py:478`
- `tests/test_workspace_artifact_tool_floor.py:479`
- `tests/test_workspace_artifact_tool_floor.py:480`

## `_artifact_mutation_surface_for_missing` — function, line 20784
- **called from:**
- `src/agent_loop.py:26544`
- `tests/test_workspace_artifact_tool_floor.py:614`
- `tests/test_workspace_artifact_tool_floor.py:619`
- `tests/test_workspace_artifact_tool_floor.py:996`
- `tests/test_workspace_artifact_tool_floor.py:1080`
- `tests/test_workspace_artifact_tool_floor.py:1110`
- `tests/test_workspace_artifact_tool_floor.py:1205`
- `tests/test_workspace_artifact_tool_floor.py:1214`
- `tests/test_workspace_artifact_tool_floor.py:1226`
- `tests/test_workspace_artifact_tool_floor.py:1235`

## `_artifact_recovery_capability_floor` — function, line 20867
- **called from:**
- `src/agent_loop.py:26562`
- `tests/test_workspace_artifact_tool_floor.py:1247`
- `tests/test_workspace_artifact_tool_floor.py:1256`

## `_force_answer_keeps_artifact_tools` — function, line 20889
- **called from:**
- `src/agent_loop.py:25787`
- `src/agent_loop.py:30474`
- `tests/test_workspace_artifact_tool_floor.py:2351`
- `tests/test_workspace_artifact_tool_floor.py:2357`
- `tests/test_workspace_artifact_tool_floor.py:2363`
- `tests/test_workspace_artifact_tool_floor.py:2369`
- `tests/test_workspace_artifact_tool_floor.py:2377`

## `_artifact_calls_are_verification_only` — function, line 20925
- **called from:**
- `src/agent_loop.py:30535`
- `src/agent_loop.py:36955`
- `tests/test_workspace_artifact_tool_floor.py:38`
- `tests/test_workspace_artifact_tool_floor.py:39`
- `tests/test_workspace_artifact_tool_floor.py:40`
- `tests/test_workspace_artifact_tool_floor.py:41`

## `_post_correction_verification_available` — function, line 20939
- **called from:**
- `src/agent_loop.py:25797`
- `src/agent_loop.py:30484`
- `tests/test_workspace_artifact_tool_floor.py:54`
- `tests/test_workspace_artifact_tool_floor.py:57`
- `tests/test_workspace_artifact_tool_floor.py:60`
- `tests/test_workspace_artifact_tool_floor.py:63`

## `_artifact_browser_render_required` — function, line 20947
- **called from:**
- `src/agent_loop.py:26547`
- `src/agent_loop.py:26564`
- `src/agent_loop.py:35997`
- `tests/test_workspace_artifact_tool_floor.py:137`
- `tests/test_workspace_artifact_tool_floor.py:138`

## `_completed_artifact_acquisition_tools_to_remove` — function, line 20956
- **called from:**
- `src/agent_loop.py:35996`
- `tests/test_workspace_artifact_tool_floor.py:130`
- `tests/test_workspace_artifact_tool_floor.py:131`

## `_artifact_mutation_route_surface` — function, line 20973
- **called from:**
- `src/agent_loop.py:26568`
- `tests/test_agent_rounds_exhausted.py:1811`
- `tests/test_agent_rounds_exhausted.py:1821`

## `_request_scoped_allowed_tool_names` — function, line 20996
- **called from:**
- `src/agent_loop.py:32489`
- `tests/test_agent_rounds_exhausted.py:1838`
- `tests/test_agent_rounds_exhausted.py:1841`
- `tests/test_runtime_behavior_regressions.py:226`
- `tests/test_runtime_behavior_regressions.py:239`

## `_empty_action_tool_hint` — function, line 21018
- **called from:**
- `src/agent_loop.py:31237`
- `tests/test_agent_rounds_exhausted.py:944`

## `_source_media_text_companion_recovery_tools` — function, line 21037
- **called from:**
- `src/agent_loop.py:26728`
- `src/agent_loop.py:26734`
- `tests/test_workspace_artifact_tool_floor.py:1117`
- `tests/test_workspace_artifact_tool_floor.py:1121`
- `tests/test_workspace_artifact_tool_floor.py:1125`

## `_bounded_local_media_inspection_blocks` — function, line 21051
- **called from:**
- `src/agent_loop.py:21098`
- `src/agent_loop.py:32261`

## `_bounded_local_pdf_inspection_blocks` — function, line 21089
- **called from:**
- `tests/test_workspace_artifact_tool_floor.py:1267`
- `tests/test_workspace_artifact_tool_floor.py:1274`
- `tests/test_workspace_artifact_tool_floor.py:1281`

## `_browser_render_recovery_blocks` — function, line 21106
- **called from:**
- `src/agent_loop.py:32183`
- `tests/test_workspace_artifact_tool_floor.py:642`

## `_svg_render_recovery_blocks` — function, line 21178
- **called from:**
- `src/agent_loop.py:32203`
- `tests/test_workspace_artifact_tool_floor.py:319`

## `_artifact_synthesis_messages` — function, line 21248
- **called from:**
- `src/agent_loop.py:28508`
- `src/agent_loop.py:32395`
- `tests/test_agent_rounds_exhausted.py:2446`

## `_artifact_generator_execution_block` — function, line 21277
- **called from:**
- `src/agent_loop.py:32366`
- `tests/test_workspace_artifact_tool_floor.py:1430`
- `tests/test_workspace_artifact_tool_floor.py:1470`
- `tests/test_workspace_artifact_tool_floor.py:1473`
- `tests/test_workspace_artifact_tool_floor.py:1476`
- `tests/test_workspace_artifact_tool_floor.py:1504`
- `tests/test_workspace_artifact_tool_floor.py:1518`

## `_mutated_script` — function, line 21297
- **called from:**
- `src/agent_loop.py:21327`
- `src/agent_loop.py:21340`

## `_failed_artifact_generator_repair_reads` — function, line 21361
- **called from:**
- `src/agent_loop.py:32169`
- `tests/test_workspace_artifact_tool_floor.py:1535`
- `tests/test_workspace_artifact_tool_floor.py:1543`

## `_enforce_caller_disabled_tool_policy` — function, line 21403
- **called from:**
- `src/agent_loop.py:24218`
- `tests/test_core_agent_tool_floor.py:19`

## `_apply_spec_decision_to_contract` — function, line 21439
- **called from:**
- `src/agent_loop.py:21563`
- `src/agent_loop.py:21590`

## `_denied` — function, line 21472
- **called from:**
- `src/agent_loop.py:21478`
- `src/agent_loop.py:21480`

## `_spec_router_contract` — function, line 21535
- **called from:**
- `tests/test_spec_contract_security.py:34`
- `tests/test_spec_route_policy_conflict.py:53`
- `tests/test_spec_route_policy_conflict.py:155`
- `tests/test_spec_route_policy_conflict.py:178`

## `_spec_router_contract_async` — function (async), line 21569
- **called from:**
- `src/agent_loop.py:21690`

## `stream_agent_loop` — function (async), line 21607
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

## `_direct_candidate_request` — function, line 22712
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_direct_terminal_event` — function, line 22745
- **called from:**
- `src/agent_loop.py:22921`
- `src/agent_loop.py:22937`
- `src/agent_loop.py:22950`

## `_route_finetune_modes` — function, line 23635
- **called from:**
- `src/agent_loop.py:23780`
- `src/agent_loop.py:23902`
- `src/agent_loop.py:24787`

## `_route_relevant_tools` — function, line 23691
- **called from:**
- `src/agent_loop.py:23912`
- `src/agent_loop.py:24788`

## `_trim_route_request_messages` — function, line 24572
- **called from:**
- `src/agent_loop.py:25349`
- `src/agent_loop.py:26922`
- `src/agent_loop.py:27026`
- `src/agent_loop.py:27675`
- `src/agent_loop.py:28159`

## `_without_protection` — function, line 24575
- **called from:**
- `src/agent_loop.py:24615`
- `src/agent_loop.py:24717`
- `src/agent_loop.py:24724`

## `_build_route_request_state` — function (async), line 24726
- **called from:**
- `src/agent_loop.py:25331`
- `src/agent_loop.py:26911`
- `src/agent_loop.py:27016`
- `src/agent_loop.py:28152`

## `_is_direct_conversation_message` — function, line 25293
- **called from:**
- `src/agent_loop.py:25305`
- `src/agent_loop.py:25309`
- `src/agent_loop.py:25315`

## `_looks_like_unfinished_action_promise` — function, line 25717
- **called from:**
- `src/agent_loop.py:30503`
- `src/agent_loop.py:30610`
- `src/agent_loop.py:30661`
- `src/agent_loop.py:31294`

## `_filter_route_tool_schemas` — function, line 25758
- **called from:**
- `src/agent_loop.py:25828`
- `src/agent_loop.py:25851`
- `src/agent_loop.py:25941`
- `src/agent_loop.py:25949`

## `_tool_schemas_for_route` — function, line 25769
- **called from:**
- `src/agent_loop.py:26782`
- `src/agent_loop.py:26947`

## `_push_approved_progress` — function (async), line 25983
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_run_approved_tool` — function (async), line 25986
- **called from:**
- `src/agent_loop.py:26003`

## `_runtime_candidate` — function, line 26867
- **called from:**
- `src/agent_loop.py:26878`
- `src/agent_loop.py:26882`
- `src/agent_loop.py:26883`

## `_candidate_request` — function (async), line 26903
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_candidate_capability_recovery` — function (async), line 27000
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_apply_candidate_compaction` — function, line 27069
- **called from:**
- `src/agent_loop.py:28084`
- `src/agent_loop.py:28205`
- `src/agent_loop.py:28215`
- `src/agent_loop.py:28238`

## `_finalize_round_usage` — function, line 27103
- **called from:**
- `src/agent_loop.py:27187`
- `src/agent_loop.py:27322`
- `src/agent_loop.py:27641`
- `src/agent_loop.py:27658`
- `src/agent_loop.py:27815`
- `src/agent_loop.py:27831`
- `src/agent_loop.py:27847`
- `src/agent_loop.py:27993`
- `src/agent_loop.py:28389`

## `_push_progress` — function (async), line 33953
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_run_tool` — function (async), line 33956
- **called from:**
- `src/agent_loop.py:34010`

## `_calendar_time_label` — function, line 35467
- **called from:**
- `src/agent_loop.py:35500`
- `src/agent_loop.py:35507`
