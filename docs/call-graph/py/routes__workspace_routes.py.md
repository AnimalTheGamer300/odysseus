# `routes/workspace_routes.py` — definitions & call sites

4 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `setup_workspace_routes` — function, line 14
- **called from:**
- `app.py:911`
- `tests/test_workspace_confine.py:493`
- `tests/test_workspace_confine.py:543`

## `browse` — function, line 18
- **route:** `GET /browse`
- decorator: `router.get("/browse")`
- **called from:**
- `tests/test_workspace_confine.py:499`
- `tests/test_workspace_confine.py:503`
- `tests/test_workspace_confine.py:551`
- `tests/test_workspace_confine.py:553`

## `vet` — function, line 69
- **route:** `GET /vet`
- decorator: `router.get("/vet")`
- **called from:**
- `tests/test_workspace_confine.py:556`
- `tests/test_workspace_confine.py:558`
- `tests/test_workspace_confine.py:563`

## `default_workspace` — function, line 86
- **route:** `GET /default`
- decorator: `router.get("/default")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_
