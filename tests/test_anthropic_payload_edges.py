"""Adversarial Anthropic payload shapes at the provider boundary."""

from src.llm_core import _build_anthropic_payload


def test_empty_tool_call_list_does_not_emit_empty_assistant_turn():
    payload = _build_anthropic_payload(
        "claude-x",
        [
            {"role": "assistant", "content": "", "tool_calls": []},
            {"role": "user", "content": "next"},
        ],
        0.7,
        100,
    )

    assert payload["messages"] == [{"role": "user", "content": "next"}]


def test_malformed_tool_entries_do_not_crash_or_emit_invalid_tool_use():
    payload = _build_anthropic_payload(
        "claude-x",
        [
            {"role": "assistant", "content": "working", "tool_calls": [None, {"id": "missing-name"}]},
            {"role": "user", "content": "next"},
        ],
        0.7,
        100,
    )

    assert payload["messages"] == [
        {"role": "assistant", "content": [{"type": "text", "text": "working"}]},
        {"role": "user", "content": "next"},
    ]


def test_tool_result_image_url_is_converted_to_anthropic_image_block():
    payload = _build_anthropic_payload(
        "claude-x",
        [
            {
                "role": "assistant",
                "content": "working",
                "tool_calls": [{
                    "id": "c1",
                    "type": "function",
                    "function": {"name": "fetch_image", "arguments": "{}"},
                }],
            },
            {
                "role": "tool",
                "tool_call_id": "c1",
                "content": [{
                    "type": "image_url",
                    "image_url": {"url": "data:image/png;base64,AA=="},
                }],
            },
        ],
        0.7,
        100,
    )

    result = payload["messages"][1]["content"][0]
    assert result["type"] == "tool_result"
    assert result["content"] == [{
        "type": "image",
        "source": {
            "type": "base64",
            "media_type": "image/png",
            "data": "AA==",
        },
    }]
