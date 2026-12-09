"""ComfyUI custom nodes for Nano Banana 3 via live BeatAPI (nano-banana-3-beta)."""
from __future__ import annotations

import io
import urllib.request
from typing import Any, Dict, Tuple

from .beatapi_client import (
    DEFAULT_MODEL,
    extract_media_url,
    resolve_model,
    submit_and_poll,
    tensor_to_png_bytes,
    upload_png_bytes,
)

MODELS = ["nano-banana-3-beta","nano-banana-2.1","nano-banana-pro","nano-banana-2"]
RESOLUTIONS = ["1K", "2K", "4K", "8K"]
ASPECT_RATIOS = ["1:1","1:4","1:8","2:3","3:2","3:4","4:1","4:3","4:5","5:4","8:1","9:16","16:9","21:9","auto"]


def _url_to_comfy_image(url: str) -> Any:
    import numpy as np
    from PIL import Image

    with urllib.request.urlopen(url, timeout=60) as resp:
        raw = resp.read()
    img = Image.open(io.BytesIO(raw)).convert("RGBA")
    arr = np.asarray(img, dtype=np.float32) / 255.0
    try:
        import torch
        return torch.from_numpy(arr)[None, ...]
    except ImportError:
        return arr[None, ...]


class BeatAPINanoBanana3ImageNode:
    """Generate, edit, upscale (2K-8K), or layer-split images with live BeatAPI nano-banana-3-beta."""

    CATEGORY = "BeatAPI/Nano Banana 3"
    RETURN_TYPES = ("IMAGE", "STRING", "STRING")
    RETURN_NAMES = ("image", "image_url", "task_id")
    FUNCTION = "generate"

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        return {
            "required": {
                "prompt": ("STRING", {"multiline": True, "default": ""}),
                "model": (MODELS, {"default": DEFAULT_MODEL}),
                "resolution": (RESOLUTIONS, {"default": "1K"}),
                "aspect_ratio": (ASPECT_RATIOS, {"default": "1:1"}),
                "output_format": (["png", "jpeg"], {"default": "png"}),
            },
            "optional": {
                "api_key": ("STRING", {"default": "", "multiline": False}),
                "custom_model_override": ("STRING", {"default": ""}),
                "mode": (["generate_or_edit", "upscale", "layers"], {"default": "generate_or_edit"}),
                "background": (["auto", "opaque", "transparent"], {"default": "auto"}),
                "document_pdf_url": ("STRING", {"default": ""}),
                "video_url": ("STRING", {"default": ""}),
                "reference_image_1": ("IMAGE",),
                "reference_image_2": ("IMAGE",),
                "poll_timeout": ("INT", {"default": 180, "min": 20, "max": 600}),
            },
        }

    def generate(
        self,
        prompt: str,
        model: str,
        resolution: str,
        aspect_ratio: str,
        output_format: str,
        api_key: str = "",
        custom_model_override: str = "",
        mode: str = "generate_or_edit",
        background: str = "auto",
        document_pdf_url: str = "",
        video_url: str = "",
        reference_image_1: Any = None,
        reference_image_2: Any = None,
        poll_timeout: int = 180,
    ) -> Tuple[Any, str, str]:
        chosen_model = resolve_model(custom_model_override or model)
        ref_urls = []
        for img in (reference_image_1, reference_image_2):
            if img is not None:
                ref_urls.append(upload_png_bytes(tensor_to_png_bytes(img), api_key))

        if mode == "upscale":
            # BeatAPI OpenAPI contract: upscale=true takes 1 image, resolution 2K/4K/8K, NO prompt, NO aspect_ratio
            upscale_res = resolution if resolution in ("2K", "4K", "8K") else "4K"
            payload: Dict[str, Any] = {
                "model": chosen_model,
                "images": ref_urls[:1],
                "upscale": True,
                "resolution": upscale_res,
                "output_format": output_format,
            }
        elif mode == "layers":
            # BeatAPI OpenAPI contract: layers=true takes 1 image, optional prompt, 1K/2K, output_format=png
            layer_res = resolution if resolution in ("1K", "2K") else "2K"
            payload = {
                "model": chosen_model,
                "images": ref_urls[:1],
                "layers": True,
                "resolution": layer_res,
                "output_format": "png",
            }
            if prompt.strip():
                payload["prompt"] = prompt.strip()
        else:
            fmt = "png" if background == "transparent" else output_format
            payload = {
                "model": chosen_model,
                "prompt": prompt,
                "resolution": resolution,
                "aspect_ratio": aspect_ratio,
                "output_format": fmt,
            }
            if background and background != "auto":
                payload["background"] = background
            if ref_urls:
                payload["images"] = ref_urls
            if document_pdf_url.strip():
                payload["documents"] = [document_pdf_url.strip()]
            if video_url.strip():
                payload["videos"] = [video_url.strip()]

        task = submit_and_poll(payload, api_key=api_key, poll_timeout=poll_timeout)
        image_url = extract_media_url(task)
        return (_url_to_comfy_image(image_url), image_url, str(task["id"]))


NODE_CLASS_MAPPINGS = {
    "BeatAPINanoBanana3ImageNode": BeatAPINanoBanana3ImageNode,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "BeatAPINanoBanana3ImageNode": "BeatAPI Nano Banana 3 Image (nano-banana-3-beta)",
}
