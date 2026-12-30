<p align="center">
  <img src="assets/banner.svg" alt="Nano Banana 3 ComfyUI Custom Nodes" width="100%" />
</p>

# Nano Banana 3 ComfyUI Custom Nodes

[![CI](https://github.com/BeatAPI/nano-banana-3-comfyui/actions/workflows/ci.yml/badge.svg)](https://github.com/BeatAPI/nano-banana-3-comfyui/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/BeatAPI/nano-banana-3-comfyui?style=flat-square&color=1258ff)](https://github.com/BeatAPI/nano-banana-3-comfyui/releases)
[![ComfyUI Custom Nodes](https://img.shields.io/badge/ComfyUI-Custom%20Nodes-10b981?style=flat-square)](https://github.com/BeatAPI/nano-banana-3-comfyui)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

Nano Banana 3 is Google's image generation and editing model for 1K–8K output, transparent PNGs, raster layers and upscaling.

The ComfyUI node sends image tasks to the API, so generation runs without a local inference GPU. Use the supplied workflows for cutouts, upscaling and layers.

[Nano Banana 3 API](https://beatapi.io/nano-banana-3-api) · [Nano Banana 3 image examples and prompts](https://beatapi.io/nano-banana-3-prompts) · [API pricing](https://beatapi.io/pricing) · [Nano Banana 3 API reference](https://beatapi.io/docs/api-reference/image-api/nano-banana-3)

[Create an API key](https://beatapi.io/dashboard/apikeys)

## Architecture

```mermaid
flowchart LR
  A["ComfyUI Canvas (Local IMAGE Tensors)"] --> B["BeatAPI Nano Banana 3 Custom Nodes"]
  B -->|"Optional local media"| C["POST /v1/files"]
  C -->|"Public HTTPS URL"| B
  B -->|"Idempotency-Key + model=nano-banana-3-beta"| D["POST /v1/images/tasks"]
  D -->|"task_id"| E["Poll GET /v1/tasks/{id} or Webhook"]
  E -->|"succeeded"| F["PNG / JPEG Image URL + Usage Receipt"]
  E -->|"failed / moderated"| G["100% Automatic Refund"]
```

## Included Node & Parameters (`BeatAPINanoBanana3ImageNode`)

Category: **`BeatAPI/Nano Banana 3`**

| Input / Output | Direction | Type | Description |
| --- | --- | --- | --- |
| `prompt` | Required | `STRING` | Generation or edit prompt (automatically omitted in `upscale` mode; optional in `layers` mode). |
| `model` | Required | `ENUM` | Defaults to live `nano-banana-3-beta`; also supports `nano-banana-2.1`, `nano-banana-pro`, `nano-banana-2`. |
| `resolution` | Required | `ENUM` | `1K` ($0.025), `2K` ($0.025), `4K` ($0.035), `8K` ($0.05 - 85% off Google). |
| `aspect_ratio` | Required | `ENUM` | All 14 official presets (`1:1` through `8:1`) + `auto`. |
| `output_format` | Required | `ENUM` | `png` or `jpeg` (forced `png` for `transparent` background and `layers` mode). |
| `mode` | Optional | `ENUM` | `generate_or_edit`, `upscale` (`upscale: true`), or `layers` (`layers: true`). |
| `background` | Optional | `ENUM` | `auto`, `opaque`, or `transparent` (alpha PNG returned as RGBA tensor). |
| `document_pdf_url` / `video_url` | Optional | `STRING` | Public HTTPS PDF or MP4/YouTube URL read before drawing. |
| `reference_image_1` / `reference_image_2` | Optional | `IMAGE` | ComfyUI `IMAGE` tensors uploaded automatically to `POST /v1/files`. |
| `image` / `image_url` / `task_id` | Output | `IMAGE` / `STRING` | Decoded RGBA ComfyUI `IMAGE` tensor ready for `SaveImage`, plus CDN URL & task ID. |

## Installation

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/BeatAPI/nano-banana-3-comfyui.git
cd nano-banana-3-comfyui
pip install -r requirements.txt
```

Export `BEATAPI_API_KEY` from [API key dashboard](https://beatapi.io/dashboard/apikeys) before launching ComfyUI.

## Ready-to-Import ComfyUI Workflows

- [`workflows/text-to-image.json`](workflows/text-to-image.json) - Text-to-image node wired directly into ComfyUI `SaveImage`.
- [`workflows/image-edit.json`](workflows/image-edit.json) - `LoadImage` → live `nano-banana-3-beta` reference editing → `SaveImage`.

## Nano Banana 3 image controls

| Parameter | What It Does on `POST /v1/images/tasks` | Contract Rules |
| --- | --- | --- |
| **`background: "transparent"`** | Generates native alpha-channel PNG cutouts, icons, and product stickers in one call | Requires `output_format: "png"` (cannot combine with `jpeg`) |
| **`upscale: true`** | Enlarges 1 image in `images` to `2K`, `4K`, or `8K` without redrawing composition | Send **no `prompt`** and omit `aspect_ratio` |
| **`layers: true`** | Splits 1 image in `images` into a background layer + transparent PNG foreground layers | `prompt` optional; `resolution` `1K`/`2K`; `output_format: "png"` |
| **`documents: [pdf_url]`** | Reads 1–3 public HTTPS PDF files before drawing (e.g. report-to-infographic) | Public HTTPS PDF links |
| **`videos: [video_url]`** | Watches 1 public MP4 or YouTube URL before drawing (e.g. trailer-to-poster) | 1 HTTPS MP4 or public YouTube URL |
| **`resolution: "8K"`** | Ultra-high-res 8K output for **$0.05/img** (85% off Google’s `$0.3402` list) | Defaults to `jpeg` at 8K; send `output_format: "png"` for PNG |

## Production Prompt & Workflow Cookbook (`nano-banana-3-beta`)

### Recipe 1: Transparent PNG Product Cutout (**$0.025 at 2K** - 50% off Google)
> *"A glass water bottle sticker with crisp highlights and frosted label, clean edges on transparent background."*
- Params: `model: "nano-banana-3-beta"`, `resolution: "2K"`, `background: "transparent"`, `output_format: "png"`.

### Recipe 2: Content-Preserving 8K Upscale (**$0.05** - 85% off Google’s $0.3402)
- Pass `model: "nano-banana-3-beta"`, `images: ["https://..."]`, `upscale: true`, `resolution: "8K"` (send **no `prompt`** and omit `aspect_ratio`).

### Recipe 3: Layer Split (`layers: true`) & Multimodal PDF/Video Grounding
- **Layer Split:** `images: [product_url]`, `layers: true`, `resolution: "2K"`, `output_format: "png"`, optional `prompt: "Separate the bottle, the label, and the background."`.
- **PDF Infographic / Video Poster:** pass `documents: ["https://.../report.pdf"]` with `aspect_ratio: "9:16"`, or `videos: ["https://.../trailer.mp4"]` with `aspect_ratio: "2:3"`.

## Nano Banana 3 pricing

| Tier | BeatAPI Rate | Savings vs Google Official List |
| --- | --- | --- |
| `1K (nano-banana-3-beta)` | **$0.025** / image | 26% off Google list ($0.0336/img) |
| `2K (nano-banana-3-beta)` | **$0.025** / image | 50% off Google list ($0.0504/img) |
| `4K (nano-banana-3-beta)` | **$0.035** / image | 69% off Google list ($0.1130/img) |
| `8K (nano-banana-3-beta)` | **$0.05** / image | 85% off Google list ($0.3402/img · defaults to jpeg) |

## Live Gateway Contract & Practical Notes

- **Gateway Base URL:** `https://api.beatapi.io`
- **Create Task Endpoint:** `POST /v1/images/tasks`
- **Task Status Endpoint:** `GET /v1/tasks/{task_id}`
- **Media Upload Endpoint:** `POST /v1/files` (raw binary body + exact `Content-Type` + explicit `Content-Length`)
- **Default Live Model:** `nano-banana-3-beta` (selectable live models: `nano-banana-3-beta`, `nano-banana-2.1`, `nano-banana-pro`, `nano-banana-2`)
- Live BeatAPI gateway model ID: **`nano-banana-3-beta`** (`POST /v1/images/tasks`, strict OpenAPI schema `additionalProperties: false`).
- **Transparent PNG:** set `background: "transparent"` + `output_format: "png"` (combining `transparent` with `jpeg` is rejected).
- **Upscale (`upscale: true`):** enlarges 1 image in `images` without redrawing - send **no `prompt`**, omit `aspect_ratio`, and set `resolution` to `2K`, `4K`, or `8K`.
- **Layer Split (`layers: true`):** splits 1 image in `images` into a background layer + transparent PNG foreground layers (`prompt` optional, `resolution` `1K` or `2K`, `output_format: "png"`).
- **Multimodal Grounding:** pass 1–3 public HTTPS PDF URLs in `documents` (e.g. PDF-to-infographic) or 1 MP4 / YouTube URL in `videos` (e.g. trailer-to-poster).
- **8K Default Format:** at `8K`, `output_format` defaults to `jpeg` - pass `output_format: "png"` explicitly if you need PNG.

## Troubleshooting & HTTP Status Codes

| HTTP Status | Meaning | How to Fix |
| --- | --- | --- |
| `401 Unauthorized` | Missing or invalid `BEATAPI_API_KEY` | Generate or rotate your Bearer key at [API key dashboard](https://beatapi.io/dashboard/apikeys). |
| `402 Payment Required` | Insufficient USD balance for selected tier | Top up your BeatAPI balance; failed jobs are refunded automatically. |
| `413 / 415` | Upload file exceeds size limit or unsupported MIME | Keep images/audio ≤ 50 MB and videos ≤ 100 MB; send raw bytes with exact `Content-Type` & `Content-Length`. |
| `422 Unprocessable Entity` | Parameter outside live model contract | Verify resolution, aspect ratio, duration, and reference counts against the live model spec. |
| `429 Too Many Requests` | Short-term burst rate limit hit | Respect `Retry-After` and reuse the same `Idempotency-Key` when retrying safely. |
| `status: "failed"` | render or safety check failed | Inspect `task.error.message`; BeatAPI automatically refunds failed tasks. |

## Running Tests

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT - see [LICENSE](LICENSE).

## Companion repositories

| Repository | Use case |
| --- | --- |
| [nano-banana-3-api](https://github.com/BeatAPI/nano-banana-3-api) | Python client and API examples |
| [nano-banana-3-mcp](https://github.com/BeatAPI/nano-banana-3-mcp) | MCP tools for AI assistants |
| [n8n-nodes-nano-banana-3](https://github.com/BeatAPI/n8n-nodes-nano-banana-3) | n8n workflow automation |
| [nano-banana-3-comfyui](https://github.com/BeatAPI/nano-banana-3-comfyui) | ComfyUI nodes and workflows |
| [awesome-nano-banana-3-prompts](https://github.com/BeatAPI/awesome-nano-banana-3-prompts) | Prompts and credited image examples |
