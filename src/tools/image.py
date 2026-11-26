"""Image-domain tool implementations.

Extracted from tool_implementations.py as part of slice 1 (#4082/#4071).
Holds the edit_image (gallery) tool.
``src.tool_implementations`` re-exports these for backward compatibility.
``_INTERNAL_BASE`` still lives in tool_implementations.py and is pulled back
function-locally here.
"""
import asyncio
import hashlib
import io
import uuid
import re
import base64
import mimetypes
from pathlib import Path
from typing import Dict, Optional

from src.tools._common import _parse_tool_args


async def do_fetch_image(content: str, owner: Optional[str] = None) -> Dict:
    """Fetch an image from a URL or local path for vision analysis.

    Returns ``image_data_url`` (data: URL) so the agent loop can inject it
    as a vision message in the next round. Pass save_to_gallery=true to
    also store it in the user's gallery.
    """
    try:
        args = _parse_tool_args(content)
    except ValueError:
        return {"error": "Invalid JSON arguments", "exit_code": 1}

    url = args.get("url", "")
    path = args.get("path", "")
    # Only the schema's literal JSON boolean true opts into a durable write.
    # bool("false") is True in Python and used to create an unexpected gallery
    # row while the capability classifier correctly saw no write requested.
    save_to_gallery = args.get("save_to_gallery", False) is True

    if not url and not path:
        return {"error": "url or path is required", "exit_code": 1}

    try:
        from src.media_ingress import limits_from_env

        max_image_bytes = limits_from_env().max_image_source_bytes
        if url:
            from src.outbound_fetch import _get_public_url

            # Use the canonical SSRF-guarded, DNS-pinned redirect reader. The
            # previous direct AsyncClient followed redirects to private hosts
            # and buffered an unbounded response before the model ever saw it.
            resp = await asyncio.to_thread(
                _get_public_url,
                url,
                headers={"Accept": "image/*"},
                timeout=60,
                max_bytes=max_image_bytes,
            )
            resp.raise_for_status()
            if resp.truncated:
                return {
                    "error": f"Image exceeds the {max_image_bytes}-byte source limit",
                    "exit_code": 1,
                }
            raw = resp.content
            content_type = resp.headers.get("content-type", "").split(";")[0].strip() or "application/octet-stream"
            suggested_name = Path(url).name or "fetched_image"
        else:
            p = Path(path).expanduser()
            if not p.is_file():
                return {"error": f"Image file not found: {path}", "exit_code": 1}
            # Bound local reads as well; read one extra byte to detect an
            # oversized/racing file without buffering the whole thing first.
            with p.open("rb") as source:
                raw = source.read(max_image_bytes + 1)
            if len(raw) > max_image_bytes:
                return {
                    "error": f"Image exceeds the {max_image_bytes}-byte source limit",
                    "exit_code": 1,
                }
            content_type = mimetypes.guess_type(str(p))[0] or "application/octet-stream"
            suggested_name = p.name

        if not content_type or not content_type.startswith("image/"):
            return {"error": f"Not an image: {content_type}", "exit_code": 1}

        b64 = base64.b64encode(raw).decode("ascii")
        image_data_url = f"data:{content_type};base64,{b64}"

        result: Dict = {
            "output": f"Fetched image ({suggested_name}, {len(raw)} bytes)",
            "exit_code": 0,
            "image_data_url": image_data_url,
            "image_url": image_data_url,
            "image_name": suggested_name,
            "image_size": len(raw),
        }

        if save_to_gallery:
            from src.database import GalleryImage, SessionLocal
            db = SessionLocal()
            try:
                img = GalleryImage(
                    filename=suggested_name,
                    prompt=args.get("prompt", ""),
                    model="fetch_image",
                    size=str(len(raw)),
                    quality="",
                    owner=owner,
                )
                db.add(img)
                db.commit()
                db.refresh(img)
                result["image_id"] = img.id
                result["gallery_saved"] = True
            except Exception as e:
                db.rollback()
                result["gallery_error"] = str(e)
            finally:
                db.close()

        return result

    except Exception as e:
        return {"error": str(e), "exit_code": 1}


async def do_edit_image(content: str, owner: Optional[str] = None, *, incognito: bool = False) -> Dict:
    """Create an owner-scoped edited copy of a gallery image."""
    try:
        args = _parse_tool_args(content)
    except ValueError:
        return {"error": "Invalid JSON arguments", "exit_code": 1}
    image_id = args.get("image_id", "")
    action = args.get("action", "")
    if not image_id or not action:
        return {"error": "image_id and action are required", "exit_code": 1}
    if action not in {"prompt", "upscale", "rembg"}:
        return {
            "error": f"Unsupported edit action: {action}. Use prompt, upscale or rembg.",
            "exit_code": 1,
        }

    if str(image_id).startswith('odysseus://attachment/'):
        from src.tool_utils import get_upload_handler
        from src.settings import load_settings
        ref = re.fullmatch(r'odysseus://attachment/([A-Za-z0-9_-]+(?:\.[A-Za-z0-9]+)?)', image_id)
        handler = get_upload_handler()
        info = handler.resolve_upload(ref[1], owner=owner, allow_admin=False) if ref and owner and handler else None
        if not info or not info.get('path') or not handler.is_image_file(info.get('name') or info.get('id') or ref[1], info.get('mime', '')):
            return {'error': 'Uploaded image not found or not accessible', 'exit_code': 1}
        if action != 'prompt':
            return {'error': 'Uploaded images support action=prompt here', 'exit_code': 1}
        if not load_settings().get('image_gen_enabled', True):
            return {'error': 'Image generation is disabled by the administrator.', 'exit_code': 1}
        from src.ai_interaction import do_edit_image as edit_with_model
        return await edit_with_model(str(args.get('prompt') or '').strip(), info['path'], owner=owner, size='auto', incognito=incognito)

    from core.database import GalleryImage, SessionLocal
    from src.constants import GENERATED_IMAGES_DIR

    db = SessionLocal()
    try:
        q = db.query(GalleryImage).filter(
            GalleryImage.id == image_id,
            GalleryImage.is_active == True,  # noqa: E712
        )
        # A tool call without an owner must never fall through to another
        # user's gallery row.
        q = q.filter(GalleryImage.owner == owner) if owner else q.filter(False)
        source = q.first()
        if not source:
            return {"error": "Image not found", "exit_code": 1}

        root = Path(GENERATED_IMAGES_DIR).resolve()
        source_name = Path(str(source.filename or "")).name
        source_path = (root / source_name).resolve()
        if source_name != source.filename or source_path.parent != root or not source_path.is_file():
            return {"error": "Image file not found", "exit_code": 1}

        if action == "prompt":
            from src.settings import load_settings
            if not load_settings().get('image_gen_enabled', True):
                return {"error": "Image generation is disabled by the administrator.", "exit_code": 1}
            prompt = str(args.get('prompt') or '').strip()
            if not prompt:
                return {"error": "prompt is required for instruction-based editing", "exit_code": 1}
            session_id = source.session_id
            db.close()
            from src.ai_interaction import do_edit_image as edit_with_model
            return await edit_with_model(prompt, str(source_path), session_id=session_id, owner=owner, size='auto', incognito=incognito)

        from PIL import Image

        with Image.open(source_path) as opened:
            image = opened.convert("RGBA")
            if action == "upscale":
                try:
                    scale = int(args.get("scale") or 2)
                except (TypeError, ValueError):
                    scale = 2
                if scale not in {2, 4}:
                    return {"error": "scale must be 2 or 4", "exit_code": 1}
                image = image.resize(
                    (image.width * scale, image.height * scale),
                    Image.Resampling.LANCZOS,
                )
            else:
                try:
                    from rembg import remove
                except ImportError:
                    return {
                        "error": "Background removal is not installed. Install the rembg optional dependency.",
                        "exit_code": 1,
                    }
                image = remove(image)

            output = io.BytesIO()
            image.save(output, format="PNG")
            output_bytes = output.getvalue()
            width, height = image.size

        if incognito:
            import base64
            return {
                'output': f'Image edited ({action}). Private result, not saved to gallery.',
                'exit_code': 0, 'image_id': None,
                'image_url': 'data:image/png;base64,' + base64.b64encode(output_bytes).decode('ascii'),
                'image_prompt': source.prompt or action, 'image_model': f'edit_image:{action}',
                'image_size': f'{width}x{height}', 'image_quality': source.quality or '',
            }

        root.mkdir(parents=True, exist_ok=True)
        filename = f"{uuid.uuid4().hex[:12]}.png"
        (root / filename).write_bytes(output_bytes)
        new_id = str(uuid.uuid4())
        derived = GalleryImage(
            id=new_id,
            filename=filename,
            prompt=source.prompt or action,
            caption=source.caption,
            model=f"edit_image:{action}",
            size=f"{width}x{height}",
            quality=source.quality,
            tags=source.tags,
            ai_tags=source.ai_tags,
            session_id=source.session_id,
            album_id=source.album_id,
            owner=owner,
            file_hash=hashlib.sha256(output_bytes).hexdigest(),
            file_size=len(output_bytes),
            width=width,
            height=height,
        )
        db.add(derived)
        db.commit()
        return {
            "output": f"Image edited ({action}). New image ID: {new_id}",
            "exit_code": 0,
            "image_id": new_id,
            "image_url": f"/api/generated-image/{filename}",
            "image_prompt": derived.prompt,
            "image_model": derived.model,
            "image_size": derived.size,
            "image_quality": derived.quality or "",
        }
    except Exception as e:
        db.rollback()
        return {"error": str(e), "exit_code": 1}
    finally:
        db.close()
