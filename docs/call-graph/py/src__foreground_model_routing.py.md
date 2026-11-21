# `src/foreground_model_routing.py` — definitions & call sites

6 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `ForegroundModelPolicy` — class, line 26
- decorator: `dataclass(frozen=True)`
- **called from:**
- `src/foreground_model_routing.py:73`
- `src/foreground_model_routing.py:76`
- `src/foreground_model_routing.py:80`
- `src/foreground_model_routing.py:92`
- `src/foreground_model_routing.py:138`
- `src/foreground_model_routing.py:140`
- `tests/test_foreground_model_routing.py:1720`
- `tests/test_foreground_model_routing.py:1767`
- `tests/test_foreground_model_routing.py:1888`
- `tests/test_foreground_model_routing.py:1922`
- `tests/test_foreground_model_routing.py:2054`
- `tests/test_foreground_model_routing.py:2076`
- `tests/test_foreground_model_routing.py:2100`
- `tests/test_foreground_model_routing.py:2105`
- `tests/test_foreground_model_routing.py:2157`
- `tests/test_foreground_model_routing.py:2192`
- `tests/test_foreground_model_routing.py:2193`
- `tests/test_foreground_model_routing.py:2218`
- `tests/test_foreground_model_routing.py:2297`

## `_load_policy_preferences` — function, line 36
- **called from:**
- `src/foreground_model_routing.py:71`

## `resolve_foreground_model_policy` — function, line 59
- **called from:**
- `routes/chat_routes.py:2509`
- `routes/chat_routes.py:3281`
- `src/foreground_model_routing.py:152`
- `src/foreground_model_routing.py:164`
- `src/foreground_model_routing.py:183`
- `tests/test_foreground_model_routing.py:1922`
- `tests/test_foreground_model_routing.py:1948`
- `tests/test_foreground_model_routing.py:1989`
- `tests/test_foreground_model_routing.py:2024`
- `tests/test_foreground_model_routing.py:2053`
- `tests/test_foreground_model_routing.py:2054`
- `tests/test_foreground_model_routing.py:2076`
- `tests/test_foreground_model_routing.py:2100`
- `tests/test_foreground_model_routing.py:2105`
- `tests/test_foreground_model_routing.py:2157`
- `tests/test_foreground_model_routing.py:2192`
- `tests/test_foreground_model_routing.py:2193`
- `tests/test_foreground_model_routing.py:2217`
- `tests/test_foreground_model_routing.py:2218`
- `tests/test_foreground_model_routing.py:2240`
- `tests/test_foreground_model_routing.py:2271`
- `tests/test_foreground_model_routing.py:2294`

## `resolve_foreground_fallback_candidates` — function, line 149
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `build_foreground_model_candidates` — function, line 155
- **called from:**
- `routes/chat_routes.py:2552`
- `routes/chat_routes.py:4357`
- `tests/test_foreground_model_routing.py:1722`
- `tests/test_foreground_model_routing.py:1883`

## `build_foreground_route_descriptors` — function, line 173
- **called from:**
- `routes/chat_routes.py:2559`
- `routes/chat_routes.py:4364`
- `tests/test_foreground_model_routing.py:1762`
