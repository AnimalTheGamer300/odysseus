"""Regression guards for fetch_image's folded chat presentation."""

import ast
from pathlib import Path
from types import SimpleNamespace


_REPO = Path(__file__).resolve().parent.parent


def _generated_image_emission_condition():
    tree = ast.parse((_REPO / "src" / "agent_loop.py").read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if not isinstance(node, ast.If):
            continue
        if any(
            isinstance(child, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "generated_image_data" for target in child.targets)
            for child in node.body
        ):
            return node.test
    raise AssertionError("generated_image emission branch not found")


def test_only_artwork_tools_emit_standalone_generated_image_events():
    condition = ast.Expression(_generated_image_emission_condition())
    result = {"image_url": "data:image/png;base64,iVBORw0KGgo="}

    def emits(tool):
        return bool(eval(compile(condition, "<generated-image guard>", "eval"), {
            "block": SimpleNamespace(tool_type=tool),
            "result": result,
        }))

    assert not emits("fetch_image")
    assert emits("generate_image")
    assert emits("edit_image")


def test_only_approved_artwork_tools_emit_standalone_generated_image_events():
    tree = ast.parse((_REPO / "src" / "agent_loop.py").read_text(encoding="utf-8"))
    condition = next(
        node.test
        for node in ast.walk(tree)
        if isinstance(node, ast.If)
        and any(isinstance(child, ast.Name) and child.id == "approved_result" for child in ast.walk(node.test))
        and any(isinstance(child, ast.Constant) and child.value == "generated_image" for child in ast.walk(node))
    )
    result = {"image_url": "data:image/png;base64,iVBORw0KGgo="}

    def emits(tool):
        return bool(eval(compile(ast.Expression(condition), "<approved-generated-image guard>", "eval"), {
            "approved": SimpleNamespace(tool_name=tool),
            "approved_result": result,
        }))

    assert not emits("fetch_image")
    assert emits("generate_image")
    assert emits("edit_image")
