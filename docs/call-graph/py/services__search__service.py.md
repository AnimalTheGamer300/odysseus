# `services/search/service.py` — definitions & call sites

7 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `SearchResult` — class, line 15
- decorator: `dataclass`
- **called from:**
- `services/search/service.py:83`

## `SearchResponse` — class, line 24
- decorator: `dataclass`
- **called from:**
- `services/search/service.py:90`

## `SearchService` — class, line 32
- **called from:**
- `tests/test_search_service_nondict_rows.py:20`
- `tests/test_searchservice_search_call.py:40`

## `SearchService.__init__` — method, line 43
- **called from:**
- `core/exceptions.py:8`
- `core/exceptions.py:15`
- `core/exceptions.py:22`
- `core/exceptions.py:29`
- `routes/email/email_helpers.py:217`
- `routes/email/email_helpers.py:232`
- `routes/email/email_helpers.py:244`
- `routes/email/email_helpers.py:260`
- `routes/email/email_routes.py:1664`
- `scripts/css_snapshot.py:194`
- `scripts/probe_browser_budget.py:56`
- `src/agent_tools/document_tools.py:759`
- `src/agent_tools/filesystem_tools.py:384`
- `src/builtin_actions.py:552`
- `src/chatgpt_subscription.py:495`
- `src/containment.py:175`
- `src/outbound_fetch.py:220`
- `src/path_confinement.py:81`
- `src/process_ownership.py:110`
- `src/report_math.py:31`
- `tests/conftest.py:199`
- `tests/test_admin_routes_auth_disabled.py:16`
- `tests/test_agent_state_dir_confinement.py:799`
- `tests/test_calendar_default_transaction.py:456`
- `tests/test_chat_attachment_picker.py:10`
- `tests/test_deep_research_action_planning.py:11`
- `tests/test_deep_research_browser_fallback.py:10`
- `tests/test_deep_research_browser_fallback.py:29`
- `tests/test_deep_research_browser_fallback.py:56`
- `tests/test_deep_research_extraction_controls.py:13`
- `tests/test_deep_research_full_loop_navigation.py:11`
- `tests/test_embedding_lanes.py:257`
- `tests/test_embedding_lanes.py:284`
- `tests/test_integrations_store_shape.py:46`
- `tests/test_llm_core_streaming.py:50`
- `tests/test_retired_settings_interfaces.py:31`
- `tests/test_searxng_ca_validation.py:35`
- `tests/test_upload_handler_atomicity.py:42`
- `tests/test_upload_multifile.py:154`
- `static/js/cookbookDownload.js:155`

## `SearchService.search` — method (async), line 47
- **called from:**
- `app.py:140`
- `mcp_servers/email_server.py:63`
- `mcp_servers/email_server.py:457`
- `mcp_servers/email_server.py:463`
- `mcp_servers/email_server.py:476`
- `mcp_servers/email_server.py:560`
- `mcp_servers/email_server.py:629`
- `mcp_servers/email_server.py:1351`
- `mcp_servers/email_server.py:1354`
- `mcp_servers/email_server.py:2720`
- `routes/calendar_routes.py:1881`
- `routes/chat_helpers.py:39`
- `routes/chat_helpers.py:152`
- `routes/chat_helpers.py:698`
- `routes/chat_helpers.py:1379`
- `routes/chat_helpers.py:1776`
- `routes/chat_helpers.py:1804`
- `routes/chat_routes.py:247`
- `routes/chat_routes.py:256`
- `routes/chat_routes.py:266`
- `routes/chat_routes.py:276`
- `routes/chat_routes.py:292`
- `routes/chat_routes.py:315`
- `routes/chat_routes.py:326`
- `routes/chat_routes.py:347`
- `routes/chat_routes.py:348`
- `routes/chat_routes.py:356`
- `routes/chat_routes.py:360`
- `routes/chat_routes.py:389`
- `routes/chat_routes.py:390`
- `routes/chat_routes.py:1210`
- `routes/chat_routes.py:1704`
- `routes/chat_routes.py:1706`
- `routes/chat_routes.py:1819`
- `routes/chat_routes.py:1820`
- `routes/chat_routes.py:1823`
- `routes/chat_routes.py:1894`
- `routes/chat_routes.py:2777`
- `routes/chat_routes.py:2783`
- `routes/chat_routes.py:2799`
- `routes/chat_routes.py:2802`
- `routes/chat_routes.py:3467`
- `routes/chat_routes.py:3617`
- `routes/chat_routes.py:3618`
- `routes/contacts/contacts_routes.py:617`
- `routes/contacts/contacts_routes.py:621`
- `routes/contacts/contacts_routes.py:625`
- `routes/cookbook_helpers.py:684`
- `routes/cookbook_helpers.py:1302`
- `routes/cookbook_helpers.py:1305`
- `routes/cookbook_helpers.py:1623`
- `routes/cookbook_helpers.py:1625`
- `routes/cookbook_helpers.py:1625`
- `routes/cookbook_output.py:70`
- `routes/cookbook_routes.py:136`
- `routes/cookbook_routes.py:159`
- `routes/cookbook_routes.py:792`
- `routes/cookbook_routes.py:864`
- `routes/cookbook_routes.py:1423`
- `routes/cookbook_routes.py:1716`
- … +2635 more (grep the name in repo)

## `SearchService.fetch_content` — method (async), line 96
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `SearchService.get_config` — method, line 100
- **called from:**
- `tests/test_email_oauth.py:911`
