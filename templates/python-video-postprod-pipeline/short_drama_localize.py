#!/usr/bin/env python3
"""
Batch Short-Drama / YouTube Localization Pipeline (Hard Subtitle Removal + Multi-Language Burn-In).

Reads a JSON list of episodes and uses Noryva's pay-per-second `video-subtitle-remove` API
to erase original hardcoded subtitles (e.g., Chinese/English) and burn in translated captions
(e.g., Spanish `es` or Portuguese `pt`) with zero monthly subscription.

Example input file (episodes.json):
[
  {"name": "ep01", "video": "https://cdn.example.com/ep01.mp4", "seconds": 90},
  {"name": "ep02", "video": "https://cdn.example.com/ep02.mp4", "seconds": 115}
]

Run:
  export NORYVA_API_KEY="sk-..."
  python short_drama_localize.py --input episodes.json --target-lang pt --out-dir ./localized
"""

import argparse
import json
import os
import sys
from pathlib import Path
from noryva_cli import run_job


def main():
    p = argparse.ArgumentParser(description="Batch strip hardcoded subtitles and burn translated captions via Noryva API")
    p.add_argument("--input", required=True, help="Path to JSON array of {name, video, seconds}")
    p.add_argument("--target-lang", default="es", help="Target language code (en, es, pt, ja, ko, fr, de, id, vi, th, ...)")
    p.add_argument("--source-lang", default="zh_en", choices=["zh_en", "other"])
    p.add_argument("--strength", default="standard", choices=["standard", "strong"])
    p.add_argument("--position", default="bottom", choices=["bottom", "top", "full"])
    p.add_argument("--out-dir", default="./localized_output")
    args = p.parse_args()

    api_key = os.environ.get("NORYVA_API_KEY", "").strip()
    if not api_key:
        print("Error: set NORYVA_API_KEY first (https://noryva.ai).", file=sys.stderr)
        sys.exit(1)

    episodes = json.loads(Path(args.input).read_text(encoding="utf-8"))
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    for idx, ep in enumerate(episodes, 1):
        name = ep["name"]
        out_file = out_dir / f"{name}_{args.target_lang}.mp4"
        print(f"\n=== [{idx}/{len(episodes)}] Localizing {name} -> {args.target_lang} ===")
        payload = {
            "model": "video-subtitle-remove",
            "video": ep["video"],
            "seconds": int(ep["seconds"]),
            "source_language": args.source_lang,
            "translate_to": args.target_lang,
            "strength": args.strength,
            "position": args.position,
        }
        run_job(api_key, payload, str(out_file))


if __name__ == "__main__":
    main()
