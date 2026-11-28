# `src/agent_tools/spawn_agent_tools.py` — definitions & call sites

8 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_parse_args` — function, line 61
- **called from:**
- `src/agent_tools/spawn_agent_tools.py:324`
- `src/agent_tools/web_tools.py:1950`
- `src/agent_tools/web_tools_prewave3.py:1954`
- `src/agent_tools/web_tools_prewave3.py:2825`
- `tests/test_spawn_agent.py:46`
- `tests/test_spawn_agent.py:50`
- `tests/test_spawn_agent.py:53`

## `_headers_for_endpoint` — function, line 78
- **called from:**
- `src/agent_tools/spawn_agent_tools.py:117`

## `_resolve_subagent_model` — function (async), line 99
- **called from:**
- `src/agent_jobs.py:150`
- `src/agent_tools/spawn_agent_tools.py:150`

## `run_subagent` — function (async), line 121
- **called from:**
- `src/agent_jobs.py:214`
- `src/agent_tools/spawn_agent_tools.py:348`
- `tests/test_spawn_agent.py:72`
- `tests/test_spawn_agent.py:87`
- `tests/test_spawn_agent.py:132`
- `tests/test_subagent_authority.py:64`
- `tests/test_subagent_sessions.py:186`
- `tests/test_subagent_sessions.py:218`

## `SpawnAgentTool` — class, line 322
- **called from:**
- `src/agent_tools/__init__.py:72`
- `tests/test_spawn_agent.py:182`
- `tests/test_spawn_agent.py:200`

## `SpawnAgentTool.execute` — method (async), line 323
- **called from:**
- `core/database.py:146`
- `core/database.py:151`
- `core/database.py:158`
- `core/database.py:160`
- `core/database.py:547`
- `core/database.py:962`
- `core/database.py:965`
- `core/database.py:968`
- `core/database.py:980`
- `core/database.py:1003`
- `core/database.py:1005`
- `core/database.py:1025`
- `core/database.py:1027`
- `core/database.py:1047`
- `core/database.py:1049`
- `core/database.py:1068`
- `core/database.py:1076`
- `core/database.py:1092`
- `core/database.py:1099`
- `core/database.py:1100`
- `core/database.py:1121`
- `core/database.py:1124`
- `core/database.py:1145`
- `core/database.py:1148`
- `core/database.py:1149`
- `core/database.py:1169`
- `core/database.py:1172`
- `core/database.py:1192`
- `core/database.py:1195`
- `core/database.py:1222`
- `core/database.py:1225`
- `core/database.py:1226`
- `core/database.py:1247`
- `core/database.py:1250`
- `core/database.py:1251`
- `core/database.py:1272`
- `core/database.py:1275`
- `core/database.py:1295`
- `core/database.py:1298`
- `core/database.py:1300`
- `core/database.py:1302`
- `core/database.py:1304`
- `core/database.py:1323`
- `core/database.py:1326`
- `core/database.py:1346`
- `core/database.py:1349`
- `core/database.py:1370`
- `core/database.py:1373`
- `core/database.py:1394`
- `core/database.py:1397`
- `core/database.py:1416`
- `core/database.py:1419`
- `core/database.py:1442`
- `core/database.py:1459`
- `core/database.py:1462`
- `core/database.py:1464`
- `core/database.py:1466`
- `core/database.py:1468`
- `core/database.py:1470`
- `core/database.py:1472`
- … +728 more (grep the name in repo)

## `CheckAgentsTool` — class, line 363
- **called from:**
- `src/agent_tools/__init__.py:73`
- `tests/test_spawn_agent.py:212`
- `tests/test_spawn_agent.py:215`

## `CheckAgentsTool.execute` — method (async), line 366
- **called from:**
- `core/database.py:146`
- `core/database.py:151`
- `core/database.py:158`
- `core/database.py:160`
- `core/database.py:547`
- `core/database.py:962`
- `core/database.py:965`
- `core/database.py:968`
- `core/database.py:980`
- `core/database.py:1003`
- `core/database.py:1005`
- `core/database.py:1025`
- `core/database.py:1027`
- `core/database.py:1047`
- `core/database.py:1049`
- `core/database.py:1068`
- `core/database.py:1076`
- `core/database.py:1092`
- `core/database.py:1099`
- `core/database.py:1100`
- `core/database.py:1121`
- `core/database.py:1124`
- `core/database.py:1145`
- `core/database.py:1148`
- `core/database.py:1149`
- `core/database.py:1169`
- `core/database.py:1172`
- `core/database.py:1192`
- `core/database.py:1195`
- `core/database.py:1222`
- `core/database.py:1225`
- `core/database.py:1226`
- `core/database.py:1247`
- `core/database.py:1250`
- `core/database.py:1251`
- `core/database.py:1272`
- `core/database.py:1275`
- `core/database.py:1295`
- `core/database.py:1298`
- `core/database.py:1300`
- `core/database.py:1302`
- `core/database.py:1304`
- `core/database.py:1323`
- `core/database.py:1326`
- `core/database.py:1346`
- `core/database.py:1349`
- `core/database.py:1370`
- `core/database.py:1373`
- `core/database.py:1394`
- `core/database.py:1397`
- `core/database.py:1416`
- `core/database.py:1419`
- `core/database.py:1442`
- `core/database.py:1459`
- `core/database.py:1462`
- `core/database.py:1464`
- `core/database.py:1466`
- `core/database.py:1468`
- `core/database.py:1470`
- `core/database.py:1472`
- … +728 more (grep the name in repo)
