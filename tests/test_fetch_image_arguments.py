"""Image-fetch argument types must match its capability classification."""

import json
from types import SimpleNamespace

import pytest

from src.tools.image import do_fetch_image


@pytest.mark.asyncio
@pytest.mark.parametrize("value", ["false", "true", 1, 0])
async def test_gallery_write_requires_literal_json_true(tmp_path, value):
    image = tmp_path / "pixel.png"
    image.write_bytes(b"not-a-real-png-but-valid-for-the-fetch-boundary")

    result = await do_fetch_image(json.dumps({
        "path": str(image),
        "save_to_gallery": value,
    }))

    assert result["exit_code"] == 0
    assert "gallery_saved" not in result
    assert "gallery_error" not in result


@pytest.mark.asyncio
async def test_local_image_read_is_size_capped(tmp_path, monkeypatch):
    from src.media_ingress import MediaIngressLimits

    image = tmp_path / "large.png"
    image.write_bytes(b"12345")
    monkeypatch.setattr(
        "src.media_ingress.limits_from_env",
        lambda: MediaIngressLimits(max_image_source_bytes=4),
    )

    result = await do_fetch_image(json.dumps({"path": str(image)}))

    assert result["exit_code"] == 1
    assert "4-byte source limit" in result["error"]


@pytest.mark.asyncio
async def test_remote_image_uses_guarded_reader_and_rejects_truncation(monkeypatch):
    from src.media_ingress import MediaIngressLimits

    monkeypatch.setattr(
        "src.media_ingress.limits_from_env",
        lambda: MediaIngressLimits(max_image_source_bytes=1234),
    )
    calls = []

    def fake_get(url, **kwargs):
        calls.append((url, kwargs))
        return SimpleNamespace(
            headers={"content-type": "image/png"},
            content=b"partial",
            truncated=True,
            raise_for_status=lambda: None,
        )

    monkeypatch.setattr("src.outbound_fetch._get_public_url", fake_get)
    result = await do_fetch_image(json.dumps({"url": "https://example.com/a.png"}))

    assert result["exit_code"] == 1
    assert "1234-byte source limit" in result["error"]
    assert calls == [("https://example.com/a.png", {
        "headers": {"Accept": "image/*"},
        "timeout": 60,
        "max_bytes": 1234,
    })]
