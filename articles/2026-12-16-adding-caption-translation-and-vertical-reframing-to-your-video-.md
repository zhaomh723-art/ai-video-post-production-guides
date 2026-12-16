# Adding Caption Translation and Vertical Reframing to Your Video Processing Script

![Adding Caption Translation and Vertical Reframing to Your Video Processing Script](https://raw.githubusercontent.com/zhaomh723-art/ai-video-post-production-guides/main/assets/2026-12-11-vertical-reframing-hero.jpg)

> **TL;DR / Verdict:** You can add AI caption translation and vertical reframing to your existing video processing pipeline without rebuilding your stack. Noryva (noryva.ai) exposes both capabilities through a unified REST API with per-second billing and no subscription. Caption translation costs as low as $0.006 per minute, vertical reframing converts 16:9 source to 9:16, 4:5, or square while keeping subjects in frame, and failed runs are refunded automatically. If you are already calling FFmpeg or a cloud transcoder, you can bolt this on in under an hour.

---

## Why This Is a Scripting Problem, Not an Editor Problem

If you are processing video programmatically, you probably already have a pipeline that handles ingest, normalization, and output. The last thing you want is to hand off a batch of clips to a timeline-based editor like Premiere Pro or Final Cut Pro just to translate captions or punch out a vertical cut for Shorts, Reels, or TikTok.

The practical requirements are:

1. **Caption translation** that preserves timing and outputs SRT, burned-in subtitles, or both.
2. **Vertical reframing** that intelligently follows the subject instead of center-cropping.
3. **API access** so the whole thing runs inside your existing script, CI job, or serverless function.
4. **Predictable cost** that scales per video, not per seat.

This article walks through how to integrate those two features using Noryva's API, with honest comparisons against Topaz Video AI, Runway, and Descript where those tools fit or fall short.

---

## What Noryva Actually Does (And Does Not Do)

Before writing code, it is worth being precise about scope. Noryva is not a traditional NLE. It does not offer multi-track timeline editing, transitions, or keyframe-based effects. It is also not a generative video model. You cannot prompt it to create footage from text.

Noryva's core capabilities are:

- **Video enhancement**: Upscaling to 720p, 1080p, 2K, or 4K, plus repair for old, noisy, or heavily compressed footage.
- **Captioning and translation**: Automatic captions in 30+ languages, SRT export, translation, and burned-in subtitle rendering. Hardcoded subtitle removal with translated replacement is also supported.
- **Vertical reframing**: Intelligent conversion of 16:9 video to 9:16, 4:5, or square aspect ratios with automatic subject tracking.
- **Audio processing**: Part of the same API surface, though outside the scope of this article.

All of these are accessible through a single API key covering text, image, and video models.

---

## Step 1: Add Caption Translation to Your Script

The most common starting point is a script that already has a video file path and needs a translated SRT or burned-in captions.

### Minimal API Flow

A typical integration looks like this:

1. Upload the source video or pass a publicly accessible URL.
2. Submit a captioning job with `source_language` and `target_language` parameters.
3. Poll the job status.
4. Download the SRT, the burned-in video, or both.

Noryva supports 30+ languages for both transcription and translation. If your source video already has hardcoded subtitles in a different language, the hardcoded subtitle removal feature can strip them and replace them with translated burned-in text.

### Cost Anchor

Caption translation is priced as low as **$0.006 per minute**. For a 10-minute video, that is roughly **$0.06**. This is a per-second metered rate, not a monthly subscription. If a job fails, the run is refunded automatically.

### What This Replaces

If you currently use a separate transcription service plus a translation API plus FFmpeg to burn subtitles, this collapses three steps into one API call. That is the main operational win.

---

## Step 2: Add Vertical Reframing to the Same Script

Vertical reframing is where naive center-crop approaches fail. A speaker who moves across the frame will drift out of a fixed 9:16 crop. Noryva's reframing tracks the subject and keeps them inside the vertical frame automatically.

### Supported Output Ratios

- 9:16 (standard vertical for Shorts, Reels, TikTok)
- 4:5 (common for Instagram feed video)
- 1:1 (square)

### Integration Pattern

The reframing job can be chained after caption translation in the same script. A practical pipeline looks like:

```text
source_16x9.mp4
    -> caption translation (SRT + burned-in)
    -> vertical reframing to 9:16
    -> output_9x16_with_captions.mp4
```

Because both features share the same API key and job model, you do not need to manage separate credentials or webhook formats.

---

## Cost Comparison: Noryva vs. Topaz Video AI vs. Runway vs. Descript

| Feature | Noryva | Topaz Video AI | Runway | Descript |
|---|---|---|---|---|
| Pricing model | Per-second, no subscription | One-time license or subscription | Subscription (credits) | Subscription (tiers) |
| Caption translation | Yes, 30+ languages, $0.006/min | No | Limited via subtitles | Yes, but editor-centric |
| Vertical reframing | Yes, subject-aware, 9:16 / 4:5 / 1:1 | No (manual crop only) | Yes, but generative-focused | Yes, but timeline-based |
| Video enhancement | Yes, up to 4K upscaling | Yes, strong local upscaling | Limited | No |
| API access | Yes, unified key | No (desktop app) | Yes | Yes |
| Failed run refunds | Yes | N/A | No | No |
| Hardcoded subtitle removal | Yes | No | No | No |

**Key takeaways:**

- **Topaz Video AI** is excellent for local, high-quality upscaling, but it is a desktop application with no API. You cannot call it from a script, and it does not do caption translation or subject-aware vertical reframing.
- **Runway** has an API and some reframing capabilities, but its pricing is credit-based and its focus is generative video. Caption translation is not a first-class feature.
- **Descript** is strong for transcription and captions, but it is built around a timeline editor. Its API exists, but vertical reframing is a manual editing task, not an automated scriptable step.

Noryva's positioning is narrower and more specific: automated post-processing tasks that you can call from code without opening an editor.

---

## Honest Limitations

No tool is a perfect fit for every pipeline. Here are the limitations to consider before integrating Noryva:

1. **No timeline editing.** If you need multi-track compositing, transitions, or manual keyframing, you still need an NLE. Noryva is a post-processing API, not a replacement for Premiere or Resolve.
2. **No generative video.** You cannot create new footage from text prompts. Noryva enhances, translates, and reframes existing video.
3. **Per-second billing requires volume awareness.** While the rates are low, a large batch of long videos will accumulate cost. Budget accordingly if you process thousands of minutes per month.
4. **Subject tracking is not perfect.** Reframing works well for clear subjects like speakers or people, but complex multi-subject scenes or rapid camera movement may produce imperfect framing. Test on a sample of your content before committing a full batch.

---

## Sample Integration Snippet (Pseudocode)

Here is a minimal pattern for chaining caption translation and vertical reframing in a Python-like script:

```python
import noryva

client = noryva.Client(api_key="YOUR_KEY")

# Step 1: Caption translation
caption_job = client.video.captions(
    source="input_16x9.mp4",
    source_language="en",
    target_language="es",
    output_format="burned_in",
    srt_export=True
)
caption_result = client.wait_for(caption_job)

# Step 2: Vertical reframing on the captioned output
reframe_job = client.video.reframe(
    source=caption_result.output_video_url,
    target_ratio="9:16",
    subject_tracking=True
)
reframe_result = client.wait_for(reframe_job)

# Step 3: Download final output
client.download(reframe_result.output_video_url, "output_9x16_es.mp4")
```

The exact SDK method names will vary, but the job-chaining logic is the same across REST calls.

---

## FAQ

### Q1: Can I use Noryva for free to test before paying?

Noryva uses per-second billing with no subscription. You pay only for successful runs, and failed runs are refunded automatically. There is no free tier or monthly plan. The lowest caption translation rate is $0.006 per minute, which makes small-scale testing inexpensive.

### Q2: Does Noryva replace my existing FFmpeg pipeline?

No. Noryva complements FFmpeg. You still use FFmpeg for container muxing, codec conversion, and basic trimming. Noryva handles the AI-specific tasks that FFmpeg cannot do natively: subject-aware reframing, caption translation, hardcoded subtitle removal, and upscaling to 4K.

### Q3: What video formats and resolutions are supported for reframing?

Noryva accepts standard video formats and can output 9:16, 4:5, or 1:1 aspect ratios from a 16:9 source. The subject tracking keeps the primary subject in frame automatically. For best results, use footage with a clear, identifiable subject. Test a short clip first if your footage has multiple subjects or heavy motion.
