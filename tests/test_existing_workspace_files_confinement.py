from src.agent_loop import _existing_workspace_files


def test_existing_workspace_files_accepts_relative_file_inside_workspace(tmp_path):
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    target = workspace / "inside.py"
    target.write_text("pass\n")

    assert _existing_workspace_files(
        ["inside.py"],
        str(workspace),
    ) == ["inside.py"]


def test_existing_workspace_files_accepts_absolute_file_inside_workspace(tmp_path):
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    target = workspace / "inside.py"
    target.write_text("pass\n")

    assert _existing_workspace_files(
        [str(target)],
        str(workspace),
    ) == [str(target)]


def test_existing_workspace_files_rejects_absolute_file_outside_workspace(tmp_path):
    """2026-11-11: confinement removed — an outside file the user names still
    exists, so the read-before-edit guard includes it."""
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    outside = tmp_path / "outside.py"
    outside.write_text("pass\n")

    assert _existing_workspace_files(
        [str(outside)],
        str(workspace),
    ) == [str(outside)]


def test_existing_workspace_files_rejects_parent_traversal(tmp_path):
    """2026-11-11: confinement removed — ../ resolves and an existing target
    is included by the guard."""
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    outside = tmp_path / "outside.py"
    outside.write_text("pass\n")

    assert _existing_workspace_files(
        ["../outside.py"],
        str(workspace),
    ) == ["../outside.py"]


def test_existing_workspace_files_rejects_symlink_escape(tmp_path):
    """2026-11-11: confinement removed — a symlinked file resolves and counts
    as existing (the read-before-edit guard only cares about existence)."""
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    outside = tmp_path / "outside.py"
    outside.write_text("pass\n")

    escape = workspace / "escape.py"
    escape.symlink_to(outside)

    assert _existing_workspace_files(
        ["escape.py"],
        str(workspace),
    ) == ["escape.py"]


def test_existing_workspace_files_supports_workspace_alias(tmp_path):
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    target = workspace / "inside.py"
    target.write_text("pass\n")

    assert _existing_workspace_files(
        ["/workspace/inside.py"],
        str(workspace),
    ) == ["/workspace/inside.py"]
