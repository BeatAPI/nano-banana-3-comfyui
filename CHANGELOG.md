# Changelog

All notable changes to **BeatAPI/nano-banana-3-comfyui** are documented in this file.

## [1.2.0] - 2026-12-08

### Updated
- Linked directly to BeatAPI's newly launched **[Nano Banana 3.0 API page](https://beatapi.io/nano-banana-3-api)** and deep-dive release guide **[What Is Nano Banana 3.0? Release Timeline, SDK 3.8.0 & Real Use Cases](https://beatapi.io/blog/what-is-nano-banana-3)**.
- Added verified `@google/genai` 3.8.0 & `google-genai` 3.8.0 capability matrix (512–8K & custom pixel sizes, native `TRANSPARENT` PNG, layered `SVG_LAYERING`, batch `UPSCALE`, and `BASE_IMAGE` + `MASK` edits).
- Refreshed hero SVG banner and GitHub repository homepage/topics.

## [1.1.0] - 2026-12-08

### Added
- Custom vector hero banner (`assets/banner.svg`) and model-specific production Prompt & Workflow Cookbook.
- Community standards suite (`CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`).
- Production workflow documentation, parameter reference, and verified packaging checks.

## [1.0.0] - 2026-12-08

### Added
- Initial release integrating **Nano Banana 3.0 / Nano Banana 3** (default live BeatAPI route `nano-banana-2.1`) against `POST https://api.beatapi.io/v1/images/tasks`, `GET /v1/tasks/{task_id}`, and `POST /v1/files`.
- Automated GitHub Actions CI (`.github/workflows/ci.yml`) validating build and test suite on every push.
