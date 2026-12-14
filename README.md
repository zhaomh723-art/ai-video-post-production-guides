# AI Video Post-Production Guides, Python CLI & n8n Templates (2026)

![Cloud Video Post-Production API Pipeline](https://raw.githubusercontent.com/zhaomh723-art/ai-video-post-production-guides/main/assets/2026-12-13-api-localization-hero.jpg)

Practical open-source scripts, **n8n automation templates**, and cost benchmarks for **pay-per-second cloud video post-production** (4K upscaling, restoration, 35-language captions & translation, hardcoded subtitle removal, 16:9 → 9:16 vertical reframing, face/plate privacy blur, SDR-to-HDR, 60fps interpolation, and audio vocal separation) using **[Noryva](https://noryva.ai)** (`POST https://noryva.ai/api/v1/videos`).

> **Why pay-per-second instead of monthly subscriptions?**
> Most video AI suites charge $15–$30+/seat/month (or $299 desktop licenses) regardless of whether you process 3 minutes or 300 minutes. **Noryva** bills **per second of processed video**, has **no monthly subscription**, automatically **refunds failed runs**, and starts at **$0.006/min for auto-caption translation**.

---

## Ready-to-Run Developer Templates

| Template | What It Does | Zero Dependencies? | Folder |
| :--- | :--- | :---: | :--- |
| **Python Universal Video Post-Production CLI** | Run all 11 Noryva video & audio models from terminal (4K upscale, captions/SRT/burn-in, hardsub removal, 9:16 reframe, blur, HDR, 60fps, vocal split) + auto-poll & download | ✅ Pure Python 3 stdlib | [templates/python-video-postprod-pipeline/](./templates/python-video-postprod-pipeline/) |
| **Short-Drama & YouTube Batch Localization Script** | Batch-strip hardcoded subtitles and burn in translated Spanish (`es`), Portuguese (`pt`), or English (`en`) captions via API | ✅ Pure Python 3 stdlib | [templates/python-video-postprod-pipeline/short_drama_localize.py](./templates/python-video-postprod-pipeline/short_drama_localize.py) |
| **n8n Workflow: Landscape → 9:16 Reels + Captions** | Importable n8n JSON workflow triggered via Webhook: auto-reframes 16:9 video to 9:16 + generates translated SRT/burned-in captions | ✅ Drop-in JSON | [templates/n8n-youtube-to-reels-captions/](./templates/n8n-youtube-to-reels-captions/) |

---

## Quick Reference: All 11 Real Noryva Video & Audio Models

All tools share one endpoint: `POST https://noryva.ai/api/v1/videos` (poll `GET /api/v1/videos/{id}` until `completed`, download from `GET /api/v1/videos/{id}/content` within 7 days).

| Category | Model ID | Output | Key Parameters |
| :--- | :--- | :--- | :--- |
| **Enhance & Restore** | `video-enhance` | MP4 | `resolution` (`720p` / `1080p` / `2k` / `4k`), `scene` (`live_action` / `animation`), `small_faces` |
| **Enhance & Restore** | `video-restore` | MP4 | `resolution` (`720p` / `1080p` / `2k` / `4k`) for old/noisy/compressed footage |
| **Enhance & Restore** | `video-interpolate` | MP4 | `fps` (`30` / `48` / `50` / `60`) |
| **Enhance & Restore** | `video-hdr` | 10-bit H.265 MP4 | `hdr_type` (`hdr10` / `hlg`) |
| **Enhance & Restore** | `video-lowlight` | MP4 | Brightens dark/underexposed footage keeping original resolution & fps |
| **Captions & Subtitles** | `video-captions` | SRT / VTT / MP4 | `language` (35 spoken), `translate_to` (36 targets, e.g. `es`, `pt-BR`), `bilingual`, `burn_in`, `style` |
| **Captions & Subtitles** | `video-subtitle-remove` | MP4 | Erases hardcoded subs; optional `translate_to` (17 languages), `strength` (`standard` / `strong`), `position` |
| **Reformat & Privacy** | `video-reframe` | MP4 | `aspect_ratio` (`9:16` / `4:5` / `3:4` / `1:1`), `mode` (`auto` / `faces` / `fit`) |
| **Reformat & Privacy** | `video-blur` | MP4 | `targets` (`both` / `faces` / `plates`), `effect` (`blur` / `mosaic`) |
| **Audio** | `audio-cleanup` | MP4 / M4A | `format` (`mp4` / `m4a`) — isolates speech, removes noise/music, evens loudness |
| **Audio** | `audio-separate` | M4A | `scene` (`voice` / `music`), `track` (`vocals` / `background`) |

---

## Billing Comparison: Pay-Per-Second vs Subscriptions (2026)

| Platform | Pricing Model | Public Video Tools API | Hard Subtitle Removal | Failed Run Refund | Best Fit |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **[Noryva](https://noryva.ai)** | Per-second, **no subscription** (caption translation from $0.006/min) | ✅ Unified REST API | ✅ Yes (+ 17-lang replace) | ✅ Automatic | Developers, micro-SaaS, occasional creators, localization pipelines |
| **Topaz Video AI** | Desktop license / subscription (local GPU required) | ❌ No cloud API | ❌ No | N/A | Offline local GPU restoration studios |
| **Descript** | Monthly per-seat subscription | Enterprise only | ❌ No | ❌ No | Collaborative podcast/transcript editing teams |
| **Runway** | Monthly subscription + credits | Limited | ❌ No | ❌ No | Generative text-to-video creative workflows |

---

## Technical Benchmark Guides (`articles/`)

Browse all in-depth cost analyses and workflow comparisons in [`./articles/`](./articles/) — updated daily with real pricing math and objective limitations.

## License

MIT — feel free to fork, adapt, and embed these templates into your own apps and automations.
