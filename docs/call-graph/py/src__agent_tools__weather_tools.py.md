# `src/agent_tools/weather_tools.py` — definitions & call sites

4 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_get_json` — function, line 10
- **called from:**
- `src/agent_runtime/context_resolution.py:331`
- `src/agent_runtime/context_resolution.py:339`
- `src/agent_runtime/context_resolution.py:365`

## `weather_location_from_query` — function, line 16
- **called from:**
- `src/agent_tools/web_tools.py:397`
- `src/agent_tools/web_tools_prewave3.py:401`
- `tests/test_weather_search_recovery.py:92`
- `tests/test_weather_search_recovery.py:93`
- `tests/test_weather_search_recovery.py:94`

## `WeatherTool` — class, line 34
- **called from:**
- `src/agent_tools/__init__.py:45`
- `src/agent_tools/web_tools.py:424`
- `src/agent_tools/web_tools_prewave3.py:428`
- `tests/test_weather_search_recovery.py:37`

## `WeatherTool.execute` — method (async), line 35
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
