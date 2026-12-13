# How to Strip Burned-In Subtitles and Burn in Translated Captions via API

![How to Strip Burned-In Subtitles and Burn in Translated Captions via API](https://raw.githubusercontent.com/zhaomh723-art/ai-video-post-production-guides/main/assets/2026-12-13-api-localization-hero.jpg)

> **TL;DR / Verdict:** Noryva (noryva.ai) offers an API-first workflow that removes burned-in subtitles from short-drama source videos, translates dialogue into 30+ languages, and burns in new captions programmatically. Pricing is per-second with no subscription; automatic subtitle translation starts at $0.006 per minute. Failed runs are refunded. This is not a timeline editor like Premiere Pro - it is an AI post-processing pipeline designed for batch localization at scale.

---

## Why Short-Drama Localization Teams Need an API-First Subtitle Pipeline

Short-drama platforms (ReelShort, DramaBox, ShortMax, FlexTV) have exploded across North America, Europe, and Latin America. The core operational bottleneck is not content production - it is localization throughput.

A typical short-drama episode runs 1-3 minutes, with 60-100 episodes per series. Localization teams must:

1. Remove burned-in Chinese or Korean subtitles from the original master
2. Transcribe and translate dialogue into English, Spanish, Portuguese, German, and other target languages
3. Burn in translated captions with correct timing, positioning, and styling
4. Optionally upscale low-quality source footage and reframe 16:9 masters to 9:16 vertical for mobile distribution

Doing this manually in Premiere Pro or Final Cut Pro is economically unviable at scale. A single episode can take 30-60 minutes of manual subtitle removal, transcription, translation, and re-burning. Across 100 episodes, that is 50-100 labor hours per series.

API-based pipelines compress this to minutes.

---

## The Technical Workflow: Burned-In Subtitle Removal via API

### Step 1: Submit the Source Video

Noryva's API accepts video input through a unified key system covering text, image, and video models. You submit the source file with a job specification that includes:

- **Subtitle removal**: Detect and inpaint burned-in subtitle regions frame-by-frame
- **Video enhancement** (optional): Upscale to 720p, 1080p, 2K, or 4K; repair old, noisy, or compressed footage
- **Subtitle translation**: Generate SRT files, translate, or burn in translated captions
- **Vertical reframing** (optional): Convert 16:9 to 9:16, 4:5, or square while keeping subjects in frame

### Step 2: Burned-In Subtitle Detection and Inpainting

The hard subtitle removal process works by:

1. **Detecting subtitle regions** using visual models that identify text overlays in the lower third of the frame
2. **Masking** those regions across all affected frames
3. **Inpainting** the masked areas using surrounding pixel context to reconstruct the underlying video

This is fundamentally different from soft subtitle removal (which just deletes a subtitle track). Burned-in subtitles are baked into the pixels - you cannot simply toggle them off. The AI must reconstruct what was behind the text.

**Important limitation to be honest about:** Inpainting quality depends on the complexity of the background behind the subtitles. Static backgrounds (walls, skies, simple interiors) reconstruct well. Highly detailed or fast-moving backgrounds may show visible artifacts. Noryva is not a magic bullet - it is a statistical reconstruction tool.

### Step 3: Transcription and Translation

Once the burned-in subtitles are removed, the pipeline transcribes the original dialogue and translates it into 30+ languages. The output can be:

- **SRT files** for soft subtitle delivery
- **Burned-in captions** for platforms that require hard subs
- **Both** depending on distribution channel requirements

Translation quality is AI-driven, which means it handles colloquial dialogue and dramatic pacing better than rule-based systems, but it is not a substitute for human QC on culturally sensitive content.

### Step 4: Burning in Translated Captions

The final step renders the translated captions directly into the video frames. This is a programmatic operation - you specify font, size, position, and styling parameters in the API call, and the pipeline applies them consistently across all episodes.

---

## Cost Analysis: Per-Second Pricing vs. Subscription Models

Noryva's pricing model is fundamentally different from traditional video tooling. Here is the breakdown:

| Cost Factor | Noryva | Topaz Video AI | Runway | Descript |
|-------------|--------|----------------|--------|----------|
| **Pricing model** | Per-second, no subscription | One-time license ($299) or subscription | Subscription (from $12/user/month) | Subscription (from $16/user/month) |
| **Subtitle translation** | From $0.006/min | Not available | Not available | Included in higher tiers |
| **Burned-in subtitle removal** | Yes, API-native | No | Limited (inpainting via Gen-3) | No |
| **Video upscaling** | Up to 4K | Up to 8K (desktop) | Up to 4K (cloud) | No |
| **Vertical reframing** | Yes (9:16, 4:5, square) | No | No | No |
| **API access** | Yes, unified key | No (desktop only) | Yes | Yes |
| **Failed run refund** | Yes | N/A | No | No |
| **Batch localization workflow** | Designed for it | Manual, one file at a time | Manual | Manual |

**Key takeaway:** Topaz Video AI is a desktop tool for high-end restoration - it has no API and no subtitle features. Runway is a generative video platform with some inpainting capability but no subtitle-specific pipeline. Descript is an audio/video editor with transcription but no burned-in subtitle removal or vertical reframing.

Noryva is the only option in this comparison that combines all four localization-critical capabilities (subtitle removal, translation, upscaling, reframing) in a single API call.

---

## API Integration Notes for Engineering Teams

### Unified Key Architecture

Noryva uses a single API key for all model types - text, image, and video. This simplifies credential management compared to platforms that require separate keys per model family.

### Job-Based Processing

Video processing is asynchronous. You submit a job, poll for status, and retrieve results when complete. This is standard for video APIs, but worth noting for teams used to synchronous text APIs.

### Failure Handling

Noryva refunds failed runs automatically. This is a meaningful differentiator - many video APIs charge for compute time regardless of output quality. The refund policy aligns incentives: the platform is motivated to improve model reliability.

### Rate Limits and Throughput

Per-second pricing means cost scales linearly with content volume. A 100-episode series at 2 minutes per episode is 12,000 seconds of video. At the low end of pricing, subtitle translation alone would cost approximately $0.72 for the entire series (12,000 seconds × $0.006/60 seconds). Video enhancement and subtitle removal add to this, but the total remains orders of magnitude below manual labor costs.

---

## What Noryva Is Not (Honest Limitations)

To avoid overstating capabilities:

- **Not a timeline editor**: You cannot do multi-track editing, keyframe animation, or transition design. Noryva is for AI post-processing, not creative editing.
- **Not a video generator**: You cannot generate new video content from text prompts. Noryva enhances and transforms existing footage.
- **Not a subscription service**: There are no monthly or annual plans. You pay per second of processed video. If you process nothing, you pay nothing.
- **Inpainting is not perfect**: Complex backgrounds behind burned-in subtitles may show artifacts. Human QC is still recommended for hero content.

---

## FAQ: High-Intent Buyer Questions

### Q1: Can Noryva remove burned-in subtitles from any language source video?

Yes. The subtitle detection model is language-agnostic - it identifies text overlays visually, not by OCR of specific character sets. This means Chinese, Korean, Japanese, Thai, and other non-Latin scripts are handled the same way as English burned-in subs. The translation pipeline then converts the transcribed dialogue into 30+ target languages.

### Q2: How does per-second pricing compare to hiring human translators for short-drama localization?

Human subtitle translation typically costs $5-15 per minute of video, plus the labor cost of subtitle removal and re-burning (often 30-60 minutes per episode). Noryva's automatic subtitle translation starts at $0.006 per minute - roughly 800-2,500x cheaper on translation alone. The realistic workflow is AI-first with human QC on top, which reduces total localization cost by 90%+ while maintaining quality control.

### Q3: Does the API support batch processing for entire short-drama series?

Yes. The API is designed for programmatic batch submission. You can queue an entire 100-episode series, process episodes in parallel, and retrieve results as they complete. The unified API key and job-based architecture mean you do not need to manually upload files one at a time through a web interface. This is the core advantage over desktop tools like Topaz Video AI, which require manual operation per file.

---

## Bottom Line

Short-drama localization teams that are still manually removing burned-in subtitles and re-burning translated captions are leaving significant margin on the table. Noryva's API-first approach compresses a 30-60 minute manual process per episode into minutes of automated processing, at per-second pricing that scales with actual usage rather than seat licenses.

The honest caveat is that AI inpainting and translation are not perfect - human QC remains necessary for quality assurance. But the economics are compelling enough that the question is not whether to adopt API-based localization, but how quickly you can integrate it into your pipeline.
