"""Make Gemini stills for a Short: python3 tools/gen_scenes.py <short-dir> [keys...]
Reads <dir>/scenes.json: {"style": "...", "aspect": "9:16", "scenes": {"s1": "...", ...}} and writes
<dir>/assets/gen/<key>.jpg (1188x2112 for 9:16, slight overscan for camera moves)."""
import json, base64, sys, subprocess, io, concurrent.futures as cf
from pathlib import Path
from PIL import Image, ImageEnhance

RULES = ("Ordinary people only; no prophets, no religious or holy figures, no halos, no angels, no women as the "
         "focus, no close-up portraits. No text, no letters, no writing, no logos. ")
MODEL = "gemini-2.5-flash-image"
# Shorts rule (user 25 Nov 2026): daylight pictures, no sunset/brown cast. scenes.json "light": "day" (default) | "free"
DAY = ("Lighting: bright clear late-morning daylight, deep blue sky, crisp sunlight, vivid rich saturated colours and strong "
       "contrast like a high-end film; no sunset haze, no orange or brown cast over everything, no washed-out pastel look. ")
DAWN = ("Lighting: a real sunrise at the moment of hope: a bright gold sun rising over a deep blue sky, clean light, "
        "crisp true colours; no brown haze. ")

def light(cfg, k):
    """Shorts rule (user 25 Nov): daylight by default; dark_keys = the one hardship beat; dawn_keys = the turn only."""
    if cfg.get("light", "day") != "day" or k in cfg.get("dark_keys", []):
        return ""
    return DAWN if k in cfg.get("dawn_keys", []) else DAY

def trim_bars(im):
    """Crop black letterbox/pillarbox bars Gemini sometimes adds."""
    g = im.convert("L"); w, h = g.size
    rows = [y for y in range(h) if max(g.crop((0, y, w, y + 1)).getdata()) > 24]
    cols = [x for x in range(w) if max(g.crop((x, 0, x + 1, h)).getdata()) > 24]
    if rows and cols and (rows[0] > 4 or h - rows[-1] > 4 or cols[0] > 4 or w - cols[-1] > 4):
        im = im.crop((cols[0], rows[0], cols[-1] + 1, rows[-1] + 1))
    return im


def trim_flat(im):
    """Crop a flat single-colour band Gemini sometimes leaves at the bottom or top (any colour)."""
    import statistics
    g = im.convert("L"); w, h = g.size
    def flat(y):
        row = g.crop((0, y, w, y + 1)).get_flattened_data() if hasattr(g, "get_flattened_data") else g.crop((0, y, w, y + 1)).getdata()
        return statistics.pstdev(list(row)) < 4
    b = h - 1
    while b > h * 0.6 and flat(b): b -= 1
    t0 = 0
    while t0 < h * 0.4 and flat(t0): t0 += 1
    if b < h - 8 or t0 > 8:
        im = im.crop((0, t0, w, b + 1))
    return im


# Rule 20c (user 30 Nov): "face_keys" = a close-up emotional FACE of an ordinary, non-holy person on the first frame.
FACE_RULES = ("One ordinary present-day or historical commoner only: never a prophet, a Companion, a saint, a righteous or "
              "holy figure, an angel; no halo, no glow around the head. Expressive, natural, respectful. No text, no letters. ")
FACE_STYLE = ("High-quality 3D animated feature film still, close to photoreal (modern big-studio animation look), "
              "cinematic close-up portrait, shallow depth of field. Vertical 9:16, the face in the lower two thirds, "
              "the top third simple (text sits there). ")


# Rule 27 (user, 1 Dec: "images are close to cartoon"): scenes.json "look": "photoreal" swaps the animated-film look
# for a real historical-drama film look (same people rules). Keep gemini-2.5-flash-image: gemini-3-pro-image turns 9:16 sideways.
ANIM = "High-quality 3D animated feature film still, close to photoreal (modern big-studio animation look), rich detail, cinematic lighting and depth of field."
PHOTO = ("Photorealistic cinematic film still from a big historical drama, shot on ARRI Alexa, 35mm lens, natural skin and "
         "material texture, real light, shallow depth of field, rich detail.")
PHOTO_FACE = ("Photorealistic cinematic close-up from a big historical drama, shot on ARRI Alexa, 50mm lens, natural skin texture, "
              "real light, shallow depth of field. Vertical 9:16, the face in the lower two thirds, the top third simple (text sits there). ")


def gen(d, cfg, k):
    face = k in cfg.get("face_keys", [])
    real = cfg.get("look") == "photoreal"
    style = cfg["style"].replace(ANIM, PHOTO) if real else cfg["style"]
    if real and ANIM not in cfg["style"]:
        style = PHOTO + " " + cfg["style"]
    txt = ((PHOTO_FACE if real else FACE_STYLE) + FACE_RULES if face else style + " " + RULES) + light(cfg, k) + cfg["scenes"][k]
    body = {"contents": [{"parts": [{"text": txt}]}],
            "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": cfg.get("aspect", "9:16")}}}
    out = subprocess.run(["curl", "-sS", "-H", "x-goog-api-key: proxy-injected", "-H", "Content-Type: application/json",
                          "-d", json.dumps(body), f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"],
                         capture_output=True, text=True).stdout
    r = json.loads(out)
    if "error" in r:
        return k, "ERROR " + r["error"]["message"][:200]
    c = (r.get("candidates") or [{}])[0]
    if "content" not in c:
        return k, "blocked " + str(c.get("finishReason", r.get("promptFeedback")))[:120]
    for p in c["content"]["parts"]:
        if "inlineData" in p:
            im = Image.open(io.BytesIO(base64.b64decode(p["inlineData"]["data"]))).convert("RGB")
            im = trim_flat(trim_bars(im))
            size = (1188, 2112) if cfg.get("aspect", "9:16") == "9:16" else (2112, 1188)
            tw, th = size
            s = max(tw / im.width, th / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
            l, u = (im.width - tw) // 2, (im.height - th) // 2; im = im.crop((l, u, l + tw, u + th))
            im = ImageEnhance.Sharpness(im).enhance(1.3)
            im.save(d / "assets/gen" / f"{k}.jpg", quality=90)
            return k, "ok"
    return k, "no image"

if __name__ == "__main__":
    d = Path(sys.argv[1]); cfg = json.loads((d / "scenes.json").read_text(encoding="utf-8"))
    (d / "assets/gen").mkdir(parents=True, exist_ok=True)
    keys = sys.argv[2:] or list(cfg["scenes"])
    with cf.ThreadPoolExecutor(7) as ex:
        for k, s in ex.map(lambda k: gen(d, cfg, k), keys):
            print(d.name, k, s)
