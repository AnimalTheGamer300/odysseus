# `routes/chat_routes.py` — definitions & call sites

103 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_append_internal_chat_context` — function, line 112
- **called from:**
- `routes/chat_routes.py:2529`
- `routes/chat_routes.py:3356`
- `tests/test_request_authority.py:474`

## `_clean_v3_route_for_model` — function, line 131
- **called from:**
- `routes/chat_routes.py:2845`
- `routes/chat_routes.py:3168`
- `tests/test_clean_v3_route_ownership.py:10`
- `tests/test_clean_v3_route_ownership.py:14`
- `tests/test_clean_v3_route_ownership.py:18`
- `tests/test_clean_v3_route_ownership.py:19`
- `tests/test_clean_v3_route_ownership.py:23`
- `tests/test_clean_v3_route_ownership.py:24`
- `tests/test_clean_v3_route_ownership.py:25`
- `tests/test_clean_v3_route_ownership.py:29`
- `tests/test_clean_v3_route_ownership.py:30`
- `tests/test_clean_v3_route_ownership.py:34`
- `tests/test_clean_v3_route_ownership.py:35`
- `tests/test_clean_v3_route_ownership.py:36`
- `tests/test_clean_v3_route_ownership.py:37`
- `tests/test_clean_v3_route_ownership.py:41`
- `tests/test_clean_v3_route_ownership.py:42`
- `tests/test_compact_core_contract_path.py:16`

## `_turn_contract_enabled` — function, line 142
- **called from:**
- `routes/chat_routes.py:3293`
- `routes/chat_routes.py:3499`
- `tests/test_clean_v3_route_ownership.py:46`
- `tests/test_clean_v3_route_ownership.py:55`
- `tests/test_clean_v3_route_ownership.py:64`
- `tests/test_clean_v3_route_ownership.py:96`
- `tests/test_clean_v3_route_ownership.py:116`
- `tests/test_context_resolution_route.py:504`

## `_request_privileges` — function, line 160
- **called from:**
- `routes/chat_routes.py:3301`
- `routes/chat_routes.py:3702`
- `tests/test_context_resolution_route.py:522`

## `_native_runtime_requires_local_browser` — function, line 173
- **called from:**
- `routes/chat_routes.py:2820`
- `tests/test_clean_v3_route_ownership.py:113`
- `tests/test_clean_v3_route_ownership.py:115`

## `_AgentRenderState` — class, line 189
- **called from:**
- `routes/chat_routes.py:4291`
- `tests/test_foreground_model_routing.py:49`
- `tests/test_runtime_evidence_contract.py:205`

## `_AgentRenderState.__init__` — method, line 192
- **called from:**
- `core/exceptions.py:8`
- `core/exceptions.py:15`
- `core/exceptions.py:22`
- `core/exceptions.py:29`
- `routes/email/email_helpers.py:217`
- `routes/email/email_helpers.py:232`
- `routes/email/email_helpers.py:244`
- `routes/email/email_helpers.py:260`
- `routes/email/email_routes.py:1664`
- `scripts/css_snapshot.py:194`
- `scripts/probe_browser_budget.py:56`
- `src/agent_tools/document_tools.py:759`
- `src/agent_tools/filesystem_tools.py:384`
- `src/builtin_actions.py:552`
- `src/chatgpt_subscription.py:495`
- `src/containment.py:175`
- `src/outbound_fetch.py:220`
- `src/path_confinement.py:81`
- `src/process_ownership.py:110`
- `src/report_math.py:31`
- `tests/conftest.py:199`
- `tests/test_admin_routes_auth_disabled.py:16`
- `tests/test_agent_state_dir_confinement.py:799`
- `tests/test_calendar_default_transaction.py:456`
- `tests/test_chat_attachment_picker.py:10`
- `tests/test_deep_research_action_planning.py:11`
- `tests/test_deep_research_browser_fallback.py:10`
- `tests/test_deep_research_browser_fallback.py:29`
- `tests/test_deep_research_browser_fallback.py:56`
- `tests/test_deep_research_extraction_controls.py:13`
- `tests/test_deep_research_full_loop_navigation.py:11`
- `tests/test_embedding_lanes.py:257`
- `tests/test_embedding_lanes.py:284`
- `tests/test_integrations_store_shape.py:46`
- `tests/test_llm_core_streaming.py:50`
- `tests/test_retired_settings_interfaces.py:31`
- `tests/test_searxng_ca_validation.py:35`
- `tests/test_upload_handler_atomicity.py:42`
- `tests/test_upload_multifile.py:154`
- `static/js/cookbookDownload.js:155`

## `_AgentRenderState.consume` — method, line 197
- **called from:**
- `routes/chat_routes.py:3075`
- `routes/chat_routes.py:5133`
- `routes/skills_routes.py:700`
- `services/skills/agent_runner.py:146`
- `services/skills/agent_runner.py:277`
- `services/skills/audit_workflow.py:119`
- `services/skills/audit_workflow.py:153`
- `services/skills/job_coordinator.py:24`
- `src/task_scheduler.py:2133`
- `tests/test_agent_render_ownership.py:23`
- `tests/test_agent_render_ownership.py:24`
- `tests/test_agent_render_ownership.py:31`
- `tests/test_agent_render_ownership.py:32`
- `tests/test_agent_render_ownership.py:44`
- `tests/test_agent_render_ownership.py:45`
- `tests/test_agent_render_ownership.py:46`
- `tests/test_agent_render_ownership.py:47`
- `tests/test_agent_render_ownership.py:58`
- `tests/test_agent_render_ownership.py:59`
- `tests/test_agent_render_ownership.py:60`
- `tests/test_agent_render_ownership.py:74`
- `tests/test_agent_render_ownership.py:80`
- `tests/test_agent_render_ownership.py:81`
- `tests/test_agent_rounds_exhausted.py:3588`
- `tests/test_exact_approval_ungranted_process.py:33`
- `tests/test_external_context_tool_gate.py:1345`
- `tests/test_foreground_model_routing.py:50`
- `tests/test_local_mcp_capabilities.py:531`
- `tests/test_owned_resource_identity.py:49`
- `tests/test_remote_resource_identity.py:39`
- `tests/test_request_authority.py:271`
- `tests/test_request_authority.py:303`
- `tests/test_resource_identity.py:549`
- `tests/test_runtime_evidence_contract.py:207`
- `tests/test_runtime_resource_integration.py:45`
- `tests/test_skills_audit_services.py:357`
- `tests/test_teacher_eval_tier2.py:299`
- `tests/test_tool_approval_single_action_scope.py:41`
- `tests/test_tool_approval_single_action_scope.py:65`
- `tests/test_tool_approval_single_action_scope.py:81`
- `tests/test_tool_approval_task_scope.py:79`
- `tests/test_tool_approval_task_scope.py:108`
- `tests/test_tool_approval_task_scope.py:174`
- `tests/test_tool_approvals.py:50`
- `tests/test_tool_approvals.py:85`
- `tests/test_tool_approvals.py:94`
- `tests/test_tool_approvals.py:108`
- `tests/test_tool_approvals.py:180`
- `tests/test_tool_approvals.py:238`
- `tests/test_tool_approvals.py:290`
- `tests/test_tool_approvals.py:403`
- `tests/test_tool_approvals.py:439`
- `tests/test_tool_approvals.py:473`
- `tests/test_turn_contract_integration.py:225`
- `static/js/cookbookRunning.js:4167`

## `_AgentRenderState.metadata` — method, line 222
- **called from:**
- `routes/chat_routes.py:230`
- `routes/chat_routes.py:5232`
- `routes/chat_routes.py:5276`
- `routes/chat_routes.py:5362`
- `tests/test_agent_render_ownership.py:26`
- `tests/test_agent_render_ownership.py:36`
- `tests/test_agent_render_ownership.py:52`
- `tests/test_agent_render_ownership.py:76`
- `tests/test_agent_render_ownership.py:84`
- `tests/test_media_ingress.py:46`
- `tests/test_media_ingress.py:157`
- `tests/test_nested_invocation_ownership.py:85`
- `tests/test_nested_invocation_ownership.py:86`
- `tests/test_nested_invocation_ownership.py:130`
- `tests/test_nested_invocation_ownership.py:130`
- `tests/test_nested_invocation_ownership.py:292`
- `tests/test_nested_invocation_ownership.py:302`
- `tests/test_nested_invocation_ownership.py:303`
- `tests/test_nested_invocation_ownership.py:304`
- `tests/test_nested_invocation_ownership.py:306`
- `tests/test_nested_invocation_ownership.py:544`
- `static/js/chatRenderer.js:3643`
- `static/js/fileHandler.js:461`

## `_AgentRenderState.message_saved` — method, line 229
- **called from:**
- `routes/chat_routes.py:5273`
- `routes/chat_routes.py:5333`
- `routes/chat_routes.py:5407`
- `tests/test_agent_render_ownership.py:27`
- `tests/test_agent_render_ownership.py:39`
- `tests/test_agent_render_ownership.py:40`
- `tests/test_agent_render_ownership.py:53`
- `tests/test_agent_render_ownership.py:54`
- `tests/test_agent_render_ownership.py:63`

## `_visible_response_text_for_save` — function, line 233
- **called from:**
- `routes/chat_routes.py:4831`
- `routes/chat_routes.py:4833`
- `routes/chat_routes.py:4840`
- `routes/chat_routes.py:5299`
- `routes/chat_routes.py:5301`
- `routes/chat_routes.py:5306`
- `routes/chat_routes.py:5366`
- `routes/chat_routes.py:5368`
- `routes/chat_routes.py:5372`
- `routes/chat_routes.py:5391`
- `tests/test_foreground_model_routing.py:39`
- `tests/test_foreground_model_routing.py:40`
- `tests/test_foreground_model_routing.py:41`
- `tests/test_foreground_model_routing.py:43`

## `_is_personal_data_search_without_web_target` — function, line 244
- **called from:**
- `routes/chat_routes.py:2776`
- `tests/test_chat_route_tool_policy.py:45`
- `tests/test_chat_route_tool_policy.py:48`
- `tests/test_chat_route_tool_policy.py:51`
- `tests/test_chat_route_tool_policy.py:54`
- `tests/test_chat_route_tool_policy.py:57`

## `_explicitly_denies_web_lookup` — function, line 264
- **called from:**
- `routes/chat_routes.py:304`
- `routes/chat_routes.py:3640`
- `routes/chat_routes.py:3645`
- `routes/chat_routes.py:3653`
- `tests/test_chat_route_tool_policy.py:652`

## `_explicitly_denies_tool_use` — function, line 275
- **called from:**
- `routes/chat_routes.py:3858`

## `_contains_explicit_url_target` — function, line 290
- **called from:**
- `routes/chat_routes.py:2775`
- `tests/test_chat_route_tool_policy.py:63`
- `tests/test_chat_route_tool_policy.py:64`
- `tests/test_chat_route_tool_policy.py:65`
- `tests/test_chat_route_tool_policy.py:66`
- `tests/test_chat_route_tool_policy.py:72`

## `_authorizes_exact_url_fetch` — function, line 295
- **called from:**
- `routes/chat_routes.py:2795`
- `tests/test_chat_route_tool_policy.py:91`
- `tests/test_chat_route_tool_policy.py:94`
- `tests/test_chat_route_tool_policy.py:97`
- `tests/test_chat_route_tool_policy.py:100`

## `_is_explicit_browser_automation_request` — function, line 313
- **called from:**
- `routes/chat_routes.py:304`
- `routes/chat_routes.py:2789`
- `tests/test_chat_route_tool_policy.py:73`
- `tests/test_chat_route_tool_policy.py:74`
- `tests/test_chat_route_tool_policy.py:77`

## `_is_external_discovery_request` — function, line 324
- **called from:**
- `routes/chat_routes.py:2792`
- `tests/test_chat_route_tool_policy.py:83`
- `tests/test_chat_route_tool_policy.py:86`
- `tests/test_chat_route_tool_policy.py:87`

## `_mentions_pdf_url` — function, line 339
- **called from:**
- `routes/chat_routes.py:359`
- `src/agent_loop.py:7636`
- `tests/test_redos_core_parsers.py:259`
- `tests/test_redos_residual_python.py:121`

## `_prefers_structured_document_tools` — function, line 353
- **called from:**
- `routes/chat_routes.py:3984`
- `tests/test_chat_route_tool_policy.py:111`
- `tests/test_chat_route_tool_policy.py:114`
- `tests/test_chat_route_tool_policy.py:117`

## `_is_contextual_web_link_followup` — function, line 369
- **called from:**
- `routes/chat_routes.py:3632`

## `_parse_client_tools` — function, line 398
- **called from:**
- `routes/chat_routes.py:617`

## `_parse_legacy_client_runtime_context` — function, line 418
- **called from:**
- `routes/chat_routes.py:726`

## `clean_skill_name` — function, line 420
- **called from:**
- `routes/chat_routes.py:672`
- `routes/chat_routes.py:684`

## `clean_contract_atom` — function, line 424
- **called from:**
- `routes/chat_routes.py:480`
- `routes/chat_routes.py:516`
- `routes/chat_routes.py:552`
- `routes/chat_routes.py:654`

## `clean_short_text` — function, line 428
- **called from:**
- `routes/chat_routes.py:447`
- `routes/chat_routes.py:448`
- `routes/chat_routes.py:501`
- `routes/chat_routes.py:528`
- `routes/chat_routes.py:633`
- `routes/chat_routes.py:652`
- `routes/chat_routes.py:653`
- `routes/chat_routes.py:656`
- `routes/chat_routes.py:658`
- `routes/chat_routes.py:688`
- `routes/chat_routes.py:689`
- `routes/chat_routes.py:699`

## `clean_multiline_text` — function, line 432
- **called from:**
- `routes/chat_routes.py:452`
- `routes/chat_routes.py:703`

## `clean_local_agents_md` — function, line 438
- **called from:**
- `routes/chat_routes.py:641`

## `clean_bool_map` — function, line 462
- **called from:**
- `routes/chat_routes.py:519`
- `routes/chat_routes.py:522`

## `clean_host_shell_request` — function, line 476
- **called from:**
- `routes/chat_routes.py:525`

## `clean_runtime_contract` — function, line 506
- **called from:**
- `routes/chat_routes.py:638`

## `_native_context_has_workspace_inputs` — function, line 714
- **called from:**
- `routes/chat_routes.py:2857`
- `tests/test_chat_route_tool_policy.py:451`
- `tests/test_chat_route_tool_policy.py:456`

## `_parse_client_runtime_context` — function, line 724
- **called from:**
- `routes/chat_routes.py:2722`
- `tests/test_client_tool_contract.py:30`
- `tests/test_client_tool_contract.py:43`
- `tests/test_client_tool_routing.py:913`
- `tests/test_client_tool_routing.py:932`
- `tests/test_client_tool_routing.py:982`
- `tests/test_client_tool_routing.py:1025`
- `tests/test_client_tool_routing.py:1026`
- `tests/test_client_tool_routing.py:1034`
- `tests/test_client_tool_routing.py:1071`
- `tests/test_client_tool_routing.py:1089`
- `tests/test_client_tool_routing.py:1169`
- `tests/test_native_terminal_context.py:13`
- `tests/test_tui_round_cap.py:164`
- `tests/test_tui_round_cap.py:171`

## `_external_execution_bridge` — function, line 812
- **called from:**
- `routes/chat_routes.py:5082`
- `tests/test_remote_resource_identity.py:282`

## `route_tool` — function (async), line 827
- **called from:**
- `src/tool_execution.py:2200`

## `_stream_agent_with_execution_bridge` — function (async), line 858
- **called from:**
- `routes/chat_routes.py:5081`
- `tests/test_turn_contract_integration.py:120`
- `tests/test_turn_contract_integration.py:161`

## `_should_detach_chat_stream` — function, line 869
- **called from:**
- `routes/chat_routes.py:5581`
- `tests/test_compare_stop_disconnect_poll.py:485`

## `_post_response_extraction_allowed` — function, line 895
- **called from:**
- `routes/chat_routes.py:4865`
- `routes/chat_routes.py:5347`
- `routes/chat_routes.py:5423`
- `tests/test_compare_stop_disconnect_poll.py:518`

## `_client_runtime_context_system_message` — function, line 921
- **called from:**
- `routes/chat_routes.py:4072`
- `tests/test_client_tool_routing.py:1007`
- `tests/test_client_tool_routing.py:1059`
- `tests/test_client_tool_routing.py:1149`

## `_client_runtime_context_requests_workspace_profile` — function, line 1123
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_client_runtime_context_cwd` — function, line 1131
- **called from:**
- `routes/chat_routes.py:961`
- `routes/chat_routes.py:1155`
- `tests/test_client_tool_routing.py:1177`
- `tests/test_client_tool_routing.py:1178`

## `_agent_turn_cwd` — function, line 1140
- **called from:**
- `routes/chat_routes.py:5114`
- `tests/test_client_tool_routing.py:605`
- `tests/test_client_tool_routing.py:611`
- `tests/test_client_tool_routing.py:612`

## `_effective_agent_rounds` — function, line 1160
- **called from:**
- `routes/chat_routes.py:5018`
- `tests/test_client_tool_routing.py:1017`
- `tests/test_client_tool_routing.py:1018`
- `tests/test_client_tool_routing.py:1019`
- `tests/test_tui_round_cap.py:62`
- `tests/test_tui_round_cap.py:63`
- `tests/test_tui_round_cap.py:70`
- `tests/test_tui_round_cap.py:79`
- `tests/test_tui_round_cap.py:103`
- `tests/test_tui_round_cap.py:107`
- `tests/test_tui_round_cap.py:120`
- `tests/test_tui_round_cap.py:132`
- `tests/test_tui_round_cap.py:180`

## `_effective_native_output_tokens` — function, line 1223
- **called from:**
- `routes/chat_routes.py:5025`
- `tests/test_tui_round_cap.py:151`
- `tests/test_tui_round_cap.py:152`
- `tests/test_tui_round_cap.py:155`
- `tests/test_tui_round_cap.py:158`

## `_annotate_chat_cost` — function, line 1256
- **called from:**
- `routes/chat_routes.py:4675`
- `routes/chat_routes.py:4823`

## `_stream_failure_status` — function, line 1284
- **called from:**
- `routes/chat_routes.py:4685`
- `tests/test_foreground_model_routing.py:137`

## `_reject_delegated_tool_approval` — function, line 1298
- **called from:**
- `routes/chat_routes.py:3047`
- `tests/test_api_token_tool_authority.py:525`
- `tests/test_api_token_tool_authority.py:533`

## `_mark_tool_approval_resolved` — function, line 1315
- **called from:**
- `routes/chat_routes.py:3090`
- `tests/test_tool_approval_task_scope.py:290`

## `_tool_approval_resolution_stream` — function (async), line 1374
- **called from:**
- `routes/chat_routes.py:3101`
- `tests/test_tool_approval_task_scope.py:308`

## `_chat_candidate_request_factory` — function, line 1379
- **called from:**
- `routes/chat_routes.py:2577`
- `routes/chat_routes.py:4380`

## `factory` — function (async), line 1396
- **called from:**
- `tests/test_admin_listing_authorization.py:63`
- `tests/test_background_tool_jobs.py:16`
- `tests/test_calendar_default_transaction.py:79`
- `tests/test_calendar_default_transaction.py:180`
- `tests/test_calendar_default_transaction.py:225`
- `tests/test_calendar_default_transaction.py:251`
- `tests/test_calendar_default_transaction.py:295`
- `tests/test_calendar_default_transaction.py:499`
- `tests/test_calendar_default_transaction.py:511`
- `tests/test_calendar_default_transaction.py:526`
- `tests/test_chat_document_owner_context.py:58`
- `tests/test_chat_document_owner_context.py:94`
- `tests/test_chat_document_owner_context.py:115`
- `tests/test_chat_helpers.py:511`
- `tests/test_chat_helpers.py:565`
- `tests/test_chat_helpers.py:602`
- `tests/test_chat_image_preservation.py:20`
- `tests/test_chat_image_preservation.py:32`
- `tests/test_chat_image_preservation.py:48`
- `tests/test_chat_tidy_content_preservation.py:60`
- `tests/test_chat_tidy_content_preservation.py:75`
- `tests/test_chat_tidy_content_preservation.py:79`
- `tests/test_chat_tidy_content_preservation.py:90`
- `tests/test_chat_tidy_content_preservation.py:107`
- `tests/test_chat_tidy_content_preservation.py:120`
- `tests/test_chat_tidy_content_preservation.py:146`
- `tests/test_chatgpt_session_binding.py:26`
- `tests/test_chatgpt_session_binding.py:49`
- `tests/test_chatgpt_session_binding.py:65`
- `tests/test_chatgpt_session_binding.py:79`
- `tests/test_chatgpt_session_binding.py:92`
- `tests/test_chatgpt_session_binding.py:103`
- `tests/test_chatgpt_session_binding.py:130`
- `tests/test_chatgpt_subscription_device_flow_multi_account.py:174`
- `tests/test_chatgpt_subscription_usage.py:26`
- `tests/test_cleanup_transcript_preservation.py:36`
- `tests/test_cleanup_transcript_preservation.py:67`
- `tests/test_cleanup_transcript_preservation.py:79`
- `tests/test_cleanup_transcript_preservation.py:91`
- `tests/test_cleanup_transcript_preservation.py:107`
- `tests/test_cleanup_transcript_preservation.py:115`
- `tests/test_cleanup_transcript_preservation.py:128`
- `tests/test_cleanup_transcript_preservation.py:157`
- `tests/test_cleanup_transcript_preservation.py:166`
- `tests/test_cleanup_transcript_preservation.py:206`
- `tests/test_cleanup_transcript_preservation.py:224`
- `tests/test_cleanup_transcript_preservation.py:233`
- `tests/test_cleanup_transcript_preservation.py:260`
- `tests/test_cleanup_transcript_preservation.py:276`
- `tests/test_cleanup_transcript_preservation.py:306`
- `tests/test_cleanup_transcript_preservation.py:318`
- `tests/test_cleanup_transcript_preservation.py:358`
- `tests/test_cleanup_transcript_preservation.py:375`
- `tests/test_cookbook_endpoint_registration.py:75`
- `tests/test_cookbook_endpoint_registration.py:474`
- `tests/test_cost_tracking.py:142`
- `tests/test_cost_tracking.py:158`
- `tests/test_cost_tracking.py:176`
- `tests/test_cost_tracking.py:187`
- `tests/test_default_chat_model_filter.py:36`
- … +50 more (grep the name in repo)

## `_candidate_index` — function, line 1426
- **called from:**
- `routes/chat_routes.py:2596`

## `_stream_set` — function, line 1433
- **called from:**
- `routes/chat_routes.py:4269`
- `routes/chat_routes.py:4578`
- `routes/chat_routes.py:4768`
- `routes/chat_routes.py:4775`
- `routes/chat_routes.py:4909`
- `routes/chat_routes.py:4918`
- `routes/chat_routes.py:5154`
- `routes/chat_routes.py:5164`
- `routes/chat_routes.py:5271`
- `routes/chat_routes.py:5472`
- `routes/chat_routes.py:5481`

## `_persist_stream_partial` — function, line 1446
- **called from:**
- `routes/chat_routes.py:4929`
- `routes/chat_routes.py:4947`
- `routes/chat_routes.py:4965`
- `routes/chat_routes.py:5492`
- `routes/chat_routes.py:5517`
- `routes/chat_routes.py:5539`
- `tests/test_partial_tool_events.py:59`
- `tests/test_partial_tool_events.py:73`

## `_persist_continue_separator` — function, line 1521
- **called from:**
- `routes/chat_routes.py:3028`

## `_sink_tool_state` — function, line 1557
- **called from:**
- `routes/chat_routes.py:4343`
- `routes/chat_routes.py:5490`
- `routes/chat_routes.py:5511`
- `routes/chat_routes.py:5534`
- `tests/test_partial_tool_events.py:34`
- `tests/test_partial_tool_events.py:35`
- `tests/test_partial_tool_events.py:44`
- `tests/test_partial_tool_events.py:54`

## `_checkpoint_draft` — function, line 1575
- **called from:**
- `routes/chat_routes.py:4348`

## `_message_plain_text` — function, line 1602
- **called from:**
- `routes/chat_routes.py:1619`
- `routes/chat_routes.py:1696`

## `_last_user_plain_text` — function, line 1616
- **called from:**
- `routes/chat_routes.py:1628`

## `_ensure_current_request_is_latest_user` — function, line 1623
- **called from:**
- `routes/chat_routes.py:4281`

## `_recent_session_text` — function, line 1689
- **called from:**
- `routes/chat_routes.py:1706`
- `routes/chat_routes.py:1823`

## `_is_contextual_web_followup` — function, line 1702
- **called from:**
- `routes/chat_routes.py:3190`
- `routes/chat_routes.py:3638`
- `tests/test_chat_route_tool_policy.py:395`

## `_has_recent_web_tool_event` — function, line 1709
- **called from:**
- `routes/chat_routes.py:3639`

## `_successful_session_tool_names` — function, line 1714
- **called from:**
- `routes/chat_routes.py:3866`
- `tests/test_clean_v3_route_ownership.py:90`

## `_most_recent_successful_web_tool` — function, line 1749
- **called from:**
- `routes/chat_routes.py:1711`
- `routes/chat_routes.py:3918`
- `routes/chat_routes.py:3936`
- `tests/test_chat_route_tool_policy.py:405`
- `tests/test_chat_route_tool_policy.py:414`

## `_has_recent_private_browser_success` — function, line 1772
- **called from:**
- `routes/chat_routes.py:3173`
- `tests/test_chat_route_tool_policy.py:259`
- `tests/test_chat_route_tool_policy.py:260`
- `tests/test_chat_route_tool_policy.py:261`

## `has_success` — function, line 1774
- **called from:**
- `routes/chat_routes.py:1793`
- `routes/chat_routes.py:1811`

## `_is_contextual_browser_followup` — function, line 1816
- **called from:**
- `routes/chat_routes.py:3203`
- `routes/chat_routes.py:3564`
- `tests/test_chat_route_tool_policy.py:270`
- `tests/test_chat_route_tool_policy.py:281`
- `tests/test_chat_route_tool_policy.py:285`

## `_resolve_request_workspace` — function, line 1826
- **called from:**
- `routes/chat_routes.py:1873`
- `routes/chat_routes.py:2744`
- `tests/test_workspace_confine.py:591`
- `tests/test_workspace_confine.py:592`
- `tests/test_workspace_confine.py:596`
- `tests/test_workspace_confine.py:597`
- `tests/test_workspace_confine.py:615`

## `_resolve_persisted_session_workspace` — function, line 1866
- **called from:**
- `routes/chat_routes.py:3017`
- `tests/test_workspace_confine.py:630`
- `tests/test_workspace_confine.py:652`
- `tests/test_workspace_confine.py:658`

## `_resolve_workspace_from_message_path` — function, line 1885
- **called from:**
- `routes/chat_routes.py:3213`

## `_session_url_matches_endpoint` — function, line 1916
- **called from:**
- `routes/chat_helpers.py:1004`
- `routes/chat_routes.py:1944`
- `routes/chat_routes.py:2020`
- `routes/chat_routes.py:2098`
- `routes/chat_routes.py:2103`
- `routes/chat_routes.py:2221`
- `routes/chat_routes.py:2233`

## `_clear_orphaned_session_endpoint` — function, line 1929
- **called from:**
- `routes/chat_routes.py:2478`
- `routes/chat_routes.py:3136`
- `tests/test_chatgpt_session_binding.py:77`

## `_endpoint_cache_contains_model` — function, line 1973
- **called from:**
- `routes/chat_routes.py:2022`

## `_is_image_generation_session` — function, line 1993
- **called from:**
- `routes/chat_routes.py:3265`
- `tests/test_chat_image_routing.py:68`
- `tests/test_chat_image_routing.py:77`
- `tests/test_chat_image_routing.py:86`
- `tests/test_chat_image_routing.py:96`
- `tests/test_chat_image_routing.py:105`

## `_first_image_attachment` — function, line 2031
- **called from:**
- `routes/chat_routes.py:4405`

## `_ts_or_zero` — function, line 2054
- **called from:**
- `routes/chat_routes.py:2102`

## `_recover_empty_session_model` — function, line 2061
- **called from:**
- `routes/chat_routes.py:2484`
- `routes/chat_routes.py:3144`
- `tests/test_chatgpt_session_binding.py:78`
- `tests/test_pinned_model_route_selection.py:46`
- `tests/test_pinned_model_route_selection.py:55`
- `tests/test_pinned_model_route_selection.py:64`

## `_reconcile_selected_route_from_request` — function, line 2186
- **called from:**
- `routes/chat_routes.py:2474`
- `routes/chat_routes.py:3135`
- `tests/test_chatgpt_session_binding.py:99`
- `tests/test_chatgpt_session_binding.py:105`
- `tests/test_chatgpt_session_binding.py:114`
- `tests/test_selected_endpoint_header_hydration.py:62`

## `_set_user_time_from_request` — function, line 2294
- **called from:**
- `routes/chat_routes.py:2418`
- `routes/chat_routes.py:2669`
- `tests/test_user_time.py:115`
- `tests/test_user_time.py:131`

## `_parse_selected_note_ids` — function, line 2320
- **called from:**
- `routes/chat_routes.py:2674`
- `tests/test_selected_notes_context.py:15`
- `tests/test_selected_notes_context.py:27`

## `_format_selected_notes_context` — function, line 2344
- **called from:**
- `routes/chat_routes.py:3044`

## `_resolve_prompt_thinking_mode` — function, line 2383
- **called from:**
- `tests/test_prompt_controls_regressions.py:61`
- `tests/test_prompt_controls_regressions.py:62`

## `setup_chat_routes` — function, line 2396
- **called from:**
- `app.py:801`
- `tests/test_api_token_tool_authority.py:563`
- `tests/test_chat_document_owner_context.py:76`
- `tests/test_foreground_model_routing.py:289`
- `tests/test_foreground_model_routing.py:1212`
- `tests/test_history_display_model_hydration.py:513`
- `tests/test_session_load_404s.py:68`

## `chat_endpoint` — function (async), line 2416
- **route:** `POST /api/chat`
- decorator: `router.post("/api/chat", response_model=Dict[str, Any])`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `chat_stream` — function (async), line 2655
- **route:** `POST /api/chat_stream`
- decorator: `router.post("/api/chat_stream")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `stream_with_save` — function (async), line 4091
- **called from:**
- `routes/chat_routes.py:5558`

## `_on_research_done` — function, line 4183
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_checkpoint` — function, line 4313
- **called from:**
- `routes/chat_routes.py:4915`
- `routes/chat_routes.py:5478`

## `_image_progress_callback` — function (async), line 4428
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_chat_provenance_extra` — function, line 4514
- **called from:**
- `routes/chat_routes.py:4933`
- `routes/chat_routes.py:4951`
- `routes/chat_routes.py:4969`

## `_commit_chat_compaction` — function, line 4525
- **called from:**
- `routes/chat_routes.py:4557`
- `routes/chat_routes.py:4590`
- `routes/chat_routes.py:4599`
- `routes/chat_routes.py:4613`
- `routes/chat_routes.py:4755`
- `routes/chat_routes.py:4826`

## `_agent_provenance_extra` — function, line 4990
- **called from:**
- `routes/chat_routes.py:5496`
- `routes/chat_routes.py:5521`
- `routes/chat_routes.py:5543`

## `_safe_stream` — function (async), line 5554
- **called from:**
- `routes/chat_routes.py:5585`
- `routes/chat_routes.py:5590`

## `chat_resume` — function (async), line 5606
- **route:** `GET /api/chat/resume/{session_id}`
- decorator: `router.get("/api/chat/resume/{session_id}")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `chat_stop` — function (async), line 5626
- **route:** `POST /api/chat/stop/{session_id}`
- decorator: `router.post("/api/chat/stop/{session_id}")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `chat_finish` — function (async), line 5633
- **route:** `POST /api/chat/finish/{session_id}`
- decorator: `router.post("/api/chat/finish/{session_id}")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `chat_stream_status` — function (async), line 5644
- **route:** `GET /api/chat/stream_status/{session_id}`
- decorator: `router.get("/api/chat/stream_status/{session_id}")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `inject_context` — function (async), line 5667
- **route:** `POST /api/inject_context/{session_id}`
- decorator: `router.post("/api/inject_context/{session_id}")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `search_messages` — function (async), line 5682
- **route:** `GET /api/search`
- decorator: `router.get("/api/search")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `reasoning_control` — function (async), line 5706
- **route:** `GET /api/chat/reasoning-control`
- decorator: `router.get("/api/chat/reasoning-control")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `rewrite_message` — function (async), line 5752
- **route:** `POST /api/rewrite`
- decorator: `router.post("/api/rewrite")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `stream_rewrite` — function (async), line 5789
- **called from:**
- `routes/chat_routes.py:5863`
