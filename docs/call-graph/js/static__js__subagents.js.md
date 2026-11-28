# `static/js/subagents.js` — definitions & call sites

9 definitions (regex-based, best-effort).
**Exports:** `default`

## `$` — arrow, line 14
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_isOpen` — arrow, line 15
- **called from:**
- `static/js/subagents.js:30`
- `static/js/subagents.js:145`
- `static/js/subagents.js:189`
- `static/js/subagents.js:195`
- `static/js/subagents.js:217`
- `static/js/subagents.js:221`

## `_closeMenu` — function, line 17
- **called from:**
- `static/js/settings.js:4245`
- `static/js/settings.js:4254`
- `static/js/settings.js:5311`
- `static/js/settings.js:5335`
- `static/js/subagents.js:17`
- `static/js/subagents.js:98`
- `static/js/subagents.js:139`
- `static/js/subagents.js:189`
- `static/js/subagents.js:218`
- `static/js/subagents.js:223`
- `static/js/subagents.js:229`

## `_positionMenu` — function, line 27
- **called from:**
- `static/js/subagents.js:27`
- `static/js/subagents.js:73`
- `static/js/subagents.js:145`

## `_openMenu` — function, line 64
- **called from:**
- `static/js/settings.js:4245`
- `static/js/subagents.js:64`
- `static/js/subagents.js:190`
- `static/js/subagents.js:195`

## `_menuItems` — function, line 80
- **called from:**
- `static/js/subagents.js:80`
- `static/js/subagents.js:196`
- `static/js/subagents.js:201`

## `_render` — function, line 84
- **called from:**
- `tests/test_codeql_python_residual_closure.py:583`
- `tests/test_codeql_python_residual_closure.py:586`
- `tests/test_codeql_python_residual_closure.py:591`
- `static/js/calendar.js:142`
- `static/js/calendar.js:225`
- `static/js/calendar.js:273`
- `static/js/calendar.js:278`
- `static/js/calendar.js:312`
- `static/js/calendar.js:341`
- `static/js/calendar.js:366`
- `static/js/calendar.js:585`
- `static/js/calendar.js:776`
- `static/js/calendar.js:881`
- `static/js/calendar.js:884`
- `static/js/calendar.js:924`
- `static/js/calendar.js:927`
- `static/js/calendar.js:934`
- `static/js/calendar.js:1342`
- `static/js/calendar.js:1914`
- `static/js/calendar.js:1918`
- `static/js/calendar.js:1922`
- `static/js/calendar.js:1972`
- `static/js/calendar.js:1976`
- `static/js/calendar.js:1981`
- `static/js/calendar.js:2361`
- `static/js/calendar.js:2373`
- `static/js/calendar.js:2650`
- `static/js/calendar.js:2745`
- `static/js/calendar.js:2761`
- `static/js/calendar.js:2768`
- `static/js/calendar.js:2775`
- `static/js/calendar.js:2785`
- `static/js/calendar.js:2801`
- `static/js/calendar.js:2804`
- `static/js/calendar.js:2807`
- `static/js/calendar.js:2876`
- `static/js/calendar.js:2924`
- `static/js/calendar.js:2929`
- `static/js/calendar.js:2976`
- `static/js/calendar.js:2990`
- `static/js/calendar.js:3066`
- `static/js/calendar.js:3217`
- `static/js/calendar.js:3223`
- `static/js/calendar.js:3238`
- `static/js/calendar.js:3280`
- `static/js/calendar.js:3301`
- `static/js/calendar.js:3324`
- `static/js/calendar.js:3366`
- `static/js/calendar.js:3802`
- `static/js/calendar.js:3880`
- `static/js/calendar.js:4015`
- `static/js/calendar.js:4227`
- `static/js/calendar.js:4244`
- `static/js/calendar.js:4304`
- `static/js/calendar.js:4324`
- `static/js/calendar.js:4344`
- `static/js/calendar.js:4366`
- `static/js/calendar.js:4504`
- `static/js/calendar.js:4547`
- `static/js/calendar.js:4570`
- … +15 more (grep the name in repo)

## `refresh` — function, line 155
- **called from:**
- `routes/calendar_routes.py:1395`
- `routes/calendar_routes.py:1470`
- `routes/calendar_routes.py:1614`
- `routes/document/document_routes.py:179`
- `routes/document/document_routes.py:209`
- `routes/document/document_routes.py:322`
- `routes/document/document_routes.py:396`
- `routes/document/document_routes.py:911`
- `routes/document/document_routes.py:950`
- `routes/document/document_routes.py:1065`
- `routes/editor_draft_routes.py:181`
- `routes/editor_draft_routes.py:217`
- `routes/gallery/gallery_routes.py:1488`
- `routes/note/note_routes.py:686`
- `routes/note/note_routes.py:763`
- `routes/signature_routes.py:121`
- `routes/task/task_routes.py:570`
- `routes/task/task_routes.py:823`
- `routes/task/task_routes.py:924`
- `scripts/eval_odysseus_app_route_smoke.py:59`
- `scripts/eval_odysseus_everyday_live_hard.py:191`
- `scripts/eval_odysseus_everyday_live_hard.py:241`
- `scripts/eval_odysseus_live_hard_examples.py:249`
- `scripts/eval_odysseus_live_hard_examples.py:322`
- `scripts/run_sft_overnight_fixture_flows.py:86`
- `scripts/run_sft_overnight_fixture_flows.py:141`
- `src/agent_runtime/effect_log.py:378`
- `src/bg_jobs.py:350`
- `src/bg_jobs.py:395`
- `src/chatgpt_subscription.py:425`
- `src/chatgpt_subscription.py:435`
- `src/tools/image.py:115`
- `tests/test_background_resource_identity.py:106`
- `tests/test_background_resource_identity.py:245`
- `tests/test_runtime_resource_integration.py:251`
- `static/js/chatRenderer.js:3885`
- `static/js/chatStream.js:172`
- `static/js/cookbookDownload.js:181`
- `static/js/document.js:6424`
- `static/js/document.js:6448`
- `static/js/editor/panels/panels.js:526`
- `static/js/editor/panels/studio-panels.js:294`
- `static/js/editor/panels/studio-panels.js:300`
- `static/js/editor/preflight.js:239`
- `static/js/editor/tools/transform-session.js:384`
- `static/js/editor/tools/transform-session.js:397`
- `static/js/galleryEditor.js:10578`
- `static/js/research/panel.js:1465`
- `static/js/research/panel.js:1469`
- `static/js/research/panel.js:1528`
- `static/js/research/panel.js:1576`
- `static/js/search.js:42`
- `static/js/settings.js:583`
- `static/js/settings.js:779`
- `static/js/settings.js:933`
- `static/js/slashAutocomplete.js:253`
- `static/js/slashAutocomplete.js:266`
- `static/js/subagents.js:77`
- `static/js/subagents.js:155`
- `static/js/subagents.js:230`

## `_init` — function, line 178
- **called from:**
- `services/tts/tts_service.py:291`
- `static/js/subagents.js:178`
- `static/js/subagents.js:237`
