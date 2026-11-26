# `static/js/search.js` — definitions & call sites

5 definitions (regex-based, best-effort).
**Exports:** `default`, `getCurrentProvider`, `getProviderLabel`, `init`, `refresh`

## `init` — function, line 14
- **called from:**
- `static/app.js:3824`
- `static/app.js:3825`
- `static/app.js:3826`
- `static/app.js:3827`
- `static/app.js:3828`
- `static/app.js:3829`
- `static/app.js:3833`
- `static/app.js:3836`
- `static/app.js:3838`
- `static/app.js:3841`
- `static/app.js:3850`
- `static/app.js:4486`
- `static/app.js:4487`
- `static/js/a11y.js:174`
- `static/js/a11y.js:223`
- `static/js/censor.js:44`
- `static/js/chat.js:2062`
- `static/js/chat.js:2067`
- `static/js/compare/index.js:57`
- `static/js/cookbookDownload.js:10`
- `static/js/cookbookRunning.js:337`
- `static/js/cookbookServe.js:21`
- `static/js/document.js:1065`
- `static/js/emailInbox.js:159`
- `static/js/fileHandler.js:201`
- `static/js/group.js:24`
- `static/js/models.js:27`
- `static/js/presets.js:79`
- `static/js/rag.js:12`
- `static/js/research/jobs.js:66`
- `static/js/research/panel.js:206`
- `static/js/research/panel.js:210`
- `static/js/search-chat.js:204`
- `static/js/search.js:14`
- `static/js/tourAutoplay.js:117`
- `static/js/tourAutoplay.js:129`
- `static/js/tourHints.js:158`
- `static/js/tourHints.js:170`
- `static/js/voiceRecorder.js:268`

## `_fetchProvider` — function, line 19
- **called from:**
- `static/js/search.js:16`
- `static/js/search.js:19`
- `static/js/search.js:46`

## `getCurrentProvider` — function, line 27
- **called from:**
- `static/js/search.js:27`

## `getProviderLabel` — function, line 37
- **called from:**
- `static/js/chat.js:3501`
- `static/js/chat.js:3531`
- `static/js/search.js:37`

## `refresh` — function, line 42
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
- `static/js/subagents.js:111`
- `static/js/subagents.js:121`
