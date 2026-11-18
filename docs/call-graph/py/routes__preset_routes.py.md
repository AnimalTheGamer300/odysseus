# `routes/preset_routes.py` — definitions & call sites

10 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `UserTemplateRequest` — class, line 18
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `setup_preset_routes` — function, line 28
- **called from:**
- `app.py:824`
- `tests/test_preset_expand_owner_scope.py:27`

## `get_presets` — function (async), line 32
- **route:** `GET /api/presets`
- decorator: `router.get("/api/presets")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `update_custom_preset` — function (async), line 38
- **route:** `POST /api/presets/custom`
- decorator: `router.post("/api/presets/custom")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `get_user_templates` — function (async), line 61
- **route:** `GET /api/presets/templates`
- decorator: `router.get("/api/presets/templates")`
- **called from:**
- `routes/preset_routes.py:62`
- `src/preset_manager.py:400`
- `src/preset_manager.py:576`
- `tests/test_preset_prompt_file.py:166`
- `tests/test_preset_prompt_file.py:281`

## `save_user_template` — function (async), line 65
- **route:** `POST /api/presets/templates`
- decorator: `router.post("/api/presets/templates")`
- **called from:**
- `routes/preset_routes.py:69`
- `tests/test_preset_prompt_file.py:149`
- `tests/test_preset_prompt_file.py:319`

## `delete_user_template` — function (async), line 75
- **route:** `DELETE /api/presets/templates/{template_id}`
- decorator: `router.delete("/api/presets/templates/{template_id}")`
- **called from:**
- `routes/preset_routes.py:76`
- `tests/test_preset_prompt_file.py:321`

## `expand_character_prompt` — function (async), line 82
- **route:** `POST /api/presets/expand`
- decorator: `router.post("/api/presets/expand")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `get_group_presets` — function (async), line 123
- **route:** `GET /api/presets/groups`
- decorator: `router.get("/api/presets/groups")`
- **called from:**
- `routes/preset_routes.py:125`

## `save_group_presets` — function (async), line 128
- **route:** `POST /api/presets/groups`
- decorator: `router.post("/api/presets/groups")`
- **called from:**
- `routes/preset_routes.py:131`
