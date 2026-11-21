# `src/execution_capabilities.py` — definitions & call sites

8 definitions. Callers = static call sites (`name(` / `.name(`) across the whole app scope (incl. tests).

## `VerifierCapability` — class, line 11
- decorator: `dataclass(frozen=True)`
- **called from:**
- `src/execution_capabilities.py:52`

## `VerifierCapability.to_dict` — method, line 16
- **called from:**
- `core/models.py:175`
- `routes/chat_routes.py:5692`
- `services/memory/builtin_skills.py:66`
- `services/memory/builtin_skills.py:73`
- `services/memory/skills.py:280`
- `services/memory/skills.py:453`
- `services/memory/skills.py:501`
- `src/agent_evidence.py:1270`
- `src/agent_loop.py:28804`
- `src/agent_loop.py:31372`
- `src/agent_loop.py:31633`
- `src/agent_loop.py:31898`
- `src/agent_loop.py:31938`
- `src/agent_loop.py:31969`
- `src/agent_loop.py:32022`
- `src/agent_loop.py:32355`
- `src/agent_loop.py:34570`
- `src/agent_loop.py:36605`
- `src/agent_loop.py:36928`
- `src/agent_loop.py:37141`
- `src/agent_loop.py:37196`
- `src/agent_loop.py:37253`
- `src/agent_loop.py:37587`
- `src/agent_loop.py:37599`
- `src/agent_loop.py:37705`
- `src/agent_loop.py:38683`
- `src/agent_loop.py:38684`
- `src/agent_loop.py:38689`
- `src/agent_runtime/authority.py:282`
- `src/agent_runtime/authority.py:283`
- `src/agent_runtime/authority.py:284`
- `src/agent_runtime/authority.py:285`
- `src/agent_runtime/authority.py:286`
- `src/agent_runtime/authority.py:287`
- `src/agent_runtime/authority.py:288`
- `src/agent_runtime/authority.py:289`
- `src/agent_runtime/authority.py:681`
- `src/agent_runtime/authority.py:705`
- `src/agent_runtime/authority.py:705`
- `src/agent_runtime/completion.py:356`
- `src/agent_runtime/completion.py:385`
- `src/agent_runtime/completion.py:388`
- `src/agent_runtime/completion.py:389`
- `src/agent_runtime/completion.py:392`
- `src/agent_runtime/context_resolution.py:78`
- `src/agent_runtime/context_resolution.py:78`
- `src/agent_runtime/context_resolution.py:154`
- `src/agent_runtime/context_resolution.py:155`
- `src/agent_runtime/context_resolution.py:502`
- `src/agent_runtime/context_resolution.py:518`
- `src/agent_runtime/effect_adapters.py:296`
- `src/agent_runtime/effect_log.py:263`
- `src/agent_runtime/effects.py:156`
- `src/agent_runtime/effects.py:161`
- `src/agent_runtime/effects.py:168`
- `src/agent_runtime/effects.py:173`
- `src/agent_runtime/effects.py:177`
- `src/agent_runtime/effects.py:181`
- `src/agent_runtime/effects.py:186`
- `src/agent_runtime/effects.py:271`
- … +146 more (grep the name in repo)

## `ExecutionCapabilities` — class, line 21
- decorator: `dataclass(frozen=True)`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `ExecutionCapabilities.from_probe` — method, line 29
- decorator: `classmethod`
- **called from:**
- `tests/test_execution_capabilities.py:5`
- `tests/test_execution_capabilities.py:33`

## `ExecutionCapabilities.verifier_commands` — method, line 71
- decorator: `property`
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `ExecutionCapabilities.to_dict` — method, line 74
- **called from:**
- `core/models.py:175`
- `routes/chat_routes.py:5692`
- `services/memory/builtin_skills.py:66`
- `services/memory/builtin_skills.py:73`
- `services/memory/skills.py:280`
- `services/memory/skills.py:453`
- `services/memory/skills.py:501`
- `src/agent_evidence.py:1270`
- `src/agent_loop.py:28804`
- `src/agent_loop.py:31372`
- `src/agent_loop.py:31633`
- `src/agent_loop.py:31898`
- `src/agent_loop.py:31938`
- `src/agent_loop.py:31969`
- `src/agent_loop.py:32022`
- `src/agent_loop.py:32355`
- `src/agent_loop.py:34570`
- `src/agent_loop.py:36605`
- `src/agent_loop.py:36928`
- `src/agent_loop.py:37141`
- `src/agent_loop.py:37196`
- `src/agent_loop.py:37253`
- `src/agent_loop.py:37587`
- `src/agent_loop.py:37599`
- `src/agent_loop.py:37705`
- `src/agent_loop.py:38683`
- `src/agent_loop.py:38684`
- `src/agent_loop.py:38689`
- `src/agent_runtime/authority.py:282`
- `src/agent_runtime/authority.py:283`
- `src/agent_runtime/authority.py:284`
- `src/agent_runtime/authority.py:285`
- `src/agent_runtime/authority.py:286`
- `src/agent_runtime/authority.py:287`
- `src/agent_runtime/authority.py:288`
- `src/agent_runtime/authority.py:289`
- `src/agent_runtime/authority.py:681`
- `src/agent_runtime/authority.py:705`
- `src/agent_runtime/authority.py:705`
- `src/agent_runtime/completion.py:356`
- `src/agent_runtime/completion.py:385`
- `src/agent_runtime/completion.py:388`
- `src/agent_runtime/completion.py:389`
- `src/agent_runtime/completion.py:392`
- `src/agent_runtime/context_resolution.py:78`
- `src/agent_runtime/context_resolution.py:78`
- `src/agent_runtime/context_resolution.py:154`
- `src/agent_runtime/context_resolution.py:155`
- `src/agent_runtime/context_resolution.py:502`
- `src/agent_runtime/context_resolution.py:518`
- `src/agent_runtime/effect_adapters.py:296`
- `src/agent_runtime/effect_log.py:263`
- `src/agent_runtime/effects.py:156`
- `src/agent_runtime/effects.py:161`
- `src/agent_runtime/effects.py:168`
- `src/agent_runtime/effects.py:173`
- `src/agent_runtime/effects.py:177`
- `src/agent_runtime/effects.py:181`
- `src/agent_runtime/effects.py:186`
- `src/agent_runtime/effects.py:271`
- … +146 more (grep the name in repo)

## `_safe_source_path` — function, line 84
- **called from:**
- `src/execution_capabilities.py:48`

## `verifier_prompt` — function, line 91
- **called from:**
- `tests/test_execution_capabilities.py:43`
