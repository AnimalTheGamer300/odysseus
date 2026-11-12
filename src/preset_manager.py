import os
import json
import uuid
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class PresetManager:
    # The IRIS system prompt lives here as a single markdown file (2026-11-12,
    # Sir's call). presets.json keeps only the pointer, so the prompt is
    # editable outside the frontend UI, diffable in git, and IRIS's own Rule 12
    # self-evolution writes land live without a copy step.
    IRIS_PROMPT_FILE = "/run/media/crao/BTnvme/LLM/Sandbox/iris-prompt.md"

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
        self.presets_file = os.path.join(data_dir, "presets.json")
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
            return presets
        except Exception as e:
            logger.error(f"Error loading presets: {e}")
            return self.DEFAULT_PRESETS.copy()
    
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
    
    @staticmethod
    def _resolve_prompt_text(preset: Any) -> str:
        """Return a preset's system prompt, preferring its prompt_file.

        The file wins when a pointer is set, and it is read on every call so
        a hand-edit (or IRIS's own Rule 12 self-evolution write) goes live
        without a restart — same per-request read the vision protocol prompt
        uses in routes/chat_helpers.py. A missing or unreadable file falls
        back to whatever embedded text the JSON still carries, so a bad path
        degrades instead of blanking the persona.
        """
        if not isinstance(preset, dict):
            return ""
        path = str(preset.get("prompt_file") or "").strip()
        if not path:
            return str(preset.get("system_prompt") or "")
        try:
            with open(path, encoding="utf-8") as f:
                return f.read()
        except Exception:
            logger.warning("prompt_file unreadable, serving embedded fallback: %s", path)
            return str(preset.get("system_prompt") or "")

    def _hydrated(self, preset: Any) -> Dict[str, Any]:
        """Copy a preset with its system_prompt resolved from prompt_file."""
        if not isinstance(preset, dict):
            return preset
        out = dict(preset)
        out["system_prompt"] = self._resolve_prompt_text(preset)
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
        current = self.presets.get("custom") if isinstance(self.presets, dict) else {}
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
        # File-backed personas keep their prompt on disk. Write it there and
        # store only the pointer in presets.json, so there is never a second
        # (stale) copy of the prompt to drift from — the exact disease this
        # whole feature exists to cure. Non-file-backed presets keep the
        # embedded text, exactly as before.
        prompt_file = ""
        if isinstance(current, dict):
            prompt_file = str(current.get("prompt_file") or "").strip()
        embedded_prompt = system_prompt
        if prompt_file:
            if self._write_prompt_path(prompt_file, system_prompt):
                embedded_prompt = ""
            else:
                logger.warning(
                    "Custom persona is file-backed but the write failed; "
                    "keeping the embedded prompt so the persona still serves."
                )
        self.presets["custom"] = {
            "name": name or "Custom",
            "character_name": name,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "system_prompt": embedded_prompt,
            "prompt_file": prompt_file,
            "inject_prefix": inject_prefix,
            "inject_suffix": inject_suffix,
            "thinking_mode": thinking_mode if thinking_mode in {"on", "off"} else "",
            "show_persona_name": bool(show_persona_name),
            "enabled": enabled,
            "persona_memory": persona_memory if enabled and name else "",
            "persona_memory_schema": persona_memory_schema if enabled and name else "general",
        }
        return self.save(self.presets)
    
    def get_all(self) -> Dict[str, Any]:
        """Get all presets, with every prompt_file resolved."""
        return {k: self._hydrated(v) for k, v in self.presets.items()}

    def get_user_templates(self) -> list:
        """Get user-saved character templates, file-backed prompts resolved."""
        return [self._hydrated(t) for t in self.presets.get("user_templates", [])]

    def save_user_template(self, template: dict) -> bool:
        """Save a new user template or update existing by id."""
        # A file-backed template keeps its prompt on disk, matching
        # update_custom: write the prompt to the file, store only the
        # pointer, so the two can never drift apart.
        if isinstance(template, dict) and str(template.get("prompt_file") or "").strip():
            _pfile = str(template["prompt_file"]).strip()
            if self._write_prompt_path(_pfile, str(template.get("system_prompt") or "")):
                template = dict(template)
                template["system_prompt"] = ""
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
        """Delete a user template by id."""
        templates = self.presets.get("user_templates", [])
        self.presets["user_templates"] = [t for t in templates if t.get("id") != template_id]
        return self.save(self.presets)

    def update_persona_memory(self, name: str, memory: str) -> bool:
        """Persist auto-maintained continuity notes for a saved/active persona."""
        name = (name or "").strip()
        memory = (memory or "").strip()
        if not name:
            return False

        changed = False
        custom = self.presets.get("custom")
        if isinstance(custom, dict) and custom.get("character_name") == name:
            if custom.get("persona_memory", "") != memory:
                custom["persona_memory"] = memory
                changed = True

        templates = self.presets.get("user_templates", [])
        if isinstance(templates, list):
            for template in templates:
                if isinstance(template, dict) and template.get("name") == name:
                    if template.get("persona_memory", "") != memory:
                        template["persona_memory"] = memory
                        changed = True

        return self.save(self.presets) if changed else True

    def get_group_presets(self) -> list:
        """Get saved group chat presets."""
        return self.presets.get("group_presets", [])

    def save_group_presets(self, groups: list) -> bool:
        """Save group chat presets."""
        self.presets["group_presets"] = groups
        return self.save(self.presets)
