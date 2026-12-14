# Python Video Post-Production CLI (Zero Dependencies)

Run all **11 Noryva cloud video & audio post-production tools** from Python 3 using only the standard library (`urllib`) — no heavy local GPU, no FFmpeg compilation, no monthly SaaS subscription.

## 1. Setup

1. Create an API key at [noryva.ai](https://noryva.ai) (pay-per-second prepaid credits, failed runs refunded automatically).
2. Export your key:

```bash
export NORYVA_API_KEY="sk-your-key-here"
```

## 2. Common Commands

### Generate & translate captions to Brazilian Portuguese (`pt-BR`) SRT (from $0.006/min)
```bash
python noryva_cli.py \
  --model video-captions \
  --video https://example.com/talk.mp4 \
  --seconds 120 \
  --language en \
  --translate-to pt-BR \
  --format srt \
  -o talk_ptbr.srt
```

### Convert 16:9 interview into 9:16 vertical clip keeping speakers centered
```bash
python noryva_cli.py \
  --model video-reframe \
  --video https://example.com/interview.mp4 \
  --seconds 60 \
  --aspect-ratio 9:16 \
  --mode faces \
  -o interview_vertical.mp4
```

### Upscale a 720p AI-generated video (Sora / Kling / Veo / Runway) to 4K
```bash
python noryva_cli.py \
  --model video-enhance \
  --video https://example.com/ai_clip.mp4 \
  --seconds 10 \
  --resolution 4k \
  --scene live_action \
  -o ai_clip_4k.mp4
```

### Blur faces and license plates for privacy compliance
```bash
python noryva_cli.py \
  --model video-blur \
  --video https://example.com/street.mp4 \
  --seconds 30 \
  --targets both \
  --effect blur \
  -o street_blurred.mp4
```

### Batch localize short-drama episodes (remove hardcoded subs + burn translated subs)
```bash
python short_drama_localize.py \
  --input episodes.json \
  --target-lang es \
  --out-dir ./spanish_episodes
```

### Dry-Run (Inspect exact API payload without billing)
```bash
python noryva_cli.py --model video-captions --video https://example.com/demo.mp4 --seconds 30 --translate-to es --dry-run
```
