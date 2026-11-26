# `src/preset_manager.py` — definitions & call sites

23 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `PresetManager` — class, line 10
- **called from:**
- `src/app_initializer.py:99`
- `tests/test_preset_atomic_save.py:26`
- `tests/test_preset_atomic_save.py:39`
- `tests/test_preset_atomic_save.py:42`
- `tests/test_preset_atomic_save.py:47`
- `tests/test_preset_fill_missing_defaults.py:33`
- `tests/test_preset_fill_missing_defaults.py:63`
- `tests/test_preset_fill_missing_defaults.py:76`
- `tests/test_preset_prompt_file.py:41`
- `tests/test_preset_prompt_file.py:176`
- `tests/test_preset_prompt_file.py:250`
- `tests/test_preset_store_shape.py:9`
- `tests/test_review_regressions.py:264`
- `tests/test_review_regressions.py:280`
- `tests/test_review_regressions.py:286`
- `tests/test_review_regressions.py:310`

## `PresetManager.__init__` — method, line 94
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

## `PresetManager.load` — method, line 100
- **called from:**
- `app.py:1355`
- `app.py:1410`
- `companion/pairing.py:168`
- `core/auth.py:136`
- `core/auth.py:159`
- `core/database.py:1718`
- `core/database.py:1776`
- `core/database.py:1794`
- `routes/backup_routes.py:26`
- `routes/backup_routes.py:32`
- `routes/email/email_routes.py:4999`
- `routes/mcp/mcp_routes.py:471`
- `routes/mcp/mcp_routes.py:587`
- `routes/memory/memory_routes.py:89`
- `routes/memory/memory_routes.py:121`
- `routes/memory/memory_routes.py:152`
- `routes/memory/memory_routes.py:158`
- `routes/memory/memory_routes.py:174`
- `routes/memory/memory_routes.py:217`
- `routes/memory/memory_routes.py:527`
- `routes/prefs_routes.py:20`
- `routes/session_routes.py:89`
- `routes/skills_routes.py:318`
- `routes/skills_routes.py:338`
- `routes/skills_routes.py:566`
- `routes/skills_routes.py:577`
- `routes/skills_routes.py:612`
- `routes/skills_routes.py:667`
- `routes/skills_routes.py:721`
- `routes/skills_routes.py:784`
- `routes/skills_routes.py:831`
- `routes/skills_routes.py:854`
- `routes/skills_routes.py:871`
- `scripts/add_hwfit_models.py:243`
- `scripts/add_hwfit_models.py:445`
- `scripts/agent_migration_manifest.py:73`
- `scripts/analyze_odysseus_eval_targets.py:14`
- `scripts/audit_c5_benchmark_evidence.py:1377`
- `scripts/backfill_model_release_dates.py:70`
- `scripts/claim_ownerless.py:53`
- `scripts/dump_agent_prompt.py:388`
- `scripts/dump_agent_prompt.py:421`
- `scripts/import_from_vllm_recipes.py:262`
- `scripts/migrate_faiss_to_chroma.py:32`
- `scripts/pr_blocker_audit.py:157`
- `scripts/summarize_odysseus_eval_delta.py:57`
- `services/hwfit/hf_discovery.py:304`
- `services/hwfit/hf_discovery.py:326`
- `services/hwfit/models.py:273`
- `services/memory/memory_extractor.py:58`
- `services/memory/memory_extractor.py:96`
- `services/memory/memory_extractor.py:994`
- `services/memory/skill_extractor.py:263`
- `services/memory/skills.py:114`
- `services/memory/skills.py:309`
- `services/memory/skills.py:705`
- `services/search/analytics.py:75`
- `services/search/content.py:307`
- `services/search/core.py:869`
- `services/skills/audit_workflow.py:62`
- … +135 more (grep the name in repo)

## `PresetManager._migrate_to_dirs` — method, line 159
- **called from:**
- `src/preset_manager.py:153`
- `src/preset_manager.py:663`

## `PresetManager.save` — method, line 233
- **called from:**
- `companion/pairing.py:224`
- `mcp_servers/memory_server.py:187`
- `mcp_servers/memory_server.py:215`
- `mcp_servers/memory_server.py:243`
- `routes/auth_routes.py:285`
- `routes/backup_routes.py:107`
- `routes/backup_routes.py:191`
- `routes/gallery/gallery_routes.py:346`
- `routes/gallery/gallery_routes.py:378`
- `routes/gallery/gallery_routes.py:380`
- `routes/gallery/gallery_routes.py:394`
- `routes/gallery/gallery_routes.py:1054`
- `routes/gallery/gallery_routes.py:1866`
- `routes/gallery/gallery_routes.py:1869`
- `routes/gallery/gallery_routes.py:1914`
- `routes/gallery/gallery_routes.py:1986`
- `routes/gallery/gallery_routes.py:2515`
- `routes/gallery/gallery_routes.py:2566`
- `routes/gallery/gallery_routes.py:2616`
- `routes/gallery/gallery_routes.py:2925`
- `routes/gallery/gallery_routes.py:2976`
- `routes/gallery/gallery_routes.py:2990`
- `routes/memory/memory_routes.py:137`
- `routes/memory/memory_routes.py:518`
- `routes/memory/memory_routes.py:547`
- `routes/memory/memory_routes.py:569`
- `routes/upload_routes.py:524`
- `scripts/diffusion_server.py:253`
- `scripts/diffusion_server.py:1075`
- `scripts/diffusion_server.py:1170`
- `scripts/diffusion_server.py:1181`
- `scripts/diffusion_server.py:1407`
- `scripts/diffusion_server.py:1454`
- `scripts/mlx_image_server.py:181`
- `scripts/mlx_image_server.py:200`
- `scripts/mlx_image_server.py:318`
- `scripts/odysseus_domain_audit.py:343`
- `scripts/odysseus_domain_audit.py:371`
- `services/memory/memory_extractor.py:856`
- `services/memory/memory_extractor.py:1140`
- `services/memory/service.py:123`
- `src/agent_tools/editor_tools.py:307`
- `src/agent_tools/editor_tools.py:569`
- `src/agent_tools/media_tools.py:396`
- `src/agent_tools/media_tools.py:495`
- `src/agent_tools/media_tools.py:881`
- `src/agent_tools/media_tools.py:1004`
- `src/agent_tools/media_tools.py:1526`
- `src/agent_tools/media_tools.py:1537`
- `src/agent_tools/media_tools.py:1738`
- `src/agent_tools/media_tools.py:1847`
- `src/ai_interaction.py:450`
- `src/ai_interaction.py:491`
- `src/ai_interaction.py:525`
- `src/builtin_actions.py:858`
- `src/caldav_writeback.py:156`
- `src/chat_handler.py:368`
- `src/clean_agent_preview.py:5463`
- `src/document_processor.py:152`
- `src/document_processor.py:491`
- … +187 more (grep the name in repo)

## `PresetManager._abs_persona_dir` — method, line 248
- **called from:**
- `src/preset_manager.py:189`
- `src/preset_manager.py:304`
- `src/preset_manager.py:324`
- `src/preset_manager.py:417`
- `src/preset_manager.py:491`
- `src/preset_manager.py:553`
- `src/preset_manager.py:594`
- `src/preset_manager.py:645`
- `tests/test_preset_prompt_file.py:346`
- `tests/test_preset_prompt_file.py:347`

## `PresetManager._read_text_file` — method, line 265
- decorator: `staticmethod`
- **called from:**
- `src/preset_manager.py:275`
- `src/preset_manager.py:306`
- `src/preset_manager.py:329`

## `PresetManager._read_persona_config` — method, line 273
- **called from:**
- `src/preset_manager.py:326`
- `src/preset_manager.py:648`

## `PresetManager._resolve_prompt_text` — method, line 285
- **called from:**
- `src/preset_manager.py:334`

## `PresetManager._hydrated` — method, line 313
- **called from:**
- `src/preset_manager.py:370`
- `src/preset_manager.py:469`
- `src/preset_manager.py:473`

## `PresetManager._write_prompt_path` — method, line 338
- decorator: `staticmethod`
- **called from:**
- `src/preset_manager.py:202`
- `src/preset_manager.py:207`
- `src/preset_manager.py:211`
- `src/preset_manager.py:365`
- `src/preset_manager.py:433`
- `src/preset_manager.py:438`
- `src/preset_manager.py:444`
- `src/preset_manager.py:449`
- `src/preset_manager.py:499`
- `src/preset_manager.py:505`
- `src/preset_manager.py:512`
- `src/preset_manager.py:518`
- `src/preset_manager.py:598`

## `PresetManager.write_prompt_file` — method, line 351
- **called from:**
- `tests/test_preset_prompt_file.py:135`
- `tests/test_preset_prompt_file.py:141`

## `PresetManager.get` — method, line 367
- **called from:**
- `app.py:420`
- `app.py:444`
- `app.py:450`
- `app.py:477`
- `app.py:489`
- `app.py:531`
- `app.py:640`
- `app.py:573`
- `app.py:693`
- `app.py:996`
- `app.py:1008`
- `app.py:1012`
- `app.py:1020`
- `app.py:1024`
- `app.py:1028`
- `app.py:1032`
- `app.py:1036`
- `app.py:1040`
- `app.py:1044`
- `app.py:1049`
- `app.py:1055`
- `app.py:1065`
- `app.py:1074`
- `app.py:1086`
- `app.py:1087`
- `app.py:1088`
- `app.py:1088`
- `app.py:1090`
- `app.py:1090`
- `app.py:1094`
- `app.py:1115`
- `app.py:1106`
- `app.py:1117`
- `app.py:1290`
- `app.py:1293`
- `app.py:1293`
- `app.py:1294`
- `app.py:1295`
- `app.py:1300`
- `app.py:1300`
- `app.py:1321`
- `app.py:1355`
- `app.py:1369`
- `app.py:1410`
- `app.py:1413`
- `app.py:1428`
- `companion/pairing.py:116`
- `companion/pairing.py:126`
- `companion/pairing.py:173`
- `companion/pairing.py:177`
- `companion/routes.py:85`
- `companion/routes.py:97`
- `companion/routes.py:109`
- `companion/routes.py:168`
- `companion/routes.py:222`
- `core/auth.py:161`
- `core/auth.py:182`
- `core/auth.py:205`
- `core/auth.py:232`
- `core/auth.py:244`
- … +17024 more (grep the name in repo)

## `PresetManager.update_custom` — method, line 372
- **called from:**
- `routes/preset_routes.py:40`
- `tests/test_preset_atomic_save.py:66`
- `tests/test_preset_atomic_save.py:69`
- `tests/test_preset_atomic_save.py:77`
- `tests/test_preset_prompt_file.py:108`
- `tests/test_preset_prompt_file.py:124`
- `tests/test_preset_prompt_file.py:331`
- `tests/test_review_regressions.py:266`

## `PresetManager.get_all` — method, line 467
- **called from:**
- `routes/backup_routes.py:29`
- `routes/backup_routes.py:185`
- `routes/preset_routes.py:35`
- `src/app_initializer.py:165`
- `tests/test_memory_imports.py:35`
- `tests/test_memory_imports.py:43`
- `tests/test_preset_prompt_file.py:70`
- `tests/test_preset_prompt_file.py:94`

## `PresetManager.get_user_templates` — method, line 471
- **called from:**
- `routes/preset_routes.py:62`
- `src/preset_manager.py:400`
- `src/preset_manager.py:576`
- `tests/test_preset_prompt_file.py:166`
- `tests/test_preset_prompt_file.py:281`

## `PresetManager.save_user_template` — method, line 475
- **called from:**
- `routes/preset_routes.py:69`
- `tests/test_preset_prompt_file.py:149`
- `tests/test_preset_prompt_file.py:319`

## `PresetManager.delete_user_template` — method, line 539
- **called from:**
- `routes/preset_routes.py:76`
- `tests/test_preset_prompt_file.py:321`

## `PresetManager.update_persona_memory` — method, line 559
- **called from:**
- `routes/chat_helpers.py:2132`
- `services/memory/memory_extractor.py:966`
- `tests/test_preset_atomic_save.py:73`
- `tests/test_preset_prompt_file.py:306`
- `tests/test_preset_prompt_file.py:311`

## `PresetManager._store_persona_memory` — method, line 585
- **called from:**
- `src/preset_manager.py:573`
- `src/preset_manager.py:578`

## `PresetManager.resync` — method, line 617
- **called from:**
- `routes/backup_routes.py:194`
- `tests/test_preset_prompt_file.py:335`

## `PresetManager.get_group_presets` — method, line 666
- **called from:**
- `routes/preset_routes.py:125`

## `PresetManager.save_group_presets` — method, line 670
- **called from:**
- `routes/preset_routes.py:131`
