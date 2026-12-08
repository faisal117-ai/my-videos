"""Subtitle file (.srt) for a long film from its narration + per-chapter timings (exact text, no auto-caption errors).
  python3 tools/make_srt.py long/05-isa  -> long/05-isa/subtitles.srt
Chapter offsets come from index.html (vo audio data-start); long lines are split at punctuation/word
boundaries (max ~84 chars, 2 rows of ~42) with times shared out by characters within the line."""
import json, re, sys
from pathlib import Path

def ts(t):
    t = max(t, 0); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}"

def chunks(text, maxlen=84):
    words, out, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > maxlen:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
        if cur and cur[-1] in ".?!،۔;:" and len(cur) > maxlen * 0.5:
            out.append(cur); cur = ""
    if cur: out.append(cur)
    return out

def wrap2(s, n=42):
    if len(s) <= n: return s
    cut = s.rfind(" ", 0, len(s) // 2 + 8)
    return s[:cut] + "\n" + s[cut + 1:] if cut > 0 else s

d = Path(sys.argv[1])
starts = {int(m.group(1)): float(m.group(2)) for m in
          re.finditer(r'id="vo(\d+)"[^>]*data-start="([0-9.]+)"', (d / "index.html").read_text())}
cues = []
for n in sorted(starts):
    a = d / f"assets/ch{n:02d}"
    lines = json.loads((d / f"narration/ch{n:02d}.json").read_text(encoding="utf-8"))["lines"]
    lines = [x["text"] if isinstance(x, dict) else x for x in lines]
    tim = json.loads((a / "timings.json").read_text(encoding="utf-8"))
    for line, t in zip(lines, tim):
        parts = chunks(line); tot = sum(len(x) for x in parts); s0 = t["start"]
        for x in parts:   # split a long line by its share of characters
            e0 = s0 + (t["end"] - t["start"]) * len(x) / tot
            cues.append((starts[n] + s0, starts[n] + e0, x)); s0 = e0
out = []
for i, (s, e, p) in enumerate(cues, 1):
    e = max(e, s + 1.0)
    if i < len(cues): e = min(e + 0.3, cues[i][0] - 0.02)   # hold a moment, never overlap the next cue
    out.append(f"{i}\n{ts(s)} --> {ts(e)}\n{wrap2(p)}\n")
(d / "subtitles.srt").write_text("\n".join(out), encoding="utf-8")
print(d / "subtitles.srt", len(cues), "cues, last at", ts(cues[-1][1]))
