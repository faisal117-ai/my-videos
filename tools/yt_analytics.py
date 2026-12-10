"""YouTube Analytics API (permanent YT_FULL_* token, else owner sign-in from yt_studio.py; API enabled by the user 2 Dec 2026).
  python3 tools/yt_analytics.py videos <start> <end> [max]   # per-video report, sorted by views
Studio-only metrics (stayed-to-watch, traffic sources for Shorts feed) are not in this API."""
import json, subprocess, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
import os

def access():
    """Device sign-in (yt_studio login) if present, else the permanent token (env YT_FULL_*, needs scopes youtube.force-ssl + yt-analytics.readonly); else the weekly yt_studio sign-in."""
    if not os.path.exists(os.path.expanduser("~/.config/haq/yt_token.json")) and \
            os.environ.get("YT_FULL_REFRESH_TOKEN", "").startswith("1//"):
        import yt_full
        return yt_full.token()
    import yt_studio as y
    return y.access()
M = "views,engagedViews,likes,shares,subscribersGained,subscribersLost,averageViewDuration,averageViewPercentage"

def report(params):
    q = "&".join(f"{k}={v}" for k, v in params.items())
    r = json.loads(subprocess.run(["curl", "-s", "https://youtubeanalytics.googleapis.com/v2/reports?" + q,
                                   "-H", f"Authorization: Bearer {access()}"], capture_output=True, text=True).stdout)
    if "error" in r:
        sys.exit(f"Analytics error: {r['error'].get('message','')[:300]}")
    return [h["name"] for h in r["columnHeaders"]], r.get("rows", [])

if __name__ == "__main__" and sys.argv[1:2] == ["videos"]:
    s, e = sys.argv[2], sys.argv[3]; mx = sys.argv[4] if len(sys.argv) > 4 else "50"
    h, rows = report({"ids": "channel==MINE", "startDate": s, "endDate": e, "metrics": M, "dimensions": "video",
                      "sort": "-views", "maxResults": mx})
    print(json.dumps({"headers": h, "rows": rows}))
