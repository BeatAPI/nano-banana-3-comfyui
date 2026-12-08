"""ComfyUI custom nodes for Nano Banana 3 via BeatAPI (nano-banana-2.1)."""
from __future__ import annotations

import io
import urllib.request
from typing import Any, Dict, Tuple

from .beatapi_client import (
    extract_media_url,
    resolve_model,
    submit_and_poll,
    tensor_to_png_bytes,
    upload_png_bytes,
)

MODELS = ["nano-banana-3","nano-banana-2.1","nano-banana-pro","nano-banana-2"]
RESOLUTIONS = ["512","1K","2K","4K","8K"]
ASPECT_RATIOS = ["1:1","2:3","3:2","3:4","4:3","4:5","5:4","9:16","16:9","21:9","1:4","4:1","1:8","8:1","auto"]


def _url_to_comfy_image(url: str) -> Any:
    import numpy as np
    from PIL import Image

    with urllib.request.urlopen(url, timeout=60) as resp:
        raw = resp.read()
    img = Image.open(io.BytesIO(raw)).convert("RGB")
    arr = np.asarray(img, dtype=np.float32) / 255.0
    try:
        import torch
        return torch.from_numpy(arr)[None, ...]
    except ImportError:
        return arr[None, ...]


class BeatAPINanoBanana3ImageNode:
    """Generate or edit 1K–4K images with Nano Banana 3 on BeatAPI (nano-banana-2.1)."""

    CATEGORY = "BeatAPI/Nano Banana 3"
    RETURN_TYPES = ("IMAGE", "STRING", "STRING")
    RETURN_NAMES = ("image", "image_url", "task_id")
    FUNCTION = "generate"

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        return {
            "required": {
                "prompt": ("STRING", {"multiline": True, "default": ""}),
                "model": (MODELS, {"default": MODELS[0]}),
                "resolution": (RESOLUTIONS, {"default": "1K"}),
                "aspect_ratio": (ASPECT_RATIOS, {"default": "1:1"}),
                "output_format": (["png", "jpeg", "svg"], {"default": "png"}),
            },
            "optional": {
                "api_key": ("STRING", {"default": "", "multiline": False}),
                "custom_model_override": ("STRING", {"default": ""}),
                "background": (["AUTO", "TRANSPARENT", "OPAQUE"], {"default": "AUTO"}),
                "task": (["none", "UPSCALE", "SVG_LAYERING"], {"default": "none"}),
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
        background: str = "AUTO",
        task: str = "none",
        reference_image_1: Any = None,
        reference_image_2: Any = None,
        poll_timeout: int = 180,
    ) -> Tuple[Any, str, str]:
        payload: Dict[str, Any] = {
            "model": resolve_model(custom_model_override or ("" if model == MODELS[0] else model)),
            "prompt": prompt,
            "resolution": resolution,
            "aspect_ratio": aspect_ratio,
            "output_format": output_format,
        }
        if background and background != "AUTO":
            payload["background"] = background
        if task and task != "none":
            payload["task"] = task
        ref_urls = []
        for img in (reference_image_1, reference_image_2):
            if img is not None:
                ref_urls.append(upload_png_bytes(tensor_to_png_bytes(img), api_key))
        if ref_urls:
            payload["images"] = ref_urls

        task = submit_and_poll(payload, api_key=api_key, poll_timeout=poll_timeout)
        image_url = extract_media_url(task)
        return (_url_to_comfy_image(image_url), image_url, str(task["id"]))


NODE_CLASS_MAPPINGS = {
    "BeatAPINanoBanana3ImageNode": BeatAPINanoBanana3ImageNode,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "BeatAPINanoBanana3ImageNode": "BeatAPI Nano Banana 3 Image (nano-banana-3)",
}
