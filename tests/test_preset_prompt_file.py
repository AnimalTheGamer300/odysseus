"""Guard for the file-backed persona prompt (prompt_file).

Presets used to keep every persona's system prompt inside the single
data/presets.json blob, which made the IRIS prompt unreadable outside the
frontend UI and forced a manual copy step for every self-evolution edit.
`custom` (and any user template) can now point at a markdown file instead:

  * read  -> the FILE wins, hydrated per request (hand-edits go live,
            no restart); a missing file degrades to the embedded text
            rather than blanking the persona
  * write -> the prompt goes to the file and presets.json stores ONLY the
            pointer, so a stale second copy can never drift again
  * heal  -> a dropped pointer is re-pointed at the known IRIS prompt, but
            never for a fresh install with an empty custom slot

Loaded by file path rather than `import src.preset_manager` so this test
never drags in the app's import graph.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest

PRESET_MANAGER = Path(__file__).resolve().parents[1] / "src" / "preset_manager.py"


def _load_module():
    spec = importlib.util.spec_from_file_location("_preset_manager_under_test", PRESET_MANAGER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture()
def pm(tmp_path):
    """A PresetManager rooted at a throwaway data dir."""
    return _load_module().PresetManager(str(tmp_path))


def _seed(data_dir: Path, custom: dict) -> Path:
    (data_dir / "presets.json").write_text(json.dumps({"custom": custom}), encoding="utf-8")
    return data_dir / "presets.json"


class TestPromptFileWins:
    def test_file_content_is_served(self, pm, tmp_path):
        prompt_file = tmp_path / "iris.md"
        prompt_file.write_text("FROM FILE", encoding="utf-8")
        pm.presets["custom"] = {
            "name": "I.R.I.S.",
            "system_prompt": "STALE EMBEDDED",
            "prompt_file": str(prompt_file),
            "enabled": True,
        }
        assert pm.get("custom")["system_prompt"] == "FROM FILE"

    def test_get_all_hydrates_every_slot(self, pm, tmp_path):
        prompt_file = tmp_path / "iris.md"
        prompt_file.write_text("FROM FILE", encoding="utf-8")
        pm.presets["custom"] = {
            "name": "I.R.I.S.",
            "system_prompt": "",
            "prompt_file": str(prompt_file),
            "enabled": True,
        }
        assert pm.get_all()["custom"]["system_prompt"] == "FROM FILE"

    def test_reads_are_live_not_cached(self, pm, tmp_path):
        """The whole point: a hand-edit is live with no restart/reload."""
        prompt_file = tmp_path / "iris.md"
        prompt_file.write_text("VERSION ONE", encoding="utf-8")
        pm.presets["custom"] = {"name": "I.R.I.S.", "prompt_file": str(prompt_file), "enabled": True}
        assert pm.get("custom")["system_prompt"] == "VERSION ONE"
        prompt_file.write_text("VERSION TWO", encoding="utf-8")
        assert pm.get("custom")["system_prompt"] == "VERSION TWO"

    def test_missing_file_falls_back_to_embedded(self, pm, tmp_path):
        pm.presets["custom"] = {
            "name": "I.R.I.S.",
            "system_prompt": "EMBEDDED FALLBACK",
            "prompt_file": str(tmp_path / "does-not-exist.md"),
            "enabled": True,
        }
        # Degrades instead of blanking the persona.
        assert pm.get("custom")["system_prompt"] == "EMBEDDED FALLBACK"

    def test_non_file_backed_preset_is_untouched(self, pm, tmp_path):
        pm.presets["code_analyze"] = {"name": "Code Analyze", "system_prompt": "EMBEDDED ONLY"}
        assert pm.get("code_analyze")["system_prompt"] == "EMBEDDED ONLY"
        assert pm.get_all()["code_analyze"]["system_prompt"] == "EMBEDDED ONLY"


class TestWritesGoToTheFile:
    def test_update_custom_writes_file_and_stores_only_pointer(self, pm, tmp_path):
        prompt_file = tmp_path / "iris.md"
        prompt_file.write_text("OLD ON DISK", encoding="utf-8")
        pm.presets["custom"] = {
            "name": "I.R.I.S.",
            "character_name": "I.R.I.S.",
            "system_prompt": "",
            "prompt_file": str(prompt_file),
            "enabled": True,
        }
        ok = pm.update_custom(0.4, 32768, "NEW PROMPT TEXT", name="I.R.I.S.", enabled=True)
        assert ok
        # The file got the new prompt...
        assert prompt_file.read_text(encoding="utf-8") == "NEW PROMPT TEXT"
        # ...and the index slot is THIN (option B): dir pointer + external
        # prompt_file, with no config and no prompt text at all.
        stored = pm.presets["custom"]
        assert stored == {
            "dir": "personas/custom",
            "prompt_file": str(prompt_file),
        }
        # And a read still resolves it straight from disk.
        assert pm.get("custom")["system_prompt"] == "NEW PROMPT TEXT"

    def test_update_custom_without_external_pointer_uses_the_dir_file(self, pm, tmp_path):
        pm.presets["custom"] = {"name": "Custom", "system_prompt": "OLD", "enabled": True}
        assert pm.update_custom(0.4, 32768, "NEW", name="", enabled=True)
        # Option B: no external prompt_file means the prompt lives in the
        # persona directory, and the index slot stays thin.
        stored = pm.presets["custom"]
        assert stored["dir"] == "personas/custom"
        dir_prompt = Path(pm.data_dir) / "personas" / "custom" / "system_prompt.md"
        assert dir_prompt.read_text(encoding="utf-8") == "NEW"
        assert pm.get("custom")["system_prompt"] == "NEW"

    def test_write_prompt_file_refuses_non_file_backed(self, pm, tmp_path):
        pm.presets["custom"] = {"name": "Custom", "enabled": True}
        assert pm.write_prompt_file("custom", "nope") is False

    def test_write_prompt_file_is_atomic_and_readable(self, pm, tmp_path):
        prompt_file = tmp_path / "iris.md"
        prompt_file.write_text("OLD", encoding="utf-8")
        pm.presets["custom"] = {"name": "I.R.I.S.", "prompt_file": str(prompt_file), "enabled": True}
        assert pm.write_prompt_file("custom", "NEW") is True
        assert prompt_file.read_text(encoding="utf-8") == "NEW"
        # No tmp sibling left behind by the os.replace dance.
        assert [p.name for p in tmp_path.iterdir() if ".tmp." in p.name] == []

    def test_template_with_prompt_file_writes_to_disk(self, pm, tmp_path):
        prompt_file = tmp_path / "template.md"
        prompt_file.write_text("OLD TEMPLATE", encoding="utf-8")
        ok = pm.save_user_template({
            "id": "user-abc",
            "name": "Kankichi",
            "system_prompt": "NEW TEMPLATE",
            "prompt_file": str(prompt_file),
        })
        assert ok
        assert prompt_file.read_text(encoding="utf-8") == "NEW TEMPLATE"
        # The RAW stored slot is thin (option B): id + dir + external pointer.
        stored_raw = pm.presets["user_templates"][0]
        assert stored_raw == {
            "id": "user-abc",
            "dir": "personas/user-abc",
            "prompt_file": str(prompt_file),
        }
        # The hydrated view (what the UI and chat path see) shows the file's
        # content, which is the whole point.
        assert pm.get_user_templates()[0]["system_prompt"] == "NEW TEMPLATE"


class TestHealRepointsADroppedPointer:
    def _fresh_manager(self, data_dir: Path, custom: dict, prompt_file: Path):
        module = _load_module()
        original = module.PresetManager.IRIS_PROMPT_FILE
        module.PresetManager.IRIS_PROMPT_FILE = str(prompt_file)
        try:
            _seed(data_dir, custom)
            return module.PresetManager(str(data_dir))
        finally:
            module.PresetManager.IRIS_PROMPT_FILE = original

    def test_repoints_when_embedded_text_exists_and_file_exists(self, tmp_path):
        prompt_file = tmp_path / "iris.md"
        prompt_file.write_text("THE REAL PROMPT", encoding="utf-8")
        pm = self._fresh_manager(
            tmp_path,
            {"name": "I.R.I.S.", "system_prompt": "STALE EMBEDDED", "enabled": True},
            prompt_file,
        )
        assert pm.presets["custom"]["prompt_file"] == str(prompt_file)
        assert pm.get("custom")["system_prompt"] == "THE REAL PROMPT"

    def test_never_repoints_a_fresh_empty_persona(self, tmp_path):
        """A brand-new install must not be silently bound to another file."""
        prompt_file = tmp_path / "iris.md"
        prompt_file.write_text("SOMEBODY ELSES PROMPT", encoding="utf-8")
        pm = self._fresh_manager(
            tmp_path,
            {"name": "Custom", "system_prompt": "", "enabled": False},
            prompt_file,
        )
        assert pm.presets["custom"].get("prompt_file") or "" == ""
        assert pm.get("custom")["system_prompt"] == ""

    def test_never_repoints_when_the_target_file_is_absent(self, tmp_path):
        pm = self._fresh_manager(
            tmp_path,
            {"name": "I.R.I.S.", "system_prompt": "STALE EMBEDDED", "enabled": True},
            tmp_path / "nope.md",
        )
        assert pm.presets["custom"].get("prompt_file") or "" == ""


class TestIrisPromptFileTarget:
    def test_the_class_constant_points_at_the_live_prompt(self):
        target = Path(_load_module().PresetManager.IRIS_PROMPT_FILE)
        assert target.name == "iris-prompt.md"
        assert target.exists(), f"IRIS_PROMPT_FILE does not resolve: {target}"
        # The presets.json custom slot must actually point at it, or the
        # feature is wired but not switched on.
        presets = json.loads(
            (Path(__file__).resolve().parents[1] / "data" / "presets.json").read_text(encoding="utf-8")
        )
        assert str(presets["custom"].get("prompt_file") or "") == str(target)
        # And the single-copy invariant: nothing stale left embedded.
        assert (presets["custom"].get("system_prompt") or "") == ""


class TestOptionBPersonaDirs:
    """Option B: every persona lives in data/personas/<id>/ — persona.json
    (config), system_prompt.md (prompt), persona_memory.md (continuity
    notes) — and presets.json keeps only thin pointer slots."""

    def _isolated_manager(self, tmp_path, custom, mutate=None):
        """Manager over a seeded presets.json with IRIS_PROMPT_FILE pointed
        at a throwaway path.

        The load()-time heal re-points a seeded custom persona (embedded
        text, no pointer) at the real IRIS_PROMPT_FILE — and a test that
        then saves that persona writes straight into Sir's live prompt
        file. That is exactly how the file got clobbered to "CURRENT
        PROMPT" on 2026-11-12. Every manager in this class must go through
        this helper so the heal can only ever reach a throwaway path.
        """
        module = _load_module()
        original = module.PresetManager.IRIS_PROMPT_FILE
        module.PresetManager.IRIS_PROMPT_FILE = str(tmp_path / "heal-target.md")
        try:
            _seed(tmp_path, custom)
            if mutate:
                mutate(tmp_path)
            return module.PresetManager(str(tmp_path))
        finally:
            module.PresetManager.IRIS_PROMPT_FILE = original

    def test_migration_spills_templates_and_thins_the_index(self, tmp_path):
        def _add_template(data_dir):
            presets = json.loads((data_dir / "presets.json").read_text(encoding="utf-8"))
            presets["user_templates"] = [{
                "id": "user-abc", "name": "Kankichi", "temperature": 0.5,
                "system_prompt": "KANKICHI PROMPT", "persona_memory": "KANKICHI NOTES",
            }]
            (data_dir / "presets.json").write_text(json.dumps(presets), encoding="utf-8")

        (tmp_path / "iris.md").write_text("IRIS PROMPT", encoding="utf-8")
        pm = self._isolated_manager(
            tmp_path,
            {"name": "I.R.I.S.", "system_prompt": "", "enabled": True,
             "prompt_file": str(tmp_path / "iris.md")},
            mutate=_add_template,
        )

        # The template was spilled into its own directory...
        tdir = tmp_path / "personas" / "user-abc"
        assert (tdir / "persona.json").exists()
        assert (tdir / "system_prompt.md").read_text(encoding="utf-8") == "KANKICHI PROMPT"
        assert (tdir / "persona_memory.md").read_text(encoding="utf-8") == "KANKICHI NOTES"
        # ...the index slot is thin (id preserved — it is the join key)...
        assert pm.presets["user_templates"][0] == {
            "id": "user-abc", "dir": "personas/user-abc", "prompt_file": "",
        }
        # ...and hydration serves everything from the directory.
        hydrated = pm.get_user_templates()[0]
        assert hydrated["system_prompt"] == "KANKICHI PROMPT"
        assert hydrated["persona_memory"] == "KANKICHI NOTES"
        assert hydrated["temperature"] == 0.5

    def test_custom_keeps_its_external_pointer_and_is_never_duplicated(self, tmp_path):
        iris_file = tmp_path / "iris.md"
        iris_file.write_text("IRIS PROMPT", encoding="utf-8")
        pm = self._isolated_manager(
            tmp_path,
            {"name": "I.R.I.S.", "character_name": "I.R.I.S.",
             "system_prompt": "STALE", "enabled": True,
             "prompt_file": str(iris_file)},
        )
        # The prompt was NOT copied into the persona dir...
        assert not (tmp_path / "personas" / "custom" / "system_prompt.md").exists()
        # ...and reads still come from the external file.
        assert pm.get("custom")["system_prompt"] == "IRIS PROMPT"

    def test_persona_memory_round_trips_through_the_file(self, tmp_path):
        pm = self._isolated_manager(
            tmp_path,
            {"name": "I.R.I.S.", "character_name": "I.R.I.S.",
             "system_prompt": "P", "enabled": True},
        )
        assert pm.update_persona_memory("I.R.I.S.", "REMEMBERS THE THING")
        memory_file = tmp_path / "personas" / "custom" / "persona_memory.md"
        assert memory_file.read_text(encoding="utf-8") == "REMEMBERS THE THING"
        assert pm.get("custom")["persona_memory"] == "REMEMBERS THE THING"
        # Clearing the notes removes the file (old embedded-"" semantics).
        assert pm.update_persona_memory("I.R.I.S.", "")
        assert not memory_file.exists()

    def test_delete_user_template_removes_its_directory(self, tmp_path):
        pm = self._isolated_manager(
            tmp_path,
            {"name": "I.R.I.S.", "system_prompt": "P", "enabled": True},
        )
        pm.save_user_template({"id": "user-abc", "name": "Kankichi", "system_prompt": "T"})
        assert (tmp_path / "personas" / "user-abc").is_dir()
        assert pm.delete_user_template("user-abc")
        assert not (tmp_path / "personas" / "user-abc").exists()
        assert pm.presets["user_templates"] == []

    def test_resync_makes_directories_win_over_restored_text(self, tmp_path):
        pm = self._isolated_manager(
            tmp_path,
            {"name": "I.R.I.S.", "character_name": "I.R.I.S.",
             "system_prompt": "P", "enabled": True},
        )
        pm.update_custom(0.4, 1000, "CURRENT PROMPT", name="I.R.I.S.", enabled=True)
        # A restore drops a stale full slot back over the thin one.
        pm.presets["custom"] = {"name": "I.R.I.S.", "character_name": "I.R.I.S.",
                                "system_prompt": "RESTORED STALE", "enabled": True}
        assert pm.resync()
        # The directory won: no stale text left in the index...
        assert (pm.presets["custom"].get("system_prompt") or "") == ""
        # ...and reads serve the file, not the restore.
        assert pm.get("custom")["system_prompt"] == "CURRENT PROMPT"

    def test_crafted_dir_paths_cannot_escape_the_personas_root(self, tmp_path):
        pm = self._isolated_manager(
            tmp_path,
            {"name": "I.R.I.S.", "system_prompt": "P", "enabled": True},
        )
        assert pm._abs_persona_dir("../../Sandbox") is None
        assert pm._abs_persona_dir("personas/custom") is not None
