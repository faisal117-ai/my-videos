"""Daily channel snapshot + what changed (user, 1 Dec 2026: "keep monitoring and recommend as and when required").

  python3 tools/channel_watch.py

Public YouTube Data API (key injected by the proxy; ~3 units). Saves data/stats/<date>.json and prints:
channel totals vs the last snapshot, each video's views gained since then, the top and bottom movers,
films' daily views, and Shorts published in the last 3 days against the Shorts median.
"""
import json, re, subprocess, statistics, datetime as dt
from pathlib import Path

CH = "UCVWzdTZ9UL_fxTgOV3mCOGQ"
API = "https://www.googleapis.com/youtube/v3/"
OUT = Path(__file__).resolve().parent.parent / "data/stats"


def g(path):
    r = subprocess.run(["curl", "-s", API + path, "-H", "x-goog-api-key: proxy-injected"], capture_output=True, text=True)
    return json.loads(r.stdout)


def secs(d):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d)
    h, mi, s = [int(x or 0) for x in m.groups()]
    return h * 3600 + mi * 60 + s


def main():
    ch = g(f"channels?part=statistics,contentDetails&id={CH}")["items"][0]
    up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, tok = [], ""
    while True:
        r = g(f"playlistItems?part=contentDetails&maxResults=50&playlistId={up}" + (f"&pageToken={tok}" if tok else ""))
        ids += [i["contentDetails"]["videoId"] for i in r["items"]]
        tok = r.get("nextPageToken")
        if not tok:
            break
    vids = {}
    for i in range(0, len(ids), 50):
        for v in g("videos?part=snippet,statistics,contentDetails&id=" + ",".join(ids[i:i + 50]))["items"]:
            st = v["statistics"]
            vids[v["id"]] = {"t": v["snippet"]["title"], "pub": v["snippet"]["publishedAt"][:10], "len": secs(v["contentDetails"]["duration"]),
                             "views": int(st.get("viewCount", 0)), "likes": int(st.get("likeCount", 0)), "comments": int(st.get("commentCount", 0))}
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    snap = {"date": now, "channel": {k: int(v) for k, v in ch["statistics"].items() if isinstance(v, str) and v.isdigit()}, "videos": vids}
    OUT.mkdir(parents=True, exist_ok=True)
    prev = sorted(p for p in OUT.glob("*.json") if p.stem < now)
    (OUT / f"{now}.json").write_text(json.dumps(snap, ensure_ascii=False))
    c = snap["channel"]
    print(f"CHANNEL {now}: subs {c.get('subscriberCount')} · views {c.get('viewCount')} · videos {c.get('videoCount')}")
    if not prev:
        print("first snapshot; changes from tomorrow"); return
    old = json.loads(prev[-1].read_text())
    days = max(1, (dt.date.fromisoformat(now) - dt.date.fromisoformat(old["date"])).days)
    oc = old["channel"]
    print(f"since {old['date']} ({days} d): subs {c.get('subscriberCount', 0) - oc.get('subscriberCount', 0):+} · views {c.get('viewCount', 0) - oc.get('viewCount', 0):+}")
    gain = [(v["views"] - old["videos"].get(k, {}).get("views", 0), k, v) for k, v in vids.items()]
    gain.sort(reverse=True)
    print("TOP MOVERS:"); [print(f"  +{d:>5}  {v['t'][:60]}") for d, k, v in gain[:8]]
    films = [(d, v) for d, k, v in gain if v["len"] > 180]
    print("FILMS (views/day):"); [print(f"  {d / days:>6.0f}/d  {v['views']:>6}  {v['t'][:55]}") for d, v in films]
    shorts = [v for v in vids.values() if v["len"] <= 60]
    med = statistics.median(v["views"] for v in shorts if v["pub"] >= "2026-11-08") if shorts else 0
    recent = [v for v in shorts if v["pub"] >= (dt.date.fromisoformat(now) - dt.timedelta(days=3)).isoformat()]
    print(f"NEW SHORTS (last 3 days) vs Shorts median {med:.0f}:")
    for v in sorted(recent, key=lambda v: v["pub"]):
        lr = 100 * v["likes"] / v["views"] if v["views"] else 0
        print(f"  {v['pub']}  {v['views']:>6} views  {lr:4.1f}% likes  {v['t'][:50]}")


if __name__ == "__main__":
    main()
