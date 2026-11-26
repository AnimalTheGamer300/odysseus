# `static/js/settings/shell.js` — definitions & call sites

8 definitions (regex-based, best-effort).
**Exports:** `createSettingsShell`

## `createSettingsShell` — function, line 27
- **called from:**
- `static/js/settings.js:59`
- `static/js/settings/shell.js:27`

## `_modal` — arrow, line 35
- **called from:**
- `static/js/settings/shell.js:41`
- `static/js/settings/shell.js:59`
- `static/js/settings/shell.js:72`
- `static/js/settings/shell.js:93`
- `static/js/signature.js:318`
- `static/js/signature.js:382`
- `static/js/signature.js:475`

## `_admin` — arrow, line 36
- **called from:**
- `static/js/settings/shell.js:50`
- `static/js/settings/shell.js:86`

## `onPanelActivated` — function, line 38
- **called from:**
- `static/js/settings/navigation.js:53`
- `static/js/settings/shell.js:38`
- `static/js/settings/shell.js:83`

## `openAdminTab` — function, line 49
- **called from:**
- `static/js/settings/navigation.js:46`
- `static/js/settings/shell.js:49`

## `syncAdminVisibility` — function, line 58
- **called from:**
- `static/js/settings.js:5352`
- `static/js/settings.js:5352`
- `static/js/settings/shell.js:58`
- `static/js/settings/shell.js:74`

## `open` — function, line 67
- **called from:**
- `app.py:1122`
- `app.py:1188`
- `app.py:1354`
- `app.py:1409`
- `companion/pairing.py:167`
- `core/atomic_io.py:38`
- `core/atomic_io.py:74`
- `core/atomic_io.py:95`
- `core/auth.py:135`
- `core/auth.py:158`
- `core/database.py:1717`
- `core/database.py:1775`
- `core/database.py:1783`
- `core/database.py:1793`
- `core/database.py:1815`
- `core/platform_compat.py:325`
- `launcher.py:92`
- `launcher.py:131`
- `mcp_servers/email_server.py:2400`
- `routes/admin_wipe/admin_wipe_routes.py:48`
- `routes/auth_routes.py:559`
- `routes/chat_helpers.py:245`
- `routes/chat_helpers.py:264`
- `routes/chat_helpers.py:282`
- `routes/chat_helpers.py:286`
- `routes/chat_helpers.py:311`
- `routes/chat_helpers.py:346`
- `routes/chat_helpers.py:349`
- `routes/chat_helpers.py:1425`
- `routes/cookbook_routes.py:749`
- `routes/diagnostics_routes.py:42`
- `routes/document/document_routes.py:1385`
- `routes/document/document_routes.py:1445`
- `routes/document/document_routes.py:1520`
- `routes/email/email_helpers.py:673`
- `routes/email/email_helpers.py:1776`
- `routes/email/email_routes.py:4974`
- `routes/email/email_routes.py:4998`
- `routes/email/email_routes.py:5005`
- `routes/email/email_routes.py:5662`
- `routes/email/email_routes.py:5686`
- `routes/gallery/gallery_helpers.py:35`
- `routes/gallery/gallery_routes.py:62`
- `routes/gallery/gallery_routes.py:303`
- `routes/gallery/gallery_routes.py:359`
- `routes/gallery/gallery_routes.py:362`
- `routes/gallery/gallery_routes.py:391`
- `routes/gallery/gallery_routes.py:967`
- `routes/gallery/gallery_routes.py:1040`
- `routes/gallery/gallery_routes.py:1855`
- `routes/gallery/gallery_routes.py:1856`
- `routes/gallery/gallery_routes.py:1980`
- `routes/gallery/gallery_routes.py:2861`
- `routes/history/history_routes.py:62`
- `routes/history/history_routes.py:88`
- `routes/history/history_routes.py:93`
- `routes/mcp/mcp_routes.py:249`
- `routes/mcp/mcp_routes.py:470`
- `routes/mcp/mcp_routes.py:586`
- `routes/mcp/mcp_routes.py:616`
- … +503 more (grep the name in repo)

## `close` — function, line 92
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
