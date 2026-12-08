# Nano Banana 3 ComfyUI Custom Nodes (by BeatAPI)

[![Powered by BeatAPI](https://img.shields.io/badge/Powered%20by-BeatAPI-1258ff?style=flat-square)](https://beatapi.io/nano-banana-2-1-api)
[![ComfyUI Custom Nodes](https://img.shields.io/badge/ComfyUI-Custom%20Nodes-10b981?style=flat-square)](https://github.com/BeatAPI/nano-banana-3-comfyui)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

> **Watchlist Notice:** Nano Banana 3 is an unconfirmed upcoming release with no live gateway model ID yet. This repository ships production-ready BeatAPI integrations targeting live **Nano Banana 2.1** (`nano-banana-2.1`) and **Nano Banana Pro** (`nano-banana-pro`) on `POST /v1/images/tasks`, with a single `BEATAPI_MODEL` override ready for Day-0 migration.

Run **BeatAPI's Nano Banana 3 workflow** (`nano-banana-2.1`) inside ComfyUI with zero local GPU VRAM requirements. Local `IMAGE` tensors are uploaded automatically through BeatAPI `POST /v1/files`.

## Installation

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/BeatAPI/nano-banana-3-comfyui.git
cd nano-banana-3-comfyui
pip install -r requirements.txt
```

Set `BEATAPI_API_KEY` in your environment (or paste your key directly into the node's `api_key` field). Create a key at [beatapi.io/dashboard/api-keys](https://beatapi.io/dashboard/api-keys).

## Verified Live BeatAPI Pricing

| Tier | BeatAPI Rate | Notes |
| --- | --- | --- |
| `1K (nano-banana-2.1)` | **$0.016** / image | $0.016 per image |
| `2K (nano-banana-2.1)` | **$0.018** / image | $0.018 per image |
| `4K (nano-banana-2.1)` | **$0.035** / image | $0.035 per image |
| `4K (nano-banana-pro)` | **$0.044** / image | $0.044 per image (Pro tier) |

## Related BeatAPI Projects

- **Live BeatAPI Model Page:** [beatapi.io/nano-banana-2-1-api](https://beatapi.io/nano-banana-2-1-api)
- **Nano Banana Pro API:** [beatapi.io/nano-banana-pro-api](https://beatapi.io/nano-banana-pro-api)
- **BeatAPI Model Directory:** [beatapi.io/models](https://beatapi.io/models)
- **BeatAPI/awesome-nano-banana-3-prompts:** [github.com/BeatAPI/awesome-nano-banana-3-prompts](https://github.com/BeatAPI/awesome-nano-banana-3-prompts)
- **MCP Server (Claude / Cursor / Glama):** [BeatAPI/nano-banana-3-mcp](https://github.com/BeatAPI/nano-banana-3-mcp)
- **n8n Community Node:** [BeatAPI/n8n-nodes-nano-banana-3](https://github.com/BeatAPI/n8n-nodes-nano-banana-3)
- **Python / Node / cURL Starter Kit:** [BeatAPI/nano-banana-3-api](https://github.com/BeatAPI/nano-banana-3-api)
- **BeatAPI CLI & SDK:** [BeatAPI/beatapi-cli](https://github.com/BeatAPI/beatapi-cli) · [BeatAPI/beatapi-skill](https://github.com/BeatAPI/beatapi-skill)

## License

MIT — see [LICENSE](LICENSE).
