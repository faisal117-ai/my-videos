"""One-off (user approved 1 Dec): add the matching playlist link + up to 12 hashtags + 3 tags to the November Shorts'
descriptions. Titles untouched. Idempotent: skips any Short whose description already has a playlist link.
Run: python3 tools/nov_shorts_desc.py"""
import sys, json, re, subprocess
sys.path.insert(0, "tools"); import yt_studio as y
P = json.load(open("scripts/playlists.json"))
NAME = {"psh": "Stories of the Prophets | Shorts", "hsh": "Quran & Hadith Stories | Shorts", "csh": "Quran Verses for Hard Times"}
HT = {"psh": "#StoriesOfTheProphets #ProphetStories #QuranStories #Islam #Muslim #Allah #IslamicStories #Quran #QasasUlAnbiya #IslamicReminder",
      "hsh": "#Hadith #QuranStories #IslamicStories #Islam #Muslim #Allah #Quran #Sunnah #IslamicReminder #TrueStory",
      "csh": "#QuranVerses #Dua #Hope #Islam #Muslim #Allah #Quran #IslamicReminder #Sabr #Comfort"}
TAG = {"psh": ["stories of the prophets", "prophet stories", "qasas ul anbiya"], "hsh": ["hadith stories", "islamic stories", "true islamic stories"],
       "csh": ["quran verses for hard times", "dua", "islamic reminder"]}

def items(pid):
    out, tok = [], ""
    while True:
        r = y.api("GET", f"playlistItems?part=contentDetails&maxResults=50&playlistId={pid}" + (f"&pageToken={tok}" if tok else ""))
        out += [i["contentDetails"]["videoId"] for i in r["items"]]; tok = r.get("nextPageToken")
        if not tok: return out

mem = {v: k for k in ["psh", "hsh", "csh"] for v in items(P[k])}
nov = [l.split()[0] for l in open("scripts/nov_shorts_ids.txt").read().split("\n") if l.strip()]
done = skip = 0
for vid in nov:
    k = mem.get(vid)
    if not k: skip += 1; continue
    sn = y.snippet(vid); desc = sn["description"]
    if "playlist?list=" in desc: skip += 1; continue
    lines = desc.split("\n"); lines.insert(1, f"▶️ More {NAME[k]}: https://www.youtube.com/playlist?list={P[k]}")
    desc = "\n".join(lines)
    have = set(re.findall(r"#\w+", desc))
    extra = [h for h in HT[k].split() if h not in have][:max(0, 12 - len(have))]
    if extra: desc = desc.rstrip() + ("\n" if not re.search(r"#\w+\s*$", desc) else " ") + " ".join(extra)
    tags = list(dict.fromkeys((sn.get("tags") or []) + TAG[k]))[:15]
    body = {"id": vid, "snippet": {"title": sn["title"], "categoryId": sn["categoryId"], "description": desc, "tags": tags}}
    for f in ("defaultLanguage", "defaultAudioLanguage"):
        if sn.get(f): body["snippet"][f] = sn[f]
    y.api("PUT", "videos?part=snippet", body); done += 1; print("ok", vid, flush=True)
print("updated", done, "skipped", skip)
