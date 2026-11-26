# `static/js/escMenuStack.js` — definitions & call sites

12 definitions (regex-based, best-effort).
**Exports:** `_openMenuCount`, `bindExpandedCardDismiss`, `bindMenuDismiss`, `dismissOrRemove`, `dismissTopEscapeLayer`, `dismissTopMenu`, `registerEscapeLayer`, `registerMenuDismiss`, `unbindExpandedCardDismiss`

## `registerEscapeLayer` — function, line 15
- **called from:**
- `static/js/escMenuStack.js:15`
- `static/js/escMenuStack.js:29`
- `static/js/escMenuStack.js:114`
- `static/js/sessions.js:721`
- `static/js/sessions.js:1003`
- `static/js/sessions.js:1372`
- `static/js/tourHintDismiss.js:9`

## `registerMenuDismiss` — function, line 28
- **called from:**
- `static/js/cookbookRunning.js:2896`
- `static/js/documentLibrary.js:377`
- `static/js/documentLibrary.js:780`
- `static/js/escMenuStack.js:28`
- `static/js/escMenuStack.js:103`

## `dismissTopEscapeLayer` — function, line 33
- **called from:**
- `static/js/escMenuStack.js:7`
- `static/js/escMenuStack.js:33`
- `static/js/escMenuStack.js:47`
- `static/js/ui.js:1479`

## `dismissTopMenu` — function, line 46
- **called from:**
- `static/js/document.js:14633`
- `static/js/emailLibrary/index.js:3057`
- `static/js/escMenuStack.js:46`

## `_openMenuCount` — function, line 51
- **called from:**
- `static/js/escMenuStack.js:51`

## `dismissOrRemove` — function, line 62
- **called from:**
- `static/js/document.js:6656`
- `static/js/document.js:7774`
- `static/js/document.js:15234`
- `static/js/emailInbox.js:1234`
- `static/js/emailInbox.js:1244`
- `static/js/emailLibrary/menus.js:49`
- `static/js/emailLibrary/menus.js:360`
- `static/js/escMenuStack.js:62`
- `static/js/features/notes/ui/panel.js:66`
- `static/js/gallery.js:3058`
- `static/js/tasks.js:1183`
- `static/js/ui.js:1147`

## `bindMenuDismiss` — function, line 85
- **called from:**
- `static/js/calendar.js:656`
- `static/js/chatRenderer.js:1205`
- `static/js/chatRenderer.js:2432`
- `static/js/chatRenderer.js:2507`
- `static/js/chatRenderer.js:2610`
- `static/js/chatRenderer.js:2761`
- `static/js/chatRenderer.js:2902`
- `static/js/compare/index.js:164`
- `static/js/compare/index.js:1213`
- `static/js/compare/panes.js:168`
- `static/js/compare/panes.js:724`
- `static/js/compare/panes.js:1013`
- `static/js/cookbook.js:1900`
- `static/js/cookbookServe.js:1371`
- `static/js/cookbookServe.js:2699`
- `static/js/cookbookServe.js:2815`
- `static/js/cookbookServe.js:2867`
- `static/js/document.js:468`
- `static/js/document.js:1007`
- `static/js/document.js:6714`
- `static/js/document.js:7794`
- `static/js/document.js:15344`
- `static/js/emailInbox.js:1199`
- `static/js/emailLibrary/index.js:4793`
- `static/js/emailLibrary/index.js:4869`
- `static/js/emailLibrary/menus.js:351`
- `static/js/emailLibrary/menus.js:573`
- `static/js/emailLibrary/menus.js:661`
- `static/js/escMenuStack.js:75`
- `static/js/escMenuStack.js:85`
- `static/js/features/notes/ui/clipboard.js:39`
- `static/js/features/notes/ui/reminderPicker.js:321`
- `static/js/gallery.js:3049`
- `static/js/memory.js:85`
- `static/js/research/panel.js:1115`
- `static/js/research/panel.js:1440`
- `static/js/research/panel.js:1520`
- `static/js/sessions.js:3405`
- `static/js/settings.js:3491`
- `static/js/settings.js:4243`
- `static/js/settings.js:5340`
- `static/js/skills.js:607`
- `static/js/tasks.js:1221`

## `unreg` — arrow, line 87
- **called from:**
- `static/js/escMenuStack.js:95`

## `onDocClick` — arrow, line 88
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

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

## `bindExpandedCardDismiss` — function, line 111
- **called from:**
- `static/js/cookbookServe.js:1871`
- `static/js/documentLibrary.js:1135`
- `static/js/documentLibrary.js:2189`
- `static/js/documentLibrary.js:2628`
- `static/js/documentLibrary.js:3000`
- `static/js/emailLibrary/index.js:5970`
- `static/js/escMenuStack.js:111`
- `static/js/skills.js:697`
- `static/js/skills.js:1188`
- `static/js/tasks.js:1105`
- `static/js/tasks.js:2480`
- `static/js/tasks.js:3314`

## `unbindExpandedCardDismiss` — function, line 121
- **called from:**
- `static/js/cookbookServe.js:1400`
- `static/js/cookbookServe.js:1416`
- `static/js/cookbookServe.js:1872`
- `static/js/documentLibrary.js:211`
- `static/js/documentLibrary.js:2174`
- `static/js/documentLibrary.js:2182`
- `static/js/documentLibrary.js:2190`
- `static/js/documentLibrary.js:2614`
- `static/js/documentLibrary.js:2622`
- `static/js/documentLibrary.js:2629`
- `static/js/documentLibrary.js:2985`
- `static/js/documentLibrary.js:2993`
- `static/js/documentLibrary.js:3001`
- `static/js/emailLibrary/index.js:1782`
- `static/js/emailLibrary/index.js:5921`
- `static/js/emailLibrary/index.js:5959`
- `static/js/escMenuStack.js:113`
- `static/js/escMenuStack.js:121`
- `static/js/skills.js:688`
- `static/js/skills.js:693`
- `static/js/skills.js:698`
- `static/js/skills.js:1162`
- `static/js/tasks.js:1106`
- `static/js/tasks.js:1111`
- `static/js/tasks.js:2481`
- `static/js/tasks.js:2485`
- `static/js/tasks.js:3315`
