"""YouTube writes that need the youtube.force-ssl permission (user set it up 8 Dec 2026 via OAuth Playground):
subtitles and comments. Reads env YT_FULL_CLIENT_ID / YT_FULL_CLIENT_SECRET / YT_FULL_REFRESH_TOKEN
(saved by the user in the environment settings, never in the repo or chat).

  python3 tools/yt_full.py check                          # token works?
  python3 tools/yt_full.py captions <videoId>             # list subtitle tracks
  python3 tools/yt_full.py upload-srt <videoId> <lang> <file.srt> [name]
  python3 tools/yt_full.py replace-srt <captionId> <file.srt>  # new file for an existing track
  python3 tools/yt_full.py comment <videoId> "<text>"     # top-level comment (as the channel)
  python3 tools/yt_full.py reply <commentId> "<text>"     # reply to a comment
"""
import json, os, subprocess, sys

API = "https://youtube.googleapis.com/youtube/v3/"

def token():
    v = {k: os.environ.get(k) for k in ("YT_FULL_CLIENT_ID", "YT_FULL_CLIENT_SECRET", "YT_FULL_REFRESH_TOKEN")}
    if not all(v.values()):
        sys.exit("YT_FULL_* environment variables are not loaded in this session (start a new session).")
    r = subprocess.run(["curl", "-s", "https://oauth2.googleapis.com/token",
                        "--data-urlencode", f"client_id={v['YT_FULL_CLIENT_ID']}",
                        "--data-urlencode", f"client_secret={v['YT_FULL_CLIENT_SECRET']}",
                        "--data-urlencode", f"refresh_token={v['YT_FULL_REFRESH_TOKEN']}",
                        "--data-urlencode", "grant_type=refresh_token"], capture_output=True, text=True).stdout
    t = json.loads(r or "{}")
    if "access_token" not in t:
        sys.exit(f"token refresh failed: {t.get('error')} {t.get('error_description', '')}")
    return t["access_token"]

def call(method, path, body=None):
    args = ["curl", "-s", "-X", method, API + path, "-H", f"Authorization: Bearer {token()}",
            "-H", "Content-Type: application/json"]
    if body is not None:
        args += ["-d", json.dumps(body, ensure_ascii=False)]
    r = json.loads(subprocess.run(args, capture_output=True, text=True).stdout or "{}")
    if "error" in r:
        sys.exit(f"API error: {r['error'].get('code')} {r['error'].get('message')}")
    return r

def upload_srt(vid, lang, path, name=""):
    meta = json.dumps({"snippet": {"videoId": vid, "language": lang, "name": name, "isDraft": False}})
    r = subprocess.run(["curl", "-s", "-X", "POST",
                        "https://youtube.googleapis.com/upload/youtube/v3/captions?part=snippet&uploadType=multipart",
                        "-H", f"Authorization: Bearer {token()}",
                        "-F", f"metadata={meta};type=application/json; charset=UTF-8",
                        "-F", f"file=@{path};type=application/octet-stream"], capture_output=True, text=True).stdout
    d = json.loads(r or "{}")
    if "id" not in d:
        sys.exit(f"upload failed: {r[:600]}")
    print("UPLOADED", vid, lang, d["id"])

def replace_srt(cid, path):
    meta = json.dumps({"id": cid, "snippet": {"isDraft": False}})
    r = subprocess.run(["curl", "-s", "-X", "PUT",
                        "https://youtube.googleapis.com/upload/youtube/v3/captions?part=snippet&uploadType=multipart",
                        "-H", f"Authorization: Bearer {token()}",
                        "-F", f"metadata={meta};type=application/json; charset=UTF-8",
                        "-F", f"file=@{path};type=application/octet-stream"], capture_output=True, text=True).stdout
    d = json.loads(r or "{}")
    if "id" not in d:
        sys.exit(f"replace failed: {r[:600]}")
    print("REPLACED", d["id"])

if __name__ == "__main__":
    c = sys.argv[1] if len(sys.argv) > 1 else ""
    if c == "check":
        token(); print("OK: full-permission token works")
    elif c == "captions":
        for i in call("GET", f"captions?part=snippet&videoId={sys.argv[2]}").get("items", []):
            s = i["snippet"]; print(i["id"], s["language"], s["trackKind"], s.get("name", ""))
    elif c == "upload-srt":
        upload_srt(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5] if len(sys.argv) > 5 else "")
    elif c == "replace-srt":
        replace_srt(sys.argv[2], sys.argv[3])
    elif c == "comment":
        r = call("POST", "commentThreads?part=snippet", {"snippet": {"videoId": sys.argv[2],
                 "topLevelComment": {"snippet": {"textOriginal": sys.argv[3]}}}}); print("COMMENT", r["id"])
    elif c == "reply":
        r = call("POST", "comments?part=snippet", {"snippet": {"parentId": sys.argv[2], "textOriginal": sys.argv[3]}})
        print("REPLY", r["id"])
    else:
        print(__doc__)
