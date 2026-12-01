"""Edit our published YouTube videos (titles, descriptions) with the owner's one-time device sign-in.

  python3 tools/yt_studio.py login            # shows a code for google.com/device, waits for Allow
  python3 tools/yt_studio.py show <id>        # current title + first description line
  python3 tools/yt_studio.py retitle <id> "<new title>" ["<new first description line>"]

Needs env YT_OAUTH_CLIENT_ID / YT_OAUTH_CLIENT_SECRET (client type "TVs and Limited Input devices",
stored as environment variables by the user, never in the repo). The refresh token is kept in
~/.config/haq/yt_token.json, outside the repo, and only lives as long as this container.
Only changes the user approved are made with it (user, 1 Dec 2026).
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

TOK = Path.home() / ".config/haq/yt_token.json"
SCOPE = "https://www.googleapis.com/auth/youtube"
API = "https://youtube.googleapis.com/youtube/v3/"  # no API-key injection on this host (writes reject keys)


def post(url, data):
    args = ["curl", "-s", url]
    for k, v in data.items():
        args += ["--data-urlencode", f"{k}={v}"]
    return json.loads(subprocess.run(args, capture_output=True, text=True).stdout or "{}")


def client():
    cid, sec = os.environ.get("YT_OAUTH_CLIENT_ID"), os.environ.get("YT_OAUTH_CLIENT_SECRET")
    if not cid or not sec:
        sys.exit("YT_OAUTH_CLIENT_ID / YT_OAUTH_CLIENT_SECRET are not set in this session yet.")
    return cid, sec


def login():
    cid, sec = client()
    r = post("https://oauth2.googleapis.com/device/code", {"client_id": cid, "scope": SCOPE})
    if "user_code" not in r:
        sys.exit(f"device code failed: {r}")
    print(f"CODE {r['user_code']}  ->  {r['verification_url']}", flush=True)
    end = time.time() + r.get("expires_in", 900)
    while time.time() < end:
        time.sleep(r.get("interval", 5))
        t = post("https://oauth2.googleapis.com/token", {"client_id": cid, "client_secret": sec,
                 "device_code": r["device_code"], "grant_type": "urn:ietf:params:oauth:grant-type:device_code"})
        if "refresh_token" in t:
            TOK.parent.mkdir(parents=True, exist_ok=True)
            TOK.write_text(json.dumps({"refresh_token": t["refresh_token"]}))
            TOK.chmod(0o600)
            print("SIGNED IN")
            return
        if t.get("error") not in ("authorization_pending", "slow_down"):
            sys.exit(f"sign-in failed: {t.get('error')}")
    sys.exit("code expired")


def access():
    cid, sec = client()
    rt = json.loads(TOK.read_text())["refresh_token"]
    t = post("https://oauth2.googleapis.com/token", {"client_id": cid, "client_secret": sec,
             "refresh_token": rt, "grant_type": "refresh_token"})
    if "access_token" not in t:
        sys.exit(f"token refresh failed: {t.get('error')} (run login again)")
    return t["access_token"]


def api(method, path, body=None):
    args = ["curl", "-s", "-X", method, API + path, "-H", f"Authorization: Bearer {access()}",
            "-H", "Content-Type: application/json"]
    if body is not None:
        args += ["-d", json.dumps(body, ensure_ascii=False)]
    r = json.loads(subprocess.run(args, capture_output=True, text=True).stdout or "{}")
    if "error" in r:
        sys.exit(f"API error: {r['error'].get('code')} {r['error'].get('message')}")
    return r


def snippet(vid):
    items = api("GET", f"videos?part=snippet&id={vid}")["items"]
    if not items:
        sys.exit(f"video {vid} not found")
    return items[0]["snippet"]


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "login":
        login()
    elif cmd == "show":
        sn = snippet(sys.argv[2])
        print(sn["title"], "|", sn["description"].split("\n")[0][:150])
    elif cmd == "retitle":
        vid, title = sys.argv[2], sys.argv[3]
        first = sys.argv[4] if len(sys.argv) > 4 else None
        sn = snippet(vid)
        old = sn["title"]
        body = {"id": vid, "snippet": {"title": title, "categoryId": sn["categoryId"],
                "description": sn["description"], "tags": sn.get("tags", []),
                "defaultLanguage": sn.get("defaultLanguage"), "defaultAudioLanguage": sn.get("defaultAudioLanguage")}}
        body["snippet"] = {k: v for k, v in body["snippet"].items() if v is not None}
        if first and not sn["description"].startswith(first):
            body["snippet"]["description"] = first + "\n" + sn["description"]
        api("PUT", "videos?part=snippet", body)
        print(f"OK {vid}: '{old}' -> '{title}'")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()


def raw(method, path, body=None):
    """For one-off calls from other scripts: api() with JSON body."""
    return api(method, path, body)


def upload(path, title, description, tags, lang="en", privacy="private", publish_at=None, thumb=None):
    """Resumable upload of a long video (user, 1 Dec: compilations too big for GitHub/Metricool). Uploads PRIVATE so the
    user approves it in the YouTube app first (rule 8); publish_at (RFC3339) schedules it once approved."""
    import os
    status = {"privacyStatus": privacy, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}
    if publish_at:
        status["publishAt"] = publish_at
    meta = {"snippet": {"title": title, "description": description, "tags": tags, "categoryId": "27",
                        "defaultLanguage": lang, "defaultAudioLanguage": lang}, "status": status}
    size = os.path.getsize(path)
    hdr = subprocess.run(["curl", "-s", "-D", "-", "-o", "/dev/null", "-X", "POST",
                          "https://youtube.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                          "-H", f"Authorization: Bearer {access()}", "-H", "Content-Type: application/json; charset=UTF-8",
                          "-H", f"X-Upload-Content-Length: {size}", "-H", "X-Upload-Content-Type: video/mp4",
                          "-d", json.dumps(meta, ensure_ascii=False)], capture_output=True, text=True).stdout
    loc = [l.split(":", 1)[1].strip() for l in hdr.splitlines() if l.lower().startswith("location:")]
    if not loc:
        sys.exit(f"upload start failed:\n{hdr[:800]}")
    r = subprocess.run(["curl", "-s", "-X", "PUT", loc[0], "-H", f"Authorization: Bearer {access()}",
                        "-H", "Content-Type: video/mp4", "--data-binary", f"@{path}"], capture_output=True, text=True).stdout
    d = json.loads(r or "{}")
    if "id" not in d:
        sys.exit(f"upload failed: {r[:800]}")
    vid = d["id"]
    if thumb:
        subprocess.run(["curl", "-s", "-X", "POST", f"https://youtube.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}",
                        "-H", f"Authorization: Bearer {access()}", "-H", "Content-Type: image/jpeg", "--data-binary", f"@{thumb}"],
                       capture_output=True, text=True)
    print("UPLOADED", vid, d["status"].get("privacyStatus"))
    return vid
