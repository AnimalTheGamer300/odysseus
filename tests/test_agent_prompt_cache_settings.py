"""Every setting consumed by the cached base prompt must bust its cache."""

import pytest

import src.agent_loop as agent_loop


@pytest.mark.parametrize("initial,updated", [(False, True), (True, False)])
def test_image_generation_toggle_invalidates_cached_tool_prompt(
    monkeypatch, initial, updated
):
    state = {"enabled": initial}
    monkeypatch.setattr(
        agent_loop,
        "get_setting",
        lambda key, default=None: (
            state["enabled"] if key == "image_gen_enabled" else default
        ),
        raising=False,
    )

    def build_prompt():
        messages, _ = agent_loop._build_system_prompt(
            [{"role": "user", "content": "make an image"}],
            "gpt-4o",
            None,
            None,
            disabled_tools=set(),
            needs_admin=False,
            suppress_local_context=True,
            suppress_skills=True,
        )
        return next(m["content"] for m in messages if m.get("role") == "system")

    monkeypatch.setattr(agent_loop, "_cached_base_prompt", None)
    monkeypatch.setattr(agent_loop, "_cached_base_prompt_key", None)
    build_prompt()

    state["enabled"] = updated
    cached_result = build_prompt()
    assert ("`generate_image`" in cached_result) is updated

    monkeypatch.setattr(agent_loop, "_cached_base_prompt", None)
    monkeypatch.setattr(agent_loop, "_cached_base_prompt_key", None)
    assert cached_result == build_prompt()
