# `app.py` — definitions & call sites

55 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `register_static_mime_types` — function, line 21
- **called from:**
- `app.py:34`
- `tests/test_app_static_mime.py:24`

## `_PollAccessFilter` — class, line 136
- **called from:**
- `app.py:144`

## `_PollAccessFilter.filter` — method, line 137
- **called from:**
- `app.py:381`
- `app.py:507`
- `app.py:606`
- `app.py:612`
- `app.py:621`
- `app.py:1226`
- `app.py:1228`
- `app.py:1372`
- `companion/routes.py:135`
- `companion/routes.py:140`
- `core/auth.py:327`
- `core/auth.py:472`
- `core/database.py:572`
- `core/database.py:3052`
- `core/database.py:3065`
- `core/database.py:3066`
- `core/database.py:3093`
- `core/database.py:3108`
- `core/database.py:3121`
- `core/database.py:3130`
- `core/database.py:3142`
- `core/database.py:3148`
- `core/database.py:3161`
- `core/session_manager.py:137`
- `core/session_manager.py:150`
- `core/session_manager.py:150`
- `core/session_manager.py:261`
- `core/session_manager.py:261`
- `core/session_manager.py:375`
- `core/session_manager.py:469`
- `core/session_manager.py:503`
- `core/session_manager.py:532`
- `core/session_manager.py:537`
- `core/session_manager.py:602`
- `core/session_manager.py:635`
- `core/session_manager.py:644`
- `core/session_manager.py:679`
- `core/session_manager.py:711`
- `core/session_manager.py:848`
- `core/session_manager.py:870`
- `core/session_manager.py:870`
- `core/session_manager.py:889`
- `core/session_manager.py:916`
- `core/session_manager.py:1002`
- `core/session_manager.py:1007`
- `core/session_manager.py:1010`
- `core/session_manager.py:1046`
- `core/session_manager.py:1066`
- `core/session_manager.py:1083`
- `mcp_servers/email_server.py:2837`
- `mcp_servers/email_server.py:2837`
- `mcp_servers/email_server.py:2837`
- `mcp_servers/email_server.py:2837`
- `mcp_servers/email_server.py:2837`
- `routes/api_token_routes.py:166`
- `routes/api_token_routes.py:200`
- `routes/assistant_routes.py:103`
- `routes/assistant_routes.py:116`
- `routes/assistant_routes.py:146`
- `routes/assistant_routes.py:168`
- … +1597 more (grep the name in repo)

## `_RequestTimeoutMiddleware` — class, line 226
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_RequestTimeoutMiddleware.dispatch` — method (async), line 227
- **called from:**
- `tests/test_browser_identity_transport.py:86`
- `tests/test_browser_identity_transport.py:101`
- `tests/test_browser_identity_transport.py:110`
- `tests/test_browser_identity_transport.py:132`
- `tests/test_browser_identity_transport.py:157`
- `tests/test_browser_resource_identity.py:128`
- `tests/test_browser_resource_identity.py:257`
- `tests/test_browser_resource_identity.py:260`
- `tests/test_browser_resource_identity.py:273`
- `tests/test_browser_resource_identity.py:286`
- `tests/test_document_render_pdf_iframe.py:47`
- `tests/test_owned_resource_identity.py:100`
- `tests/test_owned_resource_identity.py:113`
- `tests/test_owned_resource_identity.py:146`
- `tests/test_owned_resource_identity.py:155`
- `tests/test_owned_resource_identity.py:169`
- `tests/test_owned_resource_identity.py:171`
- `tests/test_owned_resource_identity.py:172`
- `tests/test_owned_resource_identity.py:185`
- `tests/test_owned_resource_identity.py:188`
- `tests/test_owned_resource_identity.py:189`
- `tests/test_owned_resource_identity.py:300`
- `tests/test_owned_resource_identity.py:302`
- `tests/test_owned_resource_identity.py:314`
- `tests/test_owned_resource_identity.py:350`
- `tests/test_owned_resource_identity.py:384`
- `tests/test_owned_resource_identity.py:399`
- `tests/test_owned_resource_identity.py:402`
- `tests/test_owned_resource_identity.py:409`
- `tests/test_remote_resource_identity.py:69`
- `tests/test_remote_resource_identity.py:77`
- `tests/test_remote_resource_identity.py:80`
- `tests/test_remote_resource_identity.py:100`
- `tests/test_remote_resource_identity.py:122`
- `tests/test_remote_resource_identity.py:134`
- `tests/test_remote_resource_identity.py:136`
- `tests/test_remote_resource_identity.py:148`
- `tests/test_remote_resource_identity.py:190`
- `tests/test_remote_resource_identity.py:223`
- `tests/test_remote_resource_identity.py:246`
- `tests/test_remote_resource_identity.py:248`
- `tests/test_remote_resource_identity.py:253`
- `tests/test_remote_resource_identity.py:261`
- `tests/test_remote_resource_identity.py:266`
- `tests/test_remote_resource_identity.py:269`
- `tests/test_remote_resource_identity.py:287`
- `tests/test_remote_resource_identity.py:304`
- `tests/test_remote_resource_identity.py:317`
- `tests/test_remote_resource_identity.py:328`
- `tests/test_remote_resource_identity.py:337`
- `tests/test_remote_resource_identity.py:355`
- `tests/test_remote_resource_identity.py:367`
- `tests/test_remote_resource_identity.py:377`
- `tests/test_remote_resource_identity.py:392`
- `tests/test_remote_resource_identity.py:397`
- `tests/test_resource_identity.py:166`
- `tests/test_resource_identity.py:201`
- `tests/test_resource_identity.py:213`
- `tests/test_resource_identity.py:224`
- `tests/test_resource_identity.py:254`
- … +51 more (grep the name in repo)

## `_InteractiveActivityMiddleware` — class, line 240
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_InteractiveActivityMiddleware.dispatch` — method (async), line 241
- **called from:**
- `tests/test_browser_identity_transport.py:86`
- `tests/test_browser_identity_transport.py:101`
- `tests/test_browser_identity_transport.py:110`
- `tests/test_browser_identity_transport.py:132`
- `tests/test_browser_identity_transport.py:157`
- `tests/test_browser_resource_identity.py:128`
- `tests/test_browser_resource_identity.py:257`
- `tests/test_browser_resource_identity.py:260`
- `tests/test_browser_resource_identity.py:273`
- `tests/test_browser_resource_identity.py:286`
- `tests/test_document_render_pdf_iframe.py:47`
- `tests/test_owned_resource_identity.py:100`
- `tests/test_owned_resource_identity.py:113`
- `tests/test_owned_resource_identity.py:146`
- `tests/test_owned_resource_identity.py:155`
- `tests/test_owned_resource_identity.py:169`
- `tests/test_owned_resource_identity.py:171`
- `tests/test_owned_resource_identity.py:172`
- `tests/test_owned_resource_identity.py:185`
- `tests/test_owned_resource_identity.py:188`
- `tests/test_owned_resource_identity.py:189`
- `tests/test_owned_resource_identity.py:300`
- `tests/test_owned_resource_identity.py:302`
- `tests/test_owned_resource_identity.py:314`
- `tests/test_owned_resource_identity.py:350`
- `tests/test_owned_resource_identity.py:384`
- `tests/test_owned_resource_identity.py:399`
- `tests/test_owned_resource_identity.py:402`
- `tests/test_owned_resource_identity.py:409`
- `tests/test_remote_resource_identity.py:69`
- `tests/test_remote_resource_identity.py:77`
- `tests/test_remote_resource_identity.py:80`
- `tests/test_remote_resource_identity.py:100`
- `tests/test_remote_resource_identity.py:122`
- `tests/test_remote_resource_identity.py:134`
- `tests/test_remote_resource_identity.py:136`
- `tests/test_remote_resource_identity.py:148`
- `tests/test_remote_resource_identity.py:190`
- `tests/test_remote_resource_identity.py:223`
- `tests/test_remote_resource_identity.py:246`
- `tests/test_remote_resource_identity.py:248`
- `tests/test_remote_resource_identity.py:253`
- `tests/test_remote_resource_identity.py:261`
- `tests/test_remote_resource_identity.py:266`
- `tests/test_remote_resource_identity.py:269`
- `tests/test_remote_resource_identity.py:287`
- `tests/test_remote_resource_identity.py:304`
- `tests/test_remote_resource_identity.py:317`
- `tests/test_remote_resource_identity.py:328`
- `tests/test_remote_resource_identity.py:337`
- `tests/test_remote_resource_identity.py:355`
- `tests/test_remote_resource_identity.py:367`
- `tests/test_remote_resource_identity.py:377`
- `tests/test_remote_resource_identity.py:392`
- `tests/test_remote_resource_identity.py:397`
- `tests/test_resource_identity.py:166`
- `tests/test_resource_identity.py:201`
- `tests/test_resource_identity.py:213`
- `tests/test_resource_identity.py:224`
- `tests/test_resource_identity.py:254`
- … +51 more (grep the name in repo)

## `_InteractiveActivityMiddleware._stop_background` — method (async), line 247
- **called from:**
- `app.py:252`
- `app.py:762`

## `_SlowRequestLogMiddleware` — class, line 274
- **called from:**
- `tests/test_stream_disconnect_middleware.py:20`
- `tests/test_stream_disconnect_middleware.py:31`

## `_SlowRequestLogMiddleware.dispatch` — method (async), line 275
- **called from:**
- `tests/test_browser_identity_transport.py:86`
- `tests/test_browser_identity_transport.py:101`
- `tests/test_browser_identity_transport.py:110`
- `tests/test_browser_identity_transport.py:132`
- `tests/test_browser_identity_transport.py:157`
- `tests/test_browser_resource_identity.py:128`
- `tests/test_browser_resource_identity.py:257`
- `tests/test_browser_resource_identity.py:260`
- `tests/test_browser_resource_identity.py:273`
- `tests/test_browser_resource_identity.py:286`
- `tests/test_document_render_pdf_iframe.py:47`
- `tests/test_owned_resource_identity.py:100`
- `tests/test_owned_resource_identity.py:113`
- `tests/test_owned_resource_identity.py:146`
- `tests/test_owned_resource_identity.py:155`
- `tests/test_owned_resource_identity.py:169`
- `tests/test_owned_resource_identity.py:171`
- `tests/test_owned_resource_identity.py:172`
- `tests/test_owned_resource_identity.py:185`
- `tests/test_owned_resource_identity.py:188`
- `tests/test_owned_resource_identity.py:189`
- `tests/test_owned_resource_identity.py:300`
- `tests/test_owned_resource_identity.py:302`
- `tests/test_owned_resource_identity.py:314`
- `tests/test_owned_resource_identity.py:350`
- `tests/test_owned_resource_identity.py:384`
- `tests/test_owned_resource_identity.py:399`
- `tests/test_owned_resource_identity.py:402`
- `tests/test_owned_resource_identity.py:409`
- `tests/test_remote_resource_identity.py:69`
- `tests/test_remote_resource_identity.py:77`
- `tests/test_remote_resource_identity.py:80`
- `tests/test_remote_resource_identity.py:100`
- `tests/test_remote_resource_identity.py:122`
- `tests/test_remote_resource_identity.py:134`
- `tests/test_remote_resource_identity.py:136`
- `tests/test_remote_resource_identity.py:148`
- `tests/test_remote_resource_identity.py:190`
- `tests/test_remote_resource_identity.py:223`
- `tests/test_remote_resource_identity.py:246`
- `tests/test_remote_resource_identity.py:248`
- `tests/test_remote_resource_identity.py:253`
- `tests/test_remote_resource_identity.py:261`
- `tests/test_remote_resource_identity.py:266`
- `tests/test_remote_resource_identity.py:269`
- `tests/test_remote_resource_identity.py:287`
- `tests/test_remote_resource_identity.py:304`
- `tests/test_remote_resource_identity.py:317`
- `tests/test_remote_resource_identity.py:328`
- `tests/test_remote_resource_identity.py:337`
- `tests/test_remote_resource_identity.py:355`
- `tests/test_remote_resource_identity.py:367`
- `tests/test_remote_resource_identity.py:377`
- `tests/test_remote_resource_identity.py:392`
- `tests/test_remote_resource_identity.py:397`
- `tests/test_resource_identity.py:166`
- `tests/test_resource_identity.py:201`
- `tests/test_resource_identity.py:213`
- `tests/test_resource_identity.py:224`
- `tests/test_resource_identity.py:254`
- … +51 more (grep the name in repo)

## `_is_auth_exempt` — function, line 351
- **called from:**
- `app.py:436`

## `_token_cache_invalidate` — function, line 367
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_refresh_token_cache` — function, line 374
- **called from:**
- `tests/test_token_cache_atomic_swap.py:61`
- `tests/test_token_cache_atomic_swap.py:72`
- `tests/test_token_cache_atomic_swap.py:81`
- `tests/test_token_cache_atomic_swap.py:91`
- `tests/test_token_cache_atomic_swap.py:98`
- `tests/test_token_cache_atomic_swap.py:109`
- `tests/test_token_cache_atomic_swap.py:123`
- `tests/test_token_cache_atomic_swap.py:148`
- `tests/test_token_cache_atomic_swap.py:166`
- `tests/test_token_cache_atomic_swap.py:168`
- `tests/test_token_cache_atomic_swap.py:209`
- `tests/test_token_cache_atomic_swap.py:217`
- `tests/test_token_cache_atomic_swap.py:228`
- `tests/test_token_cache_atomic_swap.py:230`

## `_is_trusted_loopback` — function, line 408
- **called from:**
- `app.py:445`
- `app.py:465`

## `AuthMiddleware` — class, line 424
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `AuthMiddleware.dispatch` — method (async), line 425
- **called from:**
- `tests/test_browser_identity_transport.py:86`
- `tests/test_browser_identity_transport.py:101`
- `tests/test_browser_identity_transport.py:110`
- `tests/test_browser_identity_transport.py:132`
- `tests/test_browser_identity_transport.py:157`
- `tests/test_browser_resource_identity.py:128`
- `tests/test_browser_resource_identity.py:257`
- `tests/test_browser_resource_identity.py:260`
- `tests/test_browser_resource_identity.py:273`
- `tests/test_browser_resource_identity.py:286`
- `tests/test_document_render_pdf_iframe.py:47`
- `tests/test_owned_resource_identity.py:100`
- `tests/test_owned_resource_identity.py:113`
- `tests/test_owned_resource_identity.py:146`
- `tests/test_owned_resource_identity.py:155`
- `tests/test_owned_resource_identity.py:169`
- `tests/test_owned_resource_identity.py:171`
- `tests/test_owned_resource_identity.py:172`
- `tests/test_owned_resource_identity.py:185`
- `tests/test_owned_resource_identity.py:188`
- `tests/test_owned_resource_identity.py:189`
- `tests/test_owned_resource_identity.py:300`
- `tests/test_owned_resource_identity.py:302`
- `tests/test_owned_resource_identity.py:314`
- `tests/test_owned_resource_identity.py:350`
- `tests/test_owned_resource_identity.py:384`
- `tests/test_owned_resource_identity.py:399`
- `tests/test_owned_resource_identity.py:402`
- `tests/test_owned_resource_identity.py:409`
- `tests/test_remote_resource_identity.py:69`
- `tests/test_remote_resource_identity.py:77`
- `tests/test_remote_resource_identity.py:80`
- `tests/test_remote_resource_identity.py:100`
- `tests/test_remote_resource_identity.py:122`
- `tests/test_remote_resource_identity.py:134`
- `tests/test_remote_resource_identity.py:136`
- `tests/test_remote_resource_identity.py:148`
- `tests/test_remote_resource_identity.py:190`
- `tests/test_remote_resource_identity.py:223`
- `tests/test_remote_resource_identity.py:246`
- `tests/test_remote_resource_identity.py:248`
- `tests/test_remote_resource_identity.py:253`
- `tests/test_remote_resource_identity.py:261`
- `tests/test_remote_resource_identity.py:266`
- `tests/test_remote_resource_identity.py:269`
- `tests/test_remote_resource_identity.py:287`
- `tests/test_remote_resource_identity.py:304`
- `tests/test_remote_resource_identity.py:317`
- `tests/test_remote_resource_identity.py:328`
- `tests/test_remote_resource_identity.py:337`
- `tests/test_remote_resource_identity.py:355`
- `tests/test_remote_resource_identity.py:367`
- `tests/test_remote_resource_identity.py:377`
- `tests/test_remote_resource_identity.py:392`
- `tests/test_remote_resource_identity.py:397`
- `tests/test_resource_identity.py:166`
- `tests/test_resource_identity.py:201`
- `tests/test_resource_identity.py:213`
- `tests/test_resource_identity.py:224`
- `tests/test_resource_identity.py:254`
- … +51 more (grep the name in repo)

## `AuthMiddleware._touch_last_used` — method (async), line 503
- **called from:**
- `app.py:517`

## `AuthMiddleware._do` — method, line 504
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_RevalidatingStatic` — class, line 554
- **called from:**
- `app.py:570`

## `_RevalidatingStatic.get_response` — method (async), line 563
- **called from:**
- `app.py:564`

## `serve_generated_image` — function (async), line 574
- **route:** `GET /api/generated-image/{filename}`
- decorator: `app.get("/api/generated-image/{filename}")`
- **called from:**
- `tests/test_generated_image_ownership.py:53`
- `tests/test_generated_image_ownership.py:73`
- `tests/test_generated_image_ownership.py:92`
- `tests/test_generated_image_ownership.py:112`
- `tests/test_generated_image_ownership.py:123`
- `tests/test_generated_image_ownership.py:143`
- `tests/test_generated_image_ownership.py:164`
- `tests/test_generated_image_ownership.py:192`
- `tests/test_generated_image_ownership.py:197`
- `tests/test_generated_image_ownership.py:219`
- `tests/test_generated_image_ownership.py:223`
- `tests/test_generated_image_ownership.py:245`
- `tests/test_generated_image_ownership.py:250`
- `tests/test_generated_image_ownership.py:266`
- `tests/test_generated_image_ownership.py:277`
- `tests/test_generated_image_ownership.py:281`
- `tests/test_generated_image_ownership.py:304`
- `tests/test_generated_image_ownership.py:309`

## `session_not_found_handler` — function (async), line 715
- decorator: `app.exception_handler(SessionNotFoundError)`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `invalid_file_upload_handler` — function (async), line 719
- decorator: `app.exception_handler(InvalidFileUploadError)`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `llm_service_error_handler` — function (async), line 723
- decorator: `app.exception_handler(LLMServiceError)`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `web_search_error_handler` — function (async), line 727
- decorator: `app.exception_handler(WebSearchError)`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `activity_heartbeat` — function (async), line 743
- **route:** `POST /api/activity/heartbeat`
- decorator: `app.post("/api/activity/heartbeat")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_stop_background` — function (async), line 751
- **called from:**
- `app.py:252`
- `app.py:762`

## `serve_index` — function (async), line 997
- **route:** `GET /`
- decorator: `app.get("/")`
- **called from:**
- `app.py:1010`
- `app.py:1014`
- `app.py:1022`
- `app.py:1026`
- `app.py:1030`
- `app.py:1034`
- `app.py:1038`
- `app.py:1042`

## `serve_notes` — function (async), line 1009
- **route:** `GET /notes`
- decorator: `app.get("/notes")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `serve_calendar` — function (async), line 1013
- **route:** `GET /calendar`
- decorator: `app.get("/calendar")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `serve_cookbook` — function (async), line 1021
- **route:** `GET /cookbook`
- decorator: `app.get("/cookbook")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `serve_email` — function (async), line 1025
- **route:** `GET /email`
- decorator: `app.get("/email")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `serve_memory` — function (async), line 1029
- **route:** `GET /memory`
- decorator: `app.get("/memory")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `serve_gallery` — function (async), line 1033
- **route:** `GET /gallery`
- decorator: `app.get("/gallery")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `serve_tasks` — function (async), line 1037
- **route:** `GET /tasks`
- decorator: `app.get("/tasks")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `serve_library` — function (async), line 1041
- **route:** `GET /library`
- decorator: `app.get("/library")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `serve_backgrounds` — function (async), line 1045
- **route:** `GET /backgrounds`
- decorator: `app.get("/backgrounds")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `serve_login` — function (async), line 1050
- **route:** `GET /login`
- decorator: `app.get("/login")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `get_version` — function (async), line 1056
- **route:** `GET /api/version`
- decorator: `app.get("/api/version")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `get_busy` — function (async), line 1066
- **route:** `GET /api/busy`
- decorator: `app.get("/api/busy")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `health_check` — function (async), line 1075
- **route:** `GET /api/health`
- decorator: `app.get("/api/health")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `client_perf` — function (async), line 1079
- **route:** `POST /api/client-perf`
- decorator: `app.post("/api/client-perf")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `readiness_check` — function (async), line 1107
- **route:** `GET /api/ready`
- decorator: `app.get("/api/ready")`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `runtime_info` — function (async), line 1118
- **route:** `GET /api/runtime`
- decorator: `app.get("/api/runtime")`
- **called from:**
- `tests/test_runtime_info_route.py:18`
- `tests/test_runtime_info_route.py:46`
- `tests/test_runtime_info_route.py:71`
- `tests/test_runtime_info_route.py:96`

## `_docker_default_gateway_ip` — function, line 1186
- **called from:**
- `app.py:1148`

## `_lifespan` — function (async), line 1205
- decorator: `asynccontextmanager`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_startup_event` — function (async), line 1216
- **called from:**
- `app.py:1208`

## `_startup_mcp_connections` — function (async), line 1268
- **called from:**
- `app.py:1281`

## `_warmup_tool_index` — function (async), line 1288
- **called from:**
- `app.py:1303`

## `_warmup_endpoints` — function (async), line 1311
- **called from:**
- `app.py:1328`
- `app.py:1341`

## `_keepalive_loop` — function (async), line 1337
- **called from:**
- `app.py:1346`

## `_ensure_default_tasks` — function (async), line 1348
- **called from:**
- `app.py:1393`

## `_null_owner_sweep_loop` — function (async), line 1439
- **called from:**
- `app.py:1449`

## `_shutdown_event` — function (async), line 1475
- **called from:**
- `app.py:1211`

## `_handle_shutdown_signal` — function, line 1544
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_
