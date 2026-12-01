"""Turn a still into a short AI video clip with Kling 3.0 Turbo on Atlas Cloud (rule 27, user 1 Dec 2026).

  python3 tools/ai_clip.py <still.jpg (in repo, PUSHED to main)> "<motion prompt>" <out.mp4> [seconds=5] [WxH]

The still must already be on GitHub main (Atlas fetches it from raw.githubusercontent.com). The clip's own audio is
removed (no music rule) and it is scaled/cropped to WxH (default: the still's orientation, 1080x1920 or 1920x1080).
About $0.48 per 5-s clip. Prompts: describe MOTION only; never add a prophet, Companion, righteous person or angel.
"""
import json, subprocess, sys, time
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MODEL = "kwaivgi/kling-v3.0-turbo/image-to-video"
API = "https://api.atlascloud.ai/api/v1/model/"


def call(url, body=None):
    a = ["curl", "-s", url, "-H", "Authorization: Bearer proxy-injected", "-H", "Content-Type: application/json"]
    if body is not None:
        a += ["-X", "POST", "-d", json.dumps(body)]
    return json.loads(subprocess.run(a, capture_output=True, text=True).stdout or "{}")


def main():
    if sys.argv[1] == "--url":  # resume a finished clip: --url <src> <out.mp4> <WxH>
        return finish(sys.argv[2], Path(sys.argv[3]), sys.argv[4])
    still, prompt, out = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    secs = int(sys.argv[4]) if len(sys.argv) > 4 else 5
    rel = Path(still).resolve().relative_to(ROOT).as_posix()
    w, h = Image.open(still).size
    size = sys.argv[5] if len(sys.argv) > 5 else ("1080x1920" if h > w else "1920x1080")
    url = f"https://raw.githubusercontent.com/faisal117-ai/my-videos/main/{rel}"
    r = call(API + "generateVideo", {"model": MODEL, "prompt": prompt + " Realistic motion, no text, no music.",
                                     "image": url, "duration": secs})
    if r.get("code") != 200:
        sys.exit(f"Atlas refused: {r}")
    pid = r["data"]["id"]
    for _ in range(90):
        time.sleep(10)
        d = call(API + f"prediction/{pid}").get("data", {})
        if d.get("status") in ("completed", "succeeded"):
            break
        if d.get("status") in ("failed", "timeout", "canceled"):
            sys.exit(f"clip failed: {d.get('error')}")
    else:
        sys.exit("clip timed out")
    finish(d["outputs"][0], out, size)


def finish(src, out, size):
    """Download (retries: a new Atlas file host must be allowed in the environment) and strip audio/scale."""
    raw = out.with_suffix(".raw.mp4")
    for n in range(4):
        if subprocess.run(["curl", "-sf", "-o", str(raw), src]).returncode == 0:
            break
        time.sleep(20)
    else:
        sys.exit(f"download blocked; allow this host in the environment, then: python3 tools/ai_clip.py --url '{src}' {out} {size}")
    W, H = size.split("x")
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-an", "-vf",
                    f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", "-c:v", "libx264", "-crf", "20",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    raw.unlink()
    print("CLIP", out)


if __name__ == "__main__":
    main()
