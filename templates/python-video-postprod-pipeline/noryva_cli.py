#!/usr/bin/env python3
"""
Zero-dependency Python 3 CLI for Noryva's Pay-Per-Second Cloud Video Post-Production API.
Docs: https://noryva.ai/docs

Supports all 11 official models:
  video-enhance, video-restore, video-interpolate, video-hdr, video-lowlight,
  video-captions, video-subtitle-remove, video-reframe, video-blur,
  audio-cleanup, audio-separate

Usage:
  export NORYVA_API_KEY="sk-..."
  python noryva_cli.py --model video-captions --video https://example.com/clip.mp4 --seconds 60 --translate-to pt-BR --format srt -o output.srt
  python noryva_cli.py --model video-reframe --video https://example.com/interview.mp4 --seconds 45 --aspect-ratio 9:16 --mode faces -o reels.mp4
  python noryva_cli.py --model video-enhance --video https://example.com/ai_clip.mp4 --seconds 10 --resolution 4k -o upscaled_4k.mp4
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

BASE_URL = "https://noryva.ai/api/v1"


def api_request(method: str, path: str, api_key: str, payload=None, raw_bytes: bool = False):
    url = f"{BASE_URL}{path}"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "User-Agent": "noryva-open-cli/1.0",
    }
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            body = resp.read()
            return body if raw_bytes else json.loads(body.decode("utf-8"))
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} {url}: {err_body}") from exc


def build_payload(args) -> dict:
    payload = {
        "model": args.model,
        "video": args.video,
        "seconds": args.seconds,
    }
    if args.model in ("video-enhance", "video-restore") and args.resolution:
        payload["resolution"] = args.resolution
    if args.model == "video-enhance":
        if args.scene:
            payload["scene"] = args.scene
        if args.small_faces:
            payload["small_faces"] = True
    elif args.model == "video-interpolate" and args.fps:
        payload["fps"] = str(args.fps)
    elif args.model == "video-hdr" and args.hdr_type:
        payload["hdr_type"] = args.hdr_type
    elif args.model == "video-captions":
        if args.language:
            payload["language"] = args.language
        if args.translate_to:
            payload["translate_to"] = args.translate_to
        if args.bilingual:
            payload["bilingual"] = True
        if args.burn_in:
            payload["burn_in"] = True
            if args.style:
                payload["style"] = args.style
        elif args.format:
            payload["format"] = args.format
    elif args.model == "video-subtitle-remove":
        if args.translate_to:
            payload["translate_to"] = args.translate_to
        if args.source_language:
            payload["source_language"] = args.source_language
        if args.strength:
            payload["strength"] = args.strength
        if args.position:
            payload["position"] = args.position
    elif args.model == "video-reframe":
        if args.aspect_ratio:
            payload["aspect_ratio"] = args.aspect_ratio
        if args.mode:
            payload["mode"] = args.mode
    elif args.model == "video-blur":
        if args.targets:
            payload["targets"] = args.targets
        if args.effect:
            payload["effect"] = args.effect
    elif args.model == "audio-cleanup" and args.format:
        payload["format"] = args.format
    elif args.model == "audio-separate":
        if args.scene:
            payload["scene"] = args.scene
        if args.track:
            payload["track"] = args.track
    return payload


def run_job(api_key: str, payload: dict, output_path: str, poll_interval: int = 5, max_wait: int = 900):
    print(f"[1/3] Submitting job to POST {BASE_URL}/videos ...")
    created = api_request("POST", "/videos", api_key, payload=payload)
    task_id = created.get("id")
    if not task_id:
        raise RuntimeError(f"Unexpected response (no task id): {created}")
    print(f"      Task ID: {task_id} | Initial status: {created.get('status')}")

    print(f"[2/3] Polling GET {BASE_URL}/videos/{task_id} ...")
    deadline = time.time() + max_wait
    while time.time() < deadline:
        info = api_request("GET", f"/videos/{task_id}", api_key)
        status = info.get("status", "unknown")
        print(f"      status={status}")
        if status == "completed":
            print(f"[3/3] Downloading output from /videos/{task_id}/content -> {output_path}")
            content = api_request("GET", f"/videos/{task_id}/content", api_key, raw_bytes=True)
            with open(output_path, "wb") as f:
                f.write(content)
            print(f"Done! Saved {len(content):,} bytes to {output_path}")
            return info
        if status in ("failed", "cancelled", "error"):
            raise RuntimeError(f"Task {task_id} failed (automatically refunded by Noryva): {info.get('error') or info}")
        time.sleep(poll_interval)

    raise TimeoutError(f"Timed out waiting for task {task_id} after {max_wait}s")


def main():
    p = argparse.ArgumentParser(description="Pay-per-second cloud video post-production CLI powered by Noryva API")
    p.add_argument("--model", required=True, choices=[
        "video-enhance", "video-restore", "video-interpolate", "video-hdr", "video-lowlight",
        "video-captions", "video-subtitle-remove", "video-reframe", "video-blur",
        "audio-cleanup", "audio-separate",
    ])
    p.add_argument("--video", required=True, help="Public http(s) URL to the source video or audio file")
    p.add_argument("--seconds", required=True, type=int, help="Clip length in seconds (1 to 600)")
    p.add_argument("-o", "--output", default="output.mp4", help="Output file path (.mp4, .srt, .vtt, or .m4a)")
    p.add_argument("--resolution", choices=["720p", "1080p", "2k", "4k"])
    p.add_argument("--scene", help="live_action|animation (video-enhance) or voice|music (audio-separate)")
    p.add_argument("--small-faces", action="store_true")
    p.add_argument("--fps", choices=["30", "48", "50", "60"])
    p.add_argument("--hdr-type", choices=["hdr10", "hlg"])
    p.add_argument("--language", default=None, help="Spoken language code or auto (video-captions)")
    p.add_argument("--translate-to", default=None, help="Target language code, e.g. es, pt-BR, en, ja")
    p.add_argument("--bilingual", action="store_true")
    p.add_argument("--burn-in", action="store_true")
    p.add_argument("--style", choices=["clean", "boxed", "large", "large_boxed"])
    p.add_argument("--format", choices=["srt", "vtt", "mp4", "m4a"])
    p.add_argument("--source-language", choices=["zh_en", "other"])
    p.add_argument("--strength", choices=["standard", "strong"])
    p.add_argument("--position", choices=["bottom", "top", "full"])
    p.add_argument("--aspect-ratio", choices=["9:16", "4:5", "3:4", "1:1"])
    p.add_argument("--mode", choices=["auto", "faces", "fit"])
    p.add_argument("--targets", choices=["both", "faces", "plates"])
    p.add_argument("--effect", choices=["blur", "mosaic"])
    p.add_argument("--track", choices=["vocals", "background"])
    p.add_argument("--dry-run", action="store_true", help="Print the JSON payload without calling the API")
    args = p.parse_args()

    payload = build_payload(args)
    if args.dry_run:
        print(json.dumps(payload, indent=2))
        return

    api_key = os.environ.get("NORYVA_API_KEY", "").strip()
    if not api_key:
        print("Error: set NORYVA_API_KEY environment variable first (get a key at https://noryva.ai).", file=sys.stderr)
        sys.exit(1)

    run_job(api_key, payload, args.output)


if __name__ == "__main__":
    main()
