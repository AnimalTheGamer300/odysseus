# `scripts/audit_c5_benchmark_evidence.py` — definitions & call sites

20 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_valid_sha256` — function, line 85
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:556`

## `_is_safe_relative_path` — function, line 95
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:132`
- `scripts/audit_c5_benchmark_evidence.py:138`
- `scripts/audit_c5_benchmark_evidence.py:266`
- `scripts/audit_c5_benchmark_evidence.py:405`
- `scripts/audit_c5_benchmark_evidence.py:521`
- `scripts/audit_c5_benchmark_evidence.py:822`
- `scripts/audit_c5_benchmark_evidence.py:1096`
- `tests/test_audit_c5_benchmark_evidence.py:2466`
- `tests/test_audit_c5_benchmark_evidence.py:2467`
- `tests/test_audit_c5_benchmark_evidence.py:2468`
- `tests/test_audit_c5_benchmark_evidence.py:2469`
- `tests/test_audit_c5_benchmark_evidence.py:2470`
- `tests/test_audit_c5_benchmark_evidence.py:2471`
- `tests/test_audit_c5_benchmark_evidence.py:2472`
- `tests/test_audit_c5_benchmark_evidence.py:2481`

## `_normalize_relative_path` — function, line 126
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:408`
- `scripts/audit_c5_benchmark_evidence.py:577`
- `scripts/audit_c5_benchmark_evidence.py:826`
- `scripts/audit_c5_benchmark_evidence.py:867`
- `scripts/audit_c5_benchmark_evidence.py:944`
- `scripts/audit_c5_benchmark_evidence.py:1018`
- `tests/test_audit_c5_benchmark_evidence.py:2475`
- `tests/test_audit_c5_benchmark_evidence.py:2476`
- `tests/test_audit_c5_benchmark_evidence.py:2477`
- `tests/test_audit_c5_benchmark_evidence.py:2478`
- `tests/test_audit_c5_benchmark_evidence.py:2482`

## `_open_dir_securely` — function, line 147
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:270`

## `_open_or_create_dir_securely` — function, line 194
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:1216`

## `ArtifactOpenResult` — class, line 251
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:340`

## `_open_and_hash_artifact` — function, line 256
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:574`
- `tests/test_audit_c5_benchmark_evidence.py:1719`
- `tests/test_audit_c5_benchmark_evidence.py:2446`
- `tests/test_audit_c5_benchmark_evidence.py:2486`

## `_validate_expected_sets_structure` — function, line 357
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:458`
- `scripts/audit_c5_benchmark_evidence.py:1388`

## `_validate_manifest` — function, line 442
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:1344`

## `_audit_artifact` — function, line 466
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:1357`

## `_build_prereqs` — function, line 674
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:1398`
- `tests/test_audit_c5_benchmark_evidence.py:1390`
- `tests/test_audit_c5_benchmark_evidence.py:1411`
- `tests/test_audit_c5_benchmark_evidence.py:1439`

## `_collect_protected_targets` — function, line 1067
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:1158`
- `scripts/audit_c5_benchmark_evidence.py:1599`
- `tests/test_audit_c5_benchmark_evidence.py:1121`
- `tests/test_audit_c5_benchmark_evidence.py:1614`

## `_validate_output_destinations` — function, line 1129
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:1571`

## `_publish_file_securely` — function, line 1194
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:1608`
- `scripts/audit_c5_benchmark_evidence.py:1617`
- `tests/test_audit_c5_benchmark_evidence.py:1132`
- `tests/test_audit_c5_benchmark_evidence.py:1627`

## `audit` — function, line 1287
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:1560`
- `scripts/ref_parity_audit.py:562`
- `src/agent_loop.py:21699`
- `src/agent_loop.py:21743`
- `src/clean_agent_preview.py:6013`
- `src/clean_agent_preview.py:7158`
- `src/clean_agent_preview.py:7450`
- `src/clean_agent_preview.py:7837`
- `src/turn_contract.py:6421`
- `tests/test_audit_c5_benchmark_evidence.py:67`
- `tests/test_audit_c5_benchmark_evidence.py:183`
- `tests/test_audit_c5_benchmark_evidence.py:204`
- `tests/test_audit_c5_benchmark_evidence.py:212`
- `tests/test_audit_c5_benchmark_evidence.py:300`
- `tests/test_audit_c5_benchmark_evidence.py:301`
- `tests/test_audit_c5_benchmark_evidence.py:1191`
- `tests/test_audit_c5_benchmark_evidence.py:1222`
- `tests/test_audit_c5_benchmark_evidence.py:1239`
- `tests/test_audit_c5_benchmark_evidence.py:1243`
- `tests/test_audit_c5_benchmark_evidence.py:1366`
- `tests/test_audit_c5_benchmark_evidence.py:1385`
- `tests/test_audit_c5_benchmark_evidence.py:1406`
- `tests/test_audit_c5_benchmark_evidence.py:1433`
- `tests/test_audit_c5_benchmark_evidence.py:1460`
- `tests/test_audit_c5_benchmark_evidence.py:1475`
- `tests/test_audit_c5_benchmark_evidence.py:1491`
- `tests/test_audit_c5_benchmark_evidence.py:1741`
- `tests/test_audit_c5_benchmark_evidence.py:1757`
- `tests/test_audit_c5_benchmark_evidence.py:1772`
- `tests/test_audit_c5_benchmark_evidence.py:1787`
- `tests/test_audit_c5_benchmark_evidence.py:1802`
- `tests/test_audit_c5_benchmark_evidence.py:1817`
- `tests/test_audit_c5_benchmark_evidence.py:1832`
- `tests/test_audit_c5_benchmark_evidence.py:1847`
- `tests/test_audit_c5_benchmark_evidence.py:1862`
- `tests/test_audit_c5_benchmark_evidence.py:1877`
- `tests/test_audit_c5_benchmark_evidence.py:1897`
- `tests/test_audit_c5_benchmark_evidence.py:1912`
- `tests/test_audit_c5_benchmark_evidence.py:1927`
- `tests/test_audit_c5_benchmark_evidence.py:1952`
- `tests/test_audit_c5_benchmark_evidence.py:1978`
- `tests/test_audit_c5_benchmark_evidence.py:2012`
- `tests/test_audit_c5_benchmark_evidence.py:2041`
- `tests/test_audit_c5_benchmark_evidence.py:2071`
- `tests/test_audit_c5_benchmark_evidence.py:2093`
- `tests/test_audit_c5_benchmark_evidence.py:2117`
- `tests/test_audit_c5_benchmark_evidence.py:2180`
- `tests/test_audit_c5_benchmark_evidence.py:2214`
- `tests/test_audit_c5_benchmark_evidence.py:2273`
- `tests/test_audit_c5_benchmark_evidence.py:2297`
- `tests/test_audit_c5_benchmark_evidence.py:2325`
- `tests/test_audit_c5_benchmark_evidence.py:2342`
- `tests/test_audit_c5_benchmark_evidence.py:2358`
- `tests/test_audit_c5_benchmark_evidence.py:2371`
- `tests/test_audit_c5_benchmark_evidence.py:2388`
- `tests/test_audit_c5_benchmark_evidence.py:2415`
- `tests/test_audit_c5_benchmark_evidence.py:2435`
- `tests/test_audit_c5_benchmark_evidence.py:2556`
- `tests/test_audit_c5_benchmark_evidence.py:2640`
- `tests/test_audit_c5_benchmark_evidence.py:2728`
- … +20 more (grep the name in repo)

## `_markdown_display_value` — function, line 1416
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:1442`
- `tests/test_audit_c5_benchmark_evidence.py:2692`
- `tests/test_audit_c5_benchmark_evidence.py:2744`
- `tests/test_audit_c5_benchmark_evidence.py:2806`

## `_markdown_code` — function, line 1440
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:1459`
- `scripts/audit_c5_benchmark_evidence.py:1466`
- `scripts/audit_c5_benchmark_evidence.py:1470`
- `scripts/audit_c5_benchmark_evidence.py:1500`
- `tests/test_audit_c5_benchmark_evidence.py:2652`
- `tests/test_audit_c5_benchmark_evidence.py:2654`
- `tests/test_audit_c5_benchmark_evidence.py:2697`
- `tests/test_audit_c5_benchmark_evidence.py:2715`
- `tests/test_audit_c5_benchmark_evidence.py:2737`
- `tests/test_audit_c5_benchmark_evidence.py:2813`
- `tests/test_audit_c5_benchmark_evidence.py:2818`
- `tests/test_audit_c5_benchmark_evidence.py:2824`
- `tests/test_audit_c5_benchmark_evidence.py:2825`
- `tests/test_audit_c5_benchmark_evidence.py:2829`
- `tests/test_audit_c5_benchmark_evidence.py:2830`
- `tests/test_audit_c5_benchmark_evidence.py:2831`
- `tests/test_audit_c5_benchmark_evidence.py:2838`
- `tests/test_audit_c5_benchmark_evidence.py:2839`
- `tests/test_audit_c5_benchmark_evidence.py:2841`
- `tests/test_audit_c5_benchmark_evidence.py:2904`
- `tests/test_audit_c5_benchmark_evidence.py:2923`

## `_markdown_text` — function, line 1458
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:1489`
- `scripts/audit_c5_benchmark_evidence.py:1505`
- `scripts/audit_c5_benchmark_evidence.py:1521`
- `tests/test_audit_c5_benchmark_evidence.py:2812`
- `tests/test_audit_c5_benchmark_evidence.py:2840`
- `tests/test_audit_c5_benchmark_evidence.py:2842`

## `_markdown_summary` — function, line 1462
- **called from:**
- `scripts/audit_c5_benchmark_evidence.py:1596`
- `tests/test_audit_c5_benchmark_evidence.py:2642`
- `tests/test_audit_c5_benchmark_evidence.py:2666`
- `tests/test_audit_c5_benchmark_evidence.py:2730`
- `tests/test_audit_c5_benchmark_evidence.py:2837`
- `tests/test_audit_c5_benchmark_evidence.py:2932`
- `tests/test_audit_c5_benchmark_evidence.py:2935`
- `tests/test_audit_c5_benchmark_evidence.py:3001`
- `tests/test_audit_c5_benchmark_evidence.py:3006`

## `main` — function, line 1531
- **called from:**
- `integrations/claude/skills/odysseus/scripts/odysseus_api.py:218`
- `integrations/codex/scripts/odysseus_api.py:218`
- `scripts/add_hwfit_models.py:512`
- `scripts/agent_migration_manifest.py:635`
- `scripts/analyze_odysseus_eval_targets.py:180`
- `scripts/assemble_sft_clean_corpus.py:74`
- `scripts/audit_c5_benchmark_evidence.py:1637`
- `scripts/audit_email_sft_with_deepseek.py:323`
- `scripts/audit_historical_tool_routing.py:121`
- `scripts/audit_sft_corpus_with_deepseek.py:344`
- `scripts/audit_typo_tool_routing.py:99`
- `scripts/backfill_model_release_dates.py:136`
- `scripts/build_frontend.py:148`
- `scripts/build_historical_harness_queue.py:333`
- `scripts/build_odysseus_everyday_deepseek_heldout_cases.py:274`
- `scripts/build_odysseus_everyday_deepseek_heldout_v3_cases.py:353`
- `scripts/build_odysseus_realistic_web_synthesis_rows.py:361`
- `scripts/build_odysseus_search_teacher_edited_rows.py:267`
- `scripts/build_odysseus_sft_repair_manifest.py:230`
- `scripts/build_odysseus_tool_efficiency_sft_slice.py:447`
- `scripts/build_odysseus_v54_live_gap_teacher_sft.py:557`
- `scripts/build_odysseus_v55_web_synthesis_teacher_sft.py:519`
- `scripts/build_odysseus_v56_broad_web_teacher_sft.py:551`
- `scripts/build_odysseus_v61_app_route_web_rows.py:394`
- `scripts/build_odysseus_v62_teacher_trace_web_rows.py:288`
- `scripts/build_odysseus_web_teacher_sft.py:500`
- `scripts/build_odysseus_web_v53_repair_sft.py:483`
- `scripts/build_sft_environment_inventories.py:97`
- `scripts/build_sft_expansion_manifest.py:161`
- `scripts/build_sft_expansion_splits.py:110`
- `scripts/build_v66_calendar_heldout_cases.py:113`
- `scripts/check_brotli.py:122`
- `scripts/check_ca_trust.py:180`
- `scripts/claim_ownerless.py:106`
- `scripts/cook_sft_alex_conversations.py:298`
- `scripts/css_snapshot.py:295`
- `scripts/curate_public_search_seed_cases.py:324`
- `scripts/curate_sft_trace_run.py:178`
- `scripts/demo_email/seed_demo_emails.py:394`
- `scripts/dump_agent_prompt.py:545`
- `scripts/eval_ajax_basic_tools.py:71`
- `scripts/eval_exact_file_routing.py:202`
- `scripts/eval_followup_domain_continuity.py:209`
- `scripts/eval_odysseus_app_route_smoke.py:400`
- `scripts/eval_odysseus_contextual_tool_use.py:944`
- `scripts/eval_odysseus_crud.py:925`
- `scripts/eval_odysseus_everyday_live_hard.py:590`
- `scripts/eval_odysseus_live_hard_direct.py:261`
- `scripts/eval_odysseus_live_hard_examples.py:468`
- `scripts/eval_odysseus_tool_use.py:1490`
- `scripts/eval_qwen35_document_shape_direct.py:303`
- `scripts/eval_qwen35_implicit_memory.py:279`
- `scripts/eval_qwen35_tool_router_extended.py:571`
- `scripts/filter_sft_seed_hygiene.py:90`
- `scripts/generate_env_reference.py:1270`
- `scripts/generate_sft_environment_expansion.py:399`
- `scripts/generate_sft_flow_variants_with_kimi.py:211`
- `scripts/hf_download.py:182`
- `scripts/import_from_vllm_recipes.py:348`
- `scripts/index_documents.py:117`
- … +139 more (grep the name in repo)
