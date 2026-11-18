# `src/agent_loop.py` — definitions & call sites

642 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_local_media_discovery_call_allowed` — function, line 123
- **called from:**
- `src/agent_loop.py:33677`
- `tests/test_workspace_artifact_tool_floor.py:1695`
- `tests/test_workspace_artifact_tool_floor.py:1696`
- `tests/test_workspace_artifact_tool_floor.py:1697`
- `tests/test_workspace_artifact_tool_floor.py:1698`
- `tests/test_workspace_artifact_tool_floor.py:1701`
- `tests/test_workspace_artifact_tool_floor.py:1702`
- `tests/test_workspace_artifact_tool_floor.py:1705`
- `tests/test_workspace_artifact_tool_floor.py:1706`

## `_resolved_tool_call_id` — function, line 147
- **called from:**
- `src/agent_loop.py:32661`
- `tests/test_tool_event_call_ids.py:5`
- `tests/test_tool_event_call_ids.py:22`
- `tests/test_tool_event_call_ids.py:23`
- `tests/test_tool_event_call_ids.py:30`
- `tests/test_tool_event_call_ids.py:37`

## `_normalize_model_tool_surface` — function, line 183
- **called from:**
- `src/agent_loop.py:349`
- `src/agent_loop.py:397`
- `src/agent_loop.py:25772`
- `src/agent_loop.py:26800`
- `src/agent_loop.py:26829`

## `_route_thinking_policy` — function, line 188
- **called from:**
- `src/agent_loop.py:217`

## `_thinking_mode_for_route` — function, line 193
- **called from:**
- `src/agent_loop.py:22735`
- `src/agent_loop.py:25268`
- `tests/test_model_tool_modes.py:64`
- `tests/test_model_tool_modes.py:69`
- `tests/test_model_tool_modes.py:77`
- `tests/test_model_tool_modes.py:95`

## `_qwen_tool_router_output_budget` — function, line 227
- **called from:**
- `src/agent_loop.py:22032`
- `tests/test_minimal_native_tool_prompt.py:293`
- `tests/test_minimal_native_tool_prompt.py:294`

## `_allow_visual_tool_evidence_for_model` — function, line 237
- **called from:**
- `src/agent_loop.py:26419`
- `src/agent_loop.py:36899`
- `src/agent_loop.py:38109`
- `tests/test_minimal_native_tool_prompt.py:295`
- `tests/test_minimal_native_tool_prompt.py:298`
- `tests/test_minimal_native_tool_prompt.py:299`

## `_malformed_native_tool_recovery_instruction` — function, line 243
- **called from:**
- `tests/test_minimal_native_tool_prompt.py:302`

## `_looks_like_explicit_web_search_request` — function, line 256
- **called from:**
- `src/agent_loop.py:29377`
- `tests/test_minimal_native_tool_prompt.py:27`
- `tests/test_minimal_native_tool_prompt.py:34`

## `_repeated_artifact_mutation_can_finish` — function, line 283
- **called from:**
- `src/agent_loop.py:32594`
- `tests/test_minimal_native_tool_prompt.py:40`
- `tests/test_minimal_native_tool_prompt.py:44`
- `tests/test_minimal_native_tool_prompt.py:48`

## `_malformed_write_needs_body_handoff` — function, line 298
- **called from:**
- `src/agent_loop.py:28494`
- `tests/test_minimal_native_tool_prompt.py:55`
- `tests/test_minimal_native_tool_prompt.py:60`
- `tests/test_minimal_native_tool_prompt.py:65`

## `_post_finish_inspection_should_converge` — function, line 316
- **called from:**
- `src/agent_loop.py:36949`
- `tests/test_minimal_native_tool_prompt.py:81`
- `tests/test_minimal_native_tool_prompt.py:82`
- `tests/test_minimal_native_tool_prompt.py:85`

## `_parse_model_tool_modes` — function, line 337
- **called from:**
- `src/agent_loop.py:8818`
- `tests/test_model_tool_modes.py:28`

## `_model_id_tokens` — function, line 355
- **called from:**
- `src/agent_loop.py:374`
- `src/agent_loop.py:379`

## `_model_tool_mode_for_model` — function, line 360
- **called from:**
- `src/agent_loop.py:8819`

## `_apply_tool_surface_to_schemas` — function, line 393
- **called from:**
- `src/agent_loop.py:25842`
- `src/agent_loop.py:25913`
- `src/agent_loop.py:25947`
- `tests/test_model_tool_modes.py:50`
- `tests/test_model_tool_modes.py:58`

## `_contract_allows_early_completion` — function, line 406
- **called from:**
- `src/agent_loop.py:22037`
- `src/agent_loop.py:22117`
- `src/agent_loop.py:22219`
- `src/agent_loop.py:22327`
- `src/agent_loop.py:22503`
- `src/agent_loop.py:22544`
- `tests/test_contract_prompt_conversation.py:74`

## `_contract_prompt_domains` — function, line 417
- **called from:**
- `src/agent_loop.py:23407`
- `tests/test_contract_prompt_conversation.py:68`

## `_contract_allows_single_action_terminal` — function, line 427
- **called from:**
- `src/agent_loop.py:21750`
- `src/agent_loop.py:36709`
- `src/agent_loop.py:36748`
- `src/agent_loop.py:36759`
- `src/agent_loop.py:36770`
- `tests/test_contract_prompt_conversation.py:78`
- `tests/test_contract_prompt_conversation.py:79`
- `tests/test_contract_prompt_conversation.py:80`

## `_request_has_compound_actions` — function, line 432
- **called from:**
- `src/agent_loop.py:21751`
- `src/agent_loop.py:27340`
- `tests/test_tool_policy.py:1996`
- `tests/test_tool_policy.py:1999`
- `tests/test_tool_policy.py:2004`

## `_request_forbids_execution_retry` — function, line 459
- **called from:**
- `src/agent_loop.py:25628`
- `tests/test_contract_prompt_conversation.py:119`
- `tests/test_contract_prompt_conversation.py:123`

## `_contract_mutation_signature` — function, line 477
- **called from:**
- `src/agent_loop.py:32578`
- `src/agent_loop.py:33565`
- `src/agent_loop.py:34046`
- `tests/test_contract_prompt_conversation.py:86`
- `tests/test_contract_prompt_conversation.py:104`
- `tests/test_contract_prompt_conversation.py:109`

## `_has_accepted_contract_tool_call` — function, line 498
- **called from:**
- `src/agent_loop.py:29497`

## `_required_safe_read_operation` — function, line 505
- **called from:**
- `src/agent_loop.py:27343`
- `src/agent_loop.py:28586`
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

## `field` — function, line 514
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
- `src/agent_loop.py:516`
- `src/agent_loop.py:516`
- `src/agent_loop.py:516`
- `src/agent_loop.py:516`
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

## `_required_read_native_id` — function, line 540
- **called from:**
- `src/agent_loop.py:28597`

## `canonical_name` — function, line 543
- **called from:**
- `src/agent_loop.py:547`
- `src/agent_loop.py:547`

## `_required_read_summary` — function, line 559
- **called from:**
- `src/agent_loop.py:599`
- `tests/test_required_read_operation.py:100`
- `tests/test_required_read_operation.py:109`
- `tests/test_required_read_operation.py:112`

## `_dispatch_required_safe_read` — function (async), line 595
- **called from:**
- `src/agent_loop.py:28600`
- `tests/test_required_read_operation.py:119`

## `_tool_rejection_reason` — function, line 603
- **called from:**
- `src/agent_loop.py:33835`
- `tests/test_runtime_behavior_regressions.py:204`

## `_canonical_native_tool_name_for_offered` — function, line 688
- **called from:**
- `src/agent_loop.py:15709`

## `_native_tool_name_was_accepted` — function, line 706
- **called from:**
- `src/agent_loop.py:28455`
- `tests/test_tool_resolution_audit_aliases.py:7`
- `tests/test_tool_resolution_audit_aliases.py:8`
- `tests/test_tool_resolution_audit_aliases.py:9`
- `tests/test_tool_resolution_audit_aliases.py:13`

## `_normalize_native_alias_arguments` — function, line 726
- **called from:**
- `src/agent_loop.py:15713`

## `_redirect_local_html_inspection_call` — function, line 747
- **called from:**
- `src/agent_loop.py:15718`

## `_drop_legacy_email_alias_schemas_when_mcp_available` — function, line 772
- **called from:**
- `src/agent_loop.py:25912`
- `src/agent_loop.py:25946`

## `_is_qwen38_tool_router` — function, line 877
- **called from:**
- `src/agent_loop.py:210`
- `src/agent_loop.py:240`
- `src/agent_loop.py:14751`
- `src/agent_loop.py:22019`
- `src/agent_loop.py:22713`
- `src/agent_loop.py:23635`
- `src/agent_loop.py:23696`
- `src/agent_loop.py:25096`
- `src/agent_loop.py:25264`
- `src/agent_loop.py:37830`
- `src/agent_loop.py:37853`
- `tests/test_minimal_native_tool_prompt.py:277`
- `tests/test_minimal_native_tool_prompt.py:278`
- `tests/test_minimal_native_tool_prompt.py:279`
- `tests/test_minimal_native_tool_prompt.py:280`

## `_explicitly_avoids_web_lookup` — function, line 888
- **called from:**
- `src/agent_loop.py:1185`
- `src/agent_loop.py:9394`
- `src/agent_loop.py:22001`

## `_looks_like_explicit_plan_request` — function, line 898
- **called from:**
- `src/agent_loop.py:21974`
- `src/agent_loop.py:21977`
- `tests/test_agent_rounds_exhausted.py:888`
- `tests/test_agent_rounds_exhausted.py:891`
- `tests/test_tool_policy.py:145`

## `_schema_map` — function, line 920
- **called from:**
- `src/agent_loop.py:8530`

## `_schema_usage_sketch` — function, line 931
- **called from:**
- `src/agent_loop.py:1003`

## `_tool_one_liner` — function, line 946
- **called from:**
- `src/agent_loop.py:8529`

## `_schema_one_liner` — function, line 995
- **called from:**
- `src/agent_loop.py:8533`

## `_looks_like_explicit_browser_interaction` — function, line 1018
- **called from:**
- `src/agent_loop.py:1279`
- `src/agent_loop.py:8106`
- `src/agent_loop.py:9120`
- `src/agent_loop.py:9408`
- `src/agent_loop.py:11252`
- `src/agent_loop.py:11334`
- `src/agent_loop.py:23186`
- `src/agent_loop.py:23330`
- `src/agent_loop.py:23477`
- `src/agent_loop.py:23546`
- `src/agent_loop.py:23718`
- `src/agent_loop.py:23734`
- `src/agent_loop.py:23817`
- `src/agent_loop.py:23970`
- `tests/test_private_browser_tool.py:478`
- `tests/test_private_browser_tool.py:481`
- `tests/test_private_browser_tool.py:484`
- `tests/test_private_browser_tool.py:487`
- `tests/test_tool_policy.py:110`
- `tests/test_tool_policy.py:961`

## `_parse_explicit_private_browser_inspection` — function, line 1050
- **called from:**
- `src/agent_loop.py:9407`
- `src/agent_loop.py:29021`
- `tests/test_tool_policy.py:64`
- `tests/test_tool_policy.py:72`
- `tests/test_tool_policy.py:83`
- `tests/test_tool_policy.py:98`
- `tests/test_tool_policy.py:127`

## `_looks_like_map_browser_request` — function, line 1115
- **called from:**
- `src/agent_loop.py:8107`
- `src/agent_loop.py:21998`
- `src/agent_loop.py:23187`
- `tests/test_tool_policy.py:1064`

## `_looks_like_youtube_tool_turn` — function, line 1137
- **called from:**
- `src/agent_loop.py:1277`
- `src/agent_loop.py:7638`
- `src/agent_loop.py:8102`
- `src/agent_loop.py:21997`
- `tests/test_redos_core_parsers.py:435`

## `_explicitly_named_personal_tools` — function, line 1172
- **called from:**
- `src/agent_loop.py:23919`
- `tests/test_explicit_personal_tool_routing.py:6`
- `tests/test_explicit_personal_tool_routing.py:13`
- `tests/test_explicit_personal_tool_routing.py:14`

## `_qwen38_router_tool_names` — function, line 1182
- **called from:**
- `src/agent_loop.py:23697`
- `src/agent_loop.py:23742`
- `src/agent_loop.py:24117`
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

## `_parse_explicit_skill_request` — function, line 1288
- **called from:**
- `src/agent_loop.py:29008`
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

## `_parse_qwen_explicit_create_request` — function, line 1419
- **called from:**
- `src/agent_loop.py:27372`
- `src/agent_loop.py:29138`
- `tests/test_minimal_native_tool_prompt.py:1170`
- `tests/test_minimal_native_tool_prompt.py:1178`
- `tests/test_minimal_native_tool_prompt.py:1186`
- `tests/test_minimal_native_tool_prompt.py:1194`
- `tests/test_minimal_native_tool_prompt.py:1201`
- `tests/test_minimal_native_tool_prompt.py:1207`
- `tests/test_tool_policy.py:2198`
- `tests/test_tool_policy.py:2825`

## `_nth_weekday` — function, line 1599
- **called from:**
- `src/agent_loop.py:1609`
- `src/agent_loop.py:1615`

## `_parse_explicit_open_panel_request` — function, line 1658
- **called from:**
- `src/agent_loop.py:4915`
- `src/agent_loop.py:29005`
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

## `_parse_explicit_theme_change_request` — function, line 1793
- **called from:**
- `src/agent_loop.py:29023`
- `tests/test_tool_policy.py:2305`
- `tests/test_tool_policy.py:2310`

## `_calendar_open_panel_snapshot_command` — function, line 1817
- **called from:**
- `src/agent_loop.py:35617`

## `_inherit_calendar_open_range_from_tool_events` — function, line 1870
- **called from:**
- `src/agent_loop.py:34561`
- `tests/test_minimal_native_tool_prompt.py:938`

## `_fabricated_calendar_event_anchor_without_tool` — function, line 1922
- **called from:**
- `src/agent_loop.py:31556`
- `tests/test_tool_policy.py:2463`
- `tests/test_tool_policy.py:2467`

## `_calendar_anchor_was_already_persisted` — function, line 1933
- **called from:**
- `src/agent_loop.py:31559`
- `tests/test_minimal_native_tool_prompt.py:1061`
- `tests/test_minimal_native_tool_prompt.py:1064`

## `_calendar_expected_mutation_actions` — function, line 1949
- **called from:**
- `src/agent_loop.py:31558`
- `src/agent_loop.py:31563`
- `src/agent_loop.py:32036`
- `tests/test_tool_policy.py:2473`

## `_has_successful_calendar_action_evidence` — function, line 1962
- **called from:**
- `src/agent_loop.py:31561`
- `src/agent_loop.py:32040`
- `tests/test_tool_policy.py:2475`
- `tests/test_tool_policy.py:2485`

## `_has_calendar_mutation_then_verification` — function, line 1990
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_state_manager_expected_action` — function, line 2014
- **called from:**
- `src/agent_loop.py:31470`
- `tests/test_state_manager_intent_boundaries.py:11`
- `tests/test_state_manager_intent_boundaries.py:17`
- `tests/test_state_manager_intent_boundaries.py:23`

## `_actions` — function, line 2044
- **called from:**
- `src/agent_loop.py:2064`
- `src/agent_loop.py:2079`

## `_has_successful_state_manager_evidence` — function, line 2124
- **called from:**
- `src/agent_loop.py:29520`
- `src/agent_loop.py:31512`

## `_tool_block_action` — function, line 2170
- **called from:**
- `src/agent_loop.py:2190`
- `src/agent_loop.py:29523`
- `src/agent_loop.py:29533`

## `_memory_search_precedes_unrequested_list` — function, line 2183
- **called from:**
- `src/agent_loop.py:30136`
- `tests/test_tui_round_cap.py:425`
- `tests/test_tui_round_cap.py:426`

## `_drop_rejected_round_response` — function, line 2196
- **called from:**
- `src/agent_loop.py:28720`
- `src/agent_loop.py:30587`
- `src/agent_loop.py:30740`
- `src/agent_loop.py:30786`
- `src/agent_loop.py:30807`
- `src/agent_loop.py:30835`
- `src/agent_loop.py:30888`
- `src/agent_loop.py:31017`
- `src/agent_loop.py:31067`
- `src/agent_loop.py:31169`
- `src/agent_loop.py:31439`
- `src/agent_loop.py:31608`
- `src/agent_loop.py:31736`
- `src/agent_loop.py:32051`
- `tests/test_tool_policy.py:2500`

## `_calendar_lookup_requires_fresh_tool` — function, line 2210
- **called from:**
- `src/agent_loop.py:31523`
- `tests/test_tool_policy.py:2010`
- `tests/test_tool_policy.py:2249`
- `tests/test_tool_policy.py:2254`
- `tests/test_tool_policy.py:2259`
- `tests/test_tui_round_cap.py:407`

## `_looks_like_agent_reasoning_preamble` — function, line 2258
- **called from:**
- `src/agent_loop.py:30660`
- `src/agent_loop.py:30812`
- `src/agent_loop.py:36370`
- `src/agent_loop.py:36717`
- `src/agent_loop.py:37814`
- `src/agent_loop.py:38322`
- `src/agent_loop.py:38417`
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

## `_strip_trailing_done` — function, line 2354
- **called from:**
- `src/agent_loop.py:37956`
- `tests/test_redos_core_parsers.py:214`

## `_strip_trailing_answer_promise` — function, line 2361
- **called from:**
- `src/agent_loop.py:30782`
- `tests/test_tool_policy.py:2046`
- `tests/test_tool_policy.py:2053`

## `_parse_qwen_explicit_recurring_task_request` — function, line 2387
- **called from:**
- `src/agent_loop.py:29006`

## `_parse_explicit_task_state_request` — function, line 2469
- **called from:**
- `src/agent_loop.py:29007`
- `tests/test_tool_policy.py:2315`
- `tests/test_tool_policy.py:2324`

## `_hhmm` — function, line 2486
- **called from:**
- `src/agent_loop.py:2509`

## `_parse_explicit_memory_state_request` — function, line 2532
- **called from:**
- `src/agent_loop.py:29009`

## `_parse_explicit_memory_lookup_request` — function, line 2563
- **called from:**
- `src/agent_loop.py:22499`
- `src/agent_loop.py:29014`
- `tests/test_minimal_native_tool_prompt.py:438`
- `tests/test_tool_policy.py:223`
- `tests/test_tool_policy.py:2149`

## `_parse_qwen_explicit_note_delete` — function, line 2602
- **called from:**
- `src/agent_loop.py:25517`
- `src/agent_loop.py:26044`
- `tests/test_minimal_native_tool_prompt.py:1333`
- `tests/test_minimal_native_tool_prompt.py:1336`

## `_space_field_leaders` — function, line 2617
- **called from:**
- `src/agent_loop.py:2699`
- `src/agent_loop.py:2846`

## `_payload_fields` — function, line 2621
- **called from:**
- `src/agent_loop.py:2722`
- `src/agent_loop.py:4890`
- `tests/test_codeql_induced_redos.py:45`

## `tail` — function, line 2629
- **called from:**
- `src/text_scanning.py:232`
- `src/text_scanning.py:250`
- `static/js/galleryEditor.js:8383`
- `static/js/streamingRenderer.js:15`
- `static/js/streamingRenderer.js:34`

## `tail` — function, line 2652
- **called from:**
- `src/text_scanning.py:232`
- `src/text_scanning.py:250`
- `static/js/galleryEditor.js:8383`
- `static/js/streamingRenderer.js:15`
- `static/js/streamingRenderer.js:34`

## `tail` — function, line 2690
- **called from:**
- `src/text_scanning.py:232`
- `src/text_scanning.py:250`
- `static/js/galleryEditor.js:8383`
- `static/js/streamingRenderer.js:15`
- `static/js/streamingRenderer.js:34`

## `_captures_after_first_prefix` — function, line 2702
- **called from:**
- `src/agent_loop.py:2732`
- `src/agent_loop.py:3507`
- `src/agent_loop.py:4945`
- `src/agent_loop.py:5946`
- `src/agent_loop.py:11467`
- `src/agent_loop.py:11473`
- `tests/test_redos_core_parsers.py:630`

## `_parse_qwen_explicit_note_update` — function, line 2725
- **called from:**
- `src/agent_loop.py:25524`
- `src/agent_loop.py:26048`
- `src/agent_loop.py:26106`
- `src/agent_loop.py:26111`

## `_parse_qwen_explicit_note_search` — function, line 2742
- **called from:**
- `src/agent_loop.py:25519`

## `_parse_qwen_explicit_note_view` — function, line 2759
- **called from:**
- `src/agent_loop.py:25520`
- `tests/test_tui_round_cap.py:430`
- `tests/test_tui_round_cap.py:433`

## `_is_qwen_explicit_model_list_request` — function, line 2777
- **called from:**
- `src/agent_loop.py:2969`
- `src/agent_loop.py:29259`
- `tests/test_tool_policy.py:2787`
- `tests/test_tool_policy.py:2790`
- `tests/test_tool_policy.py:2793`
- `tests/test_tui_round_cap.py:934`
- `tests/test_tui_round_cap.py:936`

## `_is_qwen_explicit_endpoint_list_request` — function, line 2806
- **called from:**
- `src/agent_loop.py:2967`
- `src/agent_loop.py:29255`
- `tests/test_config_file_settings_routing.py:27`
- `tests/test_config_file_settings_routing.py:32`

## `_pipeline_request_parts` — function, line 2834
- **called from:**
- `src/agent_loop.py:2852`
- `tests/test_codeql_induced_redos.py:57`
- `tests/test_redos_core_parsers.py:632`

## `tail` — function, line 2843
- **called from:**
- `src/text_scanning.py:232`
- `src/text_scanning.py:250`
- `static/js/galleryEditor.js:8383`
- `static/js/streamingRenderer.js:15`
- `static/js/streamingRenderer.js:34`

## `_parse_explicit_pipeline_request` — function, line 2850
- **called from:**
- `src/agent_loop.py:2893`
- `tests/test_tool_policy.py:3330`

## `_parse_explicit_teacher_request` — function, line 2862
- **called from:**
- `src/agent_loop.py:29022`
- `tests/test_tool_policy.py:132`
- `tests/test_tool_policy.py:140`

## `_parse_qwen_explicit_admin_request` — function, line 2877
- **called from:**
- `src/agent_loop.py:27375`
- `src/agent_loop.py:29016`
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

## `_looks_like_explicit_app_settings_request` — function, line 2986
- **called from:**
- `src/agent_loop.py:2950`
- `src/agent_loop.py:11316`

## `_recent_session_id_for_title` — function, line 3019
- **called from:**
- `src/agent_loop.py:3148`
- `src/agent_loop.py:3206`

## `_recent_cookbook_session_id` — function, line 3043
- **called from:**
- `src/agent_loop.py:3090`

## `_parse_explicit_cookbook_task_action` — function, line 3078
- **called from:**
- `src/agent_loop.py:27357`
- `tests/test_tool_policy.py:2769`
- `tests/test_tool_policy.py:2775`
- `tests/test_tool_policy.py:3283`

## `_parse_qwen_explicit_session_action` — function, line 3107
- **called from:**
- `src/agent_loop.py:27354`
- `src/agent_loop.py:29020`
- `tests/test_tool_policy.py:2708`
- `tests/test_tool_policy.py:2721`
- `tests/test_tool_policy.py:2934`
- `tests/test_tool_policy.py:2945`
- `tests/test_tool_policy.py:2949`

## `_parse_qwen_explicit_session_create` — function, line 3154
- **called from:**
- `src/agent_loop.py:27355`
- `src/agent_loop.py:29017`
- `tests/test_tool_policy.py:2955`

## `_parse_qwen_explicit_session_send` — function, line 3190
- **called from:**
- `src/agent_loop.py:27356`
- `tests/test_tool_policy.py:2744`

## `_session_find_query_capture` — function, line 3225
- **called from:**
- `tests/test_redos_core_parsers.py:634`

## `_parse_qwen_explicit_session_find` — function, line 3239
- **called from:**
- `tests/test_tool_policy.py:2963`
- `tests/test_tool_policy.py:2967`
- `tests/test_tool_policy.py:2973`

## `_parse_qwen_explicit_chat_transcript_search` — function, line 3248
- **called from:**
- `src/agent_loop.py:27144`
- `src/agent_loop.py:27373`
- `src/agent_loop.py:29018`
- `tests/test_tool_policy.py:2978`
- `tests/test_tool_policy.py:2984`

## `_parse_qwen_explicit_resolve_contact` — function, line 3266
- **called from:**
- `src/agent_loop.py:29150`
- `tests/test_tool_policy.py:2992`
- `tests/test_tool_policy.py:2996`

## `_has_successful_tool_evidence` — function, line 3286
- **called from:**
- `src/agent_loop.py:29503`
- `src/agent_loop.py:31195`
- `tests/test_tool_policy.py:3166`

## `_summary_for_preemptive_admin_session_tool` — function, line 3308
- **called from:**
- `src/agent_loop.py:27645`

## `_is_email_account_identity_request` — function, line 3363
- **called from:**
- `src/agent_loop.py:29054`
- `src/agent_loop.py:29189`
- `tests/test_tool_policy.py:2074`
- `tests/test_tool_policy.py:2075`
- `tests/test_tool_policy.py:2076`
- `tests/test_tool_policy.py:2077`
- `tests/test_tool_policy.py:2078`

## `_is_qwen_explicit_latest_email_request` — function, line 3391
- **called from:**
- `src/agent_loop.py:23237`
- `src/agent_loop.py:29248`
- `src/agent_loop.py:34885`
- `tests/test_tui_round_cap.py:941`
- `tests/test_tui_round_cap.py:943`

## `_is_explicit_latest_email_open_request` — function, line 3425
- **called from:**
- `src/agent_loop.py:23236`
- `src/agent_loop.py:29803`
- `src/agent_loop.py:34722`

## `_parse_qwen_explicit_email_search_request` — function, line 3451
- **called from:**
- `src/agent_loop.py:3570`
- `src/agent_loop.py:23239`
- `src/agent_loop.py:29149`
- `src/agent_loop.py:29790`
- `src/agent_loop.py:34721`

## `_parse_qwen_explicit_email_topic_bulk_action_request` — function, line 3487
- **called from:**
- `src/agent_loop.py:27337`
- `src/agent_loop.py:27346`
- `src/agent_loop.py:27502`
- `src/agent_loop.py:29103`
- `src/agent_loop.py:29146`
- `src/agent_loop.py:34684`
- `tests/test_agent_loop.py:110`

## `_parse_explicit_email_uid_action` — function, line 3521
- **called from:**
- `src/agent_loop.py:27358`
- `tests/test_tool_policy.py:2833`
- `tests/test_tool_policy.py:2843`
- `tests/test_tool_policy.py:2853`
- `tests/test_tool_policy.py:2859`
- `tests/test_tool_policy.py:2862`
- `tests/test_tool_policy.py:2868`

## `_parse_explicit_email_search_tool` — function, line 3569
- **called from:**
- `src/agent_loop.py:27371`
- `tests/test_tool_policy.py:2876`
- `tests/test_tool_policy.py:2887`

## `_parse_qwen_explicit_spam_scan_request` — function, line 3578
- **called from:**
- `src/agent_loop.py:23238`
- `src/agent_loop.py:29079`
- `src/agent_loop.py:29143`
- `src/agent_loop.py:29764`
- `tests/test_tool_policy.py:3411`
- `tests/test_tool_policy.py:3416`

## `_parse_qwen_explicit_unsubscribe_scan_request` — function, line 3601
- **called from:**
- `src/agent_loop.py:29073`
- `src/agent_loop.py:29141`
- `tests/test_tool_policy.py:3018`

## `_parse_qwen_explicit_unsubscribe_email_request` — function, line 3614
- **called from:**
- `src/agent_loop.py:29067`
- `src/agent_loop.py:29142`
- `tests/test_tool_policy.py:3025`
- `tests/test_tool_policy.py:3033`

## `_parse_qwen_explicit_download_attachment_request` — function, line 3632
- **called from:**
- `src/agent_loop.py:29061`
- `src/agent_loop.py:29140`
- `tests/test_tool_policy.py:3002`
- `tests/test_tool_policy.py:3009`

## `_parse_qwen_explicit_blocked_sender_list_request` — function, line 3653
- **called from:**
- `src/agent_loop.py:29147`

## `_parse_qwen_explicit_block_sender_request` — function, line 3666
- **called from:**
- `src/agent_loop.py:29091`
- `src/agent_loop.py:29144`
- `tests/test_tool_policy.py:3057`
- `tests/test_tool_policy.py:3065`

## `_parse_qwen_explicit_bulk_email_request` — function, line 3684
- **called from:**
- `src/agent_loop.py:29097`
- `src/agent_loop.py:29145`
- `tests/test_tool_policy.py:3038`
- `tests/test_tool_policy.py:3045`
- `tests/test_tool_policy.py:3052`

## `_parse_qwen_explicit_unblock_sender_request` — function, line 3715
- **called from:**
- `src/agent_loop.py:29148`

## `_email_relative_date_range` — function, line 3725
- **called from:**
- `src/agent_loop.py:3753`

## `_parse_qwen_explicit_email_date_list_request` — function, line 3747
- **called from:**
- `src/agent_loop.py:29242`
- `src/agent_loop.py:29777`

## `_looks_like_effectful_request` — function, line 3800
- **called from:**
- `src/agent_loop.py:3839`

## `_looks_like_tool_claim_narration` — function, line 3805
- **called from:**
- `src/agent_loop.py:31684`
- `src/agent_loop.py:38612`

## `_recent_user_request_is_effectful` — function, line 3814
- **called from:**
- `src/agent_loop.py:31683`
- `src/agent_loop.py:38611`

## `_looks_like_conclusion` — function, line 3867
- **called from:**
- `src/agent_loop.py:31687`

## `_tools_ran_in_history_since_last_user` — function, line 3883
- **called from:**
- `src/agent_loop.py:31688`

## `_qwen_no_tool_boundary_answer` — function, line 3900
- **called from:**
- `src/agent_loop.py:22324`
- `tests/test_tool_policy.py:2089`
- `tests/test_tool_policy.py:2092`
- `tests/test_tool_policy.py:2095`

## `_parse_qwen_explicit_calendar_delete` — function, line 4056
- **called from:**
- `src/agent_loop.py:25528`
- `src/agent_loop.py:33428`
- `tests/test_minimal_native_tool_prompt.py:1343`
- `tests/test_minimal_native_tool_prompt.py:1346`
- `tests/test_minimal_native_tool_prompt.py:1357`

## `_parse_qwen_explicit_calendar_move` — function, line 4090
- **called from:**
- `src/agent_loop.py:29152`
- `src/agent_loop.py:33364`

## `_parse_qwen_explicit_calendar_absence_verify` — function, line 4161
- **called from:**
- `src/agent_loop.py:25529`
- `tests/test_minimal_native_tool_prompt.py:1349`

## `_parse_qwen_explicit_memory_search` — function, line 4192
- **called from:**
- `src/agent_loop.py:25679`
- `tests/test_minimal_native_tool_prompt.py:1363`
- `tests/test_minimal_native_tool_prompt.py:1366`

## `_parse_qwen_explicit_memory_delete` — function, line 4208
- **called from:**
- `src/agent_loop.py:25680`
- `src/agent_loop.py:26055`
- `tests/test_minimal_native_tool_prompt.py:1371`

## `_qwen_memory_id_from_search_output` — function, line 4225
- **called from:**
- `src/agent_loop.py:26185`
- `src/agent_loop.py:36176`

## `_extract_memory_add_text_from_user` — function, line 4243
- **called from:**
- `src/agent_loop.py:29015`
- `src/agent_loop.py:33069`

## `_parse_qwen_explicit_document_request` — function, line 4262
- **called from:**
- `src/agent_loop.py:29139`
- `tests/test_minimal_native_tool_prompt.py:1377`
- `tests/test_minimal_native_tool_prompt.py:1383`
- `tests/test_tool_policy.py:2333`

## `_parse_qwen_document_absence_verify` — function, line 4294
- **called from:**
- `src/agent_loop.py:33178`

## `_parse_qwen_explicit_contact_request` — function, line 4319
- **called from:**
- `src/agent_loop.py:29151`
- `tests/test_minimal_native_tool_prompt.py:1389`

## `_compact_openai_tool_schema` — function, line 4367
- **called from:**
- `scripts/compare_compact_tool_inventory.py:36`
- `src/agent_loop.py:401`

## `scrub` — function, line 4368
- **called from:**
- `src/agent_loop.py:4374`
- `src/agent_loop.py:4377`
- `src/agent_loop.py:4380`

## `_model_request_capture_enabled` — function, line 4387
- **called from:**
- `src/agent_loop.py:27670`
- `tests/test_model_request_snapshot.py:6`
- `tests/test_model_request_snapshot.py:8`

## `_model_request_snapshot` — function, line 4396
- **called from:**
- `src/agent_loop.py:27682`
- `tests/test_model_request_snapshot.py:14`

## `_safe_runtime_value` — function, line 4423
- **called from:**
- `src/agent_loop.py:4435`
- `src/agent_loop.py:4438`
- `src/agent_loop.py:4442`
- `src/agent_loop.py:4449`
- `src/agent_loop.py:4452`
- `src/agent_loop.py:4466`
- `src/agent_loop.py:4483`
- `src/agent_loop.py:4493`
- `src/agent_loop.py:4495`
- `src/agent_loop.py:4509`
- `src/agent_loop.py:14810`
- `src/agent_loop.py:14812`

## `_client_runtime_context_message` — function, line 4429
- **called from:**
- `src/agent_loop.py:14793`
- `tests/test_agent_runtime_context.py:653`
- `tests/test_native_terminal_context.py:53`

## `_backend_runtime_context_message` — function, line 4505
- **called from:**
- `src/agent_loop.py:14790`

## `_workspace_agents_context_message` — function, line 4528
- **called from:**
- `src/agent_loop.py:14796`

## `_expand_browser_mcp_tools` — function, line 4564
- **called from:**
- `src/agent_loop.py:23359`

## `_should_hide_raw_browser_mcp` — function, line 4597
- **called from:**
- `src/agent_loop.py:4577`
- `src/agent_loop.py:4620`
- `src/agent_loop.py:4637`

## `_with_raw_browser_mcp_hidden` — function, line 4605
- **called from:**
- `src/agent_loop.py:14867`

## `_filter_raw_browser_mcp_schemas` — function, line 4633
- **called from:**
- `src/agent_loop.py:14874`

## `_looks_like_notes_list_request` — function, line 4645
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_note_list_summary_from_tool_output` — function, line 4655
- **called from:**
- `src/agent_loop.py:13899`
- `src/agent_loop.py:35049`
- `src/agent_loop.py:38412`
- `src/clean_agent_preview.py:1045`
- `tests/test_minimal_native_tool_prompt.py:844`
- `tests/test_minimal_native_tool_prompt.py:864`
- `tests/test_minimal_native_tool_prompt.py:880`

## `_note_title_id_pairs_from_tool_output` — function, line 4713
- **called from:**
- `src/agent_loop.py:4758`
- `src/agent_loop.py:34984`
- `tests/test_tool_policy.py:2643`

## `add_pair` — function, line 4720
- **called from:**
- `src/agent_loop.py:4732`
- `src/agent_loop.py:4736`
- `src/agent_loop.py:6538`
- `src/agent_loop.py:6542`

## `_linkify_note_titles_from_tool_events` — function, line 4740
- **called from:**
- `src/agent_loop.py:38499`
- `tests/test_minimal_native_tool_prompt.py:852`

## `_notes_expected_actions` — function, line 4787
- **called from:**
- `src/agent_loop.py:5082`
- `src/agent_loop.py:30947`
- `src/agent_loop.py:31003`
- `src/agent_loop.py:31205`
- `src/agent_loop.py:31537`
- `tests/test_tool_policy.py:2523`
- `tests/test_tool_policy.py:2547`

## `_split_note_items` — function, line 4804
- **called from:**
- `src/agent_loop.py:4952`
- `tests/test_redos_core_parsers.py:341`

## `_clean_notes_search_query` — function, line 4812
- **called from:**
- `src/agent_loop.py:4979`
- `src/agent_loop.py:5020`
- `src/agent_loop.py:32946`

## `_notes_general_definition_answer` — function, line 4820
- **called from:**
- `src/agent_loop.py:4922`
- `src/agent_loop.py:30878`

## `_is_personal_tool_definition_turn` — function, line 4855
- **called from:**
- `src/agent_loop.py:2567`
- `src/agent_loop.py:5907`
- `src/agent_loop.py:22490`
- `tests/test_tool_policy.py:2147`

## `_remaining_checklist_name` — function, line 4872
- **called from:**
- `src/agent_loop.py:4977`
- `tests/test_redos_core_parsers.py:636`

## `_inject_datetime_tool_call` — function, line 4894
- **called from:**
- `src/agent_loop.py:16386`

## `_parse_simple_notes_tool_request` — function, line 4908
- **called from:**
- `src/agent_loop.py:30876`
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

## `_notes_body_requested` — function, line 5044
- **called from:**
- `src/agent_loop.py:30967`
- `src/agent_loop.py:34981`
- `src/agent_loop.py:35067`

## `_notes_request_requires_fresh_tool` — function, line 5053
- **called from:**
- `src/agent_loop.py:30994`
- `src/agent_loop.py:31202`
- `src/agent_loop.py:31535`
- `tests/test_tool_policy.py:2506`
- `tests/test_tool_policy.py:2511`
- `tests/test_tool_policy.py:2516`
- `tests/test_tool_policy.py:3079`
- `tests/test_tool_policy.py:3138`

## `_has_successful_notes_action_evidence` — function, line 5085
- **called from:**
- `src/agent_loop.py:31001`
- `src/agent_loop.py:31203`
- `src/agent_loop.py:31535`
- `tests/test_tool_policy.py:2525`
- `tests/test_tool_policy.py:2535`
- `tests/test_tool_policy.py:2550`

## `_memory_list_summary_from_tool_output` — function, line 5123
- **called from:**
- `src/agent_loop.py:13907`
- `src/agent_loop.py:26247`
- `src/agent_loop.py:34227`
- `src/agent_loop.py:38430`
- `src/clean_agent_preview.py:1214`
- `tests/test_agent_search_dedupe.py:58`
- `tests/test_agent_search_dedupe.py:70`
- `tests/test_minimal_native_tool_prompt.py:703`
- `tests/test_skill_deeplink_static.py:62`

## `_document_list_summary_from_tool_output` — function, line 5190
- **called from:**
- `src/agent_loop.py:13913`
- `src/agent_loop.py:34268`
- `src/agent_loop.py:38453`
- `src/clean_agent_preview.py:1078`
- `tests/test_minimal_native_tool_prompt.py:632`
- `tests/test_minimal_native_tool_prompt.py:642`
- `tests/test_minimal_native_tool_prompt.py:643`

## `_document_read_summary_from_tool_output` — function, line 5229
- **called from:**
- `src/agent_loop.py:13915`
- `src/agent_loop.py:38460`
- `tests/test_minimal_native_tool_prompt.py:765`

## `_document_detail_requested` — function, line 5237
- **called from:**
- `src/agent_loop.py:34251`
- `tests/test_minimal_native_tool_prompt.py:754`
- `tests/test_minimal_native_tool_prompt.py:757`

## `_single_document_id_from_tool_output` — function, line 5250
- **called from:**
- `src/agent_loop.py:34252`
- `tests/test_minimal_native_tool_prompt.py:763`
- `tests/test_minimal_native_tool_prompt.py:764`

## `_session_link_from_row` — function, line 5261
- **called from:**
- `src/agent_loop.py:5310`
- `tests/test_redos_core_parsers.py:147`

## `_session_list_summary_from_tool_output` — function, line 5293
- **called from:**
- `src/agent_loop.py:3338`
- `src/agent_loop.py:13931`
- `tests/test_agent_search_dedupe.py:77`
- `tests/test_minimal_native_tool_prompt.py:673`
- `tests/test_redos_core_parsers.py:160`

## `_registry_list_summary_from_tool_output` — function, line 5330
- **called from:**
- `src/agent_loop.py:13909`
- `src/agent_loop.py:13935`
- `tests/test_minimal_native_tool_prompt.py:696`

## `_research_listing_row` — function, line 5349
- **called from:**
- `src/agent_loop.py:5383`
- `tests/test_redos_core_parsers.py:532`

## `_research_list_summary_from_tool_output` — function, line 5371
- **called from:**
- `src/agent_loop.py:13933`
- `tests/test_minimal_native_tool_prompt.py:656`

## `_skill_listing_row` — function, line 5403
- **called from:**
- `src/agent_loop.py:5472`
- `tests/test_redos_core_parsers.py:534`

## `_skills_list_summary_from_tool_output` — function, line 5451
- **called from:**
- `src/agent_loop.py:13939`
- `src/agent_loop.py:36237`
- `src/agent_loop.py:38437`
- `tests/test_minimal_native_tool_prompt.py:603`
- `tests/test_skill_deeplink_static.py:43`

## `_calendar_detail_requested` — function, line 5513
- **called from:**
- `src/agent_loop.py:27309`
- `src/agent_loop.py:35177`
- `src/agent_loop.py:38421`
- `tests/test_minimal_native_tool_prompt.py:784`

## `_calendar_listing_row` — function, line 5526
- **called from:**
- `src/agent_loop.py:5618`
- `tests/test_redos_core_parsers.py:536`

## `_calendar_list_summary_from_tool_output` — function, line 5565
- **called from:**
- `src/agent_loop.py:13903`
- `src/agent_loop.py:27307`
- `src/agent_loop.py:35183`
- `src/agent_loop.py:38419`
- `src/clean_agent_preview.py:1032`
- `tests/test_minimal_native_tool_prompt.py:785`
- `tests/test_minimal_native_tool_prompt.py:786`
- `tests/test_minimal_native_tool_prompt.py:806`

## `format_when` — function, line 5583
- **called from:**
- `src/agent_loop.py:5630`

## `time_label` — function, line 5606
- **called from:**
- `src/agent_loop.py:5611`
- `src/agent_loop.py:5611`
- `src/agent_loop.py:5613`
- `src/agent_loop.py:5613`

## `_ordinal_weekday_monthly_rrule_from_text` — function, line 5682
- **called from:**
- `src/agent_loop.py:1590`
- `src/agent_loop.py:5727`

## `_ambiguous_ordinal_weekday_of_week` — function, line 5699
- **called from:**
- `src/agent_loop.py:5737`

## `_normalize_calendar_ordinal_weekday_rrule` — function, line 5714
- **called from:**
- `src/agent_loop.py:33536`
- `tests/test_minimal_native_tool_prompt.py:1075`
- `tests/test_minimal_native_tool_prompt.py:1091`
- `tests/test_minimal_native_tool_prompt.py:1103`

## `_calendar_ordinal_week_ask_user_block` — function, line 5736
- **called from:**
- `src/agent_loop.py:33378`
- `tests/test_minimal_native_tool_prompt.py:1087`

## `_normalize_calendar_list_range_args` — function, line 5755
- **called from:**
- `src/agent_loop.py:33526`
- `tests/test_minimal_native_tool_prompt.py:1000`
- `tests/test_minimal_native_tool_prompt.py:1016`

## `_week_bounds` — function, line 5783
- **called from:**
- `src/agent_loop.py:5801`
- `src/agent_loop.py:5803`

## `_day_bounds` — function, line 5787
- **called from:**
- `src/agent_loop.py:5805`
- `src/agent_loop.py:5807`

## `_calendar_bounds_for_prompt` — function, line 5842
- **called from:**
- `src/agent_loop.py:5822`
- `src/agent_loop.py:5934`
- `tests/test_tool_policy.py:2141`
- `tests/test_tui_round_cap.py:367`

## `_parse_simple_calendar_tool_request` — function, line 5889
- **called from:**
- `src/agent_loop.py:29153`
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

## `_parse_ambiguous_calendar_date_ask_user` — function, line 5963
- **called from:**
- `src/agent_loop.py:27146`
- `src/agent_loop.py:29158`
- `tests/test_calendar_ordinal_date_guard.py:10`
- `tests/test_calendar_ordinal_date_guard.py:16`
- `tests/test_tool_policy.py:2210`

## `_normalize_calendar_create_relative_args` — function, line 6014
- **called from:**
- `src/agent_loop.py:33531`
- `tests/test_minimal_native_tool_prompt.py:1038`
- `tests/test_minimal_native_tool_prompt.py:1123`

## `_strip_iso_timezone` — function, line 6050
- **called from:**
- `src/agent_loop.py:6075`
- `src/agent_loop.py:6084`

## `_parse_iso` — function, line 6119
- **called from:**
- `src/agent_loop.py:6130`
- `src/agent_loop.py:6146`

## `_recover_manage_email_tool_block` — function, line 6161
- **called from:**
- `src/agent_loop.py:15750`
- `src/agent_loop.py:15758`
- `src/agent_loop.py:15847`

## `_collapse_repeated_email_singletons` — function, line 6226
- **called from:**
- `src/agent_loop.py:15777`
- `src/agent_loop.py:15862`

## `_email_list_summary_from_tool_output` — function, line 6283
- **called from:**
- `src/agent_loop.py:13949`
- `src/agent_loop.py:13958`
- `src/agent_loop.py:38465`
- `tests/test_native_tool_result_threading.py:21`

## `_single_email_uid_from_tool_output` — function, line 6390
- **called from:**
- `src/agent_loop.py:34712`

## `_visible_response_text` — function, line 6402
- **called from:**
- `src/agent_loop.py:2260`
- `src/agent_loop.py:17280`
- `src/agent_loop.py:17327`
- `src/agent_loop.py:29596`
- `src/agent_loop.py:29648`
- `src/agent_loop.py:29703`
- `src/agent_loop.py:29744`
- `src/agent_loop.py:29762`
- `src/agent_loop.py:29775`
- `src/agent_loop.py:29788`
- `src/agent_loop.py:29801`
- `src/agent_loop.py:30655`
- `src/agent_loop.py:30777`
- `src/agent_loop.py:37795`
- `src/agent_loop.py:37876`
- `src/agent_loop.py:37954`
- `src/agent_loop.py:38161`
- `src/agent_loop.py:38279`
- `src/agent_loop.py:38321`
- `src/agent_loop.py:38376`
- `src/agent_loop.py:38410`
- `src/agent_loop.py:38417`
- `src/agent_loop.py:38428`
- `src/agent_loop.py:38435`
- `src/agent_loop.py:38442`
- `src/agent_loop.py:38451`
- `src/agent_loop.py:38458`
- `src/agent_loop.py:38470`
- `src/agent_loop.py:38476`
- `src/agent_loop.py:38484`
- `src/agent_loop.py:38506`
- `tests/test_minimal_native_tool_prompt.py:432`

## `_format_email_summary_item` — function, line 6416
- **called from:**
- `src/agent_loop.py:6368`
- `src/agent_loop.py:6381`

## `_email_subject_uid_pairs_from_tool_output` — function, line 6437
- **called from:**
- `src/agent_loop.py:6491`

## `flush_current` — function, line 6445
- **called from:**
- `src/agent_loop.py:6457`
- `src/agent_loop.py:6462`
- `src/agent_loop.py:6469`

## `_linkify_email_titles_from_tool_events` — function, line 6473
- **called from:**
- `src/agent_loop.py:38500`

## `_calendar_title_uid_pairs_from_tool_event` — function, line 6521
- **called from:**
- `src/agent_loop.py:6547`
- `src/agent_loop.py:6566`

## `add_pair` — function, line 6525
- **called from:**
- `src/agent_loop.py:4732`
- `src/agent_loop.py:4736`
- `src/agent_loop.py:6538`
- `src/agent_loop.py:6542`

## `_single_calendar_uid_from_tool_event` — function, line 6546
- **called from:**
- `src/agent_loop.py:35597`

## `_linkify_calendar_titles_from_tool_events` — function, line 6555
- **called from:**
- `src/agent_loop.py:38501`
- `tests/test_minimal_native_tool_prompt.py:819`

## `_has_successful_calendar_list_evidence` — function, line 6594
- **called from:**
- `src/agent_loop.py:31189`
- `src/agent_loop.py:31529`

## `_has_successful_calendar_tool_evidence` — function, line 6619
- **called from:**
- `src/agent_loop.py:1969`

## `_friendly_email_date` — function, line 6631
- **called from:**
- `src/agent_loop.py:6695`

## `_strip_terminal_delimited_value` — function, line 6646
- **called from:**
- `src/agent_loop.py:6672`
- `src/agent_loop.py:6673`
- `src/agent_loop.py:6681`

## `_email_sender_name` — function, line 6668
- **called from:**
- `src/agent_loop.py:6692`
- `tests/test_redos_core_parsers.py:350`

## `_email_account_label` — function, line 6677
- **called from:**
- `src/agent_loop.py:6698`
- `tests/test_redos_core_parsers.py:351`

## `_format_email_attachment_summary_item` — function, line 6684
- **called from:**
- `src/agent_loop.py:6374`

## `_email_attachment_list_requested` — function, line 6712
- **called from:**
- `src/agent_loop.py:13951`
- `src/agent_loop.py:13960`
- `src/agent_loop.py:38467`

## `_email_read_summary_from_tool_output` — function, line 6717
- **called from:**
- `src/agent_loop.py:6841`
- `src/agent_loop.py:13965`
- `src/agent_loop.py:34815`
- `src/agent_loop.py:38478`

## `_email_attachment_summary_from_tool_output` — function, line 6787
- **called from:**
- `src/agent_loop.py:6962`
- `src/agent_loop.py:13967`
- `src/agent_loop.py:38483`

## `_email_read_summaries_from_tool_events` — function, line 6834
- **called from:**
- `src/agent_loop.py:38257`

## `_strip_horizontal_space_before_lf` — function, line 6847
- **called from:**
- `src/agent_loop.py:6874`
- `tests/test_redos_core_parsers.py:358`

## `_email_read_evidence_from_tool_output` — function, line 6862
- **called from:**
- `src/agent_loop.py:38203`
- `tests/test_email_fact_lookup_completion.py:72`

## `_is_terse_email_lookup_followup` — function, line 6881
- **called from:**
- `src/agent_loop.py:6894`
- `src/agent_loop.py:6903`
- `tests/test_redos_core_parsers.py:550`

## `_email_lookup_request_from_messages` — function, line 6891
- **called from:**
- `src/agent_loop.py:38189`
- `tests/test_email_fact_lookup_completion.py:37`

## `_email_fact_lookup_requested` — function, line 6908
- **called from:**
- `src/agent_loop.py:6946`
- `tests/test_email_fact_lookup_completion.py:43`
- `tests/test_email_fact_lookup_completion.py:44`
- `tests/test_email_fact_lookup_completion.py:45`
- `tests/test_email_fact_lookup_completion.py:46`

## `_email_lookup_needs_post_synthesis` — function, line 6941
- **called from:**
- `src/agent_loop.py:38196`
- `tests/test_email_fact_lookup_completion.py:55`
- `tests/test_email_fact_lookup_completion.py:58`

## `_email_attachment_summaries_from_tool_events` — function, line 6955
- **called from:**
- `src/agent_loop.py:38258`

## `_email_compact_summary_from_read_summaries` — function, line 6968
- **called from:**
- `src/agent_loop.py:38370`

## `_email_summary_requested` — function, line 7029
- **called from:**
- `src/agent_loop.py:7041`
- `src/agent_loop.py:35284`
- `src/agent_loop.py:38369`

## `_email_count_requested` — function, line 7033
- **called from:**
- `src/agent_loop.py:7041`
- `src/agent_loop.py:13941`
- `src/agent_loop.py:35284`

## `_email_direct_listing_requested` — function, line 7037
- **called from:**
- `src/agent_loop.py:13947`
- `src/agent_loop.py:13956`

## `_email_urgent_summary_from_read_summaries` — function, line 7053
- **called from:**
- `src/agent_loop.py:38366`

## `_email_accounts_summary_from_tool_output` — function, line 7116
- **called from:**
- `src/agent_loop.py:13963`

## `_web_fetch_summary_from_tool_output` — function, line 7152
- **called from:**
- `src/agent_loop.py:13977`

## `_load_mcp_disabled_map` — function, line 7181
- **called from:**
- `routes/chat_routes.py:3856`
- `src/agent_loop.py:21448`
- `src/agent_loop.py:22632`
- `src/agent_loop.py:24865`

## `_mentions_workspace_script` — function, line 7522
- **called from:**
- `src/agent_loop.py:7617`
- `src/agent_loop.py:7960`
- `src/agent_loop.py:24381`
- `tests/test_redos_core_parsers.py:258`

## `_mentions_pdf_url` — function, line 7531
- **called from:**
- `routes/chat_routes.py:358`
- `src/agent_loop.py:7635`
- `tests/test_redos_core_parsers.py:259`
- `tests/test_redos_residual_python.py:121`

## `_blocked_network_recovery_tools` — function, line 7537
- **called from:**
- `src/agent_loop.py:24937`
- `src/agent_loop.py:26745`
- `tests/test_network_guard_recovery_routing.py:17`
- `tests/test_network_guard_recovery_routing.py:40`
- `tests/test_network_guard_recovery_routing.py:57`
- `tests/test_network_guard_recovery_routing.py:93`
- `tests/test_network_guard_recovery_routing.py:99`

## `_compact_native_route_tools` — function, line 7580
- **called from:**
- `src/agent_loop.py:24838`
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

## `_compact_native_artifact_tools` — function, line 7909
- **called from:**
- `src/agent_loop.py:8033`
- `src/agent_loop.py:24950`
- `src/agent_loop.py:26805`
- `tests/test_tool_routing_audit.py:97`
- `tests/test_workspace_artifact_tool_floor.py:768`
- `tests/test_workspace_artifact_tool_floor.py:792`
- `tests/test_workspace_artifact_tool_floor.py:808`
- `tests/test_workspace_artifact_tool_floor.py:821`

## `_compact_native_media_analysis_tools` — function, line 7979
- **called from:**
- `src/agent_loop.py:24957`
- `tests/test_tool_policy.py:3451`
- `tests/test_tool_policy.py:3464`

## `_compact_native_artifact_schemas` — function, line 8013
- **called from:**
- `src/agent_loop.py:25919`
- `tests/test_tool_policy.py:3499`
- `tests/test_tool_policy.py:3559`

## `_specialize_inspect_media_schema` — function, line 8052
- **called from:**
- `src/agent_loop.py:8044`
- `tests/test_tool_policy.py:3525`

## `_web_only_route_tools` — function, line 8100
- **called from:**
- `src/agent_loop.py:23956`
- `src/agent_loop.py:26672`

## `_workspace_tools_disabled_for_owner` — function, line 8144
- **called from:**
- `routes/chat_routes.py:3847`
- `src/agent_loop.py:8162`
- `src/agent_loop.py:8178`

## `_workspace_tools_disabled_for_request` — function, line 8152
- **called from:**
- `src/agent_loop.py:21781`
- `tests/test_tool_policy.py:190`
- `tests/test_tool_policy.py:193`
- `tests/test_tool_policy.py:197`

## `_strip_workspace_tools_for_sft` — function, line 8165
- **called from:**
- `src/agent_loop.py:23629`
- `src/agent_loop.py:23770`
- `src/agent_loop.py:23891`
- `src/agent_loop.py:23912`
- `tests/test_core_agent_tool_floor.py:44`
- `tests/test_tool_policy.py:182`
- `tests/test_workspace_artifact_tool_floor.py:338`

## `_domain_rules_for_tools` — function, line 8184
- **called from:**
- `src/agent_loop.py:8544`
- `tests/test_api_call_integration_routing.py:69`
- `tests/test_tool_rag_contacts_domain.py:63`

## `get_builtin_overrides` — function, line 8470
- **called from:**
- `routes/skills_routes.py:380`
- `routes/skills_routes.py:412`
- `scripts/dump_agent_prompt.py:500`
- `src/agent_loop.py:8486`
- `src/agent_loop.py:14833`
- `src/agent_loop.py:23038`

## `_section_text` — function, line 8483
- **called from:**
- `src/agent_loop.py:8529`

## `_compact_tool_line` — function, line 8491
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_assemble_prompt` — function, line 8515
- **called from:**
- `src/agent_loop.py:8549`
- `src/agent_loop.py:15611`
- `src/agent_loop.py:15621`
- `src/agent_loop.py:15625`
- `tests/test_spawn_agent.py:60`
- `tests/test_spawn_agent.py:64`
- `tests/test_tool_policy.py:201`

## `_native_tool_route_key` — function, line 8593
- **called from:**
- `src/agent_loop.py:8598`
- `src/agent_loop.py:8609`

## `_native_tools_temporarily_disabled` — function, line 8597
- **called from:**
- `src/agent_loop.py:24813`

## `_disable_native_tools_temporarily` — function, line 8608
- **called from:**
- `src/agent_loop.py:27010`

## `_is_ollama_openai_compat_url` — function, line 8612
- **called from:**
- `scripts/dump_agent_prompt.py:90`
- `scripts/dump_agent_prompt.py:329`
- `src/agent_loop.py:8745`
- `src/llm_core.py:3172`
- `src/llm_core.py:3462`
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

## `_is_local_openai_compat_url` — function, line 8627
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_endpoint_lookup_keys` — function, line 8649
- **called from:**
- `scripts/dump_agent_prompt.py:77`
- `src/agent_loop.py:8695`
- `src/agent_loop.py:8787`
- `tests/test_tool_support_heuristic.py:171`
- `tests/test_tool_support_heuristic.py:177`

## `add` — function, line 8654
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
- `routes/chat_routes.py:1744`
- `routes/chat_routes.py:3606`
- `routes/chat_routes.py:3707`
- `routes/chat_routes.py:3943`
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
- … +2022 more (grep the name in repo)

## `_agent_route_tool_mode` — function, line 8673
- **called from:**
- `routes/chat_helpers.py:1525`
- `src/agent_loop.py:24788`
- `tests/test_model_tool_modes.py:118`
- `tests/test_model_tool_modes.py:121`
- `tests/test_tool_support_heuristic.py:224`
- `tests/test_tool_support_heuristic.py:229`

## `_configured_model_tool_surface_raw` — function, line 8760
- **called from:**
- `routes/chat_routes.py:3804`
- `src/agent_loop.py:8859`
- `src/agent_loop.py:21554`
- `src/agent_loop.py:21581`
- `src/agent_loop.py:21684`
- `src/agent_loop.py:21702`
- `src/agent_loop.py:24804`
- `src/clean_agent_preview.py:1458`
- `src/clean_agent_preview.py:1479`
- `src/clean_agent_preview.py:1526`
- `src/clean_agent_preview.py:1565`

## `_configured_model_tool_surface` — function, line 8850
- **called from:**
- `routes/chat_routes.py:3162`
- `src/agent_loop.py:24794`
- `tests/test_model_tool_modes.py:92`

## `_detect_admin_intent` — function, line 8862
- **called from:**
- `src/agent_loop.py:21965`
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

## `_extract_last_user_message` — function, line 8874
- **called from:**
- `src/agent_loop.py:8903`
- `src/agent_loop.py:10437`
- `src/agent_loop.py:11859`
- `src/agent_loop.py:13508`
- `src/agent_loop.py:13660`
- `src/agent_loop.py:13717`
- `src/agent_loop.py:14752`
- `src/agent_loop.py:15215`
- `src/agent_loop.py:15257`
- `src/agent_loop.py:21561`
- `src/agent_loop.py:21588`
- `src/agent_loop.py:21751`
- `src/agent_loop.py:21966`
- `src/agent_loop.py:32656`

## `_completion_verifier_request` — function, line 8888
- **called from:**
- `src/agent_loop.py:25397`
- `tests/test_completion_verifier_request.py:10`
- `tests/test_completion_verifier_request.py:19`

## `_message_content_text` — function, line 8906
- **called from:**
- `src/agent_loop.py:17748`
- `src/agent_loop.py:17776`
- `src/agent_loop.py:17914`
- `src/agent_loop.py:17938`
- `src/agent_loop.py:17961`
- `src/agent_loop.py:17997`
- `src/agent_loop.py:18096`
- `src/agent_loop.py:18181`
- `src/agent_loop.py:24662`
- `src/agent_loop.py:24742`
- `src/agent_loop.py:25060`

## `_user_turn_count` — function, line 8917
- **called from:**
- `src/agent_loop.py:22450`
- `tests/test_minimal_native_tool_prompt.py:425`

## `_insert_before_latest_user` — function, line 8934
- **called from:**
- `src/agent_loop.py:21962`
- `tests/test_agent_loop.py:169`
- `tests/test_agent_loop.py:188`

## `_uploaded_files_context_message` — function, line 8945
- **called from:**
- `src/agent_loop.py:21960`
- `tests/test_uploaded_file_read_routing.py:54`

## `_uploaded_file_read_only_turn` — function, line 8997
- **called from:**
- `src/agent_loop.py:21967`
- `tests/test_uploaded_file_read_routing.py:26`
- `tests/test_uploaded_file_read_routing.py:30`
- `tests/test_uploaded_file_read_routing.py:37`
- `tests/test_uploaded_file_read_routing.py:43`
- `tests/test_uploaded_file_read_routing.py:47`

## `_looks_like_workspace_coding_request` — function, line 9103
- **called from:**
- `routes/chat_routes.py:1208`
- `src/agent_loop.py:9259`
- `src/agent_loop.py:9308`
- `src/agent_loop.py:9446`
- `src/agent_loop.py:9617`
- `src/agent_loop.py:9755`
- `src/agent_loop.py:9864`
- `src/agent_loop.py:9867`
- `src/agent_loop.py:9890`
- `src/agent_loop.py:9892`
- `src/agent_loop.py:10124`
- `src/agent_loop.py:11217`
- `src/agent_loop.py:16786`
- `src/agent_loop.py:23207`
- `src/agent_loop.py:25660`
- `src/agent_loop.py:31221`
- `tests/test_tui_round_cap.py:519`

## `_looks_like_actionable_user_request` — function, line 9139
- **called from:**
- `src/agent_loop.py:31549`
- `tests/test_agent_rounds_exhausted.py:875`
- `tests/test_agent_rounds_exhausted.py:878`
- `tests/test_agent_rounds_exhausted.py:881`

## `_looks_like_unattended_clarification` — function, line 9150
- **called from:**
- `src/agent_loop.py:31426`
- `tests/test_failed_tool_completion_preamble.py:180`
- `tests/test_failed_tool_completion_preamble.py:181`
- `tests/test_failed_tool_completion_preamble.py:193`
- `tests/test_runtime_behavior_regressions.py:181`
- `tests/test_runtime_behavior_regressions.py:193`

## `_tui_read_only_inspection_turn` — function, line 9170
- **called from:**
- `src/agent_loop.py:24024`
- `tests/test_agent_rounds_exhausted.py:1424`
- `tests/test_agent_rounds_exhausted.py:1427`
- `tests/test_agent_rounds_exhausted.py:1430`

## `_looks_like_local_computer_request` — function, line 9197
- **called from:**
- `src/agent_loop.py:9296`
- `src/agent_loop.py:9592`
- `src/agent_loop.py:9674`
- `src/agent_loop.py:9715`
- `src/agent_loop.py:23210`
- `tests/test_tui_round_cap.py:196`

## `_is_explicit_local_network_request` — function, line 9208
- **called from:**
- `src/agent_loop.py:9418`
- `src/agent_loop.py:9575`
- `src/agent_loop.py:9588`
- `src/agent_loop.py:29278`
- `tests/test_client_tool_routing.py:60`
- `tests/test_client_tool_routing.py:63`
- `tests/test_client_tool_routing.py:66`

## `_looks_like_explicit_tui_personal_domain_request` — function, line 9252
- **called from:**
- `src/agent_loop.py:9572`
- `src/agent_loop.py:9585`
- `src/agent_loop.py:9751`
- `src/agent_loop.py:11223`
- `tests/test_tui_round_cap.py:852`
- `tests/test_tui_round_cap.py:868`
- `tests/test_tui_round_cap.py:878`
- `tests/test_tui_round_cap.py:897`
- `tests/test_tui_round_cap.py:907`
- `tests/test_tui_round_cap.py:958`

## `_looks_like_explicit_tui_app_or_external_request` — function, line 9262
- **called from:**
- `src/agent_loop.py:9574`
- `src/agent_loop.py:9587`
- `src/agent_loop.py:23211`
- `tests/test_tui_round_cap.py:788`
- `tests/test_tui_round_cap.py:920`
- `tests/test_tui_round_cap.py:948`

## `_is_host_bridge_failure_result` — function, line 9311
- **called from:**
- `src/agent_loop.py:26287`
- `src/agent_loop.py:34357`
- `tests/test_host_shell_polling.py:73`
- `tests/test_host_shell_polling.py:76`
- `tests/test_tui_round_cap.py:58`

## `_normalize_incomplete_shell_artifact_result` — function, line 9338
- **called from:**
- `src/agent_loop.py:34039`
- `tests/test_core_agent_tool_floor.py:69`
- `tests/test_core_agent_tool_floor.py:85`
- `tests/test_core_agent_tool_floor.py:88`

## `_host_bridge_failure_response` — function, line 9365
- **called from:**
- `src/agent_loop.py:26292`
- `src/agent_loop.py:26651`
- `src/agent_loop.py:30627`
- `tests/test_host_shell_polling.py:82`

## `_web_search_unavailable_for_turn` — function, line 9373
- **called from:**
- `src/agent_loop.py:23535`
- `tests/test_tool_policy.py:104`
- `tests/test_tool_policy.py:111`
- `tests/test_tool_policy.py:116`
- `tests/test_tui_round_cap.py:813`
- `tests/test_tui_round_cap.py:820`
- `tests/test_tui_round_cap.py:830`

## `_streamed_tool_markup_complete` — function, line 9449
- **called from:**
- `src/agent_loop.py:28303`
- `tests/test_streamed_tool_markup.py:11`
- `tests/test_streamed_tool_markup.py:12`

## `_streamed_tool_markup_starts` — function, line 9461
- **called from:**
- `src/agent_loop.py:9482`
- `src/agent_loop.py:28301`
- `src/agent_loop.py:28304`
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

## `_strip_incomplete_tool_markup_tail` — function, line 9477
- **called from:**
- `src/agent_loop.py:6412`
- `tests/test_streamed_tool_markup.py:29`

## `_tui_runtime_prefers_host_workspace` — function, line 9487
- **called from:**
- `src/agent_loop.py:9418`
- `src/agent_loop.py:9643`
- `src/agent_loop.py:14545`

## `_tui_host_bridge_is_usable` — function, line 9541
- **called from:**
- `src/agent_loop.py:9656`
- `src/agent_loop.py:15207`
- `src/agent_loop.py:21825`

## `_tui_turn_targets_local_workspace` — function, line 9558
- **called from:**
- `src/agent_loop.py:9420`
- `src/agent_loop.py:9643`
- `src/agent_loop.py:9723`
- `tests/test_agent_runtime_context.py:589`

## `_tui_local_workspace_turn` — function, line 9636
- **called from:**
- `src/agent_loop.py:9773`
- `src/agent_loop.py:24012`
- `src/agent_loop.py:24019`
- `src/agent_loop.py:25220`
- `src/agent_loop.py:25230`
- `src/agent_loop.py:25773`
- `src/agent_loop.py:29260`
- `src/agent_loop.py:29372`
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

## `_tui_local_no_web_recovery_turn` — function, line 9650
- **called from:**
- `src/agent_loop.py:28397`
- `src/agent_loop.py:29820`

## `_tui_local_no_web_request_turn` — function, line 9678
- **called from:**
- `src/agent_loop.py:9777`

## `_tui_prebridge_local_workspace_request_turn` — function, line 9731
- **called from:**
- `src/agent_loop.py:9781`

## `_tui_local_tool_constrained_turn` — function, line 9767
- **called from:**
- `src/agent_loop.py:9812`
- `src/agent_loop.py:14754`
- `src/agent_loop.py:24000`
- `src/agent_loop.py:24027`

## `_should_use_workspace_toolset` — function, line 9788
- **called from:**
- `tests/test_workspace_domain_precedence.py:5`
- `tests/test_workspace_domain_precedence.py:13`
- `tests/test_workspace_domain_precedence.py:21`
- `tests/test_workspace_domain_precedence.py:29`

## `_route_tui_local_workspace_tools` — function, line 9805
- **called from:**
- `src/agent_loop.py:23623`
- `src/agent_loop.py:23764`
- `src/agent_loop.py:23801`
- `src/agent_loop.py:24006`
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

## `_tui_local_execution_allowlist` — function, line 9879
- **called from:**
- `src/agent_loop.py:9822`
- `src/agent_loop.py:10119`
- `src/agent_loop.py:28401`
- `src/agent_loop.py:29825`
- `tests/test_agent_runtime_context.py:597`

## `_failed_tool_round_limit` — function, line 9899
- **called from:**
- `src/agent_loop.py:37514`
- `tests/test_agent_runtime_context.py:11`
- `tests/test_agent_runtime_context.py:12`
- `tests/test_agent_runtime_context.py:13`
- `tests/test_agent_runtime_context.py:14`
- `tests/test_agent_runtime_context.py:18`

## `_tui_python_runner_setup` — function, line 9921
- **called from:**
- `src/agent_loop.py:9946`
- `src/agent_loop.py:10015`
- `tests/test_runtime_evidence_contract.py:538`

## `_tui_local_test_runner_command` — function, line 9927
- **called from:**
- `src/agent_loop.py:9974`
- `src/agent_loop.py:9990`
- `src/agent_loop.py:10044`
- `tests/test_runtime_evidence_contract.py:543`
- `tests/test_tui_round_cap.py:457`

## `_tui_explicit_full_test_request` — function, line 9954
- **called from:**
- `src/agent_loop.py:9991`
- `src/agent_loop.py:10043`
- `tests/test_tui_round_cap.py:489`
- `tests/test_tui_round_cap.py:490`

## `_tui_local_smoke_test_runner_command` — function, line 9972
- **called from:**
- `src/agent_loop.py:10045`
- `tests/test_tui_round_cap.py:477`

## `_tui_smoke_test_request` — function, line 9977
- **called from:**
- `tests/test_tui_round_cap.py:471`
- `tests/test_tui_round_cap.py:472`
- `tests/test_tui_round_cap.py:473`
- `tests/test_tui_round_cap.py:474`
- `tests/test_tui_round_cap.py:475`

## `_tui_local_test_runner_host_shell_content` — function, line 9988
- **called from:**
- `src/agent_loop.py:33310`
- `tests/test_tui_round_cap.py:485`
- `tests/test_tui_round_cap.py:486`
- `tests/test_tui_round_cap.py:487`

## `_tui_normalize_pytest_command` — function, line 9997
- **called from:**
- `src/agent_loop.py:33315`
- `tests/test_tui_round_cap.py:504`
- `tests/test_tui_round_cap.py:511`

## `_tui_local_fallback_shell_command` — function, line 10018
- **called from:**
- `src/agent_loop.py:10123`
- `src/agent_loop.py:10133`
- `src/agent_loop.py:25634`
- `src/agent_loop.py:29292`
- `src/agent_loop.py:29889`
- `src/agent_loop.py:29914`
- `src/agent_loop.py:29942`
- `src/agent_loop.py:29969`
- `src/agent_loop.py:30021`
- `src/agent_loop.py:30049`
- `src/agent_loop.py:33276`
- `src/agent_loop.py:33305`
- `src/agent_loop.py:33332`
- `tests/test_agent_runtime_context.py:607`
- `tests/test_agent_runtime_context.py:612`
- `tests/test_agent_runtime_context.py:618`
- `tests/test_tui_round_cap.py:220`
- `tests/test_tui_round_cap.py:226`
- `tests/test_tui_round_cap.py:445`
- `tests/test_tui_round_cap.py:514`
- `tests/test_tui_round_cap.py:525`
- `tests/test_tui_round_cap.py:571`

## `_tui_recover_invalid_local_tools` — function, line 10110
- **called from:**
- `src/agent_loop.py:29835`
- `tests/test_tui_round_cap.py:232`
- `tests/test_tui_round_cap.py:246`
- `tests/test_tui_round_cap.py:535`

## `_native_unattended_workspace_read_floor` — function, line 10142
- **called from:**
- `src/agent_loop.py:26695`
- `tests/test_native_unattended_workspace_floor.py:11`
- `tests/test_native_unattended_workspace_floor.py:22`
- `tests/test_native_unattended_workspace_floor.py:25`
- `tests/test_native_unattended_workspace_floor.py:35`
- `tests/test_native_unattended_workspace_floor.py:38`

## `_looks_like_malformed_tui_tool_call` — function, line 10173
- **called from:**
- `src/agent_loop.py:29909`
- `tests/test_tui_round_cap.py:268`
- `tests/test_tui_round_cap.py:271`
- `tests/test_tui_round_cap.py:274`

## `_tui_project_discovery_summary` — function, line 10187
- **called from:**
- `src/agent_loop.py:34184`
- `tests/test_tui_round_cap.py:582`

## `_tui_network_target_from_text` — function, line 10210
- **called from:**
- `src/agent_loop.py:10090`
- `src/agent_loop.py:34165`

## `_tui_network_summary` — function, line 10225
- **called from:**
- `src/agent_loop.py:34163`
- `tests/test_tui_round_cap.py:559`

## `_tui_normalize_network_host_command` — function, line 10249
- **called from:**
- `src/agent_loop.py:33254`
- `tests/test_tui_round_cap.py:200`
- `tests/test_tui_round_cap.py:213`

## `_tui_normalize_workspace_host_command` — function, line 10302
- **called from:**
- `src/agent_loop.py:33349`
- `tests/test_tui_round_cap.py:256`

## `_explicitly_references_missing_workspace` — function, line 10328
- **called from:**
- `src/agent_loop.py:9619`
- `src/agent_loop.py:22508`
- `tests/test_workspace_confine.py:446`

## `_local_computer_rules` — function, line 10356
- **called from:**
- `src/agent_loop.py:15229`

## `_workspace_coding_rules` — function, line 10371
- **called from:**
- `src/agent_loop.py:15220`
- `tests/test_tool_policy.py:3483`
- `tests/test_tui_round_cap.py:546`

## `_native_artifact_workspace_rules` — function, line 10400
- **called from:**
- `src/agent_loop.py:15210`
- `tests/test_tool_policy.py:3431`

## `_native_media_workspace_rules` — function, line 10412
- **called from:**
- `src/agent_loop.py:15218`
- `tests/test_tool_policy.py:3438`

## `_is_native_artifact_workspace_turn` — function, line 10426
- **called from:**
- `src/agent_loop.py:15209`
- `tests/test_tool_policy.py:3430`
- `tests/test_tool_policy.py:3482`

## `_strip_think_blocks` — function, line 10461
- **called from:**
- `src/agent_loop.py:564`
- `src/agent_loop.py:6404`
- `src/agent_loop.py:9153`
- `src/agent_loop.py:14492`
- `src/agent_loop.py:14506`
- `src/agent_loop.py:17253`
- `src/agent_loop.py:17914`
- `src/agent_loop.py:17961`
- `src/agent_loop.py:18181`
- `src/agent_loop.py:19464`
- `src/agent_loop.py:19485`
- `src/agent_loop.py:19503`
- `src/agent_loop.py:19519`
- `src/agent_loop.py:19530`
- `src/agent_loop.py:19922`
- `src/agent_loop.py:20317`
- `src/agent_loop.py:20720`
- `src/agent_loop.py:20729`
- `src/agent_loop.py:25726`
- `src/agent_loop.py:28694`
- `src/agent_loop.py:30502`
- `src/agent_loop.py:30605`
- `src/agent_loop.py:30614`
- `src/agent_loop.py:31291`
- `src/agent_loop.py:31423`
- `src/agent_loop.py:37425`
- `src/agent_loop.py:37796`
- `src/agent_loop.py:37877`
- `src/agent_loop.py:38244`
- `src/context_compactor.py:308`
- `tests/test_context_compactor.py:309`
- `tests/test_context_compactor.py:316`
- `tests/test_context_compactor.py:322`
- `tests/test_context_compactor.py:325`
- `tests/test_context_compactor.py:326`
- `tests/test_redos_think_blocks.py:60`
- `tests/test_redos_think_blocks.py:64`
- `tests/test_redos_think_blocks.py:65`
- `tests/test_redos_think_blocks.py:75`
- `tests/test_redos_think_blocks.py:85`

## `_is_explicit_continuation` — function, line 10542
- **called from:**
- `src/agent_loop.py:11136`
- `tests/test_redos_verdict_continuation.py:63`
- `tests/test_redos_verdict_continuation.py:70`

## `_is_action_continuation` — function, line 10547
- **called from:**
- `src/agent_loop.py:11021`
- `src/agent_loop.py:11139`
- `tests/test_agent_continuation_routing.py:20`

## `_is_self_contained_workspace_sequence` — function, line 10552
- **called from:**
- `src/agent_loop.py:11134`

## `_is_casual_low_signal` — function, line 10569
- **called from:**
- `routes/chat_helpers.py:1326`
- `src/agent_loop.py:10982`
- `src/agent_loop.py:11158`
- `src/agent_loop.py:12768`
- `src/agent_loop.py:17861`
- `src/agent_loop.py:22425`

## `_is_ambiguous_short_low_signal` — function, line 10585
- **called from:**
- `src/agent_loop.py:22424`
- `tests/test_boundary_tool_routing.py:66`
- `tests/test_boundary_tool_routing.py:67`
- `tests/test_boundary_tool_routing.py:68`
- `tests/test_minimal_native_tool_prompt.py:192`

## `_has_matching_skill_for_turn` — function, line 10610
- **called from:**
- `src/agent_loop.py:22440`

## `_extract_oversized_svg` — function, line 10660
- **called from:**
- `src/agent_loop.py:30731`
- `tests/test_builtin_skills.py:114`
- `tests/test_builtin_skills.py:115`

## `_boundary` — function, line 10671
- **called from:**
- `src/agent_loop.py:10676`
- `src/agent_loop.py:10685`
- `src/agent_loop.py:10694`

## `_should_use_direct_low_signal_path` — function, line 10714
- **called from:**
- `src/agent_loop.py:22468`
- `tests/test_minimal_native_tool_prompt.py:154`
- `tests/test_minimal_native_tool_prompt.py:155`
- `tests/test_minimal_native_tool_prompt.py:170`
- `tests/test_minimal_native_tool_prompt.py:186`

## `_is_contextual_retry_continuation` — function, line 10773
- **called from:**
- `src/agent_loop.py:11132`

## `_is_contextual_link_followup` — function, line 10788
- **called from:**
- `src/agent_loop.py:10854`
- `src/agent_loop.py:11133`
- `src/agent_loop.py:22429`
- `src/agent_loop.py:25142`
- `tests/test_minimal_native_tool_prompt.py:228`
- `tests/test_minimal_native_tool_prompt.py:248`
- `tests/test_minimal_native_tool_prompt.py:249`

## `_is_terse_link_request` — function, line 10838
- **called from:**
- `src/agent_loop.py:22428`
- `tests/test_minimal_native_tool_prompt.py:227`
- `tests/test_minimal_native_tool_prompt.py:247`
- `tests/test_redos_core_parsers.py:437`

## `_contextual_link_followup_topic` — function, line 10852
- **called from:**
- `src/agent_loop.py:25145`
- `tests/test_minimal_native_tool_prompt.py:229`

## `_assistant_requested_followup` — function, line 10881
- **called from:**
- `src/agent_loop.py:11142`

## `_domain_tools_from_previous_assistant_turn` — function, line 10967
- **called from:**
- `src/agent_loop.py:22361`
- `tests/test_tool_policy.py:1770`
- `tests/test_tool_policy.py:1802`
- `tests/test_tool_policy.py:1841`

## `_record` — function, line 10984
- **called from:**
- `src/agent_loop.py:11010`
- `src/agent_loop.py:11012`
- `src/agent_runtime/owned_resources.py:236`
- `src/agent_runtime/owned_resources.py:312`
- `src/agent_runtime/owned_resources.py:342`
- `src/agent_runtime/owned_resources.py:371`
- `src/model_capability_readers/llamacpp.py:306`
- `src/model_capability_readers/llamacpp.py:328`

## `_plain_content` — function, line 10997
- **called from:**
- `src/agent_loop.py:11017`

## `_has_explicit_local_path` — function, line 11115
- **called from:**
- `src/agent_loop.py:11157`
- `src/agent_loop.py:11234`

## `_classify_agent_request` — function, line 11123
- **called from:**
- `src/agent_loop.py:22360`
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

## `has` — function, line 11168
- **called from:**
- `src/agent_loop.py:11171`
- `src/agent_loop.py:11180`
- `src/agent_loop.py:11185`
- `src/agent_loop.py:11190`
- `src/agent_loop.py:11196`
- `src/agent_loop.py:11198`
- `src/agent_loop.py:11200`
- `src/agent_loop.py:11206`
- `src/agent_loop.py:11208`
- `src/agent_loop.py:11213`
- `src/agent_loop.py:11215`
- `src/agent_loop.py:11237`
- `src/agent_loop.py:11247`
- `src/agent_loop.py:11258`
- `src/agent_loop.py:11264`
- `src/agent_loop.py:11266`
- `src/agent_loop.py:11268`
- `src/agent_loop.py:11270`
- `src/agent_loop.py:11283`
- `src/agent_loop.py:11297`
- `src/agent_loop.py:11310`
- `src/agent_loop.py:11311`
- `src/agent_loop.py:11312`
- `src/agent_loop.py:11315`
- `src/agent_loop.py:11321`
- `src/agent_loop.py:11329`
- `src/agent_loop.py:11337`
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

## `_looks_like_explicit_notes_only_turn` — function, line 11350
- **called from:**
- `src/agent_loop.py:22415`
- `tests/test_implicit_notes_routing.py:12`
- `tests/test_implicit_notes_routing.py:18`
- `tests/test_minimal_native_tool_prompt.py:117`
- `tests/test_minimal_native_tool_prompt.py:123`
- `tests/test_minimal_native_tool_prompt.py:126`

## `_looks_like_implicit_notes_turn` — function, line 11364
- **called from:**
- `src/agent_loop.py:5071`
- `src/agent_loop.py:11188`
- `src/agent_loop.py:13598`
- `tests/test_implicit_notes_routing.py:10`
- `tests/test_implicit_notes_routing.py:23`

## `_clean_file_edit_value` — function, line 11381
- **called from:**
- `src/agent_loop.py:11411`
- `src/agent_loop.py:11412`
- `src/agent_loop.py:11413`
- `src/agent_loop.py:11444`
- `src/agent_loop.py:11480`
- `src/agent_loop.py:11481`
- `src/agent_loop.py:16843`
- `src/agent_loop.py:16855`
- `src/agent_loop.py:16888`

## `_parse_exact_file_replacement` — function, line 11389
- **called from:**
- `src/agent_loop.py:11422`
- `src/agent_loop.py:22532`

## `_looks_like_exact_file_replacement` — function, line 11421
- **called from:**
- `scripts/eval_exact_file_routing.py:113`
- `src/agent_loop.py:11319`
- `tests/test_exact_file_edit_routing.py:23`
- `tests/test_exact_file_edit_routing.py:46`

## `_parse_inspection_file_replacement` — function, line 11425
- **called from:**
- `src/agent_loop.py:22533`
- `tests/test_exact_file_edit_routing.py:75`
- `tests/test_exact_file_edit_routing.py:79`
- `tests/test_exact_file_edit_routing.py:85`

## `_reconcile_inspection_edit_with_read` — function, line 11487
- **called from:**
- `src/agent_loop.py:37398`
- `tests/test_exact_file_edit_routing.py:102`
- `tests/test_exact_file_edit_routing.py:121`

## `_minimal_native_tool_prompt` — function, line 11520
- **called from:**
- `tests/test_boundary_tool_routing.py:72`
- `tests/test_boundary_tool_routing.py:78`
- `tests/test_minimal_native_tool_prompt.py:91`
- `tests/test_minimal_native_tool_prompt.py:101`
- `tests/test_minimal_native_tool_prompt.py:108`

## `_turn_targets_active_document` — function, line 11567
- **called from:**
- `src/agent_loop.py:22451`
- `tests/test_agent_loop.py:68`
- `tests/test_agent_loop.py:82`
- `tests/test_agent_loop.py:88`

## `_active_document_mutation_requires_tool` — function, line 11648
- **called from:**
- `src/agent_loop.py:22453`

## `_has_successful_active_document_mutation` — function, line 11670
- **called from:**
- `src/agent_loop.py:31490`

## `_is_email_document_obj` — function, line 11682
- **called from:**
- `src/agent_loop.py:6212`
- `src/agent_loop.py:11661`
- `src/agent_loop.py:22111`
- `src/agent_loop.py:22202`
- `src/agent_loop.py:22221`
- `src/agent_loop.py:22458`
- `src/agent_loop.py:29161`
- `src/agent_loop.py:34920`

## `_minimal_saved_memory_message` — function, line 11694
- **called from:**
- `src/agent_loop.py:13558`
- `src/agent_loop.py:13671`
- `src/agent_loop.py:13729`

## `_resolved_tool_event_name` — function, line 11740
- **called from:**
- `src/agent_loop.py:1888`
- `src/agent_loop.py:1973`
- `src/agent_loop.py:1998`
- `src/agent_loop.py:2135`
- `src/agent_loop.py:2189`
- `src/agent_loop.py:4747`
- `src/agent_loop.py:5104`
- `src/agent_loop.py:6480`
- `src/agent_loop.py:6562`
- `src/agent_loop.py:6599`
- `src/agent_loop.py:6624`
- `src/agent_loop.py:6837`
- `src/agent_loop.py:6949`
- `src/agent_loop.py:6958`
- `src/agent_loop.py:11051`
- `src/agent_loop.py:11797`
- `src/agent_loop.py:11804`
- `src/agent_loop.py:11839`
- `src/agent_loop.py:11949`
- `src/agent_loop.py:11973`
- `src/agent_loop.py:12130`
- `src/agent_loop.py:12208`
- `src/agent_loop.py:12234`
- `src/agent_loop.py:12238`
- `src/agent_loop.py:12240`
- `src/agent_loop.py:12254`
- `src/agent_loop.py:12378`
- `src/agent_loop.py:12477`
- `src/agent_loop.py:12562`
- `src/agent_loop.py:12676`
- `src/agent_loop.py:12704`
- `src/agent_loop.py:12991`
- `src/agent_loop.py:13040`
- `src/agent_loop.py:13871`
- `src/agent_loop.py:14104`
- `src/agent_loop.py:17745`
- `src/agent_loop.py:17774`
- `src/agent_loop.py:19409`
- `src/agent_loop.py:28039`
- `src/agent_loop.py:29426`
- `src/agent_loop.py:31755`
- `src/agent_loop.py:32240`
- `src/agent_loop.py:34853`
- `src/agent_loop.py:35222`
- `src/agent_loop.py:35453`
- `src/agent_loop.py:35534`
- `src/agent_loop.py:36653`
- `src/agent_loop.py:36671`
- `src/agent_loop.py:37912`
- `src/agent_loop.py:37921`
- `src/agent_loop.py:38193`
- `src/agent_loop.py:38266`
- `src/agent_loop.py:38382`

## `_minimal_recent_notes_tool_context_message` — function, line 11752
- **called from:**
- `src/agent_loop.py:13675`
- `src/agent_loop.py:13733`
- `src/agent_loop.py:15234`
- `src/agent_loop.py:23659`
- `tests/test_minimal_native_tool_prompt.py:918`
- `tests/test_minimal_native_tool_prompt.py:1322`

## `_calendar_event_context_lines` — function, line 11803
- **called from:**
- `src/agent_loop.py:11852`

## `_has_recent_email_tool_context` — function, line 11928
- **called from:**
- `src/agent_loop.py:12765`
- `src/agent_loop.py:15233`

## `_latest_email_reference_from_recent_tool_context` — function, line 11959
- **called from:**
- `src/agent_loop.py:12095`
- `src/agent_loop.py:29570`
- `src/agent_loop.py:29652`
- `src/agent_loop.py:29747`

## `_recent_mentioned_email_reference` — function, line 11998
- **called from:**
- `src/agent_loop.py:29706`

## `_split_before_assistant_prompt` — function, line 12049
- **called from:**
- `src/agent_loop.py:12075`
- `tests/test_redos_core_parsers.py:355`

## `_suggested_reply_from_recent_assistant` — function, line 12062
- **called from:**
- `src/agent_loop.py:12092`

## `_reply_draft_confirmation_block_from_recent_context` — function, line 12088
- **called from:**
- `src/agent_loop.py:29411`

## `_email_account_selector_from_label` — function, line 12108
- **called from:**
- `src/agent_loop.py:12165`

## `_recent_spam_candidates_from_tool_context` — function, line 12116
- **called from:**
- `src/agent_loop.py:12292`
- `src/agent_loop.py:29083`

## `_contextual_spam_confirmation_action` — function, line 12176
- **called from:**
- `src/agent_loop.py:12287`
- `src/agent_loop.py:29447`
- `tests/test_tool_policy.py:3375`

## `_email_bulk_or_block_tool_succeeded` — function, line 12202
- **called from:**
- `src/agent_loop.py:12290`
- `src/agent_loop.py:29448`

## `_email_bulk_or_block_tool_attempted` — function, line 12225
- **called from:**
- `src/agent_loop.py:12290`

## `_tool_block_matches_event_args` — function, line 12237
- **called from:**
- `src/agent_loop.py:29433`
- `tests/test_tool_policy.py:3579`

## `_spam_action_success_summary` — function, line 12251
- **called from:**
- `src/agent_loop.py:29468`

## `_contextual_spam_confirmation_blocks` — function, line 12281
- **called from:**
- `src/agent_loop.py:29390`
- `tests/test_tool_policy.py:3376`
- `tests/test_tool_policy.py:3395`
- `tests/test_tool_policy.py:3404`

## `_looks_like_other_email_attachment_followup` — function, line 12357
- **called from:**
- `src/agent_loop.py:29546`

## `_recent_downloaded_attachment_uids` — function, line 12367
- **called from:**
- `src/agent_loop.py:12548`

## `_email_rows_from_list_output` — function, line 12389
- **called from:**
- `src/agent_loop.py:12424`
- `src/agent_loop.py:12479`
- `src/agent_loop.py:12564`

## `_email_bulk_blocks_from_search_output` — function, line 12417
- **called from:**
- `src/agent_loop.py:27519`
- `src/agent_loop.py:34692`
- `tests/test_agent_loop.py:138`

## `_named_email_row_from_recent_list_context` — function, line 12448
- **called from:**
- `src/agent_loop.py:12500`
- `src/agent_loop.py:29600`
- `src/agent_loop.py:29723`

## `_named_email_reference_from_recent_list_context` — function, line 12499
- **called from:**
- `src/agent_loop.py:29730`

## `_attachment_content_requested` — function, line 12509
- **called from:**
- `src/agent_loop.py:29727`

## `_email_read_and_attachment_blocks_from_row` — function, line 12519
- **called from:**
- `src/agent_loop.py:29728`

## `_alternate_email_attachment_blocks_from_recent_context` — function, line 12546
- **called from:**
- `src/agent_loop.py:29547`

## `_looks_like_email_body_followup` — function, line 12601
- **called from:**
- `src/agent_loop.py:29705`
- `src/agent_loop.py:29746`

## `_contextual_email_action_request` — function, line 12615
- **called from:**
- `src/agent_loop.py:12647`
- `src/agent_loop.py:12656`
- `src/agent_loop.py:29650`

## `_inherited_contextual_email_action_request` — function, line 12642
- **called from:**
- `src/agent_loop.py:29598`

## `_email_action_tool_succeeded` — function, line 12662
- **called from:**
- `src/agent_loop.py:29599`
- `src/agent_loop.py:29651`

## `_email_state_bulk_terminal_summary` — function, line 12700
- **called from:**
- `src/agent_loop.py:38259`

## `_looks_like_contextual_email_followup` — function, line 12764
- **called from:**
- `src/agent_loop.py:22401`

## `_recent_odysseus_anchor_refs` — function, line 12789
- **called from:**
- `src/agent_loop.py:2240`
- `src/agent_loop.py:2542`
- `src/agent_loop.py:5914`
- `src/agent_loop.py:13635`
- `src/agent_loop.py:29477`
- `src/agent_loop.py:32978`
- `src/agent_loop.py:33013`
- `src/agent_loop.py:33081`
- `src/agent_loop.py:33135`
- `src/agent_loop.py:33240`
- `src/agent_loop.py:33480`
- `src/agent_loop.py:33506`
- `tests/test_minimal_native_tool_prompt.py:1427`

## `_numbered_row_parenthesized_ids` — function, line 12866
- **called from:**
- `src/agent_loop.py:13005`
- `tests/test_redos_core_parsers.py:413`

## `_ordinal_collection_mutation_target` — function, line 12938
- **called from:**
- `src/agent_loop.py:33111`
- `src/agent_loop.py:33400`
- `tests/test_native_tool_result_threading.py:76`
- `tests/test_native_tool_result_threading.py:92`

## `_recent_odysseus_note_title` — function, line 13013
- **called from:**
- `src/agent_loop.py:32980`

## `_looks_like_recent_reference` — function, line 13058
- **called from:**
- `src/agent_loop.py:32960`
- `src/agent_loop.py:33010`
- `src/agent_loop.py:33078`
- `src/agent_loop.py:33132`
- `src/agent_loop.py:33237`
- `src/agent_loop.py:33476`
- `src/agent_loop.py:33503`

## `_user_named_explicit_title` — function, line 13073
- **called from:**
- `src/agent_loop.py:32962`
- `src/agent_loop.py:33011`
- `src/agent_loop.py:33133`
- `src/agent_loop.py:33478`
- `src/agent_loop.py:33504`

## `_extract_followup_content_update` — function, line 13077
- **called from:**
- `src/agent_loop.py:2547`
- `src/agent_loop.py:6215`
- `src/agent_loop.py:13129`
- `src/agent_loop.py:13289`
- `src/agent_loop.py:22110`
- `src/agent_loop.py:22200`
- `src/agent_loop.py:29160`
- `src/agent_loop.py:32981`
- `src/agent_loop.py:33019`
- `src/agent_loop.py:33086`
- `tests/test_tool_policy.py:216`

## `_active_email_reader_reply_body` — function, line 13109
- **called from:**
- `src/agent_loop.py:22033`
- `src/agent_loop.py:29179`

## `_email_reply_draft_requested` — function, line 13143
- **called from:**
- `src/agent_loop.py:11661`
- `src/agent_loop.py:13169`
- `src/agent_loop.py:29569`
- `src/agent_loop.py:34793`
- `src/agent_loop.py:35198`

## `_email_reply_suggestion_requested` — function, line 13159
- **called from:**
- `src/agent_loop.py:35198`
- `src/agent_loop.py:35203`

## `_email_send_requested` — function, line 13167
- **called from:**
- `src/agent_loop.py:34723`
- `src/agent_loop.py:34745`
- `src/agent_loop.py:34830`

## `_email_immediate_send_requested` — function, line 13181
- **called from:**
- `src/agent_loop.py:3534`
- `src/agent_loop.py:32837`
- `src/agent_loop.py:32852`
- `src/agent_loop.py:32865`
- `src/agent_loop.py:32882`
- `src/agent_loop.py:34748`
- `src/agent_loop.py:34753`
- `src/agent_loop.py:34776`
- `tests/test_tool_policy.py:2892`
- `tests/test_tool_policy.py:2893`
- `tests/test_tool_policy.py:2894`
- `tests/test_tool_policy.py:2895`
- `tests/test_tool_policy.py:2900`

## `_email_draft_review_requested` — function, line 13193
- **called from:**
- `src/agent_loop.py:32853`
- `src/agent_loop.py:32883`
- `tests/test_tool_policy.py:2901`

## `_email_mutation_forbidden` — function, line 13215
- **called from:**
- `src/agent_loop.py:32535`
- `src/agent_loop.py:33605`
- `tests/test_tool_policy.py:2915`
- `tests/test_tool_policy.py:2917`
- `tests/test_tool_policy.py:2918`
- `tests/test_tool_policy.py:2919`
- `tests/test_tool_policy.py:2923`
- `tests/test_tool_policy.py:2927`

## `_send_recipient_name_from_request` — function, line 13259
- **called from:**
- `src/agent_loop.py:34831`

## `_contact_lookup_did_not_resolve_email` — function, line 13275
- **called from:**
- `src/agent_loop.py:34832`

## `_email_reply_body_from_request` — function, line 13288
- **called from:**
- `src/agent_loop.py:29576`
- `src/agent_loop.py:34784`
- `src/agent_loop.py:34807`

## `_is_generic_email_reply_body` — function, line 13297
- **called from:**
- `src/agent_loop.py:33287`

## `_contextual_summary_fragment` — function, line 13310
- **called from:**
- `src/agent_loop.py:13385`
- `tests/test_redos_core_parsers.py:446`
- `tests/test_redos_core_parsers.py:486`

## `_contextual_email_subject` — function, line 13327
- **called from:**
- `src/agent_loop.py:13382`
- `tests/test_codeql_induced_redos.py:82`

## `_contextual_reply_body_from_recent_email_context` — function, line 13359
- **called from:**
- `src/agent_loop.py:33288`

## `_clean_fragment` — function, line 13373
- **called from:**
- `src/agent_loop.py:13380`
- `src/agent_loop.py:13384`
- `src/agent_loop.py:13387`

## `_email_uid_from_read_context` — function, line 13404
- **called from:**
- `src/agent_loop.py:34759`
- `src/agent_loop.py:34794`

## `_email_folder_from_read_context` — function, line 13418
- **called from:**
- `src/agent_loop.py:34783`
- `src/agent_loop.py:34805`

## `_build_active_email_draft_reply_content` — function, line 13428
- **called from:**
- `src/agent_loop.py:6218`
- `src/agent_loop.py:22126`
- `src/agent_loop.py:29172`

## `_extract_followup_location_update` — function, line 13447
- **called from:**
- `src/agent_loop.py:33482`
- `src/agent_loop.py:33511`

## `_extract_followup_prompt_update` — function, line 13454
- **called from:**
- `src/agent_loop.py:33087`
- `src/agent_loop.py:33146`

## `_compact_email_draft_context` — function, line 13467
- **called from:**
- `src/agent_loop.py:14940`

## `_minimal_odysseus_doc_messages` — function, line 13502
- **called from:**
- `src/agent_loop.py:25098`
- `tests/test_external_context_tool_gate.py:557`

## `_looks_like_notes_turn` — function, line 13590
- **called from:**
- `src/agent_loop.py:23656`

## `_looks_like_notes_calendar_followup` — function, line 13601
- **called from:**
- `src/agent_loop.py:23658`

## `_contextual_calendar_action_request` — function, line 13610
- **called from:**
- `src/agent_loop.py:29476`
- `src/agent_loop.py:35596`
- `tests/test_minimal_native_tool_prompt.py:1135`
- `tests/test_minimal_native_tool_prompt.py:1136`
- `tests/test_minimal_native_tool_prompt.py:1137`

## `_calendar_context_owns_ambiguous_mutation` — function, line 13621
- **called from:**
- `src/agent_loop.py:31477`
- `tests/test_tui_round_cap.py:380`
- `tests/test_tui_round_cap.py:393`

## `_looks_like_explicit_email_action_turn` — function, line 13644
- **called from:**
- `src/agent_loop.py:12770`
- `src/agent_loop.py:22400`

## `_minimal_odysseus_notes_messages` — function, line 13654
- **called from:**
- `src/agent_loop.py:25105`

## `_minimal_datetime_context_message` — function, line 13685
- **called from:**
- `src/agent_loop.py:13678`
- `src/agent_loop.py:13736`

## `_looks_like_memory_identity_turn` — function, line 13701
- **called from:**
- `src/agent_loop.py:22359`
- `src/agent_loop.py:22686`
- `src/agent_loop.py:22721`
- `src/agent_loop.py:25136`

## `_minimal_odysseus_general_messages` — function, line 13715
- **called from:**
- `src/agent_loop.py:22684`
- `src/agent_loop.py:22719`
- `src/agent_loop.py:25134`

## `_strip_doc_model_artifacts` — function, line 13752
- **called from:**
- `src/agent_loop.py:14280`
- `src/agent_loop.py:28001`
- `src/agent_loop.py:28286`

## `_normalize_ody_qwen_text_artifacts` — function, line 13791
- **called from:**
- `src/agent_loop.py:30778`
- `src/agent_loop.py:35220`
- `src/agent_loop.py:37960`
- `tests/test_minimal_native_tool_prompt.py:535`
- `tests/test_tool_policy.py:232`
- `tests/test_tool_policy.py:233`
- `tests/test_tui_round_cap.py:553`

## `_looks_like_ody_qwen_leaked_tool_text` — function, line 13839
- **called from:**
- `src/agent_loop.py:30661`
- `src/agent_loop.py:36718`
- `tests/test_redos_core_parsers.py:310`
- `tests/test_tool_policy.py:236`

## `_contains_email_draft_headers` — function, line 13857
- **called from:**
- `src/agent_loop.py:13926`
- `tests/test_redos_core_parsers.py:537`

## `_ody_qwen_terminal_tool_summary` — function, line 13869
- **called from:**
- `src/agent_loop.py:581`
- `src/agent_loop.py:17317`
- `src/agent_loop.py:17323`
- `src/agent_loop.py:26451`
- `src/agent_loop.py:27623`
- `src/agent_loop.py:35166`
- `src/agent_loop.py:36250`
- `src/agent_loop.py:36275`
- `src/agent_loop.py:36832`
- `src/agent_loop.py:38354`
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

## `_tui_verified_coding_summary` — function, line 14099
- **called from:**
- `src/agent_loop.py:14140`
- `src/agent_loop.py:36647`
- `tests/test_minimal_native_tool_prompt.py:492`

## `_tui_coding_failure_summary` — function, line 14137
- **called from:**
- `src/agent_loop.py:28044`
- `tests/test_minimal_native_tool_prompt.py:518`

## `_looks_like_destructive_request` — function, line 14159
- **called from:**
- `src/agent_loop.py:37969`
- `tests/test_redos_core_parsers.py:436`

## `_looks_like_success_claim` — function, line 14181
- **called from:**
- `src/agent_loop.py:37970`

## `_latest_email_action_needs_followup` — function, line 14185
- **called from:**
- `src/agent_loop.py:36795`

## `_parse_qwen_task_mutation_request` — function, line 14205
- **called from:**
- `src/agent_loop.py:35105`
- `tests/test_minimal_native_tool_prompt.py:570`
- `tests/test_minimal_native_tool_prompt.py:571`
- `tests/test_minimal_native_tool_prompt.py:572`
- `tests/test_minimal_native_tool_prompt.py:573`

## `_single_task_id_from_manage_tasks_list` — function, line 14217
- **called from:**
- `src/agent_loop.py:35106`
- `tests/test_minimal_native_tool_prompt.py:575`
- `tests/test_minimal_native_tool_prompt.py:579`

## `_normalize_truncated_document_tool_fences` — function, line 14244
- **called from:**
- `src/agent_loop.py:14279`

## `_normalize_stream_document_fences` — function, line 14271
- **called from:**
- `src/agent_loop.py:28389`
- `tests/test_odysseus_doc_fence_normalization.py:8`
- `tests/test_odysseus_doc_fence_normalization.py:23`
- `tests/test_odysseus_doc_fence_normalization.py:33`

## `repl` — function, line 14283
- **called from:**
- `src/text_helpers.py:111`

## `_document_stream_events` — function, line 14307
- **called from:**
- `src/agent_loop.py:26193`
- `src/agent_loop.py:34443`
- `tests/test_external_context_tool_gate.py:1533`

## `_recent_context_for_retrieval` — function, line 14340
- **called from:**
- `src/agent_loop.py:10784`
- `src/agent_loop.py:11146`
- `src/agent_loop.py:22376`
- `src/agent_loop.py:22395`
- `src/agent_loop.py:22409`
- `tests/test_tool_output_prompt_injection.py:89`

## `_strip_agent_injected_messages` — function, line 14369
- **called from:**
- `src/agent_loop.py:24963`
- `tests/test_user_time.py:239`

## `_prepend_agent_directive` — function, line 14384
- **called from:**
- `src/agent_loop.py:25095`
- `src/agent_loop.py:25146`
- `src/agent_loop.py:25151`
- `src/agent_loop.py:25156`
- `src/agent_loop.py:25172`
- `src/agent_loop.py:25181`
- `src/agent_loop.py:25193`
- `src/agent_loop.py:25202`
- `src/agent_loop.py:25229`
- `src/agent_loop.py:25235`
- `src/agent_loop.py:25237`
- `src/agent_loop.py:25239`
- `src/agent_loop.py:25241`
- `src/agent_loop.py:25243`
- `src/agent_loop.py:25245`

## `_tui_runtime_directive` — function, line 14399
- **called from:**
- `src/agent_loop.py:25227`
- `tests/test_agent_runtime_context.py:320`
- `tests/test_agent_runtime_context.py:330`

## `_tui_read_only_inspection_directive` — function, line 14429
- **called from:**
- `src/agent_loop.py:25237`
- `tests/test_agent_rounds_exhausted.py:1435`

## `_tui_local_network_directive` — function, line 14441
- **called from:**
- `src/agent_loop.py:25239`
- `tests/test_agent_rounds_exhausted.py:1438`

## `_tui_local_workspace_directive` — function, line 14455
- **called from:**
- `src/agent_loop.py:25235`
- `tests/test_agent_rounds_exhausted.py:1442`

## `_substantive_answer_after_failed_tools` — function, line 14480
- **called from:**
- `src/agent_loop.py:36568`
- `tests/test_agent_rounds_exhausted.py:1516`
- `tests/test_agent_rounds_exhausted.py:1522`
- `tests/test_agent_rounds_exhausted.py:1523`
- `tests/test_failed_tool_completion_preamble.py:17`
- `tests/test_failed_tool_completion_preamble.py:38`
- `tests/test_failed_tool_completion_preamble.py:48`
- `tests/test_failed_tool_completion_preamble.py:62`
- `tests/test_failed_tool_completion_preamble.py:74`
- `tests/test_failed_tool_completion_preamble.py:86`
- `tests/test_failed_tool_completion_preamble.py:104`

## `_is_tool_preamble` — function, line 14504
- **called from:**
- `src/agent_loop.py:14496`
- `src/agent_loop.py:17962`
- `src/agent_loop.py:18182`
- `src/agent_loop.py:19515`
- `src/agent_loop.py:19522`
- `src/agent_loop.py:30811`
- `src/agent_loop.py:38119`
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

## `_tui_broad_host_read_reason` — function, line 14538
- **called from:**
- `src/agent_loop.py:33618`
- `tests/test_agent_rounds_exhausted.py:1464`
- `tests/test_agent_rounds_exhausted.py:1478`
- `tests/test_agent_rounds_exhausted.py:1483`
- `tests/test_agent_rounds_exhausted.py:1488`
- `tests/test_agent_rounds_exhausted.py:1493`

## `_tui_host_command_text` — function, line 14568
- **called from:**
- `src/agent_loop.py:10268`
- `src/agent_loop.py:14060`
- `src/agent_loop.py:14550`
- `src/agent_loop.py:14594`
- `src/agent_loop.py:15889`
- `src/agent_loop.py:20095`
- `src/agent_loop.py:32757`
- `src/agent_loop.py:33270`
- `src/agent_loop.py:33298`
- `src/agent_loop.py:36051`

## `_tui_bounded_host_read_command` — function, line 14586
- **called from:**
- `src/agent_loop.py:33625`
- `tests/test_agent_rounds_exhausted.py:1458`
- `tests/test_agent_rounds_exhausted.py:1501`
- `tests/test_agent_rounds_exhausted.py:1504`
- `tests/test_agent_rounds_exhausted.py:1510`
- `tests/test_agent_rounds_exhausted.py:1511`

## `_is_odysseus_qwen_model` — function, line 14634
- **called from:**
- `src/agent_loop.py:22018`
- `src/agent_loop.py:22491`
- `src/agent_loop.py:22712`
- `src/agent_loop.py:23637`
- `src/agent_loop.py:24985`
- `src/agent_loop.py:26990`
- `src/agent_loop.py:36884`

## `_is_odysseus_qwen_native` — function, line 14641
- **called from:**
- `tests/test_qwen_native_model_family.py:20`
- `tests/test_qwen_native_model_family.py:37`

## `_is_deepseek_flash_vision_model` — function, line 14647
- **called from:**
- `src/agent_loop.py:26926`
- `tests/test_agent_evidence_loop.py:52`
- `tests/test_agent_evidence_loop.py:53`
- `tests/test_agent_evidence_loop.py:54`
- `tests/test_agent_evidence_loop.py:55`

## `_deepseek_flash_visual_continuation` — function, line 14653
- **called from:**
- `src/agent_loop.py:26927`
- `tests/test_agent_evidence_loop.py:41`
- `tests/test_agent_evidence_loop.py:46`

## `_ody_qwen_temperature_cap` — function, line 14717
- **called from:**
- `src/agent_loop.py:22026`
- `src/agent_loop.py:22731`
- `src/agent_loop.py:26989`

## `_build_system_prompt` — function, line 14730
- **called from:**
- `scripts/dump_agent_prompt.py:153`
- `src/agent_loop.py:25026`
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
- `tests/test_user_time.py:200`
- `tests/test_user_time.py:230`
- `tests/test_workspace_confine.py:472`

## `_active_skill_is_eligible` — function, line 15319
- **called from:**
- `src/agent_loop.py:15334`

## `_build_base_prompt` — function, line 15567
- **called from:**
- `src/agent_loop.py:14842`
- `src/agent_loop.py:14850`

## `_resolve_tool_blocks` — function, line 15679
- **called from:**
- `src/agent_loop.py:28408`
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

## `_tool_block_content_key` — function, line 15696
- **called from:**
- `src/agent_loop.py:15763`

## `_recover_shell_wrapped_file_tool` — function, line 15884
- **called from:**
- `src/agent_loop.py:28810`
- `tests/test_agent_evidence_loop.py:744`
- `tests/test_agent_evidence_loop.py:753`
- `tests/test_agent_evidence_loop.py:762`
- `tests/test_agent_evidence_loop.py:782`

## `_recover_adjacent_fenced_write_file` — function, line 15954
- **called from:**
- `src/agent_loop.py:28647`
- `tests/test_agent_evidence_loop.py:786`
- `tests/test_agent_evidence_loop.py:806`
- `tests/test_agent_evidence_loop.py:824`

## `_recover_fenced_media_shell_command` — function, line 15998
- **called from:**
- `src/agent_loop.py:28652`
- `tests/test_agent_evidence_loop.py:838`
- `tests/test_agent_evidence_loop.py:853`
- `tests/test_agent_evidence_loop.py:862`

## `_normalize_required_artifact_write_paths` — function, line 16037
- **called from:**
- `src/agent_loop.py:28822`
- `tests/test_agent_rounds_exhausted.py:3451`

## `_artifact_lock_key` — function, line 16094
- **called from:**
- `src/agent_loop.py:16099`
- `src/agent_loop.py:16100`
- `src/agent_loop.py:16143`
- `src/agent_loop.py:16158`
- `src/agent_loop.py:16211`

## `_metric_lock_matches` — function, line 16098
- **called from:**
- `src/agent_loop.py:16205`
- `src/agent_loop.py:16223`

## `_resolved_value_locks_from_tool_events` — function, line 16110
- **called from:**
- `src/agent_loop.py:16192`
- `src/agent_loop.py:37088`

## `_normalize_csv_write_body_from_resolved_tool_evidence` — function, line 16186
- **called from:**
- `src/agent_loop.py:16077`
- `src/agent_loop.py:16083`

## `_append_tool_results` — function, line 16240
- **called from:**
- `src/agent_loop.py:26403`
- `src/agent_loop.py:36874`
- `src/agent_loop.py:38100`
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

## `_compact_web_search_tool_text_for_model` — function, line 16557
- **called from:**
- `src/agent_loop.py:36149`
- `src/agent_loop.py:38080`

## `_compute_final_metrics` — function, line 16595
- **called from:**
- `src/agent_loop.py:28629`
- `src/agent_loop.py:38582`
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

## `_usage_bucket` — function, line 16705
- **called from:**
- `src/agent_loop.py:22660`
- `src/agent_loop.py:22748`
- `src/agent_loop.py:22962`
- `src/agent_loop.py:27125`
- `src/agent_loop.py:28543`
- `src/agent_loop.py:30675`
- `src/agent_loop.py:32426`

## `_usage_bucket_summary` — function, line 16737
- **called from:**
- `src/agent_loop.py:22659`
- `src/agent_loop.py:22788`
- `src/agent_loop.py:22994`
- `src/agent_loop.py:28022`
- `src/agent_loop.py:38644`

## `_request_authorizes_workspace_mutation_completion` — function, line 16766
- **called from:**
- `src/agent_loop.py:25612`
- `tests/test_failed_tool_completion_preamble.py:156`
- `tests/test_failed_tool_completion_preamble.py:165`

## `_requested_post_edit_verification` — function, line 16790
- **called from:**
- `src/agent_loop.py:25630`
- `tests/test_agent_evidence_loop.py:879`
- `tests/test_agent_evidence_loop.py:896`

## `_requested_artifact_readback` — function, line 16812
- **called from:**
- `src/agent_loop.py:25631`
- `tests/test_agent_evidence_loop.py:897`

## `_parse_explicit_file_creation` — function, line 16826
- **called from:**
- `src/agent_loop.py:25610`
- `tests/test_agent_runtime_context.py:624`

## `_first_explicit_workspace_file` — function, line 16850
- **called from:**
- `src/agent_loop.py:33034`
- `src/agent_loop.py:36425`
- `tests/test_agent_runtime_context.py:630`

## `_read_file_block_path` — function, line 16858
- **called from:**
- `src/agent_loop.py:16878`
- `tests/test_review_20260919_fixes.py:91`
- `tests/test_review_20260919_fixes.py:94`
- `tests/test_review_20260919_fixes.py:97`

## `_read_file_targets_artifact` — function, line 16870
- **called from:**
- `src/agent_loop.py:36125`
- `tests/test_review_20260919_fixes.py:103`
- `tests/test_review_20260919_fixes.py:104`
- `tests/test_review_20260919_fixes.py:105`
- `tests/test_review_20260919_fixes.py:108`

## `_explicit_workspace_files` — function, line 16884
- **called from:**
- `src/agent_loop.py:7604`
- `src/agent_loop.py:7613`
- `src/agent_loop.py:7673`
- `src/agent_loop.py:7708`
- `src/agent_loop.py:7728`
- `src/agent_loop.py:7875`
- `src/agent_loop.py:7888`
- `src/agent_loop.py:10439`
- `src/agent_loop.py:17181`
- `src/agent_loop.py:24337`
- `src/agent_loop.py:25412`
- `src/agent_loop.py:25664`
- `tests/test_workspace_artifact_tool_floor.py:1068`

## `_explicit_local_media_files` — function, line 16907
- **called from:**
- `src/agent_loop.py:16928`
- `tests/test_workspace_artifact_tool_floor.py:513`
- `tests/test_workspace_artifact_tool_floor.py:516`
- `tests/test_workspace_artifact_tool_floor.py:519`

## `_explicit_local_media_inputs` — function, line 16921
- **called from:**
- `src/agent_loop.py:7660`
- `src/agent_loop.py:7663`
- `src/agent_loop.py:7865`
- `src/agent_loop.py:7868`
- `src/agent_loop.py:16978`
- `src/agent_loop.py:20367`
- `tests/test_workspace_artifact_tool_floor.py:520`
- `tests/test_workspace_artifact_tool_floor.py:523`

## `_runtime_local_media_inputs` — function, line 16945
- **called from:**
- `src/agent_loop.py:16979`
- `tests/test_workspace_artifact_tool_floor.py:533`
- `tests/test_workspace_artifact_tool_floor.py:539`

## `_native_local_media_inputs` — function, line 16973
- **called from:**
- `src/agent_loop.py:15214`
- `src/agent_loop.py:23605`
- `src/agent_loop.py:23841`
- `src/agent_loop.py:23846`
- `src/agent_loop.py:23944`
- `src/agent_loop.py:24452`
- `src/agent_loop.py:24898`
- `src/agent_loop.py:24903`
- `src/agent_loop.py:24946`
- `src/agent_loop.py:26541`
- `src/agent_loop.py:31322`
- `src/agent_loop.py:31788`
- `src/agent_loop.py:32263`
- `tests/test_workspace_artifact_tool_floor.py:536`

## `_direct_source_media_extraction_requested` — function, line 16985
- **called from:**
- `src/agent_loop.py:20307`
- `src/agent_loop.py:24457`
- `tests/test_workspace_artifact_tool_floor.py:1007`
- `tests/test_workspace_artifact_tool_floor.py:1011`
- `tests/test_workspace_artifact_tool_floor.py:1015`
- `tests/test_workspace_artifact_tool_floor.py:1019`
- `tests/test_workspace_artifact_tool_floor.py:1023`

## `_visible_media_caption_requested` — function, line 17034
- **called from:**
- `src/agent_loop.py:24465`
- `tests/test_workspace_artifact_tool_floor.py:1027`
- `tests/test_workspace_artifact_tool_floor.py:1030`
- `tests/test_workspace_artifact_tool_floor.py:1033`

## `_visual_text_extraction_requested` — function, line 17050
- **called from:**
- `src/agent_loop.py:7998`
- `src/agent_loop.py:23850`
- `src/agent_loop.py:24472`
- `src/agent_loop.py:24907`
- `tests/test_workspace_artifact_tool_floor.py:1039`
- `tests/test_workspace_artifact_tool_floor.py:1042`
- `tests/test_workspace_artifact_tool_floor.py:1045`
- `tests/test_workspace_artifact_tool_floor.py:1046`
- `tests/test_workspace_artifact_tool_floor.py:1049`

## `_local_media_needs_web_lookup` — function, line 17069
- **called from:**
- `src/agent_loop.py:7691`
- `src/agent_loop.py:7956`
- `src/agent_loop.py:8006`
- `src/agent_loop.py:20543`
- `src/agent_loop.py:20690`
- `src/agent_loop.py:23876`
- `src/agent_loop.py:24510`
- `src/agent_loop.py:24920`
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

## `_local_media_needs_browser_render` — function, line 17119
- **called from:**
- `routes/chat_routes.py:2818`
- `src/agent_loop.py:7683`
- `src/agent_loop.py:7940`
- `src/agent_loop.py:8008`
- `src/agent_loop.py:20395`
- `src/agent_loop.py:20952`
- `src/agent_loop.py:21120`
- `src/agent_loop.py:23866`
- `src/agent_loop.py:24485`
- `src/agent_loop.py:24928`
- `tests/test_workspace_artifact_tool_floor.py:595`
- `tests/test_workspace_artifact_tool_floor.py:599`
- `tests/test_workspace_artifact_tool_floor.py:602`

## `_existing_workspace_files` — function, line 17140
- **called from:**
- `src/agent_loop.py:25663`
- `tests/test_agent_runtime_context.py:639`
- `tests/test_existing_workspace_files_confinement.py:10`
- `tests/test_existing_workspace_files_confinement.py:22`
- `tests/test_existing_workspace_files_confinement.py:36`
- `tests/test_existing_workspace_files_confinement.py:50`
- `tests/test_existing_workspace_files_confinement.py:67`
- `tests/test_existing_workspace_files_confinement.py:79`

## `_requested_verification_command` — function, line 17162
- **called from:**
- `src/agent_loop.py:16795`
- `src/agent_loop.py:25632`
- `tests/test_agent_evidence_loop.py:876`
- `tests/test_agent_evidence_loop.py:887`

## `_build_actions_snapshot` — function, line 17196
- **called from:**
- `src/agent_loop.py:31389`

## `_run_verifier_subagent` — function (async), line 17214
- **called from:**
- `src/agent_loop.py:31387`

## `_empty_response_fallback` — function, line 17264
- **called from:**
- `src/agent_loop.py:37945`
- `tests/test_llm_core_reasoning_content_fallback.py:201`
- `tests/test_llm_core_reasoning_content_fallback.py:217`
- `tests/test_tui_round_cap.py:280`
- `tests/test_tui_round_cap.py:296`
- `tests/test_tui_round_cap.py:308`
- `tests/test_tui_round_cap.py:329`

## `build_active_plan_note` — function, line 17355
- **called from:**
- `scripts/dump_agent_prompt.py:197`
- `src/agent_loop.py:25243`
- `tests/test_plan_mode.py:98`
- `tests/test_plan_mode.py:103`
- `tests/test_plan_mode.py:104`

## `_tool_approval_gate_bypassed` — function, line 17380
- **called from:**
- `src/agent_loop.py:21822`
- `tests/test_tool_approvals.py:515`
- `tests/test_tool_approvals.py:527`
- `tests/test_tool_approvals.py:536`

## `_tool_result_signature` — function, line 17395
- **called from:**
- `src/agent_loop.py:37421`
- `tests/test_tool_result_signature.py:24`
- `tests/test_tool_result_signature.py:27`
- `tests/test_tool_result_signature.py:34`
- `tests/test_tool_result_signature.py:37`
- `tests/test_tool_result_signature.py:44`
- `tests/test_tool_result_signature.py:47`

## `_tool_call_signature` — function, line 17427
- **called from:**
- `src/agent_loop.py:32288`
- `src/agent_loop.py:32669`
- `src/agent_loop.py:33558`

## `_web_fetch_pagination_signature` — function, line 17463
- **called from:**
- `src/agent_loop.py:37434`
- `tests/test_agent_rounds_exhausted.py:3505`
- `tests/test_agent_rounds_exhausted.py:3512`

## `_web_search_meaningful_words` — function, line 17547
- **called from:**
- `src/agent_loop.py:17627`
- `src/agent_loop.py:17628`
- `src/agent_loop.py:17654`
- `src/agent_loop.py:17670`
- `src/agent_loop.py:18045`
- `src/agent_loop.py:18204`
- `src/agent_loop.py:18205`
- `src/agent_loop.py:18249`
- `src/agent_loop.py:18250`
- `src/agent_loop.py:18269`
- `src/agent_loop.py:18270`
- `src/agent_loop.py:18309`
- `src/agent_loop.py:18310`
- `src/agent_loop.py:18774`
- `src/agent_loop.py:18775`
- `src/agent_loop.py:19000`
- `src/agent_loop.py:19157`
- `src/agent_loop.py:19187`
- `src/agent_loop.py:19592`

## `_strip_web_search_conversation_prefix` — function, line 17557
- **called from:**
- `src/agent_loop.py:18732`

## `_web_search_query_from_user_text` — function, line 17567
- **called from:**
- `src/agent_loop.py:17626`
- `src/agent_loop.py:18171`
- `src/agent_loop.py:18790`
- `src/agent_loop.py:18811`
- `src/agent_loop.py:18815`
- `src/agent_loop.py:18819`
- `src/agent_loop.py:18823`
- `src/agent_loop.py:18827`
- `src/agent_loop.py:18837`
- `src/agent_loop.py:18938`
- `src/agent_loop.py:19094`
- `src/agent_loop.py:38006`
- `tests/test_tool_policy.py:432`

## `_web_search_query_drops_user_terms` — function, line 17623
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_web_search_query_has_topic` — function, line 17653
- **called from:**
- `src/agent_loop.py:17789`
- `src/agent_loop.py:17979`

## `_web_search_query_is_actionable` — function, line 17657
- **called from:**
- `src/agent_loop.py:18796`
- `src/agent_loop.py:18818`
- `src/agent_loop.py:37989`

## `_web_fetch_failure_needs_private_browser` — function, line 17673
- **called from:**
- `src/agent_loop.py:34115`

## `_private_browser_blocked_by_bot_check` — function, line 17691
- **called from:**
- `src/agent_loop.py:34127`
- `src/agent_loop.py:34317`

## `_should_retry_empty_search_in_browser` — function, line 17708
- **called from:**
- `src/agent_loop.py:34287`
- `tests/test_weather_search_recovery.py:153`
- `tests/test_weather_search_recovery.py:154`
- `tests/test_weather_search_recovery.py:155`
- `tests/test_weather_search_recovery.py:156`
- `tests/test_weather_search_recovery.py:159`

## `_has_recent_web_tool_context` — function, line 17722
- **called from:**
- `src/agent_loop.py:17858`

## `_has_recent_private_browser_context` — function, line 17754
- **called from:**
- `src/agent_loop.py:21990`

## `_is_generic_web_search_followup` — function, line 17781
- **called from:**
- `src/agent_loop.py:17668`
- `src/agent_loop.py:17848`
- `src/agent_loop.py:17980`
- `src/agent_loop.py:18001`
- `src/agent_loop.py:18004`
- `src/agent_loop.py:18121`
- `src/agent_loop.py:18810`

## `_is_contextual_web_search_followup` — function, line 17839
- **called from:**
- `src/agent_loop.py:17874`
- `src/agent_loop.py:17988`
- `src/agent_loop.py:18016`
- `src/agent_loop.py:18084`

## `_looks_like_contextual_web_resource_followup` — function, line 17853
- **called from:**
- `src/agent_loop.py:21988`

## `_looks_like_contextual_web_tool_followup` — function, line 17857
- **called from:**
- `src/agent_loop.py:21989`

## `_looks_like_contextual_weather_status_followup` — function, line 17887
- **called from:**
- `src/agent_loop.py:17946`
- `src/agent_loop.py:21987`
- `tests/test_tool_policy.py:653`
- `tests/test_weather_search_recovery.py:118`

## `_weather_tool_relevant` — function, line 17928
- **called from:**
- `src/agent_loop.py:23902`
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

## `_web_search_assistant_context_text` — function, line 17950
- **called from:**
- `src/agent_loop.py:18007`
- `src/agent_loop.py:18124`
- `tests/test_tool_policy.py:395`

## `_web_search_topic_text` — function, line 17986
- **called from:**
- `src/agent_loop.py:21996`
- `tests/test_agent_loop.py:199`
- `tests/test_agent_loop.py:216`

## `_looks_like_contextual_public_web_followup` — function, line 18013
- **called from:**
- `src/agent_loop.py:22008`
- `tests/test_tool_policy.py:426`

## `_web_search_context_anchor_words` — function, line 18029
- **called from:**
- `src/agent_loop.py:18051`
- `src/agent_loop.py:18135`
- `src/agent_loop.py:18773`
- `src/agent_loop.py:18999`

## `_web_search_context_candidate_score` — function, line 18050
- **called from:**
- `src/agent_loop.py:18114`

## `_contextual_public_web_topic_text` — function, line 18078
- **called from:**
- `src/agent_loop.py:21991`
- `tests/test_tool_policy.py:363`
- `tests/test_tool_policy.py:381`
- `tests/test_tool_policy.py:418`

## `_web_search_contextual_query_prefix` — function, line 18130
- **called from:**
- `src/agent_loop.py:18784`
- `src/agent_loop.py:18789`

## `_web_followup_context_directive` — function, line 18160
- **called from:**
- `src/agent_loop.py:25174`
- `tests/test_tool_policy.py:364`

## `_web_search_query_low_relevance` — function, line 18203
- **called from:**
- `src/agent_loop.py:18822`

## `_web_search_query_supplies_visual_entity` — function, line 18233
- **called from:**
- `src/agent_loop.py:18273`
- `src/agent_loop.py:18782`

## `_web_search_query_missing_context_anchor` — function, line 18260
- **called from:**
- `src/agent_loop.py:18787`
- `src/agent_loop.py:38004`

## `_web_search_query_has_unasked_source_terms` — function, line 18299
- **called from:**
- `src/agent_loop.py:18826`

## `_private_browser_product_query` — function, line 18318
- **called from:**
- `src/agent_loop.py:35857`
- `tests/test_native_tool_result_threading.py:28`
- `tests/test_native_tool_result_threading.py:31`
- `tests/test_native_tool_result_threading.py:34`
- `tests/test_redos_core_parsers.py:462`

## `_private_browser_uses_unrequested_placeholder` — function, line 18351
- **called from:**
- `src/agent_loop.py:33956`
- `tests/test_native_tool_result_threading.py:42`
- `tests/test_native_tool_result_threading.py:45`
- `tests/test_native_tool_result_threading.py:60`

## `_should_emit_buffered_qwen_round` — function, line 18390
- **called from:**
- `src/agent_loop.py:30863`
- `tests/test_minimal_native_tool_prompt.py:310`
- `tests/test_minimal_native_tool_prompt.py:316`
- `tests/test_minimal_native_tool_prompt.py:322`

## `_incremental_qwen_visible_text` — function, line 18426
- **called from:**
- `src/agent_loop.py:28336`
- `tests/test_minimal_native_tool_prompt.py:334`
- `tests/test_minimal_native_tool_prompt.py:335`
- `tests/test_minimal_native_tool_prompt.py:338`
- `tests/test_minimal_native_tool_prompt.py:346`
- `tests/test_minimal_native_tool_prompt.py:347`

## `_private_browser_product_catalog_ready` — function, line 18456
- **called from:**
- `src/agent_loop.py:35814`
- `tests/test_minimal_native_tool_prompt.py:360`
- `tests/test_minimal_native_tool_prompt.py:361`

## `_private_browser_open_needs_snapshot` — function, line 18477
- **called from:**
- `src/agent_loop.py:35755`
- `tests/test_minimal_native_tool_prompt.py:395`
- `tests/test_minimal_native_tool_prompt.py:396`
- `tests/test_minimal_native_tool_prompt.py:399`

## `_private_browser_product_submit_needs_snapshot` — function, line 18485
- **called from:**
- `src/agent_loop.py:35781`
- `tests/test_minimal_native_tool_prompt.py:405`
- `tests/test_minimal_native_tool_prompt.py:408`
- `tests/test_minimal_native_tool_prompt.py:411`

## `_web_search_needs_official_product_evidence` — function, line 18501
- **called from:**
- `src/agent_loop.py:18830`

## `_web_search_query_from_block` — function, line 18525
- **called from:**
- `src/agent_loop.py:18728`
- `src/agent_loop.py:27850`
- `src/agent_loop.py:30355`
- `src/agent_loop.py:33973`
- `src/agent_loop.py:34292`
- `src/agent_loop.py:34324`
- `src/agent_loop.py:37988`
- `src/agent_loop.py:38000`
- `tests/test_agent_loop.py:229`
- `tests/test_agent_loop.py:240`
- `tests/test_agent_loop.py:273`
- `tests/test_agent_loop.py:285`
- `tests/test_agent_loop.py:331`
- `tests/test_agent_loop.py:382`
- `tests/test_agent_search_dedupe.py:33`
- `tests/test_agent_search_dedupe.py:36`
- `tests/test_tool_policy.py:1180`

## `_normalize_native_tool_shell_wrapper` — function, line 18538
- **called from:**
- `src/agent_loop.py:32715`
- `tests/test_workspace_artifact_tool_floor.py:2322`
- `tests/test_workspace_artifact_tool_floor.py:2328`

## `_normalize_pdf_extract_source_url` — function, line 18569
- **called from:**
- `src/agent_loop.py:32723`
- `tests/test_workspace_artifact_tool_floor.py:368`
- `tests/test_workspace_artifact_tool_floor.py:391`
- `tests/test_workspace_artifact_tool_floor.py:410`

## `_normalize_pdf_extract_query_entities` — function, line 18628
- **called from:**
- `src/agent_loop.py:32731`
- `tests/test_workspace_artifact_tool_floor.py:430`

## `_normalize_local_pdf_inspection_query` — function, line 18688
- **called from:**
- `src/agent_loop.py:32739`
- `tests/test_workspace_artifact_tool_floor.py:450`
- `tests/test_workspace_artifact_tool_floor.py:471`

## `_normalize_web_search_block_query` — function, line 18712
- **called from:**
- `src/agent_loop.py:19003`
- `src/agent_loop.py:27846`
- `src/agent_loop.py:30351`
- `src/agent_loop.py:32790`
- `src/agent_loop.py:32810`
- `src/agent_loop.py:32827`
- `src/agent_loop.py:37995`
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

## `_browser_search_navigation_to_web_search` — function, line 18882
- **called from:**
- `src/agent_loop.py:15783`
- `src/agent_loop.py:15867`

## `_contextual_browser_opens_to_web_search` — function, line 18949
- **called from:**
- `src/agent_loop.py:32767`
- `tests/test_tool_policy.py:259`
- `tests/test_tool_policy.py:289`
- `tests/test_tool_policy.py:304`

## `_web_search_queries_overlap` — function, line 19010
- **called from:**
- `src/agent_loop.py:30356`
- `src/agent_loop.py:38010`
- `tests/test_agent_search_dedupe.py:12`
- `tests/test_agent_search_dedupe.py:19`
- `tests/test_agent_search_dedupe.py:26`

## `words` — function, line 19017
- **called from:**
- `scripts/pr_blocker_audit.py:362`
- `scripts/pr_blocker_audit.py:381`
- `scripts/pr_blocker_audit.py:584`
- `src/agent_loop.py:19023`
- `src/agent_loop.py:19024`
- `static/js/editor/look-recipes.js:30`

## `_web_search_is_coordinate_query` — function, line 19080
- **called from:**
- `src/agent_loop.py:18833`
- `src/agent_loop.py:19089`
- `src/agent_loop.py:19149`

## `_web_search_coordinate_answer_from_text` — function, line 19088
- **called from:**
- `src/agent_loop.py:19150`
- `src/agent_loop.py:19586`
- `src/agent_loop.py:19833`

## `_web_search_output_has_answer_evidence` — function, line 19119
- **called from:**
- `src/agent_loop.py:19283`
- `src/agent_loop.py:37272`
- `tests/test_tool_policy.py:2350`
- `tests/test_tool_policy.py:2356`
- `tests/test_tool_policy.py:2365`
- `tests/test_tool_policy.py:2375`

## `_web_search_fuel_euro_conversion_answer` — function, line 19173
- **called from:**
- `src/agent_loop.py:19272`
- `src/agent_loop.py:27907`

## `_web_search_answer_from_evidence` — function, line 19270
- **called from:**
- `src/agent_loop.py:27832`
- `src/agent_loop.py:27979`
- `src/agent_loop.py:28048`
- `src/agent_loop.py:38175`

## `_official_website_answer_from_search` — function, line 19291
- **called from:**
- `src/agent_loop.py:34330`
- `tests/test_agent_loop.py:312`
- `tests/test_agent_loop.py:315`

## `_tool_routing_audit_payload` — function, line 19338
- **called from:**
- `src/agent_loop.py:26814`
- `tests/test_tool_routing_audit.py:8`
- `tests/test_tool_routing_audit.py:32`
- `tests/test_tool_routing_audit.py:49`
- `tests/test_tool_routing_audit.py:61`
- `tests/test_tool_routing_audit.py:77`
- `tests/test_tool_routing_audit.py:106`

## `_names` — function, line 19354
- **called from:**
- `src/agent_loop.py:19359`
- `src/agent_loop.py:19360`
- `src/agent_loop.py:19361`
- `src/agent_loop.py:19362`
- `src/agent_loop.py:19363`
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

## `_unoffered_web_search_should_synthesize` — function, line 19399
- **called from:**
- `src/agent_loop.py:28466`
- `tests/test_tool_routing_audit.py:127`
- `tests/test_tool_routing_audit.py:132`
- `tests/test_tool_routing_audit.py:137`

## `_web_search_safety_touch_hygiene_postprocess` — function, line 19415
- **called from:**
- `src/agent_loop.py:27830`
- `src/agent_loop.py:27977`
- `src/agent_loop.py:28046`
- `src/agent_loop.py:38489`

## `_web_search_requested_unit_postprocess` — function, line 19436
- **called from:**
- `src/agent_loop.py:27984`
- `src/agent_loop.py:38493`

## `_looks_like_web_source_dump` — function, line 19451
- **called from:**
- `src/agent_loop.py:17962`
- `src/agent_loop.py:18182`
- `src/agent_loop.py:19522`
- `src/agent_loop.py:19533`
- `src/agent_loop.py:38117`

## `_looks_like_web_retry_preamble` — function, line 19462
- **called from:**
- `src/agent_loop.py:19515`
- `src/agent_loop.py:28855`
- `src/agent_loop.py:37974`
- `tests/test_tool_policy.py:447`
- `tests/test_tool_policy.py:448`
- `tests/test_tool_policy.py:449`

## `_web_model_reports_insufficient_evidence` — function, line 19483
- **called from:**
- `src/agent_loop.py:31723`
- `tests/test_tool_policy.py:2391`
- `tests/test_tool_policy.py:2394`
- `tests/test_tool_policy.py:2397`

## `_looks_like_web_preamble_only_response` — function, line 19501
- **called from:**
- `src/agent_loop.py:38120`

## `_substantive_web_model_answer` — function, line 19518
- **called from:**
- `src/agent_loop.py:19506`
- `src/agent_loop.py:19535`
- `src/agent_loop.py:19539`

## `_web_search_terminal_summary_should_replace` — function, line 19529
- **called from:**
- `src/agent_loop.py:35228`
- `src/agent_loop.py:38358`

## `_web_search_result_snippets` — function, line 19543
- **called from:**
- `src/agent_loop.py:19137`
- `src/agent_loop.py:19843`

## `_web_search_snippets_are_low_signal` — function, line 19563
- **called from:**
- `src/agent_loop.py:19844`

## `_web_search_snippet_synthesis` — function, line 19583
- **called from:**
- `src/agent_loop.py:19845`

## `score_hit` — function, line 19595
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_web_search_fetched_content_chunks` — function, line 19712
- **called from:**
- `src/agent_loop.py:19839`
- `src/agent_loop.py:19848`

## `_web_search_fetched_content_synthesis` — function, line 19777
- **called from:**
- `src/agent_loop.py:19837`
- `src/agent_loop.py:19846`

## `_public_question_misrouted_to_memory` — function, line 19814
- **called from:**
- `src/agent_loop.py:32822`

## `_compact_web_search_terminal_summary` — function, line 19829
- **called from:**
- `src/agent_loop.py:19275`

## `_status_only_shell_command` — function, line 19893
- **called from:**
- `tests/test_agent_rounds_exhausted.py:861`
- `tests/test_agent_rounds_exhausted.py:862`
- `tests/test_agent_rounds_exhausted.py:863`
- `tests/test_agent_rounds_exhausted.py:864`

## `_false_unavailable_tool_claim` — function, line 19918
- **called from:**
- `src/agent_loop.py:31469`
- `tests/test_tool_policy.py:2662`
- `tests/test_tool_policy.py:2670`

## `_read_only_shell_command` — function, line 19993
- **called from:**
- `src/agent_loop.py:14059`
- `src/agent_loop.py:35692`
- `tests/test_agent_rounds_exhausted.py:868`
- `tests/test_agent_rounds_exhausted.py:869`
- `tests/test_agent_rounds_exhausted.py:870`
- `tests/test_agent_rounds_exhausted.py:871`
- `tests/test_redos_core_parsers.py:370`

## `_workspace_mutation_tool_block` — function, line 20020
- **called from:**
- `src/agent_loop.py:20084`
- `src/agent_loop.py:20101`
- `src/agent_loop.py:20273`
- `src/agent_loop.py:20934`
- `src/agent_loop.py:21080`
- `src/agent_loop.py:31760`
- `src/agent_loop.py:31824`
- `src/agent_loop.py:31987`
- `src/agent_loop.py:32028`
- `src/agent_loop.py:32160`
- `src/agent_loop.py:34050`
- `src/agent_loop.py:35899`
- `src/agent_loop.py:35935`
- `src/agent_loop.py:35975`
- `src/agent_loop.py:37153`
- `src/agent_loop.py:37464`
- `src/agent_loop.py:37474`
- `tests/test_media_export_mutation_classification.py:18`
- `tests/test_media_export_mutation_classification.py:27`

## `_failed_workspace_mutation_attempts` — function, line 20076
- **called from:**
- `src/agent_loop.py:37453`
- `tests/test_agent_evidence_loop.py:122`

## `_workspace_pre_mutation_verification_block` — function, line 20089
- **called from:**
- `src/agent_loop.py:32100`
- `tests/test_tui_round_cap.py:88`
- `tests/test_tui_round_cap.py:91`
- `tests/test_tui_round_cap.py:94`
- `tests/test_tui_round_cap.py:97`

## `_workspace_mutation_signature` — function, line 20098
- **called from:**
- `src/agent_loop.py:20124`
- `src/agent_loop.py:32577`
- `tests/test_tool_policy.py:3548`

## `_record_successful_workspace_mutation` — function, line 20115
- **called from:**
- `src/agent_loop.py:34052`
- `tests/test_tool_policy.py:3545`
- `tests/test_tool_policy.py:3549`

## `_workspace_file_mutation_paths` — function, line 20131
- **called from:**
- `src/agent_loop.py:35904`
- `src/agent_loop.py:35940`
- `tests/test_workspace_artifact_tool_floor.py:255`
- `tests/test_workspace_artifact_tool_floor.py:256`
- `tests/test_workspace_artifact_tool_floor.py:275`
- `tests/test_workspace_artifact_tool_floor.py:313`

## `_evidenced_workspace_mutation_paths` — function, line 20161
- **called from:**
- `src/agent_loop.py:35905`
- `src/agent_loop.py:35941`
- `tests/test_workspace_artifact_tool_floor.py:293`
- `tests/test_workspace_artifact_tool_floor.py:298`

## `_workspace_inspection_tool_block` — function, line 20181
- **called from:**
- `src/agent_loop.py:20243`
- `src/agent_loop.py:31986`
- `src/agent_loop.py:32043`
- `src/agent_loop.py:32163`
- `src/agent_loop.py:34073`
- `tests/test_workspace_artifact_tool_floor.py:667`
- `tests/test_workspace_artifact_tool_floor.py:671`
- `tests/test_workspace_artifact_tool_floor.py:688`
- `tests/test_workspace_artifact_tool_floor.py:689`
- `tests/test_workspace_artifact_tool_floor.py:690`
- `tests/test_workspace_artifact_tool_floor.py:1295`

## `_personal_read_only_tool_block` — function, line 20219
- **called from:**
- `src/agent_loop.py:32044`

## `_read_only_repeat_limit` — function, line 20240
- **called from:**
- `src/agent_loop.py:20266`
- `tests/test_workspace_artifact_tool_floor.py:691`
- `tests/test_workspace_artifact_tool_floor.py:692`
- `tests/test_workspace_artifact_tool_floor.py:693`

## `_redundant_read_should_block` — function, line 20258
- **called from:**
- `src/agent_loop.py:32677`
- `tests/test_workspace_artifact_tool_floor.py:702`
- `tests/test_workspace_artifact_tool_floor.py:703`
- `tests/test_workspace_artifact_tool_floor.py:704`

## `_artifact_recovery_messages` — function, line 20277
- **called from:**
- `src/agent_loop.py:28501`
- `src/agent_loop.py:28750`
- `src/agent_loop.py:31612`
- `src/agent_loop.py:31878`
- `src/agent_loop.py:31948`
- `src/agent_loop.py:32002`
- `src/agent_loop.py:32311`
- `src/agent_loop.py:32357`
- `src/agent_loop.py:36584`
- `src/agent_loop.py:37117`
- `src/agent_loop.py:37175`
- `src/agent_loop.py:37233`
- `src/agent_loop.py:37604`
- `tests/test_workspace_artifact_tool_floor.py:623`
- `tests/test_workspace_artifact_tool_floor.py:1087`
- `tests/test_workspace_artifact_tool_floor.py:1156`
- `tests/test_workspace_artifact_tool_floor.py:1404`
- `tests/test_workspace_artifact_tool_floor.py:1551`
- `tests/test_workspace_artifact_tool_floor.py:1564`

## `_artifact_unoffered_recovery_exhausted` — function, line 20488
- **called from:**
- `src/agent_loop.py:28756`
- `src/agent_loop.py:32303`
- `tests/test_workspace_artifact_tool_floor.py:22`
- `tests/test_workspace_artifact_tool_floor.py:23`
- `tests/test_workspace_artifact_tool_floor.py:24`
- `tests/test_workspace_artifact_tool_floor.py:25`

## `_artifact_source_evidence_ready` — function, line 20494
- **called from:**
- `src/agent_loop.py:31846`
- `src/agent_loop.py:36011`
- `tests/test_workspace_artifact_tool_floor.py:1301`
- `tests/test_workspace_artifact_tool_floor.py:1305`
- `tests/test_workspace_artifact_tool_floor.py:1327`
- `tests/test_workspace_artifact_tool_floor.py:1598`
- `tests/test_workspace_artifact_tool_floor.py:1616`

## `_tokens` — function, line 20535
- **called from:**
- `services/skills/publication.py:55`
- `services/skills/publication.py:55`
- `src/agent_loop.py:20542`
- `src/agent_loop.py:20560`
- `tests/test_process_lifecycle.py:319`
- `tests/test_process_lifecycle.py:325`
- `tests/test_process_lifecycle.py:330`
- `tests/test_process_lifecycle.py:339`

## `_artifact_has_current_inspection` — function, line 20580
- **called from:**
- `src/agent_loop.py:27799`
- `src/agent_loop.py:36954`
- `src/agent_loop.py:36989`
- `src/agent_loop.py:37030`
- `tests/test_agent_evidence_loop.py:496`
- `tests/test_agent_evidence_loop.py:499`
- `tests/test_agent_evidence_loop.py:502`

## `_artifact_acquisition_recovery_messages` — function, line 20638
- **called from:**
- `src/agent_loop.py:31918`
- `src/agent_loop.py:37107`
- `tests/test_workspace_artifact_tool_floor.py:1328`

## `_artifact_body_from_synthesis` — function, line 20717
- **called from:**
- `src/agent_loop.py:28540`
- `src/agent_loop.py:28699`
- `src/agent_loop.py:32423`
- `tests/test_agent_rounds_exhausted.py:2418`
- `tests/test_agent_rounds_exhausted.py:2419`
- `tests/test_agent_rounds_exhausted.py:2431`

## `_artifact_body_matches_target` — function, line 20744
- **called from:**
- `src/agent_loop.py:28558`
- `src/agent_loop.py:28707`
- `src/agent_loop.py:32442`
- `tests/test_agent_rounds_exhausted.py:2432`
- `tests/test_agent_rounds_exhausted.py:2433`
- `tests/test_agent_rounds_exhausted.py:2440`
- `tests/test_agent_rounds_exhausted.py:2441`

## `_binary_artifact_path` — function, line 20778
- **called from:**
- `src/agent_loop.py:312`
- `src/agent_loop.py:20354`
- `src/agent_loop.py:20358`
- `src/agent_loop.py:20394`
- `src/agent_loop.py:20808`
- `src/agent_loop.py:20819`
- `src/agent_loop.py:20830`
- `src/agent_loop.py:21045`
- `src/agent_loop.py:28661`
- `src/agent_loop.py:28704`
- `src/agent_loop.py:31326`
- `src/agent_loop.py:32386`
- `tests/test_workspace_artifact_tool_floor.py:477`
- `tests/test_workspace_artifact_tool_floor.py:478`
- `tests/test_workspace_artifact_tool_floor.py:479`
- `tests/test_workspace_artifact_tool_floor.py:480`

## `_artifact_mutation_surface_for_missing` — function, line 20783
- **called from:**
- `src/agent_loop.py:26543`
- `tests/test_workspace_artifact_tool_floor.py:614`
- `tests/test_workspace_artifact_tool_floor.py:619`
- `tests/test_workspace_artifact_tool_floor.py:996`
- `tests/test_workspace_artifact_tool_floor.py:1080`
- `tests/test_workspace_artifact_tool_floor.py:1110`
- `tests/test_workspace_artifact_tool_floor.py:1205`
- `tests/test_workspace_artifact_tool_floor.py:1214`
- `tests/test_workspace_artifact_tool_floor.py:1226`
- `tests/test_workspace_artifact_tool_floor.py:1235`

## `_artifact_recovery_capability_floor` — function, line 20866
- **called from:**
- `src/agent_loop.py:26561`
- `tests/test_workspace_artifact_tool_floor.py:1247`
- `tests/test_workspace_artifact_tool_floor.py:1256`

## `_force_answer_keeps_artifact_tools` — function, line 20888
- **called from:**
- `src/agent_loop.py:25786`
- `src/agent_loop.py:30472`
- `tests/test_workspace_artifact_tool_floor.py:2351`
- `tests/test_workspace_artifact_tool_floor.py:2357`
- `tests/test_workspace_artifact_tool_floor.py:2363`
- `tests/test_workspace_artifact_tool_floor.py:2369`
- `tests/test_workspace_artifact_tool_floor.py:2377`

## `_artifact_calls_are_verification_only` — function, line 20924
- **called from:**
- `src/agent_loop.py:30533`
- `src/agent_loop.py:36953`
- `tests/test_workspace_artifact_tool_floor.py:38`
- `tests/test_workspace_artifact_tool_floor.py:39`
- `tests/test_workspace_artifact_tool_floor.py:40`
- `tests/test_workspace_artifact_tool_floor.py:41`

## `_post_correction_verification_available` — function, line 20938
- **called from:**
- `src/agent_loop.py:25796`
- `src/agent_loop.py:30482`
- `tests/test_workspace_artifact_tool_floor.py:54`
- `tests/test_workspace_artifact_tool_floor.py:57`
- `tests/test_workspace_artifact_tool_floor.py:60`
- `tests/test_workspace_artifact_tool_floor.py:63`

## `_artifact_browser_render_required` — function, line 20946
- **called from:**
- `src/agent_loop.py:26546`
- `src/agent_loop.py:26563`
- `src/agent_loop.py:35995`
- `tests/test_workspace_artifact_tool_floor.py:137`
- `tests/test_workspace_artifact_tool_floor.py:138`

## `_completed_artifact_acquisition_tools_to_remove` — function, line 20955
- **called from:**
- `src/agent_loop.py:35994`
- `tests/test_workspace_artifact_tool_floor.py:130`
- `tests/test_workspace_artifact_tool_floor.py:131`

## `_artifact_mutation_route_surface` — function, line 20972
- **called from:**
- `src/agent_loop.py:26567`
- `tests/test_agent_rounds_exhausted.py:1810`
- `tests/test_agent_rounds_exhausted.py:1820`

## `_request_scoped_allowed_tool_names` — function, line 20995
- **called from:**
- `src/agent_loop.py:32487`
- `tests/test_agent_rounds_exhausted.py:1837`
- `tests/test_agent_rounds_exhausted.py:1840`
- `tests/test_runtime_behavior_regressions.py:226`
- `tests/test_runtime_behavior_regressions.py:239`

## `_empty_action_tool_hint` — function, line 21017
- **called from:**
- `src/agent_loop.py:31235`
- `tests/test_agent_rounds_exhausted.py:944`

## `_source_media_text_companion_recovery_tools` — function, line 21036
- **called from:**
- `src/agent_loop.py:26726`
- `src/agent_loop.py:26732`
- `tests/test_workspace_artifact_tool_floor.py:1117`
- `tests/test_workspace_artifact_tool_floor.py:1121`
- `tests/test_workspace_artifact_tool_floor.py:1125`

## `_bounded_local_media_inspection_blocks` — function, line 21050
- **called from:**
- `src/agent_loop.py:21097`
- `src/agent_loop.py:32259`

## `_bounded_local_pdf_inspection_blocks` — function, line 21088
- **called from:**
- `tests/test_workspace_artifact_tool_floor.py:1267`
- `tests/test_workspace_artifact_tool_floor.py:1274`
- `tests/test_workspace_artifact_tool_floor.py:1281`

## `_browser_render_recovery_blocks` — function, line 21105
- **called from:**
- `src/agent_loop.py:32181`
- `tests/test_workspace_artifact_tool_floor.py:642`

## `_svg_render_recovery_blocks` — function, line 21177
- **called from:**
- `src/agent_loop.py:32201`
- `tests/test_workspace_artifact_tool_floor.py:319`

## `_artifact_synthesis_messages` — function, line 21247
- **called from:**
- `src/agent_loop.py:28506`
- `src/agent_loop.py:32393`
- `tests/test_agent_rounds_exhausted.py:2445`

## `_artifact_generator_execution_block` — function, line 21276
- **called from:**
- `src/agent_loop.py:32364`
- `tests/test_workspace_artifact_tool_floor.py:1430`
- `tests/test_workspace_artifact_tool_floor.py:1470`
- `tests/test_workspace_artifact_tool_floor.py:1473`
- `tests/test_workspace_artifact_tool_floor.py:1476`
- `tests/test_workspace_artifact_tool_floor.py:1504`
- `tests/test_workspace_artifact_tool_floor.py:1518`

## `_mutated_script` — function, line 21296
- **called from:**
- `src/agent_loop.py:21326`
- `src/agent_loop.py:21339`

## `_failed_artifact_generator_repair_reads` — function, line 21360
- **called from:**
- `src/agent_loop.py:32167`
- `tests/test_workspace_artifact_tool_floor.py:1535`
- `tests/test_workspace_artifact_tool_floor.py:1543`

## `_enforce_caller_disabled_tool_policy` — function, line 21402
- **called from:**
- `src/agent_loop.py:24217`
- `tests/test_core_agent_tool_floor.py:19`

## `_apply_spec_decision_to_contract` — function, line 21438
- **called from:**
- `src/agent_loop.py:21562`
- `src/agent_loop.py:21589`

## `_denied` — function, line 21471
- **called from:**
- `src/agent_loop.py:21477`
- `src/agent_loop.py:21479`

## `_spec_router_contract` — function, line 21534
- **called from:**
- `tests/test_spec_contract_security.py:34`
- `tests/test_spec_route_policy_conflict.py:53`
- `tests/test_spec_route_policy_conflict.py:155`
- `tests/test_spec_route_policy_conflict.py:178`

## `_spec_router_contract_async` — function (async), line 21568
- **called from:**
- `src/agent_loop.py:21689`

## `stream_agent_loop` — function (async), line 21606
- decorator: `with_request_authority`
- decorator: `with_turn_contract`
- decorator: `with_teacher_takeover`
- **called from:**
- `routes/chat_routes.py:860`
- `routes/chat_routes.py:864`
- `scripts/eval_exact_file_routing.py:90`
- `scripts/eval_odysseus_everyday_live_hard.py:259`
- `scripts/eval_odysseus_live_hard_examples.py:271`
- `services/skills/agent_runner.py:59`
- `services/skills/agent_runner.py:209`
- `src/agent_tools/spawn_agent_tools.py:195`
- `src/bg_monitor.py:72`
- `src/task_scheduler.py:2079`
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
- `tests/test_agent_rounds_exhausted.py:1401`
- `tests/test_agent_rounds_exhausted.py:1552`
- `tests/test_agent_rounds_exhausted.py:1596`
- `tests/test_agent_rounds_exhausted.py:1639`
- `tests/test_agent_rounds_exhausted.py:1713`
- `tests/test_agent_rounds_exhausted.py:1784`
- `tests/test_agent_rounds_exhausted.py:1863`
- `tests/test_agent_rounds_exhausted.py:1931`
- `tests/test_agent_rounds_exhausted.py:2035`
- `tests/test_agent_rounds_exhausted.py:2094`
- `tests/test_agent_rounds_exhausted.py:2134`
- `tests/test_agent_rounds_exhausted.py:2181`
- `tests/test_agent_rounds_exhausted.py:2232`
- `tests/test_agent_rounds_exhausted.py:2272`
- `tests/test_agent_rounds_exhausted.py:2318`
- `tests/test_agent_rounds_exhausted.py:2370`
- `tests/test_agent_rounds_exhausted.py:2491`
- `tests/test_agent_rounds_exhausted.py:2541`
- `tests/test_agent_rounds_exhausted.py:2639`
- `tests/test_agent_rounds_exhausted.py:2736`
- `tests/test_agent_rounds_exhausted.py:2829`
- `tests/test_agent_rounds_exhausted.py:2949`
- `tests/test_agent_rounds_exhausted.py:3069`
- … +130 more (grep the name in repo)

## `_direct_candidate_request` — function, line 22711
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_direct_terminal_event` — function, line 22744
- **called from:**
- `src/agent_loop.py:22920`
- `src/agent_loop.py:22936`
- `src/agent_loop.py:22949`

## `_route_finetune_modes` — function, line 23634
- **called from:**
- `src/agent_loop.py:23779`
- `src/agent_loop.py:23901`
- `src/agent_loop.py:24786`

## `_route_relevant_tools` — function, line 23690
- **called from:**
- `src/agent_loop.py:23911`
- `src/agent_loop.py:24787`

## `_trim_route_request_messages` — function, line 24571
- **called from:**
- `src/agent_loop.py:25348`
- `src/agent_loop.py:26920`
- `src/agent_loop.py:27024`
- `src/agent_loop.py:27673`
- `src/agent_loop.py:28157`

## `_without_protection` — function, line 24574
- **called from:**
- `src/agent_loop.py:24614`
- `src/agent_loop.py:24716`
- `src/agent_loop.py:24723`

## `_build_route_request_state` — function (async), line 24725
- **called from:**
- `src/agent_loop.py:25330`
- `src/agent_loop.py:26909`
- `src/agent_loop.py:27014`
- `src/agent_loop.py:28150`

## `_is_direct_conversation_message` — function, line 25292
- **called from:**
- `src/agent_loop.py:25304`
- `src/agent_loop.py:25308`
- `src/agent_loop.py:25314`

## `_looks_like_unfinished_action_promise` — function, line 25716
- **called from:**
- `src/agent_loop.py:30501`
- `src/agent_loop.py:30608`
- `src/agent_loop.py:30659`
- `src/agent_loop.py:31292`

## `_filter_route_tool_schemas` — function, line 25757
- **called from:**
- `src/agent_loop.py:25827`
- `src/agent_loop.py:25850`
- `src/agent_loop.py:25940`
- `src/agent_loop.py:25948`

## `_tool_schemas_for_route` — function, line 25768
- **called from:**
- `src/agent_loop.py:26780`
- `src/agent_loop.py:26945`

## `_push_approved_progress` — function (async), line 25982
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_run_approved_tool` — function (async), line 25985
- **called from:**
- `src/agent_loop.py:26002`

## `_runtime_candidate` — function, line 26865
- **called from:**
- `src/agent_loop.py:26876`
- `src/agent_loop.py:26880`
- `src/agent_loop.py:26881`

## `_candidate_request` — function (async), line 26901
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_candidate_capability_recovery` — function (async), line 26998
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_apply_candidate_compaction` — function, line 27067
- **called from:**
- `src/agent_loop.py:28082`
- `src/agent_loop.py:28203`
- `src/agent_loop.py:28213`
- `src/agent_loop.py:28236`

## `_finalize_round_usage` — function, line 27101
- **called from:**
- `src/agent_loop.py:27185`
- `src/agent_loop.py:27320`
- `src/agent_loop.py:27639`
- `src/agent_loop.py:27656`
- `src/agent_loop.py:27813`
- `src/agent_loop.py:27829`
- `src/agent_loop.py:27845`
- `src/agent_loop.py:27991`
- `src/agent_loop.py:28387`

## `_push_progress` — function (async), line 33951
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_run_tool` — function (async), line 33954
- **called from:**
- `src/agent_loop.py:34008`

## `_calendar_time_label` — function, line 35465
- **called from:**
- `src/agent_loop.py:35498`
- `src/agent_loop.py:35505`
