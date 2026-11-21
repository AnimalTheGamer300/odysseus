# `src/tool_capabilities.py` — definitions & call sites

25 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `ToolEffect` — class, line 23
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `ResultIntegrity` — class, line 39
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `ToolCapabilities` — class, line 46
- decorator: `dataclass(frozen=True)`
- **called from:**
- `src/tool_capabilities.py:56`
- `src/tool_capabilities.py:316`
- `src/tool_capabilities.py:697`
- `src/tool_capabilities.py:731`
- `src/tool_capabilities.py:742`
- `src/tool_capabilities.py:756`

## `_capabilities` — function, line 52
- **called from:**
- `src/tool_capabilities.py:67`
- `src/tool_capabilities.py:305`
- `src/tool_capabilities.py:321`
- `src/tool_capabilities.py:340`
- `src/tool_capabilities.py:344`
- `src/tool_capabilities.py:713`
- `src/tool_capabilities.py:748`
- `src/tool_capabilities.py:762`

## `_register` — function, line 62
- **called from:**
- `src/tool_capabilities.py:74`
- `src/tool_capabilities.py:78`
- `src/tool_capabilities.py:93`
- `src/tool_capabilities.py:98`
- `src/tool_capabilities.py:103`
- `src/tool_capabilities.py:108`
- `src/tool_capabilities.py:114`
- `src/tool_capabilities.py:119`
- `src/tool_capabilities.py:124`
- `src/tool_capabilities.py:142`
- `src/tool_capabilities.py:147`
- `src/tool_capabilities.py:154`
- `src/tool_capabilities.py:171`
- `src/tool_capabilities.py:183`
- `src/tool_capabilities.py:191`
- `src/tool_capabilities.py:196`
- `src/tool_capabilities.py:202`
- `src/tool_capabilities.py:207`
- `src/tool_capabilities.py:213`
- `src/tool_capabilities.py:219`
- `src/tool_capabilities.py:225`
- `src/tool_capabilities.py:229`
- `src/tool_capabilities.py:234`
- `src/tool_capabilities.py:241`
- `src/tool_capabilities.py:257`
- `src/tool_capabilities.py:263`
- `src/tool_capabilities.py:269`
- `src/tool_capabilities.py:284`

## `_local_mcp_tools` — function, line 350
- **called from:**
- `src/agent_runtime/authority.py:416`
- `src/agent_runtime/authority.py:416`
- `src/tool_capabilities.py:417`
- `src/tool_capabilities.py:418`
- `src/tool_capabilities.py:427`
- `src/tool_capabilities.py:428`
- `src/tool_capabilities.py:452`
- `src/tool_capabilities.py:453`

## `_current_mcp_manager` — function, line 377
- **called from:**
- `src/tool_capabilities.py:432`
- `src/tool_capabilities.py:457`
- `src/tool_capabilities.py:990`

## `_is_declared_local_mcp_tool` — function, line 394
- **called from:**
- `src/tool_capabilities.py:425`
- `src/tool_capabilities.py:450`
- `src/tool_capabilities.py:979`
- `src/tool_capabilities.py:1045`
- `src/tool_capabilities.py:1097`

## `_is_declared_local_mcp_read_tool` — function, line 422
- **called from:**
- `src/agent_runtime/authority.py:435`
- `src/tool_capabilities.py:487`
- `src/tool_capabilities.py:1063`

## `_is_declared_local_mcp_write_tool` — function, line 447
- **called from:**
- `src/agent_runtime/authority.py:436`
- `src/tool_capabilities.py:489`

## `capabilities_for_tool` — function, line 473
- **called from:**
- `src/agent_runtime/authority.py:439`
- `src/tool_capabilities.py:662`
- `src/tool_capabilities.py:1047`
- `tests/test_clean_agent_preview.py:17`
- `tests/test_clean_agent_preview.py:26`
- `tests/test_clean_agent_preview.py:35`
- `tests/test_external_context_tool_gate.py:200`
- `tests/test_external_context_tool_gate.py:320`
- `tests/test_external_context_tool_gate.py:369`
- `tests/test_external_context_tool_gate.py:395`
- `tests/test_external_context_tool_gate.py:428`
- `tests/test_external_context_tool_gate.py:607`
- `tests/test_external_context_tool_gate.py:622`
- `tests/test_local_mcp_capabilities.py:153`
- `tests/test_local_mcp_capabilities.py:175`
- `tests/test_local_mcp_capabilities.py:200`
- `tests/test_local_mcp_capabilities.py:208`
- `tests/test_local_mcp_capabilities.py:576`
- `tests/test_local_mcp_capabilities.py:580`
- `tests/test_local_mcp_capabilities.py:584`
- `tests/test_local_mcp_capabilities.py:587`
- `tests/test_local_mcp_capabilities.py:607`
- `tests/test_local_mcp_capabilities.py:646`
- `tests/test_local_mcp_capabilities.py:647`
- `tests/test_local_mcp_capabilities.py:650`
- `tests/test_local_mcp_capabilities.py:651`
- `tests/test_local_mcp_capabilities.py:654`
- `tests/test_local_mcp_capabilities.py:655`
- `tests/test_local_mcp_capabilities.py:658`
- `tests/test_local_mcp_capabilities.py:659`

## `_action_from_content` — function, line 616
- **called from:**
- `src/agent_runtime/authority.py:73`
- `src/tool_capabilities.py:737`

## `capabilities_for_action` — function, line 660
- **called from:**
- `src/agent_loop.py:486`
- `src/agent_loop.py:535`
- `src/agent_loop.py:16468`
- `src/agent_loop.py:33916`
- `src/agent_runtime/effect_adapters.py:239`
- `src/clean_agent_preview.py:3780`
- `src/clean_agent_preview.py:3820`
- `src/clean_agent_preview.py:4036`
- `src/clean_agent_preview.py:7932`
- `src/teacher_escalation.py:845`
- `src/tool_approvals.py:278`
- `src/tool_capabilities.py:802`
- `src/tool_capabilities.py:924`
- `src/tool_capabilities.py:982`
- `src/tool_capabilities.py:1179`
- `tests/test_agent_rounds_exhausted.py:3585`
- `tests/test_exact_approval_ungranted_process.py:32`
- `tests/test_external_context_tool_gate.py:129`
- `tests/test_external_context_tool_gate.py:133`
- `tests/test_external_context_tool_gate.py:410`
- `tests/test_external_context_tool_gate.py:413`
- `tests/test_external_context_tool_gate.py:649`
- `tests/test_external_context_tool_gate.py:674`
- `tests/test_external_context_tool_gate.py:704`
- `tests/test_external_context_tool_gate.py:732`
- `tests/test_external_context_tool_gate.py:745`
- `tests/test_external_context_tool_gate.py:750`
- `tests/test_foreground_model_routing.py:339`
- `tests/test_foreground_model_routing.py:382`
- `tests/test_foreground_model_routing.py:415`
- `tests/test_foreground_model_routing.py:452`
- `tests/test_foreground_model_routing.py:484`
- `tests/test_local_mcp_capabilities.py:526`
- `tests/test_owned_resource_identity.py:48`
- `tests/test_remote_resource_identity.py:38`
- `tests/test_request_authority.py:269`
- `tests/test_request_authority.py:289`
- `tests/test_request_authority.py:302`
- `tests/test_resource_identity.py:547`
- `tests/test_runtime_resource_integration.py:43`
- `tests/test_scheduler_prompt_cache_time.py:90`
- `tests/test_skills_audit_services.py:327`
- `tests/test_skills_routes_owner_update.py:166`
- `tests/test_tool_approval_single_action_scope.py:33`
- `tests/test_tool_approval_task_scope.py:45`
- `tests/test_tool_approvals.py:32`
- `tests/test_tool_approvals.py:236`
- `tests/test_tool_approvals.py:288`
- `tests/test_turn_contract_integration.py:223`

## `tool_result_is_successful` — function, line 769
- **called from:**
- `src/agent_loop.py:600`
- `src/agent_loop.py:1976`
- `src/agent_loop.py:2001`
- `src/agent_loop.py:2138`
- `src/agent_loop.py:4750`
- `src/agent_loop.py:5107`
- `src/agent_loop.py:6490`
- `src/agent_loop.py:6565`
- `src/agent_loop.py:6602`
- `src/agent_loop.py:6627`
- `src/agent_loop.py:6840`
- `src/agent_loop.py:6951`
- `src/agent_loop.py:6961`
- `src/agent_loop.py:14115`
- `src/agent_loop.py:14201`
- `src/agent_loop.py:14500`
- `src/agent_loop.py:17476`
- `src/agent_loop.py:19411`
- `src/agent_loop.py:20086`
- `src/agent_loop.py:20123`
- `src/agent_loop.py:22596`
- `src/agent_loop.py:26139`
- `src/agent_loop.py:26158`
- `src/agent_loop.py:26178`
- `src/agent_loop.py:26193`
- `src/agent_loop.py:26242`
- `src/agent_loop.py:26302`
- `src/agent_loop.py:26423`
- `src/agent_loop.py:26444`
- `src/agent_loop.py:28043`
- `src/agent_loop.py:34047`
- `src/agent_loop.py:34114`
- `src/agent_loop.py:34162`
- `src/agent_loop.py:34444`
- `src/agent_loop.py:35157`
- `src/agent_loop.py:35414`
- `src/agent_loop.py:35584`
- `src/agent_loop.py:35615`
- `src/agent_loop.py:35700`
- `src/agent_loop.py:35719`
- `src/agent_loop.py:35890`
- `src/agent_loop.py:35902`
- `src/agent_loop.py:35938`
- `src/agent_loop.py:35976`
- `src/agent_loop.py:36011`
- `src/agent_loop.py:36044`
- `src/agent_loop.py:36090`
- `src/agent_loop.py:36111`
- `src/agent_loop.py:36170`
- `src/agent_loop.py:36187`
- `src/agent_loop.py:36196`
- `src/agent_loop.py:36214`
- `src/agent_loop.py:36222`
- `src/agent_loop.py:36250`
- `src/agent_loop.py:36267`
- `src/agent_loop.py:36290`
- `src/agent_loop.py:36308`
- `src/agent_loop.py:36316`
- `src/agent_loop.py:36328`
- `src/agent_loop.py:36346`
- … +24 more (grep the name in repo)

## `tool_result_should_arm_gate` — function, line 781
- **called from:**
- `src/agent_loop.py:16469`
- `src/agent_loop.py:16538`
- `src/tool_capabilities.py:1218`
- `tests/test_external_context_tool_gate.py:246`
- `tests/test_external_context_tool_gate.py:274`
- `tests/test_external_context_tool_gate.py:294`
- `tests/test_external_context_tool_gate.py:305`
- `tests/test_external_context_tool_gate.py:323`
- `tests/test_local_mcp_capabilities.py:161`
- `tests/test_local_mcp_capabilities.py:177`
- `tests/test_local_mcp_capabilities.py:210`

## `ToolGateDecision` — class, line 854
- decorator: `dataclass(frozen=True)`
- **called from:**
- `src/tool_capabilities.py:1143`
- `src/tool_capabilities.py:1151`
- `src/tool_capabilities.py:1153`
- `src/tool_capabilities.py:1155`
- `src/tool_capabilities.py:1157`
- `src/tool_capabilities.py:1171`
- `src/tool_capabilities.py:1190`
- `src/tool_capabilities.py:1197`
- `src/tool_capabilities.py:1199`
- `src/tool_capabilities.py:1206`
- `src/tool_capabilities.py:1210`
- `tests/test_agent_evidence_loop.py:67`
- `tests/test_agent_rounds_exhausted.py:61`
- `tests/test_fenced_example_not_executed_for_native_models.py:59`
- `tests/test_foreground_model_routing.py:71`
- `tests/test_tool_task_cancelled_on_disconnect.py:56`

## `messages_contain_external_untrusted_context` — function, line 887
- **called from:**
- `src/agent_loop.py:21821`
- `src/tool_capabilities.py:1134`
- `tests/test_external_context_tool_gate.py:479`
- `tests/test_external_context_tool_gate.py:492`
- `tests/test_external_context_tool_gate.py:506`
- `tests/test_external_context_tool_gate.py:508`
- `tests/test_external_context_tool_gate.py:549`
- `tests/test_external_context_tool_gate.py:565`
- `tests/test_external_context_tool_gate.py:585`
- `tests/test_external_context_tool_gate.py:600`
- `tests/test_external_context_tool_gate.py:833`

## `delegated_tool_is_blocked` — function, line 916
- **called from:**
- `src/agent_loop.py:25090`
- `src/agent_loop.py:25766`
- `src/clean_agent_preview.py:5678`
- `src/tool_capabilities.py:1142`
- `src/tool_execution.py:1742`

## `_is_authorized_local_mcp_continuation` — function, line 955
- **called from:**
- `src/tool_capabilities.py:1167`

## `ToolRunSecurityContext` — class, line 1072
- decorator: `dataclass`
- **called from:**
- `src/agent_loop.py:21814`
- `src/clean_agent_preview.py:5867`
- `tests/test_api_token_tool_authority.py:46`
- `tests/test_api_token_tool_authority.py:94`
- `tests/test_api_token_tool_authority.py:98`
- `tests/test_api_token_tool_authority.py:129`
- `tests/test_api_token_tool_authority.py:157`
- `tests/test_api_token_tool_authority.py:175`
- `tests/test_api_token_tool_authority.py:192`
- `tests/test_api_token_tool_authority.py:208`
- `tests/test_api_token_tool_authority.py:215`
- `tests/test_api_token_tool_authority.py:224`
- `tests/test_api_token_tool_authority.py:232`
- `tests/test_api_token_tool_authority.py:264`
- `tests/test_api_token_tool_authority.py:416`
- `tests/test_api_token_tool_authority.py:440`
- `tests/test_api_token_tool_authority.py:471`
- `tests/test_api_token_tool_authority.py:503`
- `tests/test_api_token_tool_authority.py:593`
- `tests/test_api_token_tool_authority.py:603`
- `tests/test_api_token_tool_authority.py:613`
- `tests/test_api_token_tool_authority.py:682`
- `tests/test_api_token_tool_authority.py:686`
- `tests/test_effect_resource_bindings.py:43`
- `tests/test_effect_resource_bindings.py:471`
- `tests/test_exact_approval_ungranted_process.py:42`
- `tests/test_external_context_tool_gate.py:137`
- `tests/test_external_context_tool_gate.py:148`
- `tests/test_external_context_tool_gate.py:157`
- `tests/test_external_context_tool_gate.py:170`
- `tests/test_external_context_tool_gate.py:192`
- `tests/test_external_context_tool_gate.py:221`
- `tests/test_external_context_tool_gate.py:228`
- `tests/test_external_context_tool_gate.py:247`
- `tests/test_external_context_tool_gate.py:254`
- `tests/test_external_context_tool_gate.py:267`
- `tests/test_external_context_tool_gate.py:298`
- `tests/test_external_context_tool_gate.py:324`
- `tests/test_external_context_tool_gate.py:373`
- `tests/test_external_context_tool_gate.py:393`
- `tests/test_external_context_tool_gate.py:404`
- `tests/test_external_context_tool_gate.py:426`
- `tests/test_external_context_tool_gate.py:443`
- `tests/test_external_context_tool_gate.py:452`
- `tests/test_external_context_tool_gate.py:514`
- `tests/test_external_context_tool_gate.py:566`
- `tests/test_external_context_tool_gate.py:605`
- `tests/test_external_context_tool_gate.py:620`
- `tests/test_external_context_tool_gate.py:654`
- `tests/test_external_context_tool_gate.py:847`
- `tests/test_external_context_tool_gate.py:878`
- `tests/test_legacy_browser_authority.py:27`
- `tests/test_local_mcp_capabilities.py:163`
- `tests/test_local_mcp_capabilities.py:179`
- `tests/test_local_mcp_capabilities.py:212`
- `tests/test_local_mcp_capabilities.py:223`
- `tests/test_local_mcp_capabilities.py:255`
- `tests/test_local_mcp_capabilities.py:273`
- `tests/test_local_mcp_capabilities.py:297`
- `tests/test_local_mcp_capabilities.py:312`
- … +59 more (grep the name in repo)

## `ToolRunSecurityContext.__post_init__` — method, line 1093
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `ToolRunSecurityContext.observe_messages` — method, line 1104
- **called from:**
- `src/agent_loop.py:25360`
- `src/agent_loop.py:26946`
- `src/clean_agent_preview.py:5874`
- `tests/test_api_token_tool_authority.py:233`
- `tests/test_api_token_tool_authority.py:417`
- `tests/test_api_token_tool_authority.py:441`
- `tests/test_api_token_tool_authority.py:472`
- `tests/test_api_token_tool_authority.py:504`
- `tests/test_api_token_tool_authority.py:683`
- `tests/test_api_token_tool_authority.py:688`
- `tests/test_external_context_tool_gate.py:515`
- `tests/test_external_context_tool_gate.py:567`
- `tests/test_local_mcp_capabilities.py:325`
- `tests/test_tool_approval_task_scope.py:148`
- `tests/test_tool_approval_task_scope.py:166`

## `ToolRunSecurityContext.decision_for` — method, line 1138
- **called from:**
- `src/agent_loop.py:33591`
- `src/agent_loop.py:33669`
- `src/tool_execution.py:1743`
- `src/tool_execution.py:1952`
- `src/tool_execution.py:1957`
- `tests/test_api_token_tool_authority.py:209`
- `tests/test_api_token_tool_authority.py:211`
- `tests/test_api_token_tool_authority.py:216`
- `tests/test_api_token_tool_authority.py:217`
- `tests/test_api_token_tool_authority.py:228`
- `tests/test_api_token_tool_authority.py:420`
- `tests/test_api_token_tool_authority.py:444`
- `tests/test_api_token_tool_authority.py:506`
- `tests/test_api_token_tool_authority.py:598`
- `tests/test_api_token_tool_authority.py:599`
- `tests/test_api_token_tool_authority.py:609`
- `tests/test_api_token_tool_authority.py:618`
- `tests/test_api_token_tool_authority.py:619`
- `tests/test_api_token_tool_authority.py:684`
- `tests/test_api_token_tool_authority.py:690`
- `tests/test_external_context_tool_gate.py:141`
- `tests/test_external_context_tool_gate.py:152`
- `tests/test_external_context_tool_gate.py:153`
- `tests/test_external_context_tool_gate.py:162`
- `tests/test_external_context_tool_gate.py:163`
- `tests/test_external_context_tool_gate.py:164`
- `tests/test_external_context_tool_gate.py:165`
- `tests/test_external_context_tool_gate.py:166`
- `tests/test_external_context_tool_gate.py:175`
- `tests/test_external_context_tool_gate.py:204`
- `tests/test_external_context_tool_gate.py:224`
- `tests/test_external_context_tool_gate.py:233`
- `tests/test_external_context_tool_gate.py:250`
- `tests/test_external_context_tool_gate.py:278`
- `tests/test_external_context_tool_gate.py:309`
- `tests/test_external_context_tool_gate.py:327`
- `tests/test_external_context_tool_gate.py:380`
- `tests/test_external_context_tool_gate.py:396`
- `tests/test_external_context_tool_gate.py:406`
- `tests/test_external_context_tool_gate.py:429`
- `tests/test_external_context_tool_gate.py:436`
- `tests/test_external_context_tool_gate.py:437`
- `tests/test_external_context_tool_gate.py:445`
- `tests/test_external_context_tool_gate.py:460`
- `tests/test_external_context_tool_gate.py:463`
- `tests/test_external_context_tool_gate.py:464`
- `tests/test_external_context_tool_gate.py:518`
- `tests/test_external_context_tool_gate.py:568`
- `tests/test_external_context_tool_gate.py:615`
- `tests/test_external_context_tool_gate.py:631`
- `tests/test_external_context_tool_gate.py:661`
- `tests/test_local_mcp_capabilities.py:103`
- `tests/test_local_mcp_capabilities.py:181`
- `tests/test_local_mcp_capabilities.py:215`
- `tests/test_local_mcp_capabilities.py:259`
- `tests/test_local_mcp_capabilities.py:263`
- `tests/test_local_mcp_capabilities.py:267`
- `tests/test_local_mcp_capabilities.py:277`
- `tests/test_local_mcp_capabilities.py:278`
- `tests/test_local_mcp_capabilities.py:279`
- … +26 more (grep the name in repo)

## `ToolRunSecurityContext.observe_tool_result` — method, line 1212
- **called from:**
- `src/agent_loop.py:27302`
- `src/agent_loop.py:27498`
- `src/agent_loop.py:27620`
- `src/agent_loop.py:34111`
- `src/tool_execution.py:2000`
- `tests/test_external_context_tool_gate.py:139`
- `tests/test_external_context_tool_gate.py:194`
- `tests/test_external_context_tool_gate.py:222`
- `tests/test_external_context_tool_gate.py:230`
- `tests/test_external_context_tool_gate.py:248`
- `tests/test_external_context_tool_gate.py:256`
- `tests/test_external_context_tool_gate.py:259`
- `tests/test_external_context_tool_gate.py:275`
- `tests/test_external_context_tool_gate.py:306`
- `tests/test_external_context_tool_gate.py:325`
- `tests/test_external_context_tool_gate.py:374`
- `tests/test_external_context_tool_gate.py:454`
- `tests/test_external_context_tool_gate.py:609`
- `tests/test_external_context_tool_gate.py:624`
- `tests/test_external_context_tool_gate.py:655`
- `tests/test_local_mcp_capabilities.py:164`
- `tests/test_local_mcp_capabilities.py:180`
- `tests/test_local_mcp_capabilities.py:213`
- `tests/test_local_mcp_capabilities.py:224`
- `tests/test_local_mcp_capabilities.py:256`
- `tests/test_local_mcp_capabilities.py:274`
- `tests/test_local_mcp_capabilities.py:298`
- `tests/test_local_mcp_capabilities.py:313`
- `tests/test_local_mcp_capabilities.py:316`
- `tests/test_local_mcp_capabilities.py:338`
- `tests/test_local_mcp_capabilities.py:346`
- `tests/test_local_mcp_capabilities.py:364`
- `tests/test_local_mcp_capabilities.py:442`
- `tests/test_local_mcp_capabilities.py:491`
- `tests/test_local_mcp_capabilities.py:498`
- `tests/test_local_mcp_capabilities.py:612`
- `tests/test_local_mcp_capabilities.py:671`
- `tests/test_local_mcp_capabilities.py:699`
- `tests/test_local_mcp_capabilities.py:727`
- `tests/test_local_mcp_capabilities.py:752`
- `tests/test_local_mcp_capabilities.py:781`
- `tests/test_local_mcp_capabilities.py:932`
- `tests/test_local_mcp_capabilities.py:974`

## `blocked_tool_result` — function, line 1230
- **called from:**
- `src/tool_execution.py:1744`
- `src/tool_execution.py:1966`
