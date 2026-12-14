# n8n Workflow: 16:9 Landscape Video → 9:16 Vertical Reels + Translated SRT Captions

Automate turning horizontal YouTube clips, webinars, or podcast recordings into **9:16 vertical social clips** + **translated SRT captions** (36 languages including `en`, `es`, `pt-BR`) with **zero monthly video SaaS subscription** using [Noryva](https://noryva.ai).

## How to Import into n8n (3 Steps)

1. Download [`workflow.json`](./workflow.json).
2. In n8n, open a new workflow → click top-right **`...`** → **Import from File** → select `workflow.json`.
3. Add an environment variable `NORYVA_API_KEY` (get yours at [noryva.ai](https://noryva.ai)) — or replace `{{$env.NORYVA_API_KEY}}` with your n8n Header Auth credential.

## Trigger Example

Send a `POST` request to your n8n Webhook URL:

```bash
curl -X POST https://your-n8n-host/webhook/noryva-video-to-reels \
  -H "Content-Type: application/json" \
  -d '{
    "video_url": "https://cdn.example.com/podcast-clip.mp4",
    "seconds": 60,
    "translate_to": "pt-BR"
  }'
```

## Extending This Workflow
- **Burn captions directly into the MP4**: Set `"burn_in": true, "style": "clean"` on Node 3.
- **4K Upscale before posting**: Add a `video-enhance` node (`"resolution": "4k"`).
- **Auto-clean noisy podcast audio**: Add an `audio-cleanup` node before reframing.
- **Download the vertical MP4**: Call `GET https://noryva.ai/api/v1/videos/{{reframe_id}}/content` within 7 days of completion.
