# `src/model_context.py` — definitions & call sites

16 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_in_tailscale_range` — function, line 33
- **called from:**
- `src/model_context.py:99`

## `_is_private_ip_literal` — function, line 40
- **called from:**
- `src/model_context.py:99`

## `_normalize_base_for_compare` — function, line 48
- **called from:**
- `src/model_context.py:58`
- `src/model_context.py:69`

## `_configured_endpoint_kind` — function, line 56
- **called from:**
- `src/model_context.py:92`
- `src/model_context.py:315`
- `src/model_context.py:472`

## `is_local_endpoint` — function, line 90
- **called from:**
- `src/agent_loop.py:15640`
- `src/agent_loop.py:24972`
- `src/agent_runtime/context_resolution.py:430`
- `src/llm_core.py:35`
- `src/llm_core.py:121`
- `src/llm_core.py:1196`
- `src/llm_core.py:1237`
- `src/llm_core.py:1285`
- `src/llm_core.py:1323`
- `src/llm_core.py:1334`
- `src/model_context.py:316`
- `src/model_context.py:492`
- `src/model_context.py:551`
- `src/model_pricing.py:165`
- `tests/test_cost_tracking.py:59`
- `tests/test_cost_tracking.py:70`
- `tests/test_model_context.py:59`
- `tests/test_model_context.py:62`
- `tests/test_model_context.py:65`
- `tests/test_model_context.py:68`
- `tests/test_model_context.py:76`
- `tests/test_model_context.py:80`
- `tests/test_model_context.py:92`
- `tests/test_model_context.py:95`
- `tests/test_model_context.py:98`
- `tests/test_model_context.py:101`
- `tests/test_model_context.py:104`

## `_context_length_override` — function, line 282
- **called from:**
- `src/model_context.py:311`

## `_get_context_length_cached` — function, line 306
- **called from:**
- `src/model_context.py:342`
- `src/model_context.py:351`

## `get_context_length` — function, line 335
- **called from:**
- `routes/chat_helpers.py:1562`
- `routes/history/history_routes.py:1212`
- `routes/history/history_routes.py:1502`
- `routes/session_routes.py:1743`
- `scripts/dump_agent_prompt.py:303`
- `src/context_compactor.py:656`
- `src/context_compactor.py:1098`
- `src/llm_core.py:3110`
- `src/llm_core.py:5048`
- `tests/test_budget_auto_sentinel.py:82`
- `tests/test_context_cache_per_endpoint.py:24`
- `tests/test_context_cache_per_endpoint.py:26`
- `tests/test_context_cache_per_endpoint.py:32`
- `tests/test_context_cache_per_endpoint.py:33`
- `tests/test_context_cache_per_endpoint.py:38`
- `tests/test_context_cache_per_endpoint.py:39`
- `tests/test_model_context.py:237`
- `tests/test_model_context.py:238`
- `tests/test_model_context.py:256`
- `tests/test_model_context.py:257`
- `tests/test_model_context.py:284`
- `tests/test_model_context.py:303`
- `tests/test_model_context.py:305`
- `tests/test_model_context.py:319`
- `tests/test_model_context.py:331`

## `get_context_length_known` — function, line 345
- **called from:**
- `src/llm_core.py:2746`
- `src/llm_core.py:3207`
- `src/llm_core.py:3468`
- `src/model_context.py:365`
- `tests/test_budget_auto_sentinel.py:74`
- `tests/test_budget_auto_sentinel.py:77`

## `budget_context_for_model` — function, line 354
- **called from:**
- `src/agent_loop.py:24579`
- `tests/test_budget_auto_sentinel.py:93`
- `tests/test_budget_auto_sentinel.py:96`
- `tests/test_budget_auto_sentinel.py:99`
- `tests/test_budget_auto_sentinel.py:102`
- `tests/test_budget_auto_sentinel.py:110`

## `_lookup_known` — function, line 371
- **called from:**
- `src/agent_runtime/context_resolution.py:491`
- `src/model_context.py:470`
- `tests/test_model_context.py:170`
- `tests/test_model_context.py:173`
- `tests/test_model_context.py:176`
- `tests/test_model_context.py:179`
- `tests/test_model_context.py:182`
- `tests/test_model_context.py:185`
- `tests/test_model_context.py:189`
- `tests/test_model_context.py:194`
- `tests/test_model_context.py:199`
- `tests/test_model_context.py:202`
- `tests/test_model_context.py:205`
- `tests/test_model_context.py:208`

## `_model_ctx_from_entry` — function, line 390
- **called from:**
- `src/agent_runtime/context_resolution.py:381`
- `src/model_context.py:448`
- `src/model_context.py:543`

## `_proxy_catalog_context` — function, line 425
- **called from:**
- `src/model_context.py:485`

## `_query_context_length` — function, line 467
- **called from:**
- `src/model_context.py:325`
- `tests/test_llama_server_models_url.py:54`
- `tests/test_llama_server_models_url.py:79`

## `estimate_text_tokens` — function, line 568
- **called from:**
- `src/context_compactor.py:791`
- `src/context_compactor.py:804`
- `src/context_compactor.py:815`
- `src/context_compactor.py:825`
- `src/context_compactor.py:860`
- `src/model_context.py:602`
- `src/model_context.py:606`
- `src/model_context.py:622`
- `src/model_context.py:635`
- `src/model_context.py:639`

## `estimate_tokens` — function, line 585
- **called from:**
- `routes/chat_helpers.py:1571`
- `routes/chat_helpers.py:1575`
- `routes/chat_routes.py:1418`
- `routes/chat_routes.py:1419`
- `routes/chat_routes.py:4660`
- `routes/chat_routes.py:4709`
- `routes/chat_routes.py:4798`
- `routes/history/history_routes.py:1211`
- `routes/history/history_routes.py:1501`
- `routes/history/history_routes.py:1626`
- `scripts/dump_agent_prompt.py:261`
- `scripts/dump_agent_prompt.py:458`
- `scripts/dump_agent_prompt.py:528`
- `src/agent_loop.py:16614`
- `src/agent_loop.py:22085`
- `src/agent_loop.py:22175`
- `src/agent_loop.py:22299`
- `src/agent_loop.py:22335`
- `src/agent_loop.py:22510`
- `src/agent_loop.py:22746`
- `src/agent_loop.py:22960`
- `src/agent_loop.py:22976`
- `src/agent_loop.py:24604`
- `src/agent_loop.py:24694`
- `src/agent_loop.py:25349`
- `src/agent_loop.py:26829`
- `src/agent_loop.py:27109`
- `src/agent_loop.py:27654`
- `src/agent_loop.py:28539`
- `src/agent_loop.py:30671`
- `src/agent_loop.py:32422`
- `src/agent_loop.py:38571`
- `src/context_compactor.py:659`
- `src/context_compactor.py:853`
- `src/context_compactor.py:910`
- `src/context_compactor.py:930`
- `src/context_compactor.py:966`
- `src/context_compactor.py:971`
- `src/context_compactor.py:985`
- `src/context_compactor.py:1031`
- `src/context_compactor.py:1035`
- `src/context_compactor.py:1043`
- `src/context_compactor.py:1046`
- `src/context_compactor.py:1056`
- `src/context_compactor.py:1062`
- `src/context_compactor.py:1066`
- `src/context_compactor.py:1099`
- `src/context_compactor.py:1133`
- `src/context_compactor.py:1226`
- `src/generation_budget.py:118`
- `tests/test_compact_truncate_tool_call_args.py:45`
- `tests/test_compact_truncate_tool_call_args.py:45`
- `tests/test_context_compactor.py:102`
- `tests/test_context_compactor.py:128`
- `tests/test_context_compactor.py:807`
- `tests/test_context_resolution.py:480`
- `tests/test_estimate_tokens_tool_calls.py:23`
- `tests/test_estimate_tokens_tool_calls.py:31`
- `tests/test_estimate_tokens_tool_calls.py:41`
- `tests/test_estimate_tokens_tool_calls.py:46`
- … +11 more (grep the name in repo)
