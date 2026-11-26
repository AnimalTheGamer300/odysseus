# `companion/routes.py` — definitions & call sites

10 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `token_owner` — function, line 31
- **called from:**
- `companion/routes.py:105`
- `companion/routes.py:126`
- `tests/test_companion_readonly.py:160`
- `tests/test_companion_readonly.py:165`
- `tests/test_companion_readonly.py:170`

## `owner_can_see` — function, line 44
- **called from:**
- `companion/routes.py:142`
- `tests/test_companion_readonly.py:176`
- `tests/test_companion_readonly.py:181`
- `tests/test_companion_readonly.py:186`
- `tests/test_companion_readonly.py:190`
- `tests/test_companion_readonly.py:191`
- `tests/test_companion_readonly.py:197`
- `tests/test_companion_readonly.py:198`

## `require_models_scope` — function, line 56
- **called from:**
- `companion/routes.py:120`

## `mint_pairing_token` — function, line 68
- **called from:**
- `companion/routes.py:209`
- `tests/test_companion_pairing.py:104`
- `tests/test_companion_pairing.py:112`

## `setup_companion_routes` — function, line 82
- **called from:**
- `app.py:992`
- `tests/test_companion_pairing.py:259`
- `tests/test_companion_pairing.py:269`
- `tests/test_companion_readonly.py:121`

## `ping` — function, line 86
- **route:** `GET /ping`
- decorator: `router.get("/ping")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `info` — function, line 98
- **route:** `GET /info`
- decorator: `router.get("/info")`
- **called from:**
- `app.py:546`
- `app.py:548`
- `app.py:670`
- `app.py:672`
- `app.py:711`
- `app.py:863`
- `app.py:941`
- `app.py:948`
- `app.py:958`
- `app.py:1218`
- `app.py:1232`
- `app.py:1291`
- `app.py:1305`
- `app.py:1322`
- `app.py:1330`
- `app.py:1402`
- `app.py:1421`
- `app.py:1432`
- `app.py:1473`
- `app.py:1476`
- `app.py:1510`
- `core/auth.py:146`
- `core/auth.py:149`
- `core/auth.py:165`
- `core/auth.py:201`
- `core/auth.py:235`
- `core/auth.py:300`
- `core/auth.py:329`
- `core/auth.py:349`
- `core/auth.py:381`
- `core/auth.py:429`
- `core/auth.py:474`
- `core/auth.py:503`
- `core/auth.py:516`
- `core/auth.py:574`
- `core/auth.py:596`
- `core/auth.py:612`
- `core/database.py:985`
- `core/database.py:1007`
- `core/database.py:1029`
- `core/database.py:1051`
- `core/database.py:1126`
- `core/database.py:1151`
- `core/database.py:1174`
- `core/database.py:1197`
- `core/database.py:1228`
- `core/database.py:1253`
- `core/database.py:1277`
- `core/database.py:1328`
- `core/database.py:1351`
- `core/database.py:1375`
- `core/database.py:1421`
- `core/database.py:1496`
- `core/database.py:1519`
- `core/database.py:1542`
- `core/database.py:1579`
- `core/database.py:1602`
- `core/database.py:1626`
- `core/database.py:1660`
- `core/database.py:1689`
- … +826 more (grep the name in repo)

## `models` — function, line 110
- **route:** `GET /models`
- decorator: `router.get("/models")`
- **called from:**
- `static/js/admin.js:680`
- `static/js/admin.js:685`
- `static/js/chatRenderer.js:3322`
- `static/js/compare/models.js:65`
- `static/js/compare/selector.js:403`
- `static/js/cookbook-deps-recipes.js:71`
- `static/js/cookbook-deps-recipes.js:79`
- `static/js/cookbook.js:2838`
- `static/js/cookbookRunning.js:4157`
- `static/js/cookbookServe.js:1762`
- `static/js/editor/ai-models.js:253`
- `static/js/markdown.js:701`
- `static/js/providers.js:38`
- `static/js/settings.js:741`

## `pair_page` — function, line 169
- **route:** `GET /pair`
- decorator: `router.get("/pair")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `pair_create` — function, line 196
- **route:** `POST /pair`
- decorator: `router.post("/pair")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_
