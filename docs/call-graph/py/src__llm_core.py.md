# `src/llm_core.py` — definitions & call sites

155 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_is_managed_stream_endpoint` — function, line 26
- **called from:**
- `src/llm_core.py:232`
- `src/llm_core.py:4352`

## `_normalize_usage_counts` — function, line 49
- **called from:**
- `src/agent_loop.py:22793`
- `src/agent_loop.py:28052`
- `src/llm_core.py:3584`
- `src/llm_core.py:3695`
- `src/llm_core.py:3866`
- `src/llm_core.py:4127`

## `_count` — function, line 52
- **called from:**
- `src/llm_core.py:65`
- `src/llm_core.py:66`
- `tests/test_manage_tasks_admin_action_policy.py:94`
- `tests/test_manage_tasks_admin_action_policy.py:101`

## `_normalize_http_status` — function, line 75
- **called from:**
- `routes/chat_routes.py:1292`
- `routes/chat_routes.py:5238`
- `src/agent_loop.py:22871`
- `src/agent_loop.py:27743`
- `src/llm_core.py:2928`
- `src/llm_core.py:4428`
- `src/llm_core.py:4882`

## `_local_model_gate_enabled` — function, line 96
- **called from:**
- `src/llm_core.py:121`

## `_local_model_gate_key` — function, line 100
- **called from:**
- `src/llm_core.py:125`
- `tests/test_review_model_gate.py:15`

## `_gate_workload` — function, line 108
- **called from:**
- `src/llm_core.py:127`

## `_local_model_slot` — function (async), line 113
- decorator: `asynccontextmanager`
- **called from:**
- `src/llm_core.py:3227`
- `src/llm_core.py:3382`
- `tests/test_email_summary_llm.py:156`
- `tests/test_email_summary_llm.py:177`
- `tests/test_email_summary_llm.py:209`
- `tests/test_email_summary_llm.py:216`
- `tests/test_email_summary_llm.py:222`
- `tests/test_review_model_gate.py:18`
- `tests/test_review_model_gate.py:21`

## `LLMConfig` — class, line 182
- **called from:**
- `src/config.py:126`

## `_FallbackIneligibleHTTPException` — class, line 200
- **called from:**
- `src/llm_core.py:2954`
- `src/llm_core.py:3291`
- `src/llm_core.py:3324`
- `src/llm_core.py:3335`
- `src/llm_core.py:3346`
- `src/llm_core.py:3359`

## `_call_timeout` — function, line 206
- **called from:**
- `src/llm_core.py:3221`
- `tests/test_llm_core_connect_timeout.py:26`
- `tests/test_llm_core_connect_timeout.py:46`

## `_stream_timeout` — function, line 211
- **called from:**
- `src/llm_core.py:3507`
- `tests/test_llm_core_connect_timeout.py:35`
- `tests/test_llm_core_connect_timeout.py:47`

## `_first_token_timeout` — function, line 216
- **called from:**
- `src/llm_core.py:3960`
- `tests/test_llm_core_streaming.py:254`
- `tests/test_llm_core_streaming.py:255`

## `_cache_header_identity` — function, line 238
- **called from:**
- `src/llm_core.py:285`

## `_get_cache_key` — function, line 257
- **called from:**
- `src/llm_core.py:2696`
- `src/llm_core.py:3085`
- `tests/test_llm_core_fallback.py:565`
- `tests/test_prompt_controls_regressions.py:56`
- `tests/test_prompt_controls_regressions.py:56`

## `_strip_visible_chat_template_artifacts` — function, line 353
- **called from:**
- `src/agent_loop.py:22847`
- `src/llm_core.py:4192`

## `_harmony_suffix_hold_len` — function, line 357
- **called from:**
- `src/llm_core.py:420`

## `_HarmonyStreamRouter` — class, line 367
- **called from:**
- `src/llm_core.py:3640`
- `src/llm_core.py:3919`

## `_HarmonyStreamRouter.__init__` — method, line 370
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

## `_HarmonyStreamRouter.feed` — method, line 376
- **called from:**
- `routes/email/email_routes.py:1712`
- `src/agent_tools/document_tools.py:771`
- `src/llm_core.py:3679`
- `src/llm_core.py:4207`
- `src/llm_core.py:4312`
- `src/llm_core.py:4317`
- `src/report_math.py:48`
- `tests/test_chat_attachment_picker.py:24`

## `_HarmonyStreamRouter.flush` — method, line 382
- **called from:**
- `core/atomic_io.py:43`
- `core/atomic_io.py:76`
- `core/atomic_io.py:97`
- `core/database.py:555`
- `routes/calendar_routes.py:331`
- `routes/calendar_routes.py:339`
- `routes/email/email_routes.py:7545`
- `scripts/cook_sft_alex_conversations.py:235`
- `scripts/demo_email/demo_account.py:117`
- `scripts/demo_email/demo_account.py:165`
- `scripts/eval_exact_file_routing.py:158`
- `scripts/eval_odysseus_tool_use.py:658`
- `scripts/eval_odysseus_tool_use.py:661`
- `scripts/migrate_searxng_settings.py:133`
- `scripts/pr_blocker_audit.py:125`
- `scripts/pr_blocker_audit.py:138`
- `scripts/pr_blocker_audit.py:144`
- `scripts/pr_blocker_audit.py:151`
- `scripts/run_sft_environment_expansion.py:517`
- `src/agent_tools/filesystem_tools.py:615`
- `src/api_key_manager.py:94`
- `src/browser_identity.py:254`
- `src/containment_worker.py:80`
- `src/email_thread_parser.py:328`
- `src/email_thread_parser.py:334`
- `src/email_thread_parser.py:371`
- `src/email_thread_parser.py:385`
- `src/llm_core.py:3690`
- `src/llm_core.py:3708`
- `src/llm_core.py:3992`
- `src/llm_core.py:4329`
- `src/task_scheduler.py:2848`
- `src/upload_handler.py:799`
- `tests/smoke/stub_provider.py:136`
- `tests/test_atomic_io.py:101`
- `tests/test_codeql_python_residual_closure.py:140`
- `tests/test_codeql_python_residual_closure.py:149`
- `tests/test_codeql_python_residual_closure.py:155`
- `tests/test_codeql_python_residual_closure.py:157`
- `tests/test_daily_brief_local_calendar.py:56`
- `tests/test_launcher.py:24`
- `static/js/chat.js:4225`
- `static/js/emailLibrary/bodyRender.js:746`
- `static/js/emailLibrary/bodyRender.js:752`
- `static/js/emailLibrary/bodyRender.js:757`
- `static/js/liveThinkingThrottle.js:18`
- `static/js/liveThinkingThrottle.js:191`

## `_HarmonyStreamRouter._append_text` — method, line 385
- **called from:**
- `src/llm_core.py:416`
- `src/llm_core.py:423`

## `_HarmonyStreamRouter._handle_marker` — method, line 397
- **called from:**
- `src/llm_core.py:417`

## `_HarmonyStreamRouter._drain` — method, line 410
- **called from:**
- `src/agent_runs.py:213`
- `src/containment.py:1137`
- `src/containment.py:1168`
- `src/llm_core.py:380`
- `src/llm_core.py:383`
- `tests/test_kv_cache_invalidation_2927.py:418`
- `tests/test_kv_cache_invalidation_2927.py:419`
- `tests/test_kv_cache_invalidation_2927.py:420`
- `tests/test_kv_cache_invalidation_2927.py:449`
- `tests/test_kv_cache_invalidation_2927.py:470`
- `tests/test_model_routes.py:1169`
- `tests/test_model_routes.py:1206`

## `_stream_delta_event` — function, line 427
- **called from:**
- `src/llm_core.py:3676`
- `src/llm_core.py:3680`
- `src/llm_core.py:3691`
- `src/llm_core.py:3709`
- `src/llm_core.py:3938`
- `src/llm_core.py:3946`
- `src/llm_core.py:4190`

## `_is_numeric_token` — function, line 442
- **called from:**
- `src/llm_core.py:507`
- `src/llm_core.py:512`
- `src/llm_core.py:519`
- `src/llm_core.py:557`

## `_DegenerateStreamGuard` — class, line 448
- **called from:**
- `src/llm_core.py:3513`
- `tests/test_llm_core_fallback.py:1047`
- `tests/test_llm_core_fallback.py:1055`
- `tests/test_llm_core_fallback.py:1065`
- `tests/test_llm_core_fallback.py:1074`
- `tests/test_llm_core_fallback.py:1085`
- `tests/test_llm_core_fallback.py:1120`
- `tests/test_llm_core_fallback.py:1128`
- `tests/test_llm_core_fallback.py:1140`
- `tests/test_llm_core_fallback.py:1158`
- `tests/test_llm_core_fallback.py:1176`
- `tests/test_llm_core_fallback.py:1196`

## `_DegenerateStreamGuard.__init__` — method, line 459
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

## `_DegenerateStreamGuard.check` — method, line 469
- **called from:**
- `routes/auth_routes.py:152`
- `routes/auth_routes.py:171`
- `routes/auth_routes.py:191`
- `src/llm_core.py:3566`
- `src/llm_core.py:4186`
- `src/llm_core.py:4195`
- `tests/markdown_browser_check.py:80`
- `tests/markdown_browser_check.py:82`
- `tests/markdown_browser_check.py:84`
- `tests/markdown_browser_check.py:86`
- `tests/markdown_browser_check.py:88`
- `tests/markdown_browser_check.py:90`
- `tests/markdown_browser_check.py:92`
- `tests/markdown_browser_check.py:95`
- `tests/markdown_browser_check.py:100`
- `tests/markdown_browser_check.py:101`
- `tests/markdown_browser_check.py:104`
- `tests/markdown_browser_check.py:117`
- `tests/markdown_browser_check.py:118`
- `tests/markdown_browser_check.py:126`
- `tests/test_draft_contact_evidence.py:17`
- `tests/test_draft_contact_evidence.py:21`
- `tests/test_draft_contact_evidence.py:25`
- `tests/test_draft_contact_evidence.py:33`
- `tests/test_llm_core_fallback.py:1048`
- `tests/test_llm_core_fallback.py:1061`
- `tests/test_llm_core_fallback.py:1067`
- `tests/test_llm_core_fallback.py:1077`
- `tests/test_llm_core_fallback.py:1078`
- `tests/test_llm_core_fallback.py:1091`
- `tests/test_llm_core_fallback.py:1122`
- `tests/test_llm_core_fallback.py:1130`
- `tests/test_llm_core_fallback.py:1144`
- `tests/test_llm_core_fallback.py:1162`
- `tests/test_llm_core_fallback.py:1180`
- `tests/test_llm_core_fallback.py:1201`
- `tests/test_rate_limiter.py:11`
- `tests/test_rate_limiter.py:12`
- `tests/test_rate_limiter.py:13`
- `tests/test_rate_limiter.py:18`
- `tests/test_rate_limiter.py:19`
- `tests/test_rate_limiter.py:23`
- `tests/test_rate_limiter.py:24`
- `tests/test_rate_limiter.py:25`
- `tests/test_rate_limiter.py:26`
- `tests/test_rate_limiter.py:32`
- `tests/test_rate_limiter.py:33`
- `tests/test_rate_limiter.py:35`
- `tests/test_rate_limiter.py:42`
- `tests/test_rate_limiter.py:45`
- `static/js/editor/text-layer.js:55`
- `static/js/skills.js:1632`

## `_model_activity_key` — function, line 575
- **called from:**
- `src/llm_core.py:608`
- `src/llm_core.py:612`

## `_same_model_identity` — function, line 578
- **called from:**
- `src/llm_core.py:589`
- `src/llm_core.py:599`
- `src/llm_core.py:4086`
- `src/llm_core.py:4156`

## `_reported_model_name` — function, line 581
- **called from:**
- `src/llm_core.py:588`
- `src/llm_core.py:596`
- `src/llm_core.py:3553`
- `src/llm_core.py:3665`
- `src/llm_core.py:3792`

## `_model_actual_event` — function, line 586
- **called from:**
- `src/llm_core.py:3559`
- `src/llm_core.py:3669`
- `src/llm_core.py:3800`

## `_annotate_usage_model` — function, line 594
- **called from:**
- `src/llm_core.py:3594`
- `src/llm_core.py:3700`
- `src/llm_core.py:3871`

## `note_model_activity` — function, line 604
- **called from:**
- `src/llm_core.py:2748`
- `src/llm_core.py:3228`
- `src/llm_core.py:3512`

## `seconds_since_model_activity` — function, line 610
- **called from:**
- `src/builtin_actions.py:2293`

## `_host_key` — function, line 617
- **called from:**
- `src/llm_core.py:623`
- `src/llm_core.py:638`
- `src/llm_core.py:648`
- `src/llm_core.py:3219`
- `src/llm_core.py:3301`
- `src/llm_core.py:3510`
- `src/llm_core.py:3621`
- `src/llm_core.py:3715`
- `src/llm_core.py:3892`
- `src/llm_core.py:4340`
- `src/llm_core.py:4356`
- `src/llm_core.py:4513`
- `tests/test_llm_core_concurrency.py:51`

## `_is_host_dead` — function, line 622
- **called from:**
- `src/llm_core.py:3218`
- `src/llm_core.py:3509`

## `_mark_host_dead` — function, line 633
- **called from:**
- `src/llm_core.py:3296`
- `src/llm_core.py:3618`
- `src/llm_core.py:3712`
- `src/llm_core.py:3889`
- `src/llm_core.py:4337`
- `tests/test_llm_core_concurrency.py:68`

## `_clear_host_dead` — function, line 647
- **called from:**
- `src/llm_core.py:3243`
- `src/llm_core.py:3525`
- `src/llm_core.py:3646`
- `src/llm_core.py:3745`
- `src/llm_core.py:3953`

## `_get_http_client` — function, line 660
- **called from:**
- `src/llm_core.py:3229`
- `src/llm_core.py:3523`
- `src/llm_core.py:3644`
- `src/llm_core.py:3743`
- `src/llm_core.py:3950`

## `_get_cached_response` — function, line 670
- **called from:**
- `src/llm_core.py:2702`
- `src/llm_core.py:3091`

## `_get_cached_response_model` — function, line 675
- **called from:**
- `src/llm_core.py:3098`

## `_set_cached_response` — function, line 681
- **called from:**
- `src/llm_core.py:2772`
- `src/llm_core.py:3131`
- `src/llm_core.py:3158`
- `src/llm_core.py:3280`
- `tests/test_llm_core_concurrency.py:38`

## `_is_ollama_native_url` — function, line 711
- **called from:**
- `scripts/dump_agent_prompt.py:89`
- `src/agent_loop.py:8731`
- `src/llm_core.py:1143`
- `src/llm_core.py:1415`
- `tests/test_ollama_port_detection.py:32`
- `tests/test_ollama_port_detection.py:35`
- `tests/test_ollama_port_detection.py:38`
- `tests/test_ollama_port_detection.py:41`
- `tests/test_ollama_port_detection.py:44`
- `tests/test_ollama_port_detection.py:47`
- `tests/test_ollama_port_detection.py:50`
- `tests/test_ollama_port_detection.py:59`
- `tests/test_ollama_port_detection.py:62`
- `tests/test_ollama_port_detection.py:65`
- `tests/test_ollama_port_detection.py:68`
- `tests/test_ollama_port_detection.py:71`
- `tests/test_ollama_port_detection.py:74`
- `tests/test_tool_support_heuristic.py:43`

## `_is_ollama_openai_compat_url` — function, line 728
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

## `_ollama_api_root` — function, line 746
- **called from:**
- `src/endpoint_resolver.py:375`
- `src/endpoint_resolver.py:399`
- `src/llm_core.py:769`
- `src/llm_core.py:2603`
- `tests/test_provider_endpoints_normalization.py:62`

## `_normalize_ollama_url` — function, line 767
- **called from:**
- `scripts/dump_agent_prompt.py:300`
- `src/llm_core.py:2712`
- `src/llm_core.py:3170`
- `src/llm_core.py:3369`
- `src/llm_core.py:3431`

## `_normalize_openai_chat_url` — function, line 773
- **called from:**
- `scripts/dump_agent_prompt.py:309`
- `src/llm_core.py:2720`
- `src/llm_core.py:3181`
- `src/llm_core.py:3372`
- `src/llm_core.py:3449`

## `_ollama_normalize_messages` — function, line 785
- **called from:**
- `src/llm_core.py:912`

## `_build_ollama_payload` — function, line 881
- **called from:**
- `routes/model_routes.py:781`
- `scripts/dump_agent_prompt.py:301`
- `src/llm_core.py:2714`
- `src/llm_core.py:3175`
- `src/llm_core.py:3436`
- `tests/test_llm_core_ollama.py:159`
- `tests/test_llm_core_ollama.py:176`
- `tests/test_llm_core_ollama.py:186`
- `tests/test_llm_core_ollama.py:195`
- `tests/test_llm_core_ollama.py:214`
- `tests/test_llm_core_ollama.py:224`
- `tests/test_llm_core_ollama.py:235`
- `tests/test_llm_core_ollama.py:249`
- `tests/test_ollama_multimodal.py:32`
- `tests/test_ollama_multimodal.py:53`
- `tests/test_ollama_multimodal.py:67`
- `tests/test_ollama_multimodal.py:85`
- `tests/test_ollama_multimodal.py:93`
- `tests/test_ollama_multimodal.py:106`

## `_parse_ollama_response` — function, line 938
- **called from:**
- `src/llm_core.py:2759`
- `src/llm_core.py:3263`

## `_host_match` — function, line 943
- **called from:**
- `routes/model_routes.py:433`
- `routes/model_routes.py:435`
- `routes/model_routes.py:438`
- `routes/model_routes.py:863`
- `routes/model_routes.py:1026`
- `routes/model_routes.py:1078`
- `routes/model_routes.py:1083`
- `routes/model_routes.py:1178`
- `routes/model_routes.py:1558`
- `routes/model_routes.py:2108`
- `routes/model_routes.py:2190`
- `routes/model_routes.py:2296`
- `routes/model_routes.py:2437`
- `routes/model_routes.py:2656`
- `src/endpoint_resolver.py:363`
- `src/llm_core.py:720`
- `src/llm_core.py:761`
- `src/llm_core.py:980`
- `src/llm_core.py:1145`
- `src/llm_core.py:1147`
- `src/llm_core.py:1149`
- `src/llm_core.py:1151`
- `src/llm_core.py:1153`
- `src/llm_core.py:1155`
- `src/llm_core.py:1159`
- `src/llm_core.py:1159`
- `src/llm_core.py:1167`
- `src/llm_core.py:1169`
- `src/llm_core.py:1171`
- `src/llm_core.py:1193`
- `src/llm_core.py:1388`
- `src/llm_core.py:1389`
- `src/llm_core.py:1390`
- `src/llm_core.py:1391`
- `src/llm_core.py:1392`
- `src/llm_core.py:1393`
- `src/llm_core.py:1394`
- `src/llm_core.py:1395`
- `src/llm_core.py:1400`
- `src/llm_core.py:1401`
- `src/llm_core.py:1403`
- `src/llm_core.py:1404`
- `src/llm_core.py:1405`
- `src/llm_core.py:1406`
- `src/llm_core.py:1407`
- `src/llm_core.py:1408`
- `src/llm_core.py:1409`
- `src/llm_core.py:1438`
- `src/llm_core.py:1533`
- `tests/test_provider_detection_host_match.py:14`
- `tests/test_provider_detection_host_match.py:17`
- `tests/test_provider_detection_host_match.py:20`
- `tests/test_provider_detection_host_match.py:24`
- `tests/test_provider_detection_host_match.py:27`
- `tests/test_provider_detection_host_match.py:30`
- `tests/test_provider_detection_host_match.py:33`
- `tests/test_provider_detection_host_match.py:36`
- `tests/test_provider_detection_host_match.py:37`

## `_is_kimi_code_url` — function, line 979
- **called from:**
- `src/endpoint_resolver.py:435`
- `src/llm_core.py:1012`
- `src/llm_core.py:1028`
- `src/llm_core.py:1059`
- `src/llm_core.py:1088`
- `src/llm_core.py:1104`
- `src/llm_core.py:1120`
- `src/llm_core.py:1157`

## `_kimi_code_base_key` — function, line 988
- **called from:**
- `src/llm_core.py:1014`
- `src/llm_core.py:1022`
- `src/llm_core.py:1030`
- `src/llm_core.py:1061`
- `tests/test_kimi_code_user_agent.py:74`
- `tests/test_kimi_code_user_agent.py:131`
- `tests/test_kimi_code_user_agent.py:166`
- `tests/test_kimi_code_user_agent.py:211`

## `_is_kimi_code_access_denied` — function, line 999
- **called from:**
- `src/llm_core.py:1044`
- `src/llm_core.py:1074`
- `src/llm_core.py:1095`
- `src/llm_core.py:1111`
- `src/llm_core.py:1127`
- `tests/test_kimi_code_user_agent.py:57`
- `tests/test_kimi_code_user_agent.py:60`

## `_kimi_code_ua_candidates` — function, line 1011
- **called from:**
- `src/llm_core.py:1091`
- `src/llm_core.py:1107`
- `src/llm_core.py:1123`
- `tests/test_kimi_code_user_agent.py:65`
- `tests/test_kimi_code_user_agent.py:71`

## `_remember_kimi_code_user_agent` — function, line 1021
- **called from:**
- `src/llm_core.py:1048`
- `src/llm_core.py:1078`
- `src/llm_core.py:1097`
- `src/llm_core.py:1113`
- `src/llm_core.py:1129`
- `tests/test_kimi_code_user_agent.py:64`

## `apply_kimi_code_headers` — function, line 1025
- **called from:**
- `src/llm_core.py:1087`
- `src/llm_core.py:1103`

## `apply_kimi_code_headers_async` — function (async), line 1056
- **called from:**
- `src/llm_core.py:1119`
- `src/llm_core.py:3951`

## `httpx_get_kimi_aware` — function, line 1086
- **called from:**
- `routes/model_routes.py:1067`
- `src/llm_core.py:2608`

## `httpx_post_kimi_aware` — function, line 1102
- **called from:**
- `src/llm_core.py:2749`
- `tests/test_kimi_code_user_agent.py:90`

## `httpx_post_kimi_aware_async` — function (async), line 1118
- **called from:**
- `src/llm_core.py:3230`
- `tests/test_kimi_code_user_agent.py:121`
- `tests/test_kimi_code_user_agent.py:157`

## `_detect_provider` — function, line 1134
- **called from:**
- `routes/chat_routes.py:5722`
- `routes/gallery/gallery_routes.py:3147`
- `routes/model_routes.py:715`
- `scripts/dump_agent_prompt.py:279`
- `src/agent_tools/model_interaction_tools.py:209`
- `src/ai_interaction.py:141`
- `src/endpoint_resolver.py:371`
- `src/endpoint_resolver.py:395`
- `src/endpoint_resolver.py:417`
- `src/llm_core.py:1193`
- `src/llm_core.py:1978`
- `src/llm_core.py:2024`
- `src/llm_core.py:2595`
- `src/llm_core.py:2673`
- `src/llm_core.py:2685`
- `src/llm_core.py:2695`
- `src/llm_core.py:3061`
- `src/llm_core.py:3365`
- `src/llm_core.py:3416`
- `tests/test_cerebras_cache_affinity.py:12`
- `tests/test_copilot.py:26`
- `tests/test_copilot.py:27`
- `tests/test_copilot.py:29`
- `tests/test_featherless_provider.py:73`
- `tests/test_featherless_provider.py:78`
- `tests/test_llm_core_ollama.py:8`
- `tests/test_llm_core_ollama.py:9`
- `tests/test_llm_core_ollama.py:13`
- `tests/test_llm_core_ollama.py:14`
- `tests/test_llm_core_ollama.py:15`
- `tests/test_llm_core_temperature_moonshot.py:49`
- `tests/test_prompt_controls_regressions.py:8`
- `tests/test_provider_classification.py:53`
- `tests/test_provider_classification.py:58`
- `tests/test_provider_classification.py:62`
- `tests/test_provider_classification.py:66`
- `tests/test_provider_classification.py:70`
- `tests/test_provider_detection_builders.py:44`
- `tests/test_provider_detection_builders.py:57`
- `tests/test_provider_detection_detect.py:14`
- `tests/test_provider_detection_detect.py:15`
- `tests/test_provider_detection_detect.py:18`
- `tests/test_provider_detection_detect.py:21`
- `tests/test_provider_detection_detect.py:25`
- `tests/test_provider_detection_detect.py:28`
- `tests/test_provider_detection_detect.py:31`
- `tests/test_provider_detection_detect.py:38`
- `tests/test_provider_detection_detect.py:41`
- `tests/test_provider_detection_detect.py:44`
- `tests/test_provider_detection_detect.py:47`

## `_is_self_hosted_openai_compatible` — function, line 1176
- **called from:**
- `routes/chat_routes.py:5730`
- `src/llm_core.py:1217`
- `src/llm_core.py:1995`
- `src/llm_core.py:2038`
- `tests/test_cerebras_cache_affinity.py:18`
- `tests/test_featherless_provider.py:75`
- `tests/test_featherless_provider.py:80`

## `_apply_local_cache_affinity` — function, line 1199
- **called from:**
- `scripts/dump_agent_prompt.py:332`
- `src/llm_core.py:3209`
- `src/llm_core.py:3487`
- `tests/test_cache_affinity_local_only.py:20`
- `tests/test_cache_affinity_local_only.py:71`
- `tests/test_cerebras_cache_affinity.py:25`

## `_is_local_minimax_mlx_request` — function, line 1223
- **called from:**
- `src/llm_core.py:1340`

## `_is_odysseus_qwen_native_model` — function, line 1242
- **called from:**
- `src/llm_core.py:1334`
- `tests/test_qwen_native_model_family.py:21`
- `tests/test_qwen_native_model_family.py:38`

## `_is_odysseus_qwen_tool_router_model` — function, line 1248
- **called from:**
- `src/llm_core.py:1287`
- `src/llm_core.py:1323`
- `src/llm_core.py:3200`
- `src/llm_core.py:3479`

## `_normalize_thinking_mode` — function, line 1264
- **called from:**
- `src/llm_core.py:275`
- `src/llm_core.py:1282`
- `src/llm_core.py:1303`
- `src/llm_core.py:1528`
- `src/llm_core.py:3675`
- `src/llm_core.py:3915`
- `src/llm_core.py:4183`

## `_apply_local_qwen_thinking_mode` — function, line 1269
- **called from:**
- `src/llm_core.py:2735`
- `src/llm_core.py:3211`
- `src/llm_core.py:3489`
- `tests/test_model_tool_modes.py:103`

## `_apply_hosted_thinking_mode` — function, line 1296
- **called from:**
- `src/llm_core.py:2736`
- `src/llm_core.py:3212`
- `src/llm_core.py:3490`
- `tests/test_kimi_thinking_toggle.py:12`
- `tests/test_prompt_controls_regressions.py:10`
- `tests/test_prompt_controls_regressions.py:18`
- `tests/test_prompt_controls_regressions.py:26`
- `tests/test_prompt_controls_regressions.py:34`

## `_openrouter_requires_reasoning` — function, line 1316
- **called from:**
- `src/llm_core.py:1308`

## `_apply_local_generation_stability` — function, line 1322
- **called from:**
- `scripts/dump_agent_prompt.py:333`
- `src/llm_core.py:2734`
- `src/llm_core.py:3210`
- `src/llm_core.py:3488`
- `tests/test_llm_core_temperature_reasoning.py:92`
- `tests/test_llm_core_temperature_reasoning.py:105`
- `tests/test_llm_core_temperature_reasoning.py:123`
- `tests/test_qwen_native_model_family.py:45`

## `_provider_headers` — function, line 1366
- **called from:**
- `src/llm_core.py:2673`
- `src/llm_core.py:3182`
- `src/llm_core.py:3443`
- `src/llm_core.py:3496`

## `_provider_label` — function, line 1384
- **called from:**
- `src/llm_core.py:1684`
- `tests/test_featherless_provider.py:74`
- `tests/test_featherless_provider.py:79`
- `tests/test_provider_classification.py:94`
- `tests/test_provider_classification.py:108`
- `tests/test_provider_classification.py:111`
- `tests/test_provider_classification.py:115`
- `tests/test_provider_label_js.py:54`

## `_is_openai_hosted_chat_url` — function, line 1432
- **called from:**
- `src/llm_core.py:1501`

## `_model_disallows_reasoning_effort_with_chat_tools` — function, line 1441
- **called from:**
- `src/llm_core.py:1503`
- `src/llm_core.py:1986`

## `_is_harmony_model` — function, line 1471
- **called from:**
- `src/llm_core.py:1478`
- `src/llm_core.py:1493`
- `tests/test_harmony_tool_aliasing.py:69`
- `tests/test_harmony_tool_aliasing.py:70`
- `tests/test_harmony_tool_aliasing.py:71`
- `tests/test_harmony_tool_aliasing.py:72`
- `tests/test_harmony_tool_aliasing.py:73`

## `_alias_harmony_tools` — function, line 1476
- **called from:**
- `src/llm_core.py:934`
- `src/llm_core.py:3464`
- `tests/test_harmony_tool_aliasing.py:37`
- `tests/test_harmony_tool_aliasing.py:44`
- `tests/test_harmony_tool_aliasing.py:51`
- `tests/test_harmony_tool_aliasing.py:77`
- `tests/test_harmony_tool_aliasing.py:78`

## `_unalias_harmony_tool_name` — function, line 1491
- **called from:**
- `src/llm_core.py:3686`
- `src/llm_core.py:4299`
- `tests/test_harmony_tool_aliasing.py:56`
- `tests/test_harmony_tool_aliasing.py:57`
- `tests/test_harmony_tool_aliasing.py:59`
- `tests/test_harmony_tool_aliasing.py:65`

## `_scrub_openai_chat_tool_reasoning` — function, line 1498
- **called from:**
- `scripts/dump_agent_prompt.py:334`
- `src/llm_core.py:3494`
- `tests/test_llm_core_openai_reasoning_tools.py:18`
- `tests/test_llm_core_openai_reasoning_tools.py:31`
- `tests/test_llm_core_openai_reasoning_tools.py:43`
- `tests/test_llm_core_openai_reasoning_tools.py:55`
- `tests/test_llm_core_openai_reasoning_tools.py:67`

## `_apply_deepseek_v4_reasoning_defaults` — function, line 1508
- **called from:**
- `src/llm_core.py:2737`
- `src/llm_core.py:3213`
- `src/llm_core.py:3491`
- `tests/test_llm_core_openai_reasoning_tools.py:79`
- `tests/test_llm_core_openai_reasoning_tools.py:92`
- `tests/test_llm_core_openai_reasoning_tools.py:104`

## `_normalize_chatgpt_subscription_url` — function, line 1541
- **called from:**
- `scripts/dump_agent_prompt.py:305`
- `src/llm_core.py:3371`
- `src/llm_core.py:3442`

## `_message_content_as_text` — function, line 1548
- **called from:**
- `src/llm_core.py:1569`

## `_chatgpt_subscription_instructions` — function, line 1567
- **called from:**
- `src/llm_core.py:1629`

## `_build_chatgpt_responses_payload` — function, line 1606
- **called from:**
- `scripts/dump_agent_prompt.py:306`
- `src/llm_core.py:3444`
- `tests/test_chatgpt_reasoning_and_grouping.py:205`
- `tests/test_chatgpt_zero_native_tools.py:37`
- `tests/test_chatgpt_zero_native_tools.py:54`
- `tests/test_chatgpt_zero_native_tools.py:74`
- `tests/test_chatgpt_zero_native_tools.py:87`
- `tests/test_llm_core_temperature_reasoning.py:140`
- `tests/test_llm_core_temperature_reasoning.py:151`
- `tests/test_llm_core_temperature_reasoning.py:163`
- `tests/test_utility_reasoning_effort.py:139`
- `tests/test_utility_reasoning_effort.py:143`

## `_strip_chatgpt_native_tool_surfaces` — function, line 1650
- **called from:**
- `src/llm_core.py:1642`
- `tests/test_chatgpt_zero_native_tools.py:69`

## `_chatgpt_safe_error` — function, line 1655
- **called from:**
- `src/llm_core.py:3528`
- `src/llm_core.py:3614`

## `_format_chatgpt_subscription_error` — function, line 1665
- **called from:**
- `src/llm_core.py:3528`

## `_format_upstream_error` — function, line 1673
- **called from:**
- `src/llm_core.py:1670`
- `src/llm_core.py:3233`
- `src/llm_core.py:3649`
- `src/llm_core.py:3748`
- `src/llm_core.py:3956`
- `tests/test_provider_classification_errors.py:21`
- `tests/test_provider_classification_errors.py:29`
- `tests/test_provider_classification_errors.py:36`
- `tests/test_provider_classification_errors.py:40`
- `tests/test_provider_classification_errors.py:47`
- `tests/test_provider_classification_errors.py:51`
- `tests/test_provider_classification_errors.py:55`
- `tests/test_provider_classification_errors.py:59`
- `tests/test_provider_classification_errors.py:64`
- `tests/test_provider_classification_errors.py:70`

## `_uses_max_completion_tokens` — function, line 1717
- **called from:**
- `routes/email/email_pollers.py:1318`
- `routes/gallery/gallery_routes.py:3171`
- `routes/model_routes.py:787`
- `scripts/dump_agent_prompt.py:321`
- `src/llm_core.py:1984`
- `src/llm_core.py:2029`
- `src/llm_core.py:2732`
- `src/llm_core.py:3194`
- `src/llm_core.py:3461`
- `tests/test_provider_classification_token_params.py:26`
- `tests/test_provider_classification_token_params.py:34`

## `_restricts_temperature` — function, line 1733
- **called from:**
- `routes/gallery/gallery_routes.py:3185`
- `routes/model_routes.py:791`
- `src/llm_core.py:1757`
- `tests/test_llm_core_temperature_reasoning.py:20`
- `tests/test_llm_core_temperature_reasoning.py:29`

## `_moonshot_rejects_custom_temperature` — function, line 1747
- **called from:**
- `src/llm_core.py:1757`
- `tests/test_llm_core_temperature_moonshot.py:24`
- `tests/test_llm_core_temperature_moonshot.py:38`

## `_omit_temperature` — function, line 1755
- **called from:**
- `scripts/dump_agent_prompt.py:316`
- `src/llm_core.py:2729`
- `src/llm_core.py:3191`
- `src/llm_core.py:3456`

## `_anthropic_rejects_temperature` — function, line 1767
- **called from:**
- `src/llm_core.py:2186`
- `tests/test_llm_core_anthropic_temp_omit.py:42`
- `tests/test_llm_core_anthropic_temp_omit.py:71`
- `tests/test_llm_core_anthropic_temp_omit.py:78`

## `_disable_deepseek_v4_thinking` — function, line 1818
- **called from:**
- `scripts/dump_agent_prompt.py:331`
- `src/llm_core.py:2742`
- `src/llm_core.py:3205`
- `src/llm_core.py:3482`
- `tests/test_sanitize_promotes_metadata_thinking.py:75`
- `tests/test_sanitize_promotes_metadata_thinking.py:85`
- `tests/test_sanitize_promotes_metadata_thinking.py:94`
- `tests/test_thinking_toggle.py:132`
- `tests/test_thinking_toggle.py:142`

## `_thinking_setting_off` — function, line 1844
- **called from:**
- `src/llm_core.py:2690`
- `src/llm_core.py:3059`
- `src/llm_core.py:3421`
- `tests/test_thinking_toggle.py:46`
- `tests/test_thinking_toggle.py:54`
- `tests/test_thinking_toggle.py:65`

## `normalize_reasoning_override` — function, line 1873
- **called from:**
- `src/llm_core.py:1889`
- `tests/test_nim_reasoning_control.py:59`
- `tests/test_nim_reasoning_control.py:60`
- `tests/test_nim_reasoning_control.py:61`
- `tests/test_nim_reasoning_control.py:62`

## `set_request_reasoning` — function, line 1887
- **called from:**
- `routes/chat_routes.py:2430`
- `routes/chat_routes.py:2729`
- `tests/test_nim_reasoning_control.py:66`
- `tests/test_nim_reasoning_control.py:71`

## `_request_reasoning` — function, line 1892
- **called from:**
- `src/llm_core.py:1975`
- `src/llm_core.py:2689`
- `src/llm_core.py:3058`
- `src/llm_core.py:3420`
- `tests/test_nim_reasoning_control.py:68`

## `_nim_model_family` — function, line 1924
- **called from:**
- `src/llm_core.py:1946`

## `nim_reasoning_off_value` — function, line 1932
- **called from:**
- `routes/chat_routes.py:5727`
- `src/llm_core.py:2036`
- `tests/test_nim_reasoning_control.py:31`
- `tests/test_nim_reasoning_control.py:32`
- `tests/test_nim_reasoning_control.py:33`
- `tests/test_nim_reasoning_control.py:34`
- `tests/test_nim_reasoning_control.py:35`
- `tests/test_nim_reasoning_control.py:36`
- `tests/test_nim_reasoning_control.py:37`

## `nim_reasoning_levels` — function, line 1943
- **called from:**
- `routes/chat_routes.py:5726`
- `src/llm_core.py:1952`
- `tests/test_nim_reasoning_control.py:41`
- `tests/test_nim_reasoning_control.py:42`
- `tests/test_nim_reasoning_control.py:43`
- `tests/test_nim_reasoning_control.py:44`
- `tests/test_nim_reasoning_control.py:45`
- `tests/test_nim_reasoning_control.py:46`

## `_nim_clamp_level` — function, line 1949
- **called from:**
- `src/llm_core.py:1994`
- `tests/test_nim_reasoning_control.py:50`
- `tests/test_nim_reasoning_control.py:51`
- `tests/test_nim_reasoning_control.py:52`
- `tests/test_nim_reasoning_control.py:53`
- `tests/test_nim_reasoning_control.py:54`
- `tests/test_nim_reasoning_control.py:55`

## `_apply_request_reasoning_effort` — function, line 1964
- **called from:**
- `src/llm_core.py:2745`
- `src/llm_core.py:3208`
- `src/llm_core.py:3495`
- `tests/test_nim_reasoning_control.py:70`

## `_apply_thinking_off_openai_compat` — function, line 2001
- **called from:**
- `src/llm_core.py:2744`
- `src/llm_core.py:3207`
- `src/llm_core.py:3486`
- `tests/test_nim_reasoning_control.py:69`
- `tests/test_thinking_toggle.py:77`

## `_supports_thinking` — function, line 2048
- **called from:**
- `scripts/dump_agent_prompt.py:327`
- `scripts/dump_agent_prompt.py:329`
- `src/llm_core.py:1287`
- `src/llm_core.py:2740`
- `src/llm_core.py:3199`
- `src/llm_core.py:3203`
- `src/llm_core.py:3471`
- `src/llm_core.py:3478`
- `src/llm_core.py:3914`
- `tests/test_llm_core_thinking_models.py:22`
- `tests/test_llm_core_thinking_models.py:27`

## `_normalize_mistral_content` — function, line 2055
- **called from:**
- `src/llm_core.py:2765`
- `src/llm_core.py:3273`
- `src/llm_core.py:4173`
- `tests/test_llm_core_mistral_content.py:26`
- `tests/test_llm_core_mistral_content.py:32`
- `tests/test_llm_core_mistral_content.py:47`
- `tests/test_llm_core_mistral_content.py:61`
- `tests/test_llm_core_mistral_content.py:69`
- `tests/test_llm_core_mistral_content.py:80`
- `tests/test_llm_core_mistral_content.py:96`
- `tests/test_llm_core_mistral_content.py:102`
- `tests/test_llm_core_mistral_content.py:117`
- `tests/test_llm_core_mistral_content.py:124`
- `tests/test_llm_core_mistral_content.py:131`
- `tests/test_llm_core_mistral_content.py:143`
- `tests/test_llm_core_mistral_content.py:154`

## `_convert_openai_content_to_anthropic` — function, line 2087
- **called from:**
- `src/llm_core.py:2171`

## `_build_anthropic_payload` — function, line 2130
- **called from:**
- `routes/model_routes.py:773`
- `scripts/dump_agent_prompt.py:297`
- `src/llm_core.py:2710`
- `src/llm_core.py:3168`
- `src/llm_core.py:3429`
- `tests/test_approved_replay_message_shape.py:60`
- `tests/test_llm_core_anthropic_cache.py:7`
- `tests/test_llm_core_anthropic_cache.py:41`
- `tests/test_llm_core_anthropic_temp_clamp.py:17`
- `tests/test_llm_core_anthropic_temp_omit.py:82`
- `tests/test_llm_core_sanitize_tool_calls.py:198`
- `tests/test_llm_core_system_msg_missing_content.py:27`
- `tests/test_llm_core_system_msg_missing_content.py:38`
- `tests/test_llm_core_system_msg_missing_content.py:49`
- `tests/test_llm_core_system_msg_missing_content.py:67`
- `tests/test_llm_core_temperature_anthropic.py:11`

## `_build_anthropic_headers` — function, line 2230
- **called from:**
- `routes/model_routes.py:772`
- `src/llm_core.py:2709`
- `src/llm_core.py:3167`
- `src/llm_core.py:3428`

## `_parse_anthropic_response` — function, line 2241
- **called from:**
- `src/llm_core.py:2757`
- `src/llm_core.py:3261`
- `tests/test_anthropic_response_parse.py:13`
- `tests/test_anthropic_response_parse.py:21`
- `tests/test_anthropic_response_parse.py:25`
- `tests/test_anthropic_response_parse.py:26`
- `tests/test_anthropic_response_parse.py:27`

## `_as_content_blocks` — function, line 2256
- **called from:**
- `src/llm_core.py:2447`
- `src/llm_core.py:2447`

## `_is_untrusted_context_content` — function, line 2270
- **called from:**
- `src/llm_core.py:2280`
- `src/llm_core.py:2436`

## `_sanitize_llm_messages` — function, line 2296
- **called from:**
- `scripts/dump_agent_prompt.py:280`
- `src/llm_core.py:2686`
- `src/llm_core.py:3062`
- `src/llm_core.py:3417`
- `tests/test_approved_replay_message_shape.py:59`
- `tests/test_approved_replay_message_shape.py:72`
- `tests/test_llm_core_sanitize_tool_calls.py:53`
- `tests/test_llm_core_sanitize_tool_calls.py:82`
- `tests/test_llm_core_sanitize_tool_calls.py:106`
- `tests/test_llm_core_sanitize_tool_calls.py:137`
- `tests/test_llm_core_sanitize_tool_calls.py:165`
- `tests/test_llm_core_sanitize_tool_calls.py:193`
- `tests/test_media_ingress.py:134`
- `tests/test_sanitize_multimodal_merge.py:12`
- `tests/test_sanitize_multimodal_merge.py:26`
- `tests/test_sanitize_preserves_reasoning.py:49`
- `tests/test_sanitize_preserves_reasoning.py:70`
- `tests/test_sanitize_preserves_reasoning.py:87`
- `tests/test_sanitize_promotes_metadata_thinking.py:33`
- `tests/test_sanitize_promotes_metadata_thinking.py:47`
- `tests/test_sanitize_promotes_metadata_thinking.py:56`
- `tests/test_sanitize_promotes_metadata_thinking.py:64`
- `tests/test_temporal_grounding_stamps.py:29`
- `tests/test_temporal_grounding_stamps.py:49`
- `tests/test_temporal_grounding_stamps.py:58`
- `tests/test_temporal_grounding_stamps.py:65`
- `tests/test_temporal_grounding_stamps.py:66`
- `tests/test_temporal_grounding_stamps.py:85`
- `tests/test_temporal_grounding_stamps.py:106`
- `tests/test_temporal_grounding_stamps.py:156`

## `_is_dynamic_time_system_message` — function, line 2470
- **called from:**
- `src/llm_core.py:2136`
- `src/llm_core.py:2485`

## `_consolidate_system_messages_for_payload` — function, line 2479
- **called from:**
- `src/llm_core.py:2693`
- `src/llm_core.py:3065`
- `src/llm_core.py:3424`
- `tests/test_user_time.py:211`

## `_normalize_anthropic_url` — function, line 2500
- **called from:**
- `routes/model_routes.py:770`
- `scripts/dump_agent_prompt.py:296`
- `src/llm_core.py:2708`
- `src/llm_core.py:3166`
- `src/llm_core.py:3367`
- `src/llm_core.py:3427`

## `_model_list_base` — function, line 2510
- **called from:**
- `src/llm_core.py:2549`
- `src/llm_core.py:2566`

## `_parse_model_cache` — function, line 2522
- **called from:**
- `src/llm_core.py:2568`
- `src/llm_core.py:2571`

## `_configured_cached_model_ids` — function, line 2542
- **called from:**
- `src/llm_core.py:2592`

## `list_model_ids` — function, line 2583
- **called from:**
- `routes/session_routes.py:614`
- `routes/session_routes.py:634`
- `routes/skills_routes.py:645`
- `services/skills/model_selection.py:56`
- `src/builtin_actions.py:2165`
- `src/llm_core.py:2641`
- `tests/test_llama_server_models_url.py:33`
- `tests/test_llm_core_ollama.py:124`
- `tests/test_lmstudio_models_url.py:133`
- `tests/test_lmstudio_models_url.py:156`
- `tests/test_lmstudio_models_url.py:174`
- `tests/test_model_routes.py:1997`

## `normalize_model_id` — function, line 2632
- **called from:**
- `routes/chat_helpers.py:1468`

## `_apply_explicit_nonstream_reasoning_effort` — function, line 2654
- **called from:**
- `src/llm_core.py:2746`
- `src/llm_core.py:3216`

## `llm_call` — function, line 2667
- **called from:**
- `src/chat_processor.py:436`
- `src/document_processor.py:524`
- `src/llm_core.py:2859`
- `tests/test_llm_core_fallback.py:540`
- `tests/test_llm_core_fallback.py:546`
- `tests/test_llm_core_fallback.py:552`
- `tests/test_llm_core_ollama.py:35`
- `tests/test_llm_core_ollama.py:67`
- `tests/test_llm_core_ollama.py:101`
- `tests/test_llm_core_ollama.py:274`
- `tests/test_llm_core_reasoning_content_fallback.py:44`
- `tests/test_llm_core_reasoning_content_fallback.py:165`
- `tests/test_llm_core_temperature_moonshot.py:72`
- `tests/test_llm_core_temperature_reasoning.py:52`
- `tests/test_utility_reasoning_effort.py:158`
- `tests/test_utility_reasoning_effort.py:159`
- `tests/test_utility_reasoning_effort.py:160`
- `tests/test_utility_reasoning_effort.py:279`
- `tests/test_utility_reasoning_effort.py:491`
- `tests/test_utility_reasoning_effort.py:495`

## `_candidate_is_configured` — function, line 2778
- **called from:**
- `src/llm_core.py:2817`
- `src/llm_core.py:2953`
- `src/llm_core.py:4945`

## `_safe_route_descriptor` — function, line 2789
- **called from:**
- `src/llm_core.py:2825`

## `_dedupe_model_candidates_with_descriptors` — function, line 2809
- **called from:**
- `src/llm_core.py:2841`
- `src/llm_core.py:4948`

## `dedupe_model_candidates` — function, line 2829
- **called from:**
- `src/agent_loop.py:26845`
- `src/llm_core.py:2853`
- `src/llm_core.py:2898`
- `src/llm_core.py:2956`
- `tests/test_llm_core_fallback.py:1528`
- `tests/test_llm_core_fallback.py:1533`
- `tests/test_llm_core_fallback.py:1534`

## `llm_call_with_fallback` — function, line 2845
- **called from:**
- `routes/session_routes.py:1561`

## `_extract_finish_reason` — function, line 2868
- **called from:**
- `src/llm_core.py:3286`
- `tests/test_llm_core_reasoning_content_fallback.py:131`
- `tests/test_llm_core_reasoning_content_fallback.py:137`
- `tests/test_llm_core_reasoning_content_fallback.py:143`
- `tests/test_llm_core_reasoning_content_fallback.py:149`
- `tests/test_llm_core_reasoning_content_fallback.py:150`
- `tests/test_llm_core_reasoning_content_fallback.py:151`

## `llm_call_async_with_fallback` — function (async), line 2890
- **called from:**
- `mcp_servers/email_server.py:3096`
- `routes/email/email_routes.py:6775`
- `routes/email/email_routes.py:7115`
- `src/builtin_actions.py:727`
- `src/builtin_actions.py:1623`
- `src/builtin_actions.py:1910`
- `src/builtin_actions.py:3012`
- `src/task_endpoint.py:114`
- `tests/test_utility_reasoning_effort.py:122`

## `_nonstream_error_status` — function, line 2923
- **called from:**
- `src/llm_core.py:2996`
- `src/llm_core.py:4972`

## `llm_call_async_with_route_fallback` — function (async), line 2936
- **called from:**
- `routes/chat_routes.py:2584`
- `tests/test_llm_core_fallback.py:757`
- `tests/test_llm_core_fallback.py:786`
- `tests/test_llm_core_fallback.py:1334`
- `tests/test_llm_core_fallback.py:1363`
- `tests/test_llm_core_fallback.py:1408`
- `tests/test_llm_core_fallback.py:1422`
- `tests/test_llm_core_fallback.py:1635`
- `tests/test_llm_core_fallback.py:1660`
- `tests/test_llm_core_fallback.py:1686`

## `llm_call_async` — function (async), line 3010
- **called from:**
- `routes/auth_routes.py:885`
- `routes/calendar_routes.py:1865`
- `routes/chat_helpers.py:671`
- `routes/chat_helpers.py:763`
- `routes/document/document_routes.py:1550`
- `routes/email/email_helpers.py:465`
- `routes/email/email_routes.py:6564`
- `routes/email/email_routes.py:7156`
- `routes/memory/memory_routes.py:267`
- `routes/memory/memory_routes.py:463`
- `routes/note/note_routes.py:223`
- `routes/preset_routes.py:115`
- `routes/session_routes.py:844`
- `routes/task/task_routes.py:334`
- `routes/task/task_routes.py:1209`
- `routes/webhook/webhook_routes.py:381`
- `services/memory/memory_extractor.py:680`
- `services/memory/memory_extractor.py:937`
- `services/memory/memory_extractor.py:1028`
- `services/memory/skill_extractor.py:199`
- `src/agent_loop.py:17206`
- `src/agent_loop.py:28486`
- `src/agent_loop.py:30604`
- `src/agent_loop.py:32363`
- `src/agent_loop.py:37827`
- `src/agent_loop.py:38114`
- `src/agent_loop.py:38178`
- `src/agent_tools/model_interaction_tools.py:55`
- `src/agent_tools/model_interaction_tools.py:102`
- `src/agent_tools/session_tools.py:243`
- `src/ai_interaction.py:305`
- `src/background_tool_jobs.py:115`
- `src/context_compactor.py:683`
- `src/deep_research.py:631`
- `src/llm_core.py:2912`
- `src/llm_core.py:2975`
- `src/research_handler.py:166`
- `src/research_handler.py:198`
- `src/research_handler.py:946`
- `src/teacher_escalation.py:317`
- `src/teacher_escalation.py:491`
- `tests/test_llm_core_async_mistral_content.py:37`
- `tests/test_llm_core_async_mistral_content.py:85`
- `tests/test_llm_core_fallback.py:839`
- `tests/test_llm_core_fallback.py:840`
- `tests/test_llm_core_reasoning_content_fallback.py:65`
- `tests/test_llm_core_reasoning_content_fallback.py:91`
- `tests/test_llm_core_reasoning_content_fallback.py:116`
- `tests/test_utility_reasoning_effort.py:278`
- `tests/test_utility_reasoning_effort.py:280`
- `tests/test_utility_reasoning_effort.py:530`
- `tests/test_utility_reasoning_effort.py:534`

## `_stream_target_url` — function, line 3364
- **called from:**
- `src/llm_core.py:3381`

## `stream_llm` — function (async), line 3375
- **called from:**
- `routes/chat_routes.py:5792`
- `scripts/eval_qwen_tool_groups_stream.py:167`
- `src/email_reply_stream.py:28`
- `src/llm_core.py:3107`
- `src/llm_core.py:4570`
- `tests/test_chat_metrics.py:66`
- `tests/test_chat_metrics.py:94`
- `tests/test_kimi_code_user_agent.py:200`
- `tests/test_kv_cache_invalidation_2927.py:418`
- `tests/test_kv_cache_invalidation_2927.py:419`
- `tests/test_kv_cache_invalidation_2927.py:420`
- `tests/test_kv_cache_invalidation_2927.py:449`
- `tests/test_kv_cache_invalidation_2927.py:470`
- `tests/test_llm_core_ollama.py:312`
- `tests/test_llm_core_ollama_thinking.py:62`
- `tests/test_llm_core_reasoning.py:50`
- `tests/test_llm_core_sse_no_space.py:56`
- `tests/test_llm_core_streaming.py:105`
- `tests/test_llm_core_streaming.py:171`
- `tests/test_llm_core_streaming.py:204`
- `tests/test_llm_core_streaming.py:234`
- `tests/test_llm_core_usage_finish_delta.py:58`

## `_stream_llm_inner` — function (async), line 3401
- **called from:**
- `src/llm_core.py:3383`
- `src/llm_core.py:4358`
- `tests/test_chatgpt_zero_native_tools.py:138`
- `tests/test_llm_core_fallback.py:80`
- `tests/test_llm_core_fallback.py:1307`

## `_emit_tool_calls` — function, line 3925
- **called from:**
- `src/llm_core.py:3994`
- `src/llm_core.py:4331`

## `_format_routed_content` — function, line 3932
- **called from:**
- `src/llm_core.py:3992`
- `src/llm_core.py:4207`
- `src/llm_core.py:4312`
- `src/llm_core.py:4317`
- `src/llm_core.py:4329`

## `_choice_has_meaningful_output` — function, line 4009
- **called from:**
- `src/llm_core.py:4049`

## `_meaningful` — function, line 4015
- **called from:**
- `src/llm_core.py:4033`

## `_stream_failure_message` — function, line 4390
- **called from:**
- `src/llm_core.py:3728`
- `src/llm_core.py:3905`
- `src/llm_core.py:4387`
- `tests/test_codeql_python_residual_security.py:121`

## `_summarize_stream_error` — function, line 4400
- **called from:**
- `src/llm_core.py:4990`
- `src/llm_core.py:5072`
- `src/llm_core.py:5118`
- `src/llm_core.py:5174`
- `tests/test_llm_core_fallback.py:1747`
- `tests/test_llm_core_fallback.py:1748`
- `tests/test_llm_core_fallback.py:1749`

## `_stream_error_status` — function, line 4418
- **called from:**
- `src/llm_core.py:4624`
- `src/llm_core.py:4673`
- `src/llm_core.py:4680`
- `src/llm_core.py:5053`

## `_stream_error_fallback_override` — function, line 4434
- **called from:**
- `src/llm_core.py:4674`
- `src/llm_core.py:5054`

## `_stream_error_text` — function, line 4450
- **called from:**
- `src/llm_core.py:4475`
- `src/llm_core.py:4521`
- `src/llm_core.py:4693`

## `_is_degenerate_stream_error` — function, line 4474
- **called from:**
- `src/llm_core.py:4582`

## `_debug_llm_request_shape` — function, line 4479
- **called from:**
- `src/llm_core.py:3506`

## `_native_tool_transport_rejected` — function, line 4518
- **called from:**
- `src/llm_core.py:4759`

## `_stream_candidate_with_context_recovery` — function (async), line 4537
- **called from:**
- `src/llm_core.py:5027`
- `tests/test_llm_core_fallback.py:1232`

## `_request_factory_error_chunk` — function, line 4819
- **called from:**
- `src/llm_core.py:4983`

## `_provider_stream_error_status` — function, line 4847
- **called from:**
- `src/llm_core.py:3247`
- `src/llm_core.py:3613`
- `src/llm_core.py:3661`
- `src/llm_core.py:3882`
- `src/llm_core.py:4069`
- `tests/test_llm_core_fallback.py:618`
- `tests/test_llm_core_fallback.py:629`
- `tests/test_llm_core_fallback.py:636`
- `tests/test_llm_core_fallback.py:645`
- `tests/test_llm_core_fallback.py:654`
- `tests/test_llm_core_fallback.py:800`

## `stream_llm_with_fallback` — function (async), line 4915
- **called from:**
- `routes/chat_routes.py:4533`
- `src/agent_loop.py:22760`
- `src/agent_loop.py:27660`
- `tests/test_generation_budget.py:182`
- `tests/test_generation_budget.py:211`
- `tests/test_generation_budget.py:262`
- `tests/test_generation_budget.py:319`
- `tests/test_llm_core_fallback.py:60`
- `tests/test_llm_core_fallback.py:246`
- `tests/test_llm_core_fallback.py:283`
- `tests/test_llm_core_fallback.py:432`
- `tests/test_llm_core_fallback.py:469`
- `tests/test_llm_core_fallback.py:505`
- `tests/test_llm_core_fallback.py:703`
- `tests/test_llm_core_fallback.py:730`
- `tests/test_llm_core_fallback.py:1273`
- `tests/test_llm_core_fallback.py:1475`
- `tests/test_llm_core_fallback.py:1551`
- `tests/test_llm_core_fallback.py:1576`
- `tests/test_llm_core_fallback.py:1613`
- `tests/test_llm_core_fallback.py:1714`
- `tests/test_llm_core_fallback.py:1780`
