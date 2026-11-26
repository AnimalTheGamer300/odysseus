# `src/agent_tools/bg_job_tools.py` — definitions & call sites

6 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `_age` — function, line 22
- **called from:**
- `src/agent_tools/bg_job_tools.py:62`
- `src/agent_tools/bg_job_tools.py:128`

## `_status_label` — function, line 34
- **called from:**
- `src/agent_tools/bg_job_tools.py:62`
- `src/agent_tools/bg_job_tools.py:117`
- `src/agent_tools/bg_job_tools.py:128`

## `job_lifecycle_facts` — function, line 47
- **called from:**
- `src/agent_tools/bg_job_tools.py:118`
- `src/agent_tools/bg_job_tools.py:124`
- `src/agent_tools/bg_job_tools.py:130`
- `src/bg_monitor.py:57`

## `_row` — function, line 60
- **called from:**
- `src/agent_runtime/owned_resources.py:237`
- `src/agent_runtime/owned_resources.py:311`
- `src/agent_runtime/owned_resources.py:341`
- `src/agent_runtime/owned_resources.py:370`
- `src/agent_tools/bg_job_tools.py:100`
- `src/fixture_email.py:133`
- `src/fixture_email.py:182`
- `tests/test_token_cache_atomic_swap.py:59`
- `tests/test_token_cache_atomic_swap.py:67`
- `tests/test_token_cache_atomic_swap.py:68`
- `tests/test_token_cache_atomic_swap.py:69`
- `tests/test_token_cache_atomic_swap.py:89`
- `tests/test_token_cache_atomic_swap.py:96`
- `tests/test_token_cache_atomic_swap.py:107`
- `tests/test_token_cache_atomic_swap.py:146`
- `tests/test_token_cache_atomic_swap.py:163`
- `tests/test_token_cache_atomic_swap.py:164`
- `tests/test_token_cache_atomic_swap.py:167`
- `tests/test_token_cache_atomic_swap.py:208`
- `tests/test_token_cache_atomic_swap.py:216`
- `tests/test_token_cache_atomic_swap.py:227`
- `tests/test_token_cache_atomic_swap.py:229`

## `ManageBgJobsTool` — class, line 65
- **called from:**
- `src/agent_tools/__init__.py:74`
- `tests/test_bg_job_tools.py:70`
- `tests/test_bg_job_tools.py:108`

## `ManageBgJobsTool.execute` — method (async), line 66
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
