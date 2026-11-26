# `src/text_scanning.py` — definitions & call sites

10 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `iter_prefixed_token_matches` — function, line 15
- **called from:**
- `src/clean_agent_preview.py:4692`
- `src/text_scanning.py:50`
- `tests/test_codeql_induced_redos.py:141`

## `has_prefixed_token_match` — function, line 42
- **called from:**
- `src/agent_loop.py:7510`
- `src/agent_loop.py:7519`
- `src/turn_contract.py:112`
- `src/turn_contract.py:121`

## `contains_search_engine_navigation` — function, line 71
- **called from:**
- `src/clean_agent_preview.py:8224`
- `tests/test_redos_core_parsers.py:262`
- `tests/test_redos_core_parsers.py:510`

## `contains_detailed_sequence_request` — function, line 103
- **called from:**
- `src/agent_loop.py:31141`
- `src/clean_agent_preview.py:7276`
- `tests/test_redos_core_parsers.py:311`
- `tests/test_redos_core_parsers.py:312`

## `iter_angle_contents` — function, line 130
- **called from:**
- `src/agent_loop.py:12097`
- `src/agent_loop.py:12419`
- `src/agent_loop.py:12475`
- `src/agent_loop.py:12576`
- `tests/test_redos_core_parsers.py:400`

## `iter_markdown_links` — function, line 144
- **called from:**
- `src/agent_loop.py:3035`
- `src/agent_loop.py:3212`
- `src/agent_loop.py:4732`
- `src/agent_loop.py:6528`
- `src/agent_loop.py:12822`
- `src/text_scanning.py:177`
- `tests/test_redos_core_parsers.py:389`

## `replace_markdown_links_with_labels` — function, line 175
- **called from:**
- `src/agent_loop.py:13361`
- `tests/test_redos_core_parsers.py:396`

## `first_tag_content` — function, line 189
- **called from:**
- `src/agent_loop.py:30723`
- `tests/test_redos_core_parsers.py:467`

## `space_delimited_fields` — function, line 213
- **called from:**
- `src/agent_loop.py:2700`
- `src/agent_loop.py:2847`

## `terminal_dot_field` — function, line 256
- **called from:**
- `src/agent_loop.py:2647`
- `src/agent_loop.py:2845`
