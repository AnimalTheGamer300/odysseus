# `src/llm_core.py` — definitions & call sites

156 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_is_managed_stream_endpoint` — function, line 26
- **called from:**
- `src/llm_core.py:232`
- `src/llm_core.py:4411`

## `_normalize_usage_counts` — function, line 49
- **called from:**
- `src/agent_loop.py:22827`
- `src/agent_loop.py:28090`
- `src/llm_core.py:3643`
- `src/llm_core.py:3754`
- `src/llm_core.py:3925`
- `src/llm_core.py:4186`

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
- `src/agent_loop.py:22905`
- `src/agent_loop.py:27781`
- `src/llm_core.py:2987`
- `src/llm_core.py:4487`
- `src/llm_core.py:4941`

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
- `src/llm_core.py:3286`
- `src/llm_core.py:3441`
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
- `src/llm_core.py:3013`
- `src/llm_core.py:3350`
- `src/llm_core.py:3383`
- `src/llm_core.py:3394`
- `src/llm_core.py:3405`
- `src/llm_core.py:3418`

## `_call_timeout` — function, line 206
- **called from:**
- `src/llm_core.py:3280`
- `tests/test_llm_core_connect_timeout.py:26`
- `tests/test_llm_core_connect_timeout.py:46`

## `_stream_timeout` — function, line 211
- **called from:**
- `src/llm_core.py:3566`
- `tests/test_llm_core_connect_timeout.py:35`
- `tests/test_llm_core_connect_timeout.py:47`

## `_first_token_timeout` — function, line 216
- **called from:**
- `src/llm_core.py:4019`
- `tests/test_llm_core_streaming.py:254`
- `tests/test_llm_core_streaming.py:255`

## `_cache_header_identity` — function, line 238
- **called from:**
- `src/llm_core.py:292`

## `_get_cache_key` — function, line 257
- **called from:**
- `src/llm_core.py:2755`
- `src/llm_core.py:3144`
- `tests/test_llm_core_fallback.py:565`
- `tests/test_prompt_controls_regressions.py:56`
- `tests/test_prompt_controls_regressions.py:56`
- `tests/test_temporal_grounding_stamps.py:72`
- `tests/test_temporal_grounding_stamps.py:77`
- `tests/test_temporal_grounding_stamps.py:82`

## `_strip_visible_chat_template_artifacts` — function, line 360
- **called from:**
- `src/agent_loop.py:22881`
- `src/llm_core.py:4251`

## `_harmony_suffix_hold_len` — function, line 364
- **called from:**
- `src/llm_core.py:427`

## `_HarmonyStreamRouter` — class, line 374
- **called from:**
- `src/llm_core.py:3699`
- `src/llm_core.py:3978`

## `_HarmonyStreamRouter.__init__` — method, line 377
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

## `_HarmonyStreamRouter.feed` — method, line 383
- **called from:**
- `routes/email/email_routes.py:1712`
- `src/agent_tools/document_tools.py:771`
- `src/llm_core.py:3738`
- `src/llm_core.py:4266`
- `src/llm_core.py:4371`
- `src/llm_core.py:4376`
- `src/report_math.py:48`
- `tests/test_chat_attachment_picker.py:24`

## `_HarmonyStreamRouter.flush` — method, line 389
- **called from:**
- `core/atomic_io.py:43`
- `core/atomic_io.py:76`
- `core/atomic_io.py:97`
- `core/database.py:563`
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
- `src/llm_core.py:3749`
- `src/llm_core.py:3767`
- `src/llm_core.py:4051`
- `src/llm_core.py:4388`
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
- `static/js/chat.js:4226`
- `static/js/emailLibrary/bodyRender.js:746`
- `static/js/emailLibrary/bodyRender.js:752`
- `static/js/emailLibrary/bodyRender.js:757`
- `static/js/liveThinkingThrottle.js:18`
- `static/js/liveThinkingThrottle.js:191`

## `_HarmonyStreamRouter._append_text` — method, line 392
- **called from:**
- `src/llm_core.py:423`
- `src/llm_core.py:430`

## `_HarmonyStreamRouter._handle_marker` — method, line 404
- **called from:**
- `src/llm_core.py:424`

## `_HarmonyStreamRouter._drain` — method, line 417
- **called from:**
- `src/agent_runs.py:213`
- `src/containment.py:1137`
- `src/containment.py:1168`
- `src/llm_core.py:387`
- `src/llm_core.py:390`
- `tests/test_kv_cache_invalidation_2927.py:418`
- `tests/test_kv_cache_invalidation_2927.py:419`
- `tests/test_kv_cache_invalidation_2927.py:420`
- `tests/test_kv_cache_invalidation_2927.py:449`
- `tests/test_kv_cache_invalidation_2927.py:470`
- `tests/test_model_routes.py:1169`
- `tests/test_model_routes.py:1206`

## `_stream_delta_event` — function, line 434
- **called from:**
- `src/llm_core.py:3735`
- `src/llm_core.py:3739`
- `src/llm_core.py:3750`
- `src/llm_core.py:3768`
- `src/llm_core.py:3997`
- `src/llm_core.py:4005`
- `src/llm_core.py:4249`

## `_is_numeric_token` — function, line 449
- **called from:**
- `src/llm_core.py:514`
- `src/llm_core.py:519`
- `src/llm_core.py:526`
- `src/llm_core.py:564`

## `_DegenerateStreamGuard` — class, line 455
- **called from:**
- `src/llm_core.py:3572`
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

## `_DegenerateStreamGuard.__init__` — method, line 466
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

## `_DegenerateStreamGuard.check` — method, line 476
- **called from:**
- `routes/auth_routes.py:152`
- `routes/auth_routes.py:171`
- `routes/auth_routes.py:191`
- `src/llm_core.py:3625`
- `src/llm_core.py:4245`
- `src/llm_core.py:4254`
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

## `_model_activity_key` — function, line 582
- **called from:**
- `src/llm_core.py:615`
- `src/llm_core.py:619`

## `_same_model_identity` — function, line 585
- **called from:**
- `src/llm_core.py:596`
- `src/llm_core.py:606`
- `src/llm_core.py:4145`
- `src/llm_core.py:4215`

## `_reported_model_name` — function, line 588
- **called from:**
- `src/llm_core.py:595`
- `src/llm_core.py:603`
- `src/llm_core.py:3612`
- `src/llm_core.py:3724`
- `src/llm_core.py:3851`

## `_model_actual_event` — function, line 593
- **called from:**
- `src/llm_core.py:3618`
- `src/llm_core.py:3728`
- `src/llm_core.py:3859`

## `_annotate_usage_model` — function, line 601
- **called from:**
- `src/llm_core.py:3653`
- `src/llm_core.py:3759`
- `src/llm_core.py:3930`

## `note_model_activity` — function, line 611
- **called from:**
- `src/llm_core.py:2807`
- `src/llm_core.py:3287`
- `src/llm_core.py:3571`

## `seconds_since_model_activity` — function, line 617
- **called from:**
- `src/builtin_actions.py:2293`

## `_host_key` — function, line 624
- **called from:**
- `src/llm_core.py:630`
- `src/llm_core.py:645`
- `src/llm_core.py:655`
- `src/llm_core.py:3278`
- `src/llm_core.py:3360`
- `src/llm_core.py:3569`
- `src/llm_core.py:3680`
- `src/llm_core.py:3774`
- `src/llm_core.py:3951`
- `src/llm_core.py:4399`
- `src/llm_core.py:4415`
- `src/llm_core.py:4572`
- `tests/test_llm_core_concurrency.py:51`

## `_is_host_dead` — function, line 629
- **called from:**
- `src/llm_core.py:3277`
- `src/llm_core.py:3568`

## `_mark_host_dead` — function, line 640
- **called from:**
- `src/llm_core.py:3355`
- `src/llm_core.py:3677`
- `src/llm_core.py:3771`
- `src/llm_core.py:3948`
- `src/llm_core.py:4396`
- `tests/test_llm_core_concurrency.py:68`

## `_clear_host_dead` — function, line 654
- **called from:**
- `src/llm_core.py:3302`
- `src/llm_core.py:3584`
- `src/llm_core.py:3705`
- `src/llm_core.py:3804`
- `src/llm_core.py:4012`

## `_get_http_client` — function, line 667
- **called from:**
- `src/llm_core.py:3288`
- `src/llm_core.py:3582`
- `src/llm_core.py:3703`
- `src/llm_core.py:3802`
- `src/llm_core.py:4009`

## `_get_cached_response` — function, line 677
- **called from:**
- `src/llm_core.py:2761`
- `src/llm_core.py:3150`

## `_get_cached_response_model` — function, line 682
- **called from:**
- `src/llm_core.py:3157`

## `_set_cached_response` — function, line 688
- **called from:**
- `src/llm_core.py:2831`
- `src/llm_core.py:3190`
- `src/llm_core.py:3217`
- `src/llm_core.py:3339`
- `tests/test_llm_core_concurrency.py:38`

## `_is_ollama_native_url` — function, line 718
- **called from:**
- `scripts/dump_agent_prompt.py:89`
- `src/agent_loop.py:8731`
- `src/llm_core.py:1150`
- `src/llm_core.py:1422`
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

## `_is_ollama_openai_compat_url` — function, line 735
- **called from:**
- `scripts/dump_agent_prompt.py:90`
- `scripts/dump_agent_prompt.py:329`
- `src/agent_loop.py:8732`
- `src/llm_core.py:3257`
- `src/llm_core.py:3536`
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

## `_ollama_api_root` — function, line 753
- **called from:**
- `src/endpoint_resolver.py:375`
- `src/endpoint_resolver.py:399`
- `src/llm_core.py:776`
- `src/llm_core.py:2662`
- `tests/test_provider_endpoints_normalization.py:62`

## `_normalize_ollama_url` — function, line 774
- **called from:**
- `scripts/dump_agent_prompt.py:300`
- `src/llm_core.py:2771`
- `src/llm_core.py:3229`
- `src/llm_core.py:3428`
- `src/llm_core.py:3490`

## `_normalize_openai_chat_url` — function, line 780
- **called from:**
- `scripts/dump_agent_prompt.py:309`
- `src/llm_core.py:2779`
- `src/llm_core.py:3240`
- `src/llm_core.py:3431`
- `src/llm_core.py:3508`

## `_ollama_normalize_messages` — function, line 792
- **called from:**
- `src/llm_core.py:919`

## `_build_ollama_payload` — function, line 888
- **called from:**
- `routes/model_routes.py:781`
- `scripts/dump_agent_prompt.py:301`
- `src/llm_core.py:2773`
- `src/llm_core.py:3234`
- `src/llm_core.py:3495`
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

## `_parse_ollama_response` — function, line 945
- **called from:**
- `src/llm_core.py:2818`
- `src/llm_core.py:3322`

## `_host_match` — function, line 950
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
- `src/llm_core.py:727`
- `src/llm_core.py:768`
- `src/llm_core.py:987`
- `src/llm_core.py:1152`
- `src/llm_core.py:1154`
- `src/llm_core.py:1156`
- `src/llm_core.py:1158`
- `src/llm_core.py:1160`
- `src/llm_core.py:1162`
- `src/llm_core.py:1166`
- `src/llm_core.py:1166`
- `src/llm_core.py:1174`
- `src/llm_core.py:1176`
- `src/llm_core.py:1178`
- `src/llm_core.py:1200`
- `src/llm_core.py:1395`
- `src/llm_core.py:1396`
- `src/llm_core.py:1397`
- `src/llm_core.py:1398`
- `src/llm_core.py:1399`
- `src/llm_core.py:1400`
- `src/llm_core.py:1401`
- `src/llm_core.py:1402`
- `src/llm_core.py:1407`
- `src/llm_core.py:1408`
- `src/llm_core.py:1410`
- `src/llm_core.py:1411`
- `src/llm_core.py:1412`
- `src/llm_core.py:1413`
- `src/llm_core.py:1414`
- `src/llm_core.py:1415`
- `src/llm_core.py:1416`
- `src/llm_core.py:1445`
- `src/llm_core.py:1540`
- `tests/test_provider_detection_host_match.py:14`
- `tests/test_provider_detection_host_match.py:17`
- `tests/test_provider_detection_host_match.py:20`
- `tests/test_provider_detection_host_match.py:24`
- `tests/test_provider_detection_host_match.py:27`
- `tests/test_provider_detection_host_match.py:30`
- `tests/test_provider_detection_host_match.py:33`
- `tests/test_provider_detection_host_match.py:36`
- `tests/test_provider_detection_host_match.py:37`

## `_is_kimi_code_url` — function, line 986
- **called from:**
- `src/endpoint_resolver.py:435`
- `src/llm_core.py:1019`
- `src/llm_core.py:1035`
- `src/llm_core.py:1066`
- `src/llm_core.py:1095`
- `src/llm_core.py:1111`
- `src/llm_core.py:1127`
- `src/llm_core.py:1164`

## `_kimi_code_base_key` — function, line 995
- **called from:**
- `src/llm_core.py:1021`
- `src/llm_core.py:1029`
- `src/llm_core.py:1037`
- `src/llm_core.py:1068`
- `tests/test_kimi_code_user_agent.py:74`
- `tests/test_kimi_code_user_agent.py:131`
- `tests/test_kimi_code_user_agent.py:166`
- `tests/test_kimi_code_user_agent.py:211`

## `_is_kimi_code_access_denied` — function, line 1006
- **called from:**
- `src/llm_core.py:1051`
- `src/llm_core.py:1081`
- `src/llm_core.py:1102`
- `src/llm_core.py:1118`
- `src/llm_core.py:1134`
- `tests/test_kimi_code_user_agent.py:57`
- `tests/test_kimi_code_user_agent.py:60`

## `_kimi_code_ua_candidates` — function, line 1018
- **called from:**
- `src/llm_core.py:1098`
- `src/llm_core.py:1114`
- `src/llm_core.py:1130`
- `tests/test_kimi_code_user_agent.py:65`
- `tests/test_kimi_code_user_agent.py:71`

## `_remember_kimi_code_user_agent` — function, line 1028
- **called from:**
- `src/llm_core.py:1055`
- `src/llm_core.py:1085`
- `src/llm_core.py:1104`
- `src/llm_core.py:1120`
- `src/llm_core.py:1136`
- `tests/test_kimi_code_user_agent.py:64`

## `apply_kimi_code_headers` — function, line 1032
- **called from:**
- `src/llm_core.py:1094`
- `src/llm_core.py:1110`

## `apply_kimi_code_headers_async` — function (async), line 1063
- **called from:**
- `src/llm_core.py:1126`
- `src/llm_core.py:4010`

## `httpx_get_kimi_aware` — function, line 1093
- **called from:**
- `routes/model_routes.py:1067`
- `src/llm_core.py:2667`

## `httpx_post_kimi_aware` — function, line 1109
- **called from:**
- `src/llm_core.py:2808`
- `tests/test_kimi_code_user_agent.py:90`

## `httpx_post_kimi_aware_async` — function (async), line 1125
- **called from:**
- `src/llm_core.py:3289`
- `tests/test_kimi_code_user_agent.py:121`
- `tests/test_kimi_code_user_agent.py:157`

## `_detect_provider` — function, line 1141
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
- `src/llm_core.py:1200`
- `src/llm_core.py:1985`
- `src/llm_core.py:2031`
- `src/llm_core.py:2654`
- `src/llm_core.py:2732`
- `src/llm_core.py:2744`
- `src/llm_core.py:2754`
- `src/llm_core.py:3120`
- `src/llm_core.py:3424`
- `src/llm_core.py:3475`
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

## `_is_self_hosted_openai_compatible` — function, line 1183
- **called from:**
- `routes/chat_routes.py:5730`
- `src/llm_core.py:1224`
- `src/llm_core.py:2002`
- `src/llm_core.py:2045`
- `tests/test_cerebras_cache_affinity.py:18`
- `tests/test_featherless_provider.py:75`
- `tests/test_featherless_provider.py:80`

## `_apply_local_cache_affinity` — function, line 1206
- **called from:**
- `scripts/dump_agent_prompt.py:332`
- `src/llm_core.py:3268`
- `src/llm_core.py:3546`
- `tests/test_cache_affinity_local_only.py:20`
- `tests/test_cache_affinity_local_only.py:71`
- `tests/test_cerebras_cache_affinity.py:25`

## `_is_local_minimax_mlx_request` — function, line 1230
- **called from:**
- `src/llm_core.py:1347`

## `_is_odysseus_qwen_native_model` — function, line 1249
- **called from:**
- `src/llm_core.py:1341`
- `tests/test_qwen_native_model_family.py:21`
- `tests/test_qwen_native_model_family.py:38`

## `_is_odysseus_qwen_tool_router_model` — function, line 1255
- **called from:**
- `src/llm_core.py:1294`
- `src/llm_core.py:1330`
- `src/llm_core.py:3259`
- `src/llm_core.py:3538`

## `_normalize_thinking_mode` — function, line 1271
- **called from:**
- `src/llm_core.py:282`
- `src/llm_core.py:1289`
- `src/llm_core.py:1310`
- `src/llm_core.py:1535`
- `src/llm_core.py:3734`
- `src/llm_core.py:3974`
- `src/llm_core.py:4242`

## `_apply_local_qwen_thinking_mode` — function, line 1276
- **called from:**
- `src/llm_core.py:2794`
- `src/llm_core.py:3270`
- `src/llm_core.py:3548`
- `tests/test_model_tool_modes.py:103`

## `_apply_hosted_thinking_mode` — function, line 1303
- **called from:**
- `src/llm_core.py:2795`
- `src/llm_core.py:3271`
- `src/llm_core.py:3549`
- `tests/test_kimi_thinking_toggle.py:12`
- `tests/test_prompt_controls_regressions.py:10`
- `tests/test_prompt_controls_regressions.py:18`
- `tests/test_prompt_controls_regressions.py:26`
- `tests/test_prompt_controls_regressions.py:34`

## `_openrouter_requires_reasoning` — function, line 1323
- **called from:**
- `src/llm_core.py:1315`

## `_apply_local_generation_stability` — function, line 1329
- **called from:**
- `scripts/dump_agent_prompt.py:333`
- `src/llm_core.py:2793`
- `src/llm_core.py:3269`
- `src/llm_core.py:3547`
- `tests/test_llm_core_temperature_reasoning.py:92`
- `tests/test_llm_core_temperature_reasoning.py:105`
- `tests/test_llm_core_temperature_reasoning.py:123`
- `tests/test_qwen_native_model_family.py:45`

## `_provider_headers` — function, line 1373
- **called from:**
- `src/llm_core.py:2732`
- `src/llm_core.py:3241`
- `src/llm_core.py:3502`
- `src/llm_core.py:3555`

## `_provider_label` — function, line 1391
- **called from:**
- `src/llm_core.py:1691`
- `tests/test_featherless_provider.py:74`
- `tests/test_featherless_provider.py:79`
- `tests/test_provider_classification.py:94`
- `tests/test_provider_classification.py:108`
- `tests/test_provider_classification.py:111`
- `tests/test_provider_classification.py:115`
- `tests/test_provider_label_js.py:54`

## `_is_openai_hosted_chat_url` — function, line 1439
- **called from:**
- `src/llm_core.py:1508`

## `_model_disallows_reasoning_effort_with_chat_tools` — function, line 1448
- **called from:**
- `src/llm_core.py:1510`
- `src/llm_core.py:1993`

## `_is_harmony_model` — function, line 1478
- **called from:**
- `src/llm_core.py:1485`
- `src/llm_core.py:1500`
- `tests/test_harmony_tool_aliasing.py:69`
- `tests/test_harmony_tool_aliasing.py:70`
- `tests/test_harmony_tool_aliasing.py:71`
- `tests/test_harmony_tool_aliasing.py:72`
- `tests/test_harmony_tool_aliasing.py:73`

## `_alias_harmony_tools` — function, line 1483
- **called from:**
- `src/llm_core.py:941`
- `src/llm_core.py:3523`
- `tests/test_harmony_tool_aliasing.py:37`
- `tests/test_harmony_tool_aliasing.py:44`
- `tests/test_harmony_tool_aliasing.py:51`
- `tests/test_harmony_tool_aliasing.py:77`
- `tests/test_harmony_tool_aliasing.py:78`

## `_unalias_harmony_tool_name` — function, line 1498
- **called from:**
- `src/llm_core.py:3745`
- `src/llm_core.py:4358`
- `tests/test_harmony_tool_aliasing.py:56`
- `tests/test_harmony_tool_aliasing.py:57`
- `tests/test_harmony_tool_aliasing.py:59`
- `tests/test_harmony_tool_aliasing.py:65`

## `_scrub_openai_chat_tool_reasoning` — function, line 1505
- **called from:**
- `scripts/dump_agent_prompt.py:334`
- `src/llm_core.py:3553`
- `tests/test_llm_core_openai_reasoning_tools.py:18`
- `tests/test_llm_core_openai_reasoning_tools.py:31`
- `tests/test_llm_core_openai_reasoning_tools.py:43`
- `tests/test_llm_core_openai_reasoning_tools.py:55`
- `tests/test_llm_core_openai_reasoning_tools.py:67`

## `_apply_deepseek_v4_reasoning_defaults` — function, line 1515
- **called from:**
- `src/llm_core.py:2796`
- `src/llm_core.py:3272`
- `src/llm_core.py:3550`
- `tests/test_llm_core_openai_reasoning_tools.py:79`
- `tests/test_llm_core_openai_reasoning_tools.py:92`
- `tests/test_llm_core_openai_reasoning_tools.py:104`

## `_normalize_chatgpt_subscription_url` — function, line 1548
- **called from:**
- `scripts/dump_agent_prompt.py:305`
- `src/llm_core.py:3430`
- `src/llm_core.py:3501`

## `_message_content_as_text` — function, line 1555
- **called from:**
- `src/llm_core.py:1576`
- `src/llm_core.py:2165`
- `src/llm_core.py:2167`
- `src/llm_core.py:2188`
- `src/llm_core.py:2224`
- `src/llm_core.py:2463`
- `src/llm_core.py:2545`
- `src/llm_core.py:2547`

## `_chatgpt_subscription_instructions` — function, line 1574
- **called from:**
- `src/llm_core.py:1636`

## `_build_chatgpt_responses_payload` — function, line 1613
- **called from:**
- `scripts/dump_agent_prompt.py:306`
- `src/llm_core.py:3503`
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

## `_strip_chatgpt_native_tool_surfaces` — function, line 1657
- **called from:**
- `src/llm_core.py:1649`
- `tests/test_chatgpt_zero_native_tools.py:69`

## `_chatgpt_safe_error` — function, line 1662
- **called from:**
- `src/llm_core.py:3587`
- `src/llm_core.py:3673`

## `_format_chatgpt_subscription_error` — function, line 1672
- **called from:**
- `src/llm_core.py:3587`

## `_format_upstream_error` — function, line 1680
- **called from:**
- `src/llm_core.py:1677`
- `src/llm_core.py:3292`
- `src/llm_core.py:3708`
- `src/llm_core.py:3807`
- `src/llm_core.py:4015`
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

## `_uses_max_completion_tokens` — function, line 1724
- **called from:**
- `routes/email/email_pollers.py:1318`
- `routes/gallery/gallery_routes.py:3171`
- `routes/model_routes.py:787`
- `scripts/dump_agent_prompt.py:321`
- `src/llm_core.py:1991`
- `src/llm_core.py:2036`
- `src/llm_core.py:2791`
- `src/llm_core.py:3253`
- `src/llm_core.py:3520`
- `tests/test_provider_classification_token_params.py:26`
- `tests/test_provider_classification_token_params.py:34`

## `_restricts_temperature` — function, line 1740
- **called from:**
- `routes/gallery/gallery_routes.py:3185`
- `routes/model_routes.py:791`
- `src/llm_core.py:1764`
- `tests/test_llm_core_temperature_reasoning.py:20`
- `tests/test_llm_core_temperature_reasoning.py:29`

## `_moonshot_rejects_custom_temperature` — function, line 1754
- **called from:**
- `src/llm_core.py:1764`
- `tests/test_llm_core_temperature_moonshot.py:24`
- `tests/test_llm_core_temperature_moonshot.py:38`

## `_omit_temperature` — function, line 1762
- **called from:**
- `scripts/dump_agent_prompt.py:316`
- `src/llm_core.py:2788`
- `src/llm_core.py:3250`
- `src/llm_core.py:3515`

## `_anthropic_rejects_temperature` — function, line 1774
- **called from:**
- `src/llm_core.py:2245`
- `tests/test_llm_core_anthropic_temp_omit.py:42`
- `tests/test_llm_core_anthropic_temp_omit.py:71`
- `tests/test_llm_core_anthropic_temp_omit.py:78`

## `_disable_deepseek_v4_thinking` — function, line 1825
- **called from:**
- `scripts/dump_agent_prompt.py:331`
- `src/llm_core.py:2801`
- `src/llm_core.py:3264`
- `src/llm_core.py:3541`
- `tests/test_sanitize_promotes_metadata_thinking.py:75`
- `tests/test_sanitize_promotes_metadata_thinking.py:85`
- `tests/test_sanitize_promotes_metadata_thinking.py:94`
- `tests/test_thinking_toggle.py:132`
- `tests/test_thinking_toggle.py:142`

## `_thinking_setting_off` — function, line 1851
- **called from:**
- `src/llm_core.py:2749`
- `src/llm_core.py:3118`
- `src/llm_core.py:3480`
- `tests/test_thinking_toggle.py:46`
- `tests/test_thinking_toggle.py:54`
- `tests/test_thinking_toggle.py:65`

## `normalize_reasoning_override` — function, line 1880
- **called from:**
- `src/llm_core.py:1896`
- `tests/test_nim_reasoning_control.py:59`
- `tests/test_nim_reasoning_control.py:60`
- `tests/test_nim_reasoning_control.py:61`
- `tests/test_nim_reasoning_control.py:62`

## `set_request_reasoning` — function, line 1894
- **called from:**
- `routes/chat_routes.py:2430`
- `routes/chat_routes.py:2729`
- `tests/test_nim_reasoning_control.py:66`
- `tests/test_nim_reasoning_control.py:71`

## `_request_reasoning` — function, line 1899
- **called from:**
- `src/llm_core.py:1982`
- `src/llm_core.py:2748`
- `src/llm_core.py:3117`
- `src/llm_core.py:3479`
- `tests/test_nim_reasoning_control.py:68`

## `_nim_model_family` — function, line 1931
- **called from:**
- `src/llm_core.py:1953`

## `nim_reasoning_off_value` — function, line 1939
- **called from:**
- `routes/chat_routes.py:5727`
- `src/llm_core.py:2043`
- `tests/test_nim_reasoning_control.py:31`
- `tests/test_nim_reasoning_control.py:32`
- `tests/test_nim_reasoning_control.py:33`
- `tests/test_nim_reasoning_control.py:34`
- `tests/test_nim_reasoning_control.py:35`
- `tests/test_nim_reasoning_control.py:36`
- `tests/test_nim_reasoning_control.py:37`

## `nim_reasoning_levels` — function, line 1950
- **called from:**
- `routes/chat_routes.py:5726`
- `src/llm_core.py:1959`
- `tests/test_nim_reasoning_control.py:41`
- `tests/test_nim_reasoning_control.py:42`
- `tests/test_nim_reasoning_control.py:43`
- `tests/test_nim_reasoning_control.py:44`
- `tests/test_nim_reasoning_control.py:45`
- `tests/test_nim_reasoning_control.py:46`

## `_nim_clamp_level` — function, line 1956
- **called from:**
- `src/llm_core.py:2001`
- `tests/test_nim_reasoning_control.py:50`
- `tests/test_nim_reasoning_control.py:51`
- `tests/test_nim_reasoning_control.py:52`
- `tests/test_nim_reasoning_control.py:53`
- `tests/test_nim_reasoning_control.py:54`
- `tests/test_nim_reasoning_control.py:55`

## `_apply_request_reasoning_effort` — function, line 1971
- **called from:**
- `src/llm_core.py:2804`
- `src/llm_core.py:3267`
- `src/llm_core.py:3554`
- `tests/test_nim_reasoning_control.py:70`

## `_apply_thinking_off_openai_compat` — function, line 2008
- **called from:**
- `src/llm_core.py:2803`
- `src/llm_core.py:3266`
- `src/llm_core.py:3545`
- `tests/test_nim_reasoning_control.py:69`
- `tests/test_thinking_toggle.py:77`

## `_supports_thinking` — function, line 2055
- **called from:**
- `scripts/dump_agent_prompt.py:327`
- `scripts/dump_agent_prompt.py:329`
- `src/llm_core.py:1294`
- `src/llm_core.py:2799`
- `src/llm_core.py:3258`
- `src/llm_core.py:3262`
- `src/llm_core.py:3530`
- `src/llm_core.py:3537`
- `src/llm_core.py:3973`
- `tests/test_llm_core_thinking_models.py:22`
- `tests/test_llm_core_thinking_models.py:27`

## `_normalize_mistral_content` — function, line 2062
- **called from:**
- `src/llm_core.py:2824`
- `src/llm_core.py:3332`
- `src/llm_core.py:4232`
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

## `_convert_openai_content_to_anthropic` — function, line 2094
- **called from:**
- `src/llm_core.py:2172`
- `src/llm_core.py:2227`

## `_merge_adjacent_anthropic_messages` — function, line 2137
- **called from:**
- `src/llm_core.py:2231`

## `_build_anthropic_payload` — function, line 2157
- **called from:**
- `routes/model_routes.py:773`
- `scripts/dump_agent_prompt.py:297`
- `src/llm_core.py:2769`
- `src/llm_core.py:3227`
- `src/llm_core.py:3488`
- `tests/test_anthropic_payload_edges.py:7`
- `tests/test_anthropic_payload_edges.py:21`
- `tests/test_anthropic_payload_edges.py:38`
- `tests/test_approved_replay_message_shape.py:60`
- `tests/test_approved_replay_message_shape.py:94`
- `tests/test_llm_core_anthropic_cache.py:7`
- `tests/test_llm_core_anthropic_cache.py:41`
- `tests/test_llm_core_anthropic_temp_clamp.py:17`
- `tests/test_llm_core_anthropic_temp_omit.py:82`
- `tests/test_llm_core_sanitize_tool_calls.py:224`
- `tests/test_llm_core_system_msg_missing_content.py:28`
- `tests/test_llm_core_system_msg_missing_content.py:39`
- `tests/test_llm_core_system_msg_missing_content.py:50`
- `tests/test_llm_core_system_msg_missing_content.py:68`
- `tests/test_llm_core_system_msg_missing_content.py:88`
- `tests/test_llm_core_system_msg_missing_content.py:102`
- `tests/test_llm_core_temperature_anthropic.py:11`

## `_build_anthropic_headers` — function, line 2289
- **called from:**
- `routes/model_routes.py:772`
- `src/llm_core.py:2768`
- `src/llm_core.py:3226`
- `src/llm_core.py:3487`

## `_parse_anthropic_response` — function, line 2300
- **called from:**
- `src/llm_core.py:2816`
- `src/llm_core.py:3320`
- `tests/test_anthropic_response_parse.py:13`
- `tests/test_anthropic_response_parse.py:21`
- `tests/test_anthropic_response_parse.py:25`
- `tests/test_anthropic_response_parse.py:26`
- `tests/test_anthropic_response_parse.py:27`

## `_as_content_blocks` — function, line 2315
- **called from:**
- `src/llm_core.py:2506`
- `src/llm_core.py:2506`

## `_is_untrusted_context_content` — function, line 2329
- **called from:**
- `src/llm_core.py:2339`
- `src/llm_core.py:2495`

## `_sanitize_llm_messages` — function, line 2355
- **called from:**
- `scripts/dump_agent_prompt.py:280`
- `src/llm_core.py:2745`
- `src/llm_core.py:3121`
- `src/llm_core.py:3476`
- `tests/test_approved_replay_message_shape.py:59`
- `tests/test_approved_replay_message_shape.py:72`
- `tests/test_approved_replay_message_shape.py:95`
- `tests/test_llm_core_sanitize_tool_calls.py:53`
- `tests/test_llm_core_sanitize_tool_calls.py:82`
- `tests/test_llm_core_sanitize_tool_calls.py:115`
- `tests/test_llm_core_sanitize_tool_calls.py:132`
- `tests/test_llm_core_sanitize_tool_calls.py:163`
- `tests/test_llm_core_sanitize_tool_calls.py:191`
- `tests/test_llm_core_sanitize_tool_calls.py:219`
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
- `tests/test_temporal_grounding_stamps.py:106`
- `tests/test_temporal_grounding_stamps.py:127`
- `tests/test_temporal_grounding_stamps.py:177`

## `_is_dynamic_time_system_message` — function, line 2529
- **called from:**
- `src/llm_core.py:2164`
- `src/llm_core.py:2544`

## `_consolidate_system_messages_for_payload` — function, line 2538
- **called from:**
- `src/llm_core.py:2752`
- `src/llm_core.py:3124`
- `src/llm_core.py:3483`
- `tests/test_llm_core_system_msg_missing_content.py:81`
- `tests/test_user_time.py:211`

## `_normalize_anthropic_url` — function, line 2559
- **called from:**
- `routes/model_routes.py:770`
- `scripts/dump_agent_prompt.py:296`
- `src/llm_core.py:2767`
- `src/llm_core.py:3225`
- `src/llm_core.py:3426`
- `src/llm_core.py:3486`

## `_model_list_base` — function, line 2569
- **called from:**
- `src/llm_core.py:2608`
- `src/llm_core.py:2625`

## `_parse_model_cache` — function, line 2581
- **called from:**
- `src/llm_core.py:2627`
- `src/llm_core.py:2630`

## `_configured_cached_model_ids` — function, line 2601
- **called from:**
- `src/llm_core.py:2651`

## `list_model_ids` — function, line 2642
- **called from:**
- `routes/session_routes.py:627`
- `routes/session_routes.py:647`
- `routes/skills_routes.py:645`
- `services/skills/model_selection.py:56`
- `src/builtin_actions.py:2165`
- `src/llm_core.py:2700`
- `tests/test_llama_server_models_url.py:33`
- `tests/test_llm_core_ollama.py:124`
- `tests/test_lmstudio_models_url.py:133`
- `tests/test_lmstudio_models_url.py:156`
- `tests/test_lmstudio_models_url.py:174`
- `tests/test_model_routes.py:1997`

## `normalize_model_id` — function, line 2691
- **called from:**
- `routes/chat_helpers.py:1468`

## `_apply_explicit_nonstream_reasoning_effort` — function, line 2713
- **called from:**
- `src/llm_core.py:2805`
- `src/llm_core.py:3275`

## `llm_call` — function, line 2726
- **called from:**
- `src/chat_processor.py:445`
- `src/document_processor.py:524`
- `src/llm_core.py:2918`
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

## `_candidate_is_configured` — function, line 2837
- **called from:**
- `src/llm_core.py:2876`
- `src/llm_core.py:3012`
- `src/llm_core.py:5004`

## `_safe_route_descriptor` — function, line 2848
- **called from:**
- `src/llm_core.py:2884`

## `_dedupe_model_candidates_with_descriptors` — function, line 2868
- **called from:**
- `src/llm_core.py:2900`
- `src/llm_core.py:5007`

## `dedupe_model_candidates` — function, line 2888
- **called from:**
- `src/agent_loop.py:26883`
- `src/llm_core.py:2912`
- `src/llm_core.py:2957`
- `src/llm_core.py:3015`
- `tests/test_llm_core_fallback.py:1528`
- `tests/test_llm_core_fallback.py:1533`
- `tests/test_llm_core_fallback.py:1534`

## `llm_call_with_fallback` — function, line 2904
- **called from:**
- `routes/session_routes.py:1574`

## `_extract_finish_reason` — function, line 2927
- **called from:**
- `src/llm_core.py:3345`
- `tests/test_llm_core_reasoning_content_fallback.py:131`
- `tests/test_llm_core_reasoning_content_fallback.py:137`
- `tests/test_llm_core_reasoning_content_fallback.py:143`
- `tests/test_llm_core_reasoning_content_fallback.py:149`
- `tests/test_llm_core_reasoning_content_fallback.py:150`
- `tests/test_llm_core_reasoning_content_fallback.py:151`

## `llm_call_async_with_fallback` — function (async), line 2949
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

## `_nonstream_error_status` — function, line 2982
- **called from:**
- `src/llm_core.py:3055`
- `src/llm_core.py:5031`

## `llm_call_async_with_route_fallback` — function (async), line 2995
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

## `llm_call_async` — function (async), line 3069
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
- `routes/session_routes.py:857`
- `routes/task/task_routes.py:334`
- `routes/task/task_routes.py:1209`
- `routes/webhook/webhook_routes.py:381`
- `services/memory/memory_extractor.py:680`
- `services/memory/memory_extractor.py:937`
- `services/memory/memory_extractor.py:1028`
- `services/memory/skill_extractor.py:199`
- `src/agent_loop.py:17216`
- `src/agent_loop.py:28524`
- `src/agent_loop.py:30642`
- `src/agent_loop.py:32401`
- `src/agent_loop.py:37865`
- `src/agent_loop.py:38152`
- `src/agent_loop.py:38216`
- `src/agent_tools/model_interaction_tools.py:55`
- `src/agent_tools/model_interaction_tools.py:102`
- `src/agent_tools/session_tools.py:243`
- `src/ai_interaction.py:305`
- `src/background_tool_jobs.py:115`
- `src/context_compactor.py:683`
- `src/deep_research.py:631`
- `src/llm_core.py:2971`
- `src/llm_core.py:3034`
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

## `_stream_target_url` — function, line 3423
- **called from:**
- `src/llm_core.py:3440`

## `stream_llm` — function (async), line 3434
- **called from:**
- `routes/chat_routes.py:5792`
- `scripts/eval_qwen_tool_groups_stream.py:167`
- `src/email_reply_stream.py:28`
- `src/llm_core.py:3166`
- `src/llm_core.py:4629`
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

## `_stream_llm_inner` — function (async), line 3460
- **called from:**
- `src/llm_core.py:3442`
- `src/llm_core.py:4417`
- `tests/test_chatgpt_zero_native_tools.py:138`
- `tests/test_llm_core_fallback.py:80`
- `tests/test_llm_core_fallback.py:1307`

## `_emit_tool_calls` — function, line 3984
- **called from:**
- `src/llm_core.py:4053`
- `src/llm_core.py:4390`

## `_format_routed_content` — function, line 3991
- **called from:**
- `src/llm_core.py:4051`
- `src/llm_core.py:4266`
- `src/llm_core.py:4371`
- `src/llm_core.py:4376`
- `src/llm_core.py:4388`

## `_choice_has_meaningful_output` — function, line 4068
- **called from:**
- `src/llm_core.py:4108`

## `_meaningful` — function, line 4074
- **called from:**
- `src/llm_core.py:4092`

## `_stream_failure_message` — function, line 4449
- **called from:**
- `src/llm_core.py:3787`
- `src/llm_core.py:3964`
- `src/llm_core.py:4446`
- `tests/test_codeql_python_residual_security.py:121`

## `_summarize_stream_error` — function, line 4459
- **called from:**
- `src/llm_core.py:5049`
- `src/llm_core.py:5131`
- `src/llm_core.py:5177`
- `src/llm_core.py:5233`
- `tests/test_llm_core_fallback.py:1747`
- `tests/test_llm_core_fallback.py:1748`
- `tests/test_llm_core_fallback.py:1749`

## `_stream_error_status` — function, line 4477
- **called from:**
- `src/llm_core.py:4683`
- `src/llm_core.py:4732`
- `src/llm_core.py:4739`
- `src/llm_core.py:5112`

## `_stream_error_fallback_override` — function, line 4493
- **called from:**
- `src/llm_core.py:4733`
- `src/llm_core.py:5113`

## `_stream_error_text` — function, line 4509
- **called from:**
- `src/llm_core.py:4534`
- `src/llm_core.py:4580`
- `src/llm_core.py:4752`

## `_is_degenerate_stream_error` — function, line 4533
- **called from:**
- `src/llm_core.py:4641`

## `_debug_llm_request_shape` — function, line 4538
- **called from:**
- `src/llm_core.py:3565`

## `_native_tool_transport_rejected` — function, line 4577
- **called from:**
- `src/llm_core.py:4818`

## `_stream_candidate_with_context_recovery` — function (async), line 4596
- **called from:**
- `src/llm_core.py:5086`
- `tests/test_llm_core_fallback.py:1232`

## `_request_factory_error_chunk` — function, line 4878
- **called from:**
- `src/llm_core.py:5042`

## `_provider_stream_error_status` — function, line 4906
- **called from:**
- `src/llm_core.py:3306`
- `src/llm_core.py:3672`
- `src/llm_core.py:3720`
- `src/llm_core.py:3941`
- `src/llm_core.py:4128`
- `tests/test_llm_core_fallback.py:618`
- `tests/test_llm_core_fallback.py:629`
- `tests/test_llm_core_fallback.py:636`
- `tests/test_llm_core_fallback.py:645`
- `tests/test_llm_core_fallback.py:654`
- `tests/test_llm_core_fallback.py:800`

## `stream_llm_with_fallback` — function (async), line 4974
- **called from:**
- `routes/chat_routes.py:4533`
- `src/agent_loop.py:22794`
- `src/agent_loop.py:27698`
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
