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
- `src/tool_capabilities.py:343`
- `src/tool_capabilities.py:724`
- `src/tool_capabilities.py:749`
- `src/tool_capabilities.py:779`
- `src/tool_capabilities.py:790`
- `src/tool_capabilities.py:804`

## `_capabilities` — function, line 52
- **called from:**
- `src/tool_capabilities.py:67`
- `src/tool_capabilities.py:332`
- `src/tool_capabilities.py:348`
- `src/tool_capabilities.py:367`
- `src/tool_capabilities.py:371`
- `src/tool_capabilities.py:761`
- `src/tool_capabilities.py:796`
- `src/tool_capabilities.py:810`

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
- `src/tool_capabilities.py:216`
- `src/tool_capabilities.py:228`
- `src/tool_capabilities.py:234`
- `src/tool_capabilities.py:240`
- `src/tool_capabilities.py:246`
- `src/tool_capabilities.py:252`
- `src/tool_capabilities.py:256`
- `src/tool_capabilities.py:261`
- `src/tool_capabilities.py:268`
- `src/tool_capabilities.py:284`
- `src/tool_capabilities.py:290`
- `src/tool_capabilities.py:296`
- `src/tool_capabilities.py:311`

## `_local_mcp_tools` — function, line 377
- **called from:**
- `src/agent_runtime/authority.py:416`
- `src/agent_runtime/authority.py:416`
- `src/tool_capabilities.py:444`
- `src/tool_capabilities.py:445`
- `src/tool_capabilities.py:454`
- `src/tool_capabilities.py:455`
- `src/tool_capabilities.py:479`
- `src/tool_capabilities.py:480`

## `_current_mcp_manager` — function, line 404
- **called from:**
- `src/tool_capabilities.py:459`
- `src/tool_capabilities.py:484`
- `src/tool_capabilities.py:1038`

## `_is_declared_local_mcp_tool` — function, line 421
- **called from:**
- `src/tool_capabilities.py:452`
- `src/tool_capabilities.py:477`
- `src/tool_capabilities.py:1027`
- `src/tool_capabilities.py:1093`
- `src/tool_capabilities.py:1145`

## `_is_declared_local_mcp_read_tool` — function, line 449
- **called from:**
- `src/agent_runtime/authority.py:435`
- `src/tool_capabilities.py:514`
- `src/tool_capabilities.py:1111`

## `_is_declared_local_mcp_write_tool` — function, line 474
- **called from:**
- `src/agent_runtime/authority.py:436`
- `src/tool_capabilities.py:516`

## `capabilities_for_tool` — function, line 500
- **called from:**
- `src/agent_runtime/authority.py:439`
- `src/tool_capabilities.py:689`
- `src/tool_capabilities.py:1095`
- `tests/test_clean_agent_preview.py:17`
- `tests/test_clean_agent_preview.py:26`
- `tests/test_clean_agent_preview.py:35`
- `tests/test_external_context_tool_gate.py:150`
- `tests/test_external_context_tool_gate.py:153`
- `tests/test_external_context_tool_gate.py:220`
- `tests/test_external_context_tool_gate.py:340`
- `tests/test_external_context_tool_gate.py:389`
- `tests/test_external_context_tool_gate.py:415`
- `tests/test_external_context_tool_gate.py:448`
- `tests/test_external_context_tool_gate.py:626`
- `tests/test_external_context_tool_gate.py:641`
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

## `_action_from_content` — function, line 643
- **called from:**
- `src/agent_runtime/authority.py:73`
- `src/tool_capabilities.py:785`

## `capabilities_for_action` — function, line 687
- **called from:**
- `src/agent_loop.py:486`
- `src/agent_loop.py:535`
- `src/agent_loop.py:16447`
- `src/agent_loop.py:33904`
- `src/agent_runtime/effect_adapters.py:239`
- `src/clean_agent_preview.py:3780`
- `src/clean_agent_preview.py:3820`
- `src/clean_agent_preview.py:4036`
- `src/clean_agent_preview.py:7932`
- `src/teacher_escalation.py:845`
- `src/tool_approvals.py:278`
- `src/tool_capabilities.py:850`
- `src/tool_capabilities.py:972`
- `src/tool_capabilities.py:1030`
- `src/tool_capabilities.py:1227`
- `tests/test_agent_rounds_exhausted.py:3585`
- `tests/test_exact_approval_ungranted_process.py:32`
- `tests/test_external_context_tool_gate.py:129`
- `tests/test_external_context_tool_gate.py:133`
- `tests/test_external_context_tool_gate.py:143`
- `tests/test_external_context_tool_gate.py:146`
- `tests/test_external_context_tool_gate.py:430`
- `tests/test_external_context_tool_gate.py:433`
- `tests/test_external_context_tool_gate.py:668`
- `tests/test_external_context_tool_gate.py:693`
- `tests/test_external_context_tool_gate.py:723`
- `tests/test_external_context_tool_gate.py:751`
- `tests/test_external_context_tool_gate.py:764`
- `tests/test_external_context_tool_gate.py:769`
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

## `tool_result_is_successful` — function, line 817
- **called from:**
- `src/agent_loop.py:600`
- `src/agent_loop.py:1976`
- `src/agent_loop.py:2001`
- `src/agent_loop.py:2138`
- `src/agent_loop.py:4750`
- `src/agent_loop.py:5093`
- `src/agent_loop.py:6476`
- `src/agent_loop.py:6551`
- `src/agent_loop.py:6588`
- `src/agent_loop.py:6613`
- `src/agent_loop.py:6826`
- `src/agent_loop.py:6937`
- `src/agent_loop.py:6947`
- `src/agent_loop.py:14101`
- `src/agent_loop.py:14187`
- `src/agent_loop.py:14486`
- `src/agent_loop.py:17440`
- `src/agent_loop.py:19375`
- `src/agent_loop.py:20050`
- `src/agent_loop.py:20087`
- `src/agent_loop.py:22584`
- `src/agent_loop.py:26127`
- `src/agent_loop.py:26146`
- `src/agent_loop.py:26166`
- `src/agent_loop.py:26181`
- `src/agent_loop.py:26230`
- `src/agent_loop.py:26290`
- `src/agent_loop.py:26411`
- `src/agent_loop.py:26432`
- `src/agent_loop.py:28031`
- `src/agent_loop.py:34035`
- `src/agent_loop.py:34102`
- `src/agent_loop.py:34150`
- `src/agent_loop.py:34432`
- `src/agent_loop.py:35145`
- `src/agent_loop.py:35402`
- `src/agent_loop.py:35572`
- `src/agent_loop.py:35603`
- `src/agent_loop.py:35688`
- `src/agent_loop.py:35707`
- `src/agent_loop.py:35878`
- `src/agent_loop.py:35890`
- `src/agent_loop.py:35926`
- `src/agent_loop.py:35964`
- `src/agent_loop.py:35999`
- `src/agent_loop.py:36032`
- `src/agent_loop.py:36078`
- `src/agent_loop.py:36099`
- `src/agent_loop.py:36158`
- `src/agent_loop.py:36175`
- `src/agent_loop.py:36184`
- `src/agent_loop.py:36202`
- `src/agent_loop.py:36210`
- `src/agent_loop.py:36238`
- `src/agent_loop.py:36255`
- `src/agent_loop.py:36278`
- `src/agent_loop.py:36296`
- `src/agent_loop.py:36304`
- `src/agent_loop.py:36316`
- `src/agent_loop.py:36334`
- … +24 more (grep the name in repo)

## `tool_result_should_arm_gate` — function, line 829
- **called from:**
- `src/agent_loop.py:16448`
- `src/agent_loop.py:16502`
- `src/tool_capabilities.py:1266`
- `tests/test_external_context_tool_gate.py:266`
- `tests/test_external_context_tool_gate.py:294`
- `tests/test_external_context_tool_gate.py:314`
- `tests/test_external_context_tool_gate.py:325`
- `tests/test_external_context_tool_gate.py:343`
- `tests/test_local_mcp_capabilities.py:161`
- `tests/test_local_mcp_capabilities.py:177`
- `tests/test_local_mcp_capabilities.py:210`

## `ToolGateDecision` — class, line 902
- decorator: `dataclass(frozen=True)`
- **called from:**
- `src/tool_capabilities.py:1191`
- `src/tool_capabilities.py:1199`
- `src/tool_capabilities.py:1201`
- `src/tool_capabilities.py:1203`
- `src/tool_capabilities.py:1205`
- `src/tool_capabilities.py:1219`
- `src/tool_capabilities.py:1238`
- `src/tool_capabilities.py:1245`
- `src/tool_capabilities.py:1247`
- `src/tool_capabilities.py:1254`
- `src/tool_capabilities.py:1258`
- `tests/test_agent_evidence_loop.py:67`
- `tests/test_agent_rounds_exhausted.py:61`
- `tests/test_fenced_example_not_executed_for_native_models.py:59`
- `tests/test_foreground_model_routing.py:71`
- `tests/test_tool_task_cancelled_on_disconnect.py:56`

## `messages_contain_external_untrusted_context` — function, line 935
- **called from:**
- `src/agent_loop.py:21785`
- `src/tool_capabilities.py:1182`
- `tests/test_external_context_tool_gate.py:499`
- `tests/test_external_context_tool_gate.py:512`
- `tests/test_external_context_tool_gate.py:526`
- `tests/test_external_context_tool_gate.py:528`
- `tests/test_external_context_tool_gate.py:568`
- `tests/test_external_context_tool_gate.py:584`
- `tests/test_external_context_tool_gate.py:604`
- `tests/test_external_context_tool_gate.py:619`
- `tests/test_external_context_tool_gate.py:852`

## `delegated_tool_is_blocked` — function, line 964
- **called from:**
- `src/agent_loop.py:25078`
- `src/agent_loop.py:25754`
- `src/clean_agent_preview.py:5678`
- `src/tool_capabilities.py:1190`
- `src/tool_execution.py:1735`

## `_is_authorized_local_mcp_continuation` — function, line 1003
- **called from:**
- `src/tool_capabilities.py:1215`

## `ToolRunSecurityContext` — class, line 1120
- decorator: `dataclass`
- **called from:**
- `src/agent_loop.py:21778`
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
- `tests/test_external_context_tool_gate.py:157`
- `tests/test_external_context_tool_gate.py:168`
- `tests/test_external_context_tool_gate.py:177`
- `tests/test_external_context_tool_gate.py:190`
- `tests/test_external_context_tool_gate.py:212`
- `tests/test_external_context_tool_gate.py:241`
- `tests/test_external_context_tool_gate.py:248`
- `tests/test_external_context_tool_gate.py:267`
- `tests/test_external_context_tool_gate.py:274`
- `tests/test_external_context_tool_gate.py:287`
- `tests/test_external_context_tool_gate.py:318`
- `tests/test_external_context_tool_gate.py:344`
- `tests/test_external_context_tool_gate.py:393`
- `tests/test_external_context_tool_gate.py:413`
- `tests/test_external_context_tool_gate.py:424`
- `tests/test_external_context_tool_gate.py:446`
- `tests/test_external_context_tool_gate.py:463`
- `tests/test_external_context_tool_gate.py:472`
- `tests/test_external_context_tool_gate.py:534`
- `tests/test_external_context_tool_gate.py:585`
- `tests/test_external_context_tool_gate.py:624`
- `tests/test_external_context_tool_gate.py:639`
- `tests/test_external_context_tool_gate.py:673`
- `tests/test_external_context_tool_gate.py:865`
- `tests/test_external_context_tool_gate.py:896`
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

## `ToolRunSecurityContext.__post_init__` — method, line 1141
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `ToolRunSecurityContext.observe_messages` — method, line 1152
- **called from:**
- `src/agent_loop.py:25348`
- `src/agent_loop.py:26934`
- `src/clean_agent_preview.py:5874`
- `tests/test_api_token_tool_authority.py:233`
- `tests/test_api_token_tool_authority.py:417`
- `tests/test_api_token_tool_authority.py:441`
- `tests/test_api_token_tool_authority.py:472`
- `tests/test_api_token_tool_authority.py:504`
- `tests/test_api_token_tool_authority.py:683`
- `tests/test_api_token_tool_authority.py:688`
- `tests/test_external_context_tool_gate.py:535`
- `tests/test_external_context_tool_gate.py:586`
- `tests/test_local_mcp_capabilities.py:325`
- `tests/test_tool_approval_task_scope.py:148`
- `tests/test_tool_approval_task_scope.py:166`

## `ToolRunSecurityContext.decision_for` — method, line 1186
- **called from:**
- `src/agent_loop.py:33579`
- `src/agent_loop.py:33657`
- `src/tool_execution.py:1736`
- `src/tool_execution.py:1945`
- `src/tool_execution.py:1950`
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
- `tests/test_external_context_tool_gate.py:161`
- `tests/test_external_context_tool_gate.py:172`
- `tests/test_external_context_tool_gate.py:173`
- `tests/test_external_context_tool_gate.py:182`
- `tests/test_external_context_tool_gate.py:183`
- `tests/test_external_context_tool_gate.py:184`
- `tests/test_external_context_tool_gate.py:185`
- `tests/test_external_context_tool_gate.py:186`
- `tests/test_external_context_tool_gate.py:195`
- `tests/test_external_context_tool_gate.py:224`
- `tests/test_external_context_tool_gate.py:244`
- `tests/test_external_context_tool_gate.py:253`
- `tests/test_external_context_tool_gate.py:270`
- `tests/test_external_context_tool_gate.py:298`
- `tests/test_external_context_tool_gate.py:329`
- `tests/test_external_context_tool_gate.py:347`
- `tests/test_external_context_tool_gate.py:400`
- `tests/test_external_context_tool_gate.py:416`
- `tests/test_external_context_tool_gate.py:426`
- `tests/test_external_context_tool_gate.py:449`
- `tests/test_external_context_tool_gate.py:456`
- `tests/test_external_context_tool_gate.py:457`
- `tests/test_external_context_tool_gate.py:465`
- `tests/test_external_context_tool_gate.py:480`
- `tests/test_external_context_tool_gate.py:483`
- `tests/test_external_context_tool_gate.py:484`
- `tests/test_external_context_tool_gate.py:538`
- `tests/test_external_context_tool_gate.py:587`
- `tests/test_external_context_tool_gate.py:634`
- `tests/test_external_context_tool_gate.py:650`
- `tests/test_external_context_tool_gate.py:680`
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

## `ToolRunSecurityContext.observe_tool_result` — method, line 1260
- **called from:**
- `src/agent_loop.py:27290`
- `src/agent_loop.py:27486`
- `src/agent_loop.py:27608`
- `src/agent_loop.py:34099`
- `src/tool_execution.py:1993`
- `tests/test_external_context_tool_gate.py:159`
- `tests/test_external_context_tool_gate.py:214`
- `tests/test_external_context_tool_gate.py:242`
- `tests/test_external_context_tool_gate.py:250`
- `tests/test_external_context_tool_gate.py:268`
- `tests/test_external_context_tool_gate.py:276`
- `tests/test_external_context_tool_gate.py:279`
- `tests/test_external_context_tool_gate.py:295`
- `tests/test_external_context_tool_gate.py:326`
- `tests/test_external_context_tool_gate.py:345`
- `tests/test_external_context_tool_gate.py:394`
- `tests/test_external_context_tool_gate.py:474`
- `tests/test_external_context_tool_gate.py:628`
- `tests/test_external_context_tool_gate.py:643`
- `tests/test_external_context_tool_gate.py:674`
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

## `blocked_tool_result` — function, line 1278
- **called from:**
- `src/tool_execution.py:1737`
- `src/tool_execution.py:1959`
