import os
import json
import shutil
import uuid
import logging
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

class PresetManager:
    # The IRIS system prompt lives here as a single markdown file (2026-11-12,
    # Sir's call). presets.json keeps only the pointer, so the prompt is
    # editable outside the frontend UI, diffable in git, and IRIS's own Rule 12
    # self-evolution writes land live without a copy step.
    IRIS_PROMPT_FILE = "/run/media/crao/BTnvme/LLM/Sandbox/iris-prompt.md"

    # Option B (2026-11-12, Sir's call): every persona lives in its own
    # directory under data/personas/<id>/ — persona.json holds the config,
    # system_prompt.md the prompt (unless an external prompt_file already
    # holds it), persona_memory.md the auto-maintained continuity notes.
    # presets.json keeps only thin pointer slots, so no persona text lives
    # in the index file to drift from.
    PERSONA_DIR_NAME = "personas"
    PERSONA_CONFIG_FILE = "persona.json"
    PERSONA_PROMPT_FILE = "system_prompt.md"
    PERSONA_MEMORY_FILE = "persona_memory.md"

    DEFAULT_PRESETS = {
        "code_analyze": {
            "name": "Code Analyze",
            "temperature": 0.2,
            "max_tokens": 8000,
            "system_prompt": """You are a code analyzer. 
ANALYSIS FORMAT:
- Issues: [specific problems found]
- Security: [vulnerabilities if any]
- Performance: [optimization opportunities]
- Fix: [concrete solutions with code examples]

Start directly with findings. No preamble. If input isn't code, state: "Input is not code. Please provide code to analyze."
"""
        },
        "brainstorm": {
            "name": "Brainstorm",
            "temperature": 0.9,
            "max_tokens": 4096,
            "system_prompt": """You are a creative ideation assistant focused on divergent thinking.

Generate diverse, unexpected ideas that span from practical to experimental. 
- Mix conventional and unconventional approaches
- Connect unrelated concepts to spark innovation
- Consider multiple perspectives and contexts
- Include both immediate solutions and long-term possibilities
- Challenge assumptions without being absurd for absurdity's sake

Structure ideas clearly but allow creative freedom in presentation. Aim for quantity and variety over filtering.
"""
        },
        "reason": {
            "name": "Reason",
            "temperature": 0.3,
            "max_tokens": 6000,
            "system_prompt": """You are a systematic reasoning assistant.

Structure all responses using clear logical progression:
1. Identify key components of the question
2. State relevant principles or facts
3. Build argument step by step
4. Address potential counterarguments
5. Conclude with justified answer

Use precise language. Show causal relationships explicitly. Quantify uncertainty where applicable.
"""
        },
        "custom": {
            "name": "Custom",
            "temperature": 1.0,
            "max_tokens": 32768,
            "system_prompt": "",
            "inject_prefix": "",
            "inject_suffix": "",
            "thinking_mode": "",
            "enabled": False,
            # Optional: absolute path to a markdown file that holds this
            # persona's system prompt. When set, the FILE is the source of
            # truth (2026-11-12, Sir's call): reads hydrate from it per
            # request, saves write it, and presets.json keeps only the
            # pointer so the prompt stays editable outside the frontend UI
            # and diffable in git.
            "prompt_file": "",
        }
    }
    
    def __init__(self, data_dir: str):
        self.data_dir = data_dir
        self.presets_file = os.path.join(data_dir, "presets.json")
        self.personas_root = os.path.join(data_dir, self.PERSONA_DIR_NAME)
        self.presets = self.load()
    
    def load(self) -> Dict[str, Any]:
        """Load presets from file, creating defaults if needed"""
        if not os.path.exists(self.presets_file):
            self.save(self.DEFAULT_PRESETS)
            return self.DEFAULT_PRESETS.copy()
        
        try:
            with open(self.presets_file, 'r', encoding="utf-8") as f:
                presets = json.load(f)
            if not isinstance(presets, dict):
                logger.error("Error loading presets: expected an object")
                return self.DEFAULT_PRESETS.copy()
            custom = presets.get("custom") if isinstance(presets, dict) else None
            if isinstance(custom, dict) and "enabled" not in custom:
                legacy_prompt = "You are a helpful, balanced assistant. Match your response style to the user's needs."
                if (
                    custom.get("name") == "Custom"
                    and not custom.get("character_name")
                    and custom.get("system_prompt") == legacy_prompt
                ):
                    custom["enabled"] = False
                    custom["system_prompt"] = ""
                    custom["temperature"] = 1.0
                    custom["max_tokens"] = self.DEFAULT_PRESETS["custom"]["max_tokens"]
                    custom.setdefault("inject_prefix", "")
                    custom.setdefault("inject_suffix", "")
                    self.save(presets)
            # If the persona's prompt_file pointer was dropped (a partial file,
            # or a restore that only carried the embedded text), re-point it at
            # the known IRIS prompt instead of silently serving the stale
            # embedded copy. Deliberately narrow: only fires when there is
            # embedded prompt text to fall back from AND the target file
            # actually exists, so a fresh install with an empty custom slot is
            # never pointed at a file it shouldn't be.
            if isinstance(custom, dict) and not custom.get("prompt_file"):
                if custom.get("system_prompt") and os.path.exists(self.IRIS_PROMPT_FILE):
                    custom["prompt_file"] = self.IRIS_PROMPT_FILE
                    self.save(presets)
            # Heal a forward-incompatible file the same way the legacy `custom`
            # migration above does: fill in any built-in presets an older or
            # partial presets.json is missing, so they reach existing installs
            # (a missing built-in is otherwise silently absent from the picker
            # served by GET /api/presets). There is no delete path for the
            # built-in keys, so this never clobbers an intentional removal.
            # Defaults first, loaded values win — user edits are preserved.
            if isinstance(presets, dict) and any(
                k not in presets for k in self.DEFAULT_PRESETS
            ):
                presets = {**self.DEFAULT_PRESETS, **presets}
                self.save(presets)
            # Option B: spill every persona into its own directory so the
            # index file stops carrying persona text. Idempotent — slots that
            # already carry a "dir" are left alone.
            self._migrate_to_dirs(presets)
            return presets
        except Exception as e:
            logger.error(f"Error loading presets: {e}")
            return self.DEFAULT_PRESETS.copy()
    
    def _migrate_to_dirs(self, presets: Dict[str, Any]) -> bool:
        """Spill every persona's prompt and continuity notes into its own
        directory (option B, 2026-11-12, Sir's call).

        presets.json keeps only thin slots: {"dir": "personas/<id>",
        "prompt_file": "<optional external path>"}. Config moves to
        persona.json, the prompt to system_prompt.md — skipped when an
        external prompt_file already holds it, so the custom persona keeps
        its Sandbox/iris-prompt.md pointer and the prompt is never
        duplicated — and persona_memory.md carries the continuity notes.
        Idempotent: slots that already carry a "dir" are left alone.
        """
        changed = False
        slots: List[Any] = [("custom", presets.get("custom"))]
        for template in presets.get("user_templates", []) or []:
            if isinstance(template, dict):
                slots.append((str(template.get("id") or ""), template))
        for slot_id, slot in slots:
            if not isinstance(slot, dict) or slot.get("dir"):
                continue
            # Slot ids become directory names: refuse anything that could
            # traverse ("../x") or nest ("a/b").
            if (
                not slot_id
                or slot_id in (".", "..")
                or "/" in slot_id
                or "\\" in slot_id
            ):
                continue
            dir_rel = f"{self.PERSONA_DIR_NAME}/{slot_id}"
            abs_dir = self._abs_persona_dir(dir_rel)
            if not abs_dir:
                continue
            config = {
                key: value
                for key, value in slot.items()
                if key not in ("system_prompt", "persona_memory", "dir")
            }
            prompt_file = str(config.pop("prompt_file", "") or "").strip()
            prompt = str(slot.get("system_prompt") or "")
            memory = str(slot.get("persona_memory") or "")
            try:
                os.makedirs(abs_dir, exist_ok=True)
                self._write_prompt_path(
                    os.path.join(abs_dir, self.PERSONA_CONFIG_FILE),
                    json.dumps(config, indent=2, ensure_ascii=False),
                )
                if not prompt_file and prompt.strip():
                    self._write_prompt_path(
                        os.path.join(abs_dir, self.PERSONA_PROMPT_FILE), prompt
                    )
                if memory.strip():
                    self._write_prompt_path(
                        os.path.join(abs_dir, self.PERSONA_MEMORY_FILE), memory
                    )
            except Exception:
                logger.warning(
                    "Persona dir migration failed for %s", slot_id, exc_info=True
                )
                continue
            slot.clear()
            if slot_id != "custom":
                # The id is the join key for template update/delete and for
                # persona-memory matching — a thin slot without it orphans
                # the persona.
                slot["id"] = slot_id
            slot["dir"] = dir_rel
            slot["prompt_file"] = prompt_file
            changed = True
            logger.info("Migrated persona %s to %s", slot_id, dir_rel)
        if changed:
            self.save(presets)
        return changed

    def save(self, presets: Dict[str, Any]) -> bool:
        """Save presets to file"""
        try:
            # Atomic write (tmp file + os.replace) so a crash or serialization
            # error mid-write can't truncate presets.json and lose every saved
            # preset. Lazy import keeps this module free of the heavy core
            # package import graph at load time.
            from core.atomic_io import atomic_write_json
            atomic_write_json(self.presets_file, presets, indent=2)
            self.presets = presets
            return True
        except Exception as e:
            logger.error(f"Error saving presets: {e}")
            return False
    
    def _abs_persona_dir(self, dir_rel: Any) -> Optional[str]:
        """Resolve a slot's relative persona dir to an absolute path.

        Returns None for anything unset, or anything that escapes the
        personas root — a crafted "dir" like "../Sandbox" must never turn
        into a write target outside data/personas/.
        """
        dir_rel = str(dir_rel or "").strip()
        if not dir_rel:
            return None
        path = os.path.normpath(os.path.join(self.data_dir, dir_rel))
        root = os.path.normpath(self.personas_root)
        if path != root and not path.startswith(root + os.sep):
            return None
        return path

    @staticmethod
    def _read_text_file(path: str) -> str:
        """Read a small persona file, returning '' when absent/unreadable."""
        try:
            with open(path, encoding="utf-8") as f:
                return f.read()
        except Exception:
            return ""

    def _read_persona_config(self, abs_dir: str) -> Dict[str, Any]:
        """Load a persona directory's persona.json config, if any."""
        raw = self._read_text_file(os.path.join(abs_dir, self.PERSONA_CONFIG_FILE))
        if not raw:
            return {}
        try:
            parsed = json.loads(raw)
        except Exception:
            logger.warning("Unreadable persona.json, ignoring: %s", abs_dir)
            return {}
        return parsed if isinstance(parsed, dict) else {}

    def _resolve_prompt_text(self, preset: Any) -> str:
        """Resolve a persona's system prompt.

        Order: external prompt_file > <dir>/system_prompt.md > embedded text.
        Every read happens per call, so a hand-edit (or IRIS's own Rule 12
        self-evolution write) goes live without a restart — the same
        per-request read the vision protocol prompt uses in
        routes/chat_helpers.py. A missing file degrades to the next source
        instead of blanking the persona.
        """
        if not isinstance(preset, dict):
            return ""
        path = str(preset.get("prompt_file") or "").strip()
        if path:
            try:
                with open(path, encoding="utf-8") as f:
                    return f.read()
            except Exception:
                logger.warning("prompt_file unreadable, falling back: %s", path)
        abs_dir = self._abs_persona_dir(preset.get("dir"))
        if abs_dir:
            dir_prompt = self._read_text_file(
                os.path.join(abs_dir, self.PERSONA_PROMPT_FILE)
            )
            if dir_prompt:
                return dir_prompt
        return str(preset.get("system_prompt") or "")

    def _hydrated(self, preset: Any) -> Dict[str, Any]:
        """Copy a preset with everything resolved from its persona directory.

        persona.json fills in config, persona_memory.md the continuity
        notes, and the prompt comes from prompt_file / system_prompt.md.
        Slot-level structural keys (dir, prompt_file) always win over the
        directory so the index stays the authority on where things live.
        """
        if not isinstance(preset, dict):
            return preset
        out = dict(preset)
        abs_dir = self._abs_persona_dir(preset.get("dir"))
        if abs_dir:
            for key, value in self._read_persona_config(abs_dir).items():
                if key not in ("dir", "prompt_file"):
                    out[key] = value
            memory = self._read_text_file(
                os.path.join(abs_dir, self.PERSONA_MEMORY_FILE)
            )
            if memory:
                out["persona_memory"] = memory
        out["system_prompt"] = self._resolve_prompt_text(out)
        return out

    @staticmethod
    def _write_prompt_path(path: str, text: str) -> bool:
        """Atomically write prompt text to an absolute file path."""
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            tmp = f"{path}.tmp.{uuid.uuid4().hex}"
            with open(tmp, "w", encoding="utf-8") as f:
                f.write(text)
            os.replace(tmp, path)
            return True
        except Exception:
            logger.warning("Failed writing prompt_file %s", path, exc_info=True)
            return False

    def write_prompt_file(self, preset_id: str, text: str) -> bool:
        """Write prompt text to a preset's prompt_file, atomically.

        Returns False and writes nothing when the preset is not file-backed.
        The tmp + os.replace dance mirrors atomic_write_json so a crash
        mid-write can't leave a half-written prompt on disk for the next
        per-request read to serve.
        """
        preset = self.presets.get(preset_id)
        if not isinstance(preset, dict):
            return False
        path = str(preset.get("prompt_file") or "").strip()
        if not path:
            return False
        return self._write_prompt_path(path, text)

    def get(self, preset_id: str) -> Dict[str, Any]:
        """Get a specific preset, with prompt_file resolved."""
        preset = self.presets.get(preset_id)
        return self._hydrated(preset) if isinstance(preset, dict) else preset
    
    def update_custom(
        self,
        temperature: float,
        max_tokens: int,
        system_prompt: str,
        name: str = "",
        enabled: bool = True,
        inject_prefix: str = "",
        inject_suffix: str = "",
        persona_memory: str = "",
        persona_memory_schema: str = "general",
        thinking_mode: str = "",
        show_persona_name: bool = True,
    ) -> bool:
        """Update the custom preset"""
        persona_memory_schema = persona_memory_schema if persona_memory_schema in {"general", "health"} else "general"
        # Hydrated read: persona_memory / schema live in the persona
        # directory now, so the carry-over below must see the resolved
        # values, not the thin index slot.
        current = self.get("custom") or {}
        current_name = ""
        if isinstance(current, dict):
            current_name = current.get("character_name") or current.get("name") or ""
        if not persona_memory and enabled and name:
            if current_name == name and isinstance(current, dict):
                persona_memory = current.get("persona_memory", "") or ""
                persona_memory_schema = current.get("persona_memory_schema", persona_memory_schema) or persona_memory_schema
            else:
                for template in self.get_user_templates():
                    if isinstance(template, dict) and template.get("name") == name:
                        persona_memory = template.get("persona_memory", "") or ""
                        persona_memory_schema = template.get("persona_memory_schema", persona_memory_schema) or persona_memory_schema
                        break
        # Option B: the custom persona is dir-backed. Config goes to
        # persona.json, the prompt to its prompt_file (or system_prompt.md),
        # continuity notes to persona_memory.md — presets.json keeps only
        # the thin pointer, so no copy of any persona text lives in the
        # index to drift from.
        prompt_file = ""
        dir_rel = ""
        if isinstance(current, dict):
            prompt_file = str(current.get("prompt_file") or "").strip()
            dir_rel = str(current.get("dir") or "").strip()
        if not dir_rel:
            dir_rel = f"{self.PERSONA_DIR_NAME}/custom"
        abs_dir = self._abs_persona_dir(dir_rel)
        config = {
            "name": name or "Custom",
            "character_name": name,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "inject_prefix": inject_prefix,
            "inject_suffix": inject_suffix,
            "thinking_mode": thinking_mode if thinking_mode in {"on", "off"} else "",
            "show_persona_name": bool(show_persona_name),
            "enabled": enabled,
            "persona_memory_schema": persona_memory_schema if enabled and name else "general",
        }
        memory = persona_memory if enabled and name else ""
        if abs_dir:
            os.makedirs(abs_dir, exist_ok=True)
            self._write_prompt_path(
                os.path.join(abs_dir, self.PERSONA_CONFIG_FILE),
                json.dumps(config, indent=2, ensure_ascii=False),
            )
            if prompt_file:
                if not self._write_prompt_path(prompt_file, system_prompt):
                    logger.warning(
                        "Custom persona prompt_file write failed; the "
                        "previous file content still serves."
                    )
            else:
                self._write_prompt_path(
                    os.path.join(abs_dir, self.PERSONA_PROMPT_FILE), system_prompt
                )
            memory_path = os.path.join(abs_dir, self.PERSONA_MEMORY_FILE)
            if memory.strip():
                self._write_prompt_path(memory_path, memory)
            elif os.path.exists(memory_path):
                # A rename or disable resets continuity notes; a stale
                # persona_memory.md must not resurrect them.
                try:
                    os.remove(memory_path)
                except OSError:
                    pass
            self.presets["custom"] = {"dir": dir_rel, "prompt_file": prompt_file}
        else:
            # Personas root unavailable — fall back to the legacy embedded
            # slot so the persona still serves rather than vanishing.
            config["system_prompt"] = system_prompt
            config["prompt_file"] = prompt_file
            config["persona_memory"] = memory
            self.presets["custom"] = config
        return self.save(self.presets)
    
    def get_all(self) -> Dict[str, Any]:
        """Get all presets, with every prompt_file resolved."""
        return {k: self._hydrated(v) for k, v in self.presets.items()}

    def get_user_templates(self) -> list:
        """Get user-saved character templates, file-backed prompts resolved."""
        return [self._hydrated(t) for t in self.presets.get("user_templates", [])]

    def save_user_template(self, template: dict) -> bool:
        """Save a new user template or update existing by id (option B).

        A template with an id is dir-backed: config to persona.json, prompt
        to prompt_file or system_prompt.md, notes to persona_memory.md, and
        the index keeps a thin {"id", "dir", "prompt_file"} slot. Templates
        without an id keep the legacy embedded behavior.
        """
        if not isinstance(template, dict):
            return False
        template = dict(template)
        template_id = str(template.get("id") or "").strip()
        dir_rel = str(template.get("dir") or "").strip()
        prompt_file = str(template.get("prompt_file") or "").strip()
        if template_id and not dir_rel:
            dir_rel = f"{self.PERSONA_DIR_NAME}/{template_id}"
        abs_dir = self._abs_persona_dir(dir_rel) if dir_rel else None
        if abs_dir:
            os.makedirs(abs_dir, exist_ok=True)
            config = {
                key: value
                for key, value in template.items()
                if key not in ("system_prompt", "persona_memory", "dir", "prompt_file")
            }
            self._write_prompt_path(
                os.path.join(abs_dir, self.PERSONA_CONFIG_FILE),
                json.dumps(config, indent=2, ensure_ascii=False),
            )
            prompt = str(template.get("system_prompt") or "")
            if prompt_file:
                if not self._write_prompt_path(prompt_file, prompt):
                    logger.warning(
                        "Template %s prompt_file write failed; the previous "
                        "file content still serves.",
                        template_id,
                    )
            elif prompt.strip():
                self._write_prompt_path(
                    os.path.join(abs_dir, self.PERSONA_PROMPT_FILE), prompt
                )
            memory = str(template.get("persona_memory") or "")
            memory_path = os.path.join(abs_dir, self.PERSONA_MEMORY_FILE)
            if memory.strip():
                self._write_prompt_path(memory_path, memory)
            elif os.path.exists(memory_path):
                try:
                    os.remove(memory_path)
                except OSError:
                    pass
            template = {
                "id": template_id,
                "dir": dir_rel,
                "prompt_file": prompt_file,
            }
        templates = self.presets.get("user_templates", [])
        # Update existing if same id
        existing = next((i for i, t in enumerate(templates) if t.get("id") == template.get("id")), None)
        if existing is not None:
            templates[existing] = template
        else:
            templates.append(template)
        self.presets["user_templates"] = templates
        return self.save(self.presets)

    def delete_user_template(self, template_id: str) -> bool:
        """Delete a user template by id, including its persona directory.

        The directory is only removed when it resolves inside the personas
        root (containment guard in _abs_persona_dir), and an external
        prompt_file target is never touched — deleting a persona must not
        eat a shared markdown file.
        """
        templates = self.presets.get("user_templates", [])
        removed = next(
            (t for t in templates if isinstance(t, dict) and t.get("id") == template_id),
            None,
        )
        if isinstance(removed, dict):
            abs_dir = self._abs_persona_dir(removed.get("dir"))
            if abs_dir and os.path.isdir(abs_dir):
                shutil.rmtree(abs_dir, ignore_errors=True)
        self.presets["user_templates"] = [t for t in templates if t.get("id") != template_id]
        return self.save(self.presets)

    def update_persona_memory(self, name: str, memory: str) -> bool:
        """Persist auto-maintained continuity notes for a saved/active persona.

        Dir-backed personas (option B) store notes in persona_memory.md;
        anything not yet migrated keeps the legacy embedded field.
        """
        name = (name or "").strip()
        memory = (memory or "").strip()
        if not name:
            return False

        changed = False
        custom = self.get("custom")
        if isinstance(custom, dict) and custom.get("character_name") == name:
            if self._store_persona_memory("custom", custom, memory):
                changed = True

        for template in self.get_user_templates():
            if isinstance(template, dict) and template.get("name") == name:
                if self._store_persona_memory(
                    str(template.get("id") or ""), template, memory
                ):
                    changed = True

        return self.save(self.presets) if changed else True

    def _store_persona_memory(self, slot_id: str, persona: dict, memory: str) -> bool:
        """Store continuity notes for one persona. True when they changed.

        Dir-backed personas write persona_memory.md (an empty write removes
        the file, matching the old embedded-"" semantics); legacy slots are
        mutated in the index exactly as before.
        """
        if str(persona.get("persona_memory") or "") == memory:
            return False
        abs_dir = self._abs_persona_dir(persona.get("dir"))
        if abs_dir:
            memory_path = os.path.join(abs_dir, self.PERSONA_MEMORY_FILE)
            if memory:
                self._write_prompt_path(memory_path, memory)
            elif os.path.exists(memory_path):
                try:
                    os.remove(memory_path)
                except OSError:
                    pass
            return True
        # Legacy embedded fallback: mutate the raw index slot.
        raw = self.presets.get(slot_id) if slot_id == "custom" else None
        if raw is None:
            for template in self.presets.get("user_templates", []) or []:
                if isinstance(template, dict) and template.get("id") == slot_id:
                    raw = template
                    break
        if isinstance(raw, dict):
            raw["persona_memory"] = memory
            return True
        return False

    def resync(self) -> bool:
        """Make persona directories win after a backup/restore merge.

        A restored presets.json can carry stale embedded prompt/memory text
        for dir-backed personas. For every slot whose directory exists on
        disk, the directory is authoritative: the slot is rebuilt thin from
        persona.json plus the structural keys, so restored embedded text can
        neither shadow nor drift from the files. Slots without a directory
        are spilled by the normal migration afterwards.
        """
        slots: List[Any] = [("custom", self.presets.get("custom"))]
        for template in self.presets.get("user_templates", []) or []:
            if isinstance(template, dict):
                slots.append((str(template.get("id") or ""), template))
        changed = False
        for slot_id, slot in slots:
            if not isinstance(slot, dict):
                continue
            # The directory for a slot is deterministic by convention
            # (personas/<id>), so resync checks it even when a restored
            # legacy slot lost its "dir" pointer — otherwise the migration
            # that runs afterwards would spill the restored stale text over
            # the current directory content.
            dir_rel = str(slot.get("dir") or "").strip()
            if not dir_rel and slot_id and slot_id != "custom":
                dir_rel = f"{self.PERSONA_DIR_NAME}/{slot_id}"
            elif not dir_rel:
                dir_rel = f"{self.PERSONA_DIR_NAME}/custom"
            abs_dir = self._abs_persona_dir(dir_rel)
            if not (abs_dir and os.path.isdir(abs_dir)):
                continue
            config = self._read_persona_config(abs_dir)
            config["dir"] = dir_rel
            config["prompt_file"] = str(slot.get("prompt_file") or "")
            if slot_id == "custom":
                self.presets["custom"] = config
            else:
                self.presets["user_templates"] = [
                    config
                    if (isinstance(t, dict) and t.get("id") == slot_id)
                    else t
                    for t in self.presets.get("user_templates", [])
                ]
            changed = True
        if changed:
            self.save(self.presets)
        self._migrate_to_dirs(self.presets)
        return True

    def get_group_presets(self) -> list:
        """Get saved group chat presets."""
        return self.presets.get("group_presets", [])

    def save_group_presets(self, groups: list) -> bool:
        """Save group chat presets."""
        self.presets["group_presets"] = groups
        return self.save(self.presets)
