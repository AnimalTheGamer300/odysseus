# `static/js/editor/export-dialog.js` — definitions & call sites

11 definitions (regex-based, best-effort).
**Exports:** `encodeExportCanvas`, `normalizeExportSettings`, `openExportDialog`, `prepareExportCanvas`

## `clampNumber` — function, line 12
- **called from:**
- `static/js/editor/export-dialog.js:12`
- `static/js/editor/export-dialog.js:21`
- `static/js/editor/export-dialog.js:22`
- `static/js/editor/export-dialog.js:23`

## `normalizeExportSettings` — function, line 17
- **called from:**
- `static/js/editor/export-dialog.js:17`
- `static/js/editor/export-dialog.js:31`
- `static/js/editor/export-dialog.js:47`
- `static/js/editor/export-dialog.js:141`

## `prepareExportCanvas` — function, line 30
- **called from:**
- `static/js/editor/export-dialog.js:30`
- `static/js/editor/export-dialog.js:48`

## `encodeExportCanvas` — function, line 46
- **called from:**
- `static/js/editor/export-dialog.js:46`
- `static/js/editor/export-dialog.js:181`

## `formatBytes` — function, line 67
- **called from:**
- `static/js/editor/export-dialog.js:67`
- `static/js/editor/export-dialog.js:182`

## `openExportDialog` — function, line 74
- **called from:**
- `static/js/editor/export-dialog.js:74`

## `settings` — arrow, line 141
- **called from:**
- `static/js/cookbookRunning.js:1452`
- `static/js/cookbookRunning.js:2070`
- `static/js/cookbookRunning.js:4364`
- `static/js/cookbookServe.js:3814`
- `static/js/editor/export-dialog.js:152`
- `static/js/editor/export-dialog.js:181`
- `static/js/editor/export-dialog.js:229`
- `static/js/editor/tools/gradient.js:17`
- `static/js/editor/tools/gradient.js:38`
- `static/js/galleryEditor.js:585`
- `static/js/galleryEditor.js:11791`
- `static/js/settings.js:2047`

## `renderPreview` — arrow, line 151
- **called from:**
- `static/js/editor/export-dialog.js:175`

## `update` — arrow, line 168
- **called from:**
- `app.py:507`
- `app.py:1356`
- `app.py:1376`
- `core/database.py:3121`
- `core/session_manager.py:1002`
- `routes/auth_routes.py:474`
- `routes/auth_routes.py:487`
- `routes/backup_routes.py:200`
- `routes/backup_routes.py:207`
- `routes/backup_routes.py:215`
- `routes/chat_helpers.py:919`
- `routes/chat_helpers.py:1062`
- `routes/chat_helpers.py:1079`
- `routes/chat_helpers.py:1096`
- `routes/chat_routes.py:1443`
- `routes/chat_routes.py:1494`
- `routes/chat_routes.py:3600`
- `routes/chat_routes.py:3659`
- `routes/chat_routes.py:3671`
- `routes/chat_routes.py:3689`
- `routes/chat_routes.py:3705`
- `routes/chat_routes.py:3707`
- `routes/chat_routes.py:3710`
- `routes/chat_routes.py:3712`
- `routes/chat_routes.py:3714`
- `routes/chat_routes.py:3717`
- `routes/chat_routes.py:3725`
- `routes/chat_routes.py:3733`
- `routes/chat_routes.py:3737`
- `routes/chat_routes.py:3741`
- `routes/chat_routes.py:3752`
- `routes/chat_routes.py:3755`
- `routes/chat_routes.py:3762`
- `routes/chat_routes.py:3846`
- `routes/chat_routes.py:3855`
- `routes/chat_routes.py:3859`
- `routes/chat_routes.py:4048`
- `routes/chat_routes.py:4462`
- `routes/chat_routes.py:4714`
- `routes/chat_routes.py:4733`
- `routes/chat_routes.py:5050`
- `routes/chat_routes.py:5054`
- `routes/cookbook_routes.py:3264`
- `routes/cookbook_routes.py:3268`
- `routes/cookbook_routes.py:3271`
- `routes/cookbook_routes.py:3386`
- `routes/cookbook_routes.py:4121`
- `routes/device_flow.py:156`
- `routes/email/email_pollers.py:969`
- `routes/email/email_routes.py:187`
- `routes/email/email_routes.py:1307`
- `routes/email/email_routes.py:2526`
- `routes/email/email_routes.py:2872`
- `routes/email/email_routes.py:4906`
- `routes/email/email_routes.py:4976`
- `routes/email/email_routes.py:5502`
- `routes/email/email_routes.py:5503`
- `routes/email/email_routes.py:5506`
- `routes/email/email_routes.py:5511`
- `routes/email/email_routes.py:6640`
- … +554 more (grep the name in repo)

## `close` — arrow, line 213
- **called from:**
- `app.py:394`
- `app.py:512`
- `app.py:629`
- `app.py:1234`
- `app.py:1378`
- `app.py:1502`
- `companion/pairing.py:151`
- `companion/routes.py:165`
- `core/database.py:161`
- `core/database.py:990`
- `core/database.py:1012`
- `core/database.py:1034`
- `core/database.py:1056`
- `core/database.py:1082`
- `core/database.py:1109`
- `core/database.py:1131`
- `core/database.py:1156`
- `core/database.py:1179`
- `core/database.py:1202`
- `core/database.py:1233`
- `core/database.py:1258`
- `core/database.py:1282`
- `core/database.py:1310`
- `core/database.py:1333`
- `core/database.py:1356`
- `core/database.py:1380`
- `core/database.py:1403`
- `core/database.py:1426`
- `core/database.py:1478`
- `core/database.py:1501`
- `core/database.py:1524`
- `core/database.py:1547`
- `core/database.py:1584`
- `core/database.py:1607`
- `core/database.py:1631`
- `core/database.py:1665`
- `core/database.py:1694`
- `core/database.py:1767`
- `core/database.py:2401`
- `core/database.py:2672`
- `core/database.py:2734`
- `core/database.py:2850`
- `core/database.py:2877`
- `core/database.py:2903`
- `core/database.py:2928`
- `core/database.py:2955`
- `core/database.py:2977`
- `core/database.py:2999`
- `core/database.py:3011`
- `core/database.py:3027`
- `core/session_manager.py:68`
- `core/session_manager.py:178`
- `core/session_manager.py:449`
- `core/session_manager.py:589`
- `core/session_manager.py:624`
- `core/session_manager.py:672`
- `core/session_manager.py:792`
- `core/session_manager.py:883`
- `core/session_manager.py:910`
- `core/session_manager.py:924`
- … +1053 more (grep the name in repo)

## `onKey` — arrow, line 222
- **called from:**
- `static/js/cookbookServe.js:1082`
- `static/js/document.js:9403`
- `static/js/document.js:9453`
- `static/js/document.js:9491`
- `static/js/editor/tools/perspective-crop.js:85`
- `static/js/galleryEditor.js:13664`
- `static/js/settings.js:1644`
- `static/js/skills.js:1773`
- `static/js/ui.js:848`
- `static/js/ui.js:951`
