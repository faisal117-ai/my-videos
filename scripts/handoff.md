# Handoff (updated 19 Nov 2026, night): read this first in a new session

Read next: root `CLAUDE.md` (standing rules + which skill runs at each step), `scripts/checklist.md` (run on every
video), `scripts/channel-plan.md`, `scripts/shorts-plan.md`, `scripts/series-plan.md`, `scripts/voice.md`.

## NOW (19 Nov night): the current state in one place
- **20 Nov: the cave Short's look is the HOUSE STYLE for every Short and film** (user). Details in shorts-plan.md
  "House style approved 20 Nov 2026" (also in channel-plan.md). Cave Short scheduled Fri 20 Nov 13:00 PKT (post 434738300, user's slot); after it goes live: Related video → Musa film, pin the first comment.
- **20 Nov (session_019ZSVGSKwArszmxSEYesnzJ, "my-videos" env): cave talking clips priced, waiting on the user.**
  Atlas works but the balance is **$0.00**: nothing can be generated until the user tops up atlascloud.ai.
  Atlas itself sells `sync/lipsync-v3` ($0.22/s), so the separate Sync MCP / mcp.sync.so secret is NOT needed.
  Men's lines = beats 3, 4, 6, 8, 9 (23.7 s of speech; clips ~26 s with padding). Options (image + our
  Declan/Peter/Adam audio → talking clip): Kling v2.6 Std Avatar $0.048/s ≈ $1.25 (recommended);
  OmniHuman 1.5 $0.12/s ≈ $3.10; Kling video + Sync lipsync-v3 ≈ $7+. The old assets/gen/talk_s*.mp4 are the
  rejected code-made mouths: replace them, don't reuse.
- **User's decision (20 Nov): no talking clips for now.** SadTalker (free, CPU) was too slow; Atlas has $0. Shorts
  and films use Gemini still scenes + code effects, plus the skills and rules as usual. Cave Short rendered
  (shorts/24-cave/24-cave.mp4), waiting for approval; then schedule it (11:00 or 17:00 PKT slot after Sun 22).
- **20 Nov 00:xx PKT, START NEW SESSIONS ON THE "my-videos" ENVIRONMENT.** Session session_019ZSVGScBUUkyUorGhVgReh
  opened on "Default", which has no keys: api.atlascloud.ai is blocked there (proxy 403) and the Gemini/ElevenLabs
  keys are missing. A running session can't be moved onto "my-videos", so the cave Short wasn't touched.
  "my-videos" holds secrets for Atlas, ElevenLabs and Gemini but **none for Sync (mcp.sync.so)** yet.
- **Process rules the user insists on** (they were upset when rules were missed): run checklist.md on every video
  and report each line; use every applicable skill without being reminded (CLAUDE.md table); only what the source
  says; ask before publishing; push to the branch and main after every change; the user is on an iPhone only.
- **Schedule (Metricool, brand 8081200, Asia/Karachi):** Shorts 11:00 and 17:00 PKT, films 18:30. Shorts are
  scheduled through Sun 22 Nov (hoopoe, Nuh, idols, sacrifice; Gemini scenes, mixed). Keep 7 days ahead (Friday review).
- **Films:** Sulaiman EP 3 EN Sat 21 18:30 (post 434496552), UR Sun 22 18:30 (post 434526077), thumbnails set;
  reminders trig_011MzyGvnFdPT5WKHemEMjVJ / trig_01N1XxjsgYTHa8iGgi7qPFCd fire into session_019ZSVGUB7fBBbYPfjP19HVe.
  **Ibrahim = EP 4, Sat 28 EN / Sun 29 UR 18:30** (posts 434202929 / 434203028 still hold OLD renders and "EP 3"
  text): rebuild both with Gemini scenes before then and swap them in. Nuh film = EP 5 (5–6 Dec).
- **Published:** 22-gardens Short (19 Nov 23:57, post 434622811). Still to tell the user: set its Related video to
  the Musa film and pin the comment (Musa https://youtu.be/I9d00aHMQrQ · Yusuf https://youtu.be/2l7eG427nRY).
  After Sulaiman is live (Sat), the hoopoe Short's Related video can point to it.
- **Gemini credit:** $5 prepaid, about $4.5 used (≈90 images + 2 Omni clips). Ask the user to top up before the
  Ibrahim rebuild (Wednesday). Image ~$0.04; Omni video ~$0.07/s at 720p.
- **Voice:** Callum narrates everything (user's choice). After 31 Dec 2026 (default voices retire) switch to the
  library voice "Callum 2.0 - Husky Trickster (Default)", ID 5OSluWlAJntR1KG2pWaB (already in My Voices). The
  user's own clone "Faisal Narrator (Haq Stories)" lxAuND1y6e93CWiS40Uz (eleven_v3 only) is saved but not used.
  Character voices for ordinary men: Declan nmmIJ8k3ukOa1CSFlor3, Peter ZthjuvLPty3kTMaNKVKb, Adam IRHApOXLvnW57QJPQH2P.
- **Cave Short (Bukhari 2272):** shorts/23-cave = stickman cartoon test (not for upload). shorts/24-cave = the
  Gemini version: hook A (yt-script 62/100), title "How Did 3 Men Escape a Sealed Cave? 🪨" (yt-package),
  UPLOAD.md with yt-seo description; 11 scenes, code effects (shakes, light blooms, dust), voices, soundscape.
  Not rendered yet (user stopped it). Code-made mouth movement was rejected by the user. Next: real talking shots
  with Atlas Cloud video + Sync lip-sync (both paid: price it and ask first), then render → mix.py → checklist →
  send the raw.githubusercontent link (the user can't open the in-chat file on the iPhone).
- **Stickman skill:** saved in .claude/skills/stickman, patched for vertical; run with
  `STICKMAN_W=1080 STICKMAN_H=1920 STICKMAN_CHROME=/opt/pw-browsers/chromium`.

## Where things stood on 17 Nov (older detail)
- Channel: Haq Stories | حق کہانیاں (UCVWzdTZ9UL_fxTgOV3mCOGQ), 141 subscribers (16 Nov). Metricool brand 8081200,
  tz Asia/Karachi. Repo working branch → merged to `main` after every change (user's rule).
- Published films: English Yusuf (EP 1), Musa (EP 2); Urdu Musa (EP 1), Urdu Yusuf (EP 2, live 17 Nov 19:00).
- Scheduled in Metricool through Sun 22 Nov: two Shorts a day (11:00, 18:30); Ibrahim English EP 3 Sat 21 18:30,
  Ibrahim Urdu EP 3 Sun 22 18:30 (titles with EP numbers, Urdu/Hindi).
- Google Ads: prepaid PKR 4,250 campaign (English + Urdu Musa) runs out by itself; no more paid ads after it.
- ElevenLabs: about 64,000 characters left on 17 Nov evening (80,000 before the honorific fixes); the user keeps the full schedule; warn before the Khalid arc (12 Dec).

## Open items
- **Opening test, "stayed to watch" (17 Nov, Studio):** Pharaoh (medium, "He called himself a god… until the sea")
  **37.8%** (237 views, 8 h) · four birds (bright) 31% · Musa's mother (dark) 30% · Ayyub (bright) 29.8% (325 views;
  avg 0:23 = 82% of the Short; one big drop around 7–10 s, the second "hardship" line, then flat) · Yunus (bright,
  but its first frame is a near-black sea) **19.8%** (173 views). So brightness alone did not lift it; the first
  line did. Rule approved by the user 17 Nov (now in scripts/shorts-plan.md craft rules): open on a named person + defiance or a surprising act and a
  promise of a turn ("…until", "…then Allah"), not a list of suffering or a gruesome detail; no second hardship
  line, go to the dua by ~6 s; a truly lit first frame. Dark-opening Shorts (wall, Nuh, idols, sacrifice) still
  to compare at the Friday review.
- **Honorifics (17 Nov):** both Ibrahim EP 3 films re-voiced with "alayhis salaam" / "peace be upon him"
  (English 27 lines spliced with tools/respeak_lines.py; Urdu 11 chapters re-recorded whole, since eleven_v3
  timings are too loose to splice). New lengths EN 14:53, UR 15:23; renders swapped into Metricool with the new
  chapter times. ElevenLabs used ~15,500 characters (about 64,000 left if it was 80,000 before). The published
  Yusuf and Musa films stay as they are (user's choice, already live); the sun Short (18 Nov) keeps "one of the prophets" (user's choice).
  This session runs on the "my-videos" environment (the one with the ElevenLabs key).
- **Title test started early (18 Nov):** question titles on Thu 19 11:00 ("Can a Man Who Killed 100 Be Forgiven? 🤲"),
  Fri 20 18:30 ("What Happened After 950 Years? 🌧️"), Sat 21 11:00 ("Why Did He Leave the Biggest Idol Standing? 🪓");
  "X… then Y" kept on Qarun (Thu 18:30), hoopoe (Fri 11:00), sacrifice (Sun 11:00). Videos unchanged.
- **Core message added to this week's Shorts (19 Nov):** Qarun (+28:82, 19 Nov 18:30), Nuh (+54:10 dua, 20 Nov 18:30),
  idols (+21:69, 21 Nov 11:00) re-voiced, re-rendered and swapped in Metricool. Hoopoe and sacrifice unchanged.
- Translations ready to paste (user does it in Studio): `scripts/translations/*.md` (Arabic, Indonesian, Bengali,
  Turkish for English films; Hindi for Urdu films).
- Upcoming Shorts with dark openings are kept as they are (user's choice, a test): wall Wed, Nuh Fri, idols Sat,
  sacrifice Sun.

## Gemini image generation (19 Nov, in progress)
- The user wants ordinary people that look like animated movies, close to real (Pixar/Disney-style), in Shorts,
  films and thumbnails (film rule 9 in shorts-plan.md). Our SVG/HyperFrames drawing cannot do that look, so we
  use Google's Gemini image model (e.g. gemini-2.5-flash-image) to make the scenes, then animate them (slow
  camera moves, light, effects) under our voice and captions. A flat-figure attempt was rejected and reverted.
- The key: a network secret on the "my-videos" environment, host generativelanguage.googleapis.com, header
  x-goog-api-key, no prefix. The key is a new-style Google "auth key" starting with "AQ." (AI Studio's cURL
  quickstart confirms the X-goog-api-key header). Send "x-goog-api-key: proxy-injected"; the proxy fills it in.
- In the old session (session_019ZSVGUajUktRZV46QR3pPi) Google kept answering 400 API_KEY_INVALID (the first
  version of the secret had a "Bearer" prefix; the user re-added it without one). First job in a new session:
  curl https://generativelanguage.googleapis.com/v1beta/models?pageSize=200 with that header. If 400 again,
  ask the user to create a fresh key in AI Studio (Create API key -> Create in new project) and re-save the
  secret. The user is on an iPhone only (no computer): secrets are added in Safari at claude.ai/code (desktop
  view), environment menu -> Edit -> Network secrets.
- 19 Nov, new session (session_019ZSVGUB7fBBbYPfjP19HVe): still 400 API_KEY_INVALID, with or without the header, so the
  proxy is sending the saved value and Google rejects it. Correction: since mid-2026 AI Studio only issues
  "AQ." auth keys, so the prefix is fine; the saved value itself is wrong (copy, spaces, prefix or old key). The secure key form was declined (it may not show on the iPhone); the user is to re-save the secret
  by hand (new AQ. key, empty prefix), then say "try again".
- FIXED 19 Nov: the secret had the website typed into the Header name box. Re-added with header x-goog-api-key,
  empty prefix -> models list works (200). Image models: gemini-2.5-flash-image, gemini-3.1-flash-image(-preview),
  gemini-3.1-flash-lite-image, gemini-3-pro-image(-preview). Every image model answers 429 "free tier limit: 0",
  so billing must be turned on before any image can be made (test prompt: an ordinary market crowd, 9:16).
- 19 Nov 18:00: billing on (prepaid $5 credit, user's choice; tell the user before it runs out). Qarun Short
  rebuilt with 6 Gemini scenes (shorts/17-qarun/assets/gen, scene "photos" in tools/build_short.py: one still per
  beat, slow push-in, cross-fades, shake_beat), moved to 19:00 PKT, swapped in Metricool with isAiGeneratedContent
  true. ~7 images used so far (~$0.28). Next: hoopoe (Fri 11:00), Nuh (Fri 18:30), idols (Sat 11:00).
- Billing: the image model probably needs billing turned on in AI Studio (~$0.04/image); the user has not added
  any yet. If generation fails with a billing/quota error, tell them how (AI Studio -> Set up billing, set a cap).
- Then: make one test image (an ordinary crowd scene, no prophet, Companion, righteous woman or angel) and
  show the user; then rebuild this week's Shorts with people: Qarun (procession + envious onlookers, 28:79),
  hoopoe (Sheba's people bowing to the sun, 27:24), Nuh (chiefs mocking the ship, 11:38), idols (the people
  returning, 21:59); sacrifice has no ordinary people, leave it. Videos with realistic synthetic people go up
  with isAiGeneratedContent true.

## MCP servers added 19 Nov (late), in .mcp.json, load at session start
- **atlascloud** (npx atlascloud-mcp): paid image/video models (Kling, Seedance, Veo; talking avatars). API key saved as a
  network secret for api.atlascloud.ai (Bearer); env ATLASCLOUD_API_KEY=proxy-injected. Tested: 200.
- **sync** (https://mcp.sync.so/mcp): lip-sync. NOT working yet: host blocked and no key. The user is to add a network
  secret in the environment settings (host mcp.sync.so, header x-api-key, empty prefix).
- Next: cave Short (shorts/24-cave) with real talking shots (Atlas video + Sync lips to our Declan/Peter/Adam voices).
  Check prices first and tell the user the cost before generating. The render of 24-cave was stopped by the user;
  spec.json has still pictures only.

## Decision of 19 Nov (late): skills
- **Use every stored skill that applies, without being reminded** (user, 19 Nov). The step-by-step list is in
  CLAUDE.md (root, loaded every session) and checklist.md. Cave Short: yt-script ran (old hook 37/100 → hook A
  62/100, user chose A; "No one knew they were there" removed, not in Bukhari 2272). Next for it: yt-package, yt-seo.
- shorts/23-cave = stickman cartoon test (not for upload); shorts/24-cave = the Gemini version being built
  (11 scenes made, ~$0.44; hook re-voiced in 24-cave/hook/).
- **Code-made mouth movement rejected** (user, 19 Nov: "not good for the channel"). tools/talk_clip.py stays in the
  repo but is not used. Talking characters only with real AI video (Gemini Omni, needs credit) or not at all;
  otherwise still Gemini pictures + camera moves, shakes, light blooms, dust.

## Decision of 19 Nov
- **19 Nov 23:37 PKT:** test Short 22-gardens (Al-Kahf 18:32–42, first real animation: two Gemini Omni 1.2 Flash
  lip-synced clips of ordinary people; question + held-back answer + pauses + humming + lesson) published now at the
  user's request, title "Why Did His Garden Disappear Overnight? 🍇", AI box ticked, links to Musa and Yusuf films.
  Omni request format: POST v1beta/interactions, model gemini-omni-1.2-flash, input [image(b64,mime), text],
  generation_config.video_config.task "image_to_video", response_modalities "video", background true; poll GET
  interactions/<id>; no aspect setting (it follows the image). Every Short/film now goes through scripts/checklist.md.
- **19 Nov evening:** Sulaiman EP 3 EN rendered (10:44), mixed, re-encoded CRF 27 (80 MB, GitHub limit 100 MB;
  raw renders are git-ignored), scheduled in Metricool Sat 21 18:30 with thumbnail-en.jpg and isAiGeneratedContent
  true; reminder trig_011MzyGvnFdPT5WKHemEMjVJ (Sat 18:45, this session). Urdu film (11:41, 85 MB) scheduled Sun 22 18:30 with
  thumbnail-ur.jpg, title shortened to 96 chars (YouTube max 100); reminder trig_01N1XxjsgYTHa8iGgi7qPFCd (Sun 18:45). **Process lessons:** Shorts need `tools/mix.py` after render (README); films need
  `soundscape_long.py` → build → render → `mix.py` → CRF 27 re-encode. Gemini spend ~80 images (~$3.20).
- **Schedule change (19 Nov, user):** Ibrahim films moved to Sat 28 (EN) / Sun 29 (UR) 18:30 and become **EP 4**;
  they are to be rebuilt with Gemini scenes (same narration) and swapped in Metricool before then (old renders
  are in the slots as placeholders). **Sulaiman (AS) film = EP 3, Sat 21 (EN) / Sun 22 (UR) 18:30**, script in
  long/04-sulaiman/script.md, waiting for the user's approval before voicing. Nuh film becomes EP 5 (5–6 Dec).
  The old-session reminders for Ibrahim (trig_011f8…, trig_017D9…, trig_013xr…, trig_019fj…) were moved to
  28/29 Nov; their texts still say "EP 3" (prompts can only be edited from that session): read them as EP 4.
- **Shorts ending fixed (19 Nov):** hoopoe, Nuh, idols, sacrifice now end with the voice and card "Watch the full
  movie… link below" (tools/respeak_last_short.py re-voices only the last line). Earlier Shorts this week still
  ended "Follow for more." Apply the ending to every new Short.
- **Captions on photo Shorts:** compact top band (COMPACT_CSS in tools/build_short.py) so the picture is clear.
- **Every Short and film from now on is made with Gemini scenes** (user's rule; shorts-plan.md rule 9).
- **Evening Shorts at 17:00 PKT from 20 Nov** (user's choice; Metricool best-time data peaks 16:00, falls after 17:00). Morning Shorts stay 11:00, films stay 18:30. Nuh moved to Fri 20 Nov 17:00.
- Near-real ordinary people (crowds, soldiers, kings, the man who killed 100…) are now shown in thumbnails and scenes, as a rule (shorts-plan.md film rule 9). Never prophets, the Prophet ﷺ, Companions, righteous women or angels. Film titles lead with a story question.

## Decisions of 17–18 Nov (all recorded in the plan files; apply them to every new script)
- **Honorifics every time** (scripts/voice.md): alayhis salaam / (AS), peace be upon him / ﷺ, Razi Allah hu Anhu / (RA).
- **Core message:** help, prayer (dua), hope and Allah's mercy; the turn comes through dua and Allah's help.
- **Shorts** (scripts/shorts-plan.md): opening rule (named person + surprising act + turn; one hardship line;
  turn by ~6 s; lit first frame); 50-50 title test (story questions vs "X… then Y"); word-by-word captions test;
  sourced topics adopted from Miracle of Islam; Companions never shown in any form (their stories are allowed); no remakes; always 7 days scheduled ahead.
- **Films** (scripts/channel-plan.md): hook → 2–3 open loops → each chapter opens with a question → suspense in
  between (chapter cliffhangers, pause and sound before each turn, the answer held back, never invented drama)
  → takeaway → spoken call to the next film + comment question + end screen.
- **Films' first 30 s** (Urdu Yusuf retention, 19 Nov): ~60% left in the first 30–45 s, then a flat ~35% to the
  end. Hook in one short sentence in 5 s, payoff promised by 0:15, story by 0:30 (channel-plan.md item 9).
  The content holds; the films need exposure (Shorts links, pinned comments, Related video).
- **Shorts end:** "Watch the full movie, link below 🎥" + Related video + link in the description's first line.
- **Colours:** bright by default, dark only briefly at the hardship, brighter at the turn (Shorts and films).
- **Thumbnails:** after every upload, ask the user to change it to YouTube's suggestion (with Claude's prompt and
  headline); the rich split-scene style of thumbs/yt-yusuf-ur-well-throne.png (shorts-plan item 8).
- **Growth:** no paid promotion of any kind; daily Community post; reply in the first hour; series playlists;
  channel link in the user's bios; sponsors and halal affiliate links later.
- **Goal:** $5,000 a month long-term; checkpoints mid-January (500 subscribers, a film with 1,000 free views)
  and end of Ramadan 2027 (close to monetisation). Research: scripts/miracle-of-islam-research.md.

## Reminders already scheduled (they fire into session session_019ZSVGUajUktRZV46QR3pPi)
- Fri 20 Nov 20:00 PKT, weekly review + scripts (trig_01KAksZiQFRiZw9MvWhuAx4b): numbers, Shorts test
  (incl. four birds 31%), films' reach, then Nuh film EP 4 script (28–29 Nov), 12 Shorts for 23–29 Nov, Badr outline (5–6 Dec).
- Sat 21 Nov 18:45 PKT (trig_011f8FxKtHGsCYUpgxGrgkTS) and Sun 22 Nov 18:45 PKT (trig_017D9yP7GadUrptijSAUTz1D): remind the user to remake the Ibrahim EN / UR thumbnail from YouTube Studio's suggestion (user's rule: a reminder after every film upload).
- Sat 21 Nov 19:15 PKT (trig_019fjXXLAADao9mehepfRs9y): Ibrahim translations + Test & Compare thumbnails.
The old reminders (trig_01RXw1oCMbojRK9QmRX24mZg, trig_013d8uKtT1FYWLAk6A9BVE3S, old session) were deleted 17 Nov.
A new session can recreate these for itself (send_later / create_trigger) and delete the old ones.

### 19/20 Nov late: Sulaiman EP 3 re-made (EN + UR)
- Both films re-rendered with the fixed script, house-style shakes/light blooms, exact verse cards; mixed (-14.5 / -14.3 LUFS), CRF 27: EN 11:03 80 MB, UR 11:43 83 MB. Commit 067251a.
- Waiting for the user's approval. Then swap media, titles, descriptions, chapters and thumbnails in Metricool posts 434496552 (EN, Sat 21 Nov 18:30) and 434526077 (UR, Sun 22 Nov 18:30).
- 20 Nov: user APPROVED. Metricool updated with new mp4s, titles, descriptions + chapters, thumbnails, tags, AI box, pinned-comment text as first comment: EN post now 435454310 (Sat 21 Nov 18:30), UR post now 435454706 (Sun 22 Nov 18:30). Hindi title/description for Sulaiman EP 3 added to scripts/translations/urdu-films-hindi.md (Ibrahim moved to EP 4).
- After they go live: set Related video (EN → Musa film, UR → Urdu Yusuf), add the Hindi translation for the Urdu film, playlist + end screen per UPLOAD.md.

### 20 Nov afternoon: week 23–29 Nov plan APPROVED (scripts/week-plan-23-29nov.md), Ibrahim EP 4 = yes
- User topped up Gemini by $20. Shorts slots move to 10:00 (channel Short) and 16:00 (film Short) from Mon 23.
- 25-throne (EN) approved + scheduled Sat 21 19:00 (post 435490006). Reminder at Sat 18:38 swaps in the film link.
- 26-throne-ur approved + scheduled Sun 22 19:00 (post 435493704). Reminder Sun 18:38 swaps in the Urdu film link.
- Built and rendering: 26-throne-ur (Sun 19:00), 27-uwais (Mon 10:00; Muslim 2542 only, NOT the "stayed home
  instead of meeting the Prophet" story, which is not in that hadith), 28-two-answers (Mon 16:00).
- New tool: tools/short_pauses.py (pauses before turns in a Short).
- Next: Ibrahim film rebuild with Gemini photos (it still uses code-drawn SVG scenes, 15 chapters), then Tue–Sun Shorts.
- 27-uwais (Mon 23 10:00, post 435510123) and 28-two-answers (Mon 23 16:00, post 435510428) approved + scheduled.
  Sat 18:38 reminder (trig_01FzgjE5ti8FsEjnhGMQS6Nh) swaps the EN film link into the throne, Uwais and two-answers posts.
- Ibrahim: 44 Gemini scenes done (long/03-ibrahim/scenes.json, assets/gen). Source check: reports/Ibrahim film source
  check.md (20 lines not in source, 23 wording fixes). Next: rewrite those lines, re-voice (EN splice, UR whole chapters),
  switch spec chapters to "photos" + shakes/glows, EP 4 everywhere, render both, swap into posts 434202929 / 434203028.
- 30-gold-jar approved + scheduled Tue 24 10:00 (post 435546768); Sat reminder also swaps its film link.
- 31-calf approved + scheduled Wed 25 10:00 (post 435558164; Musa film link already real).
- 20 Nov evening: SHORTS LENGTH RULE CORRECTED to 35–45 s (user; channel-plan data: ≤45 s = 48% pushed). All nine week Shorts
  re-cut to 40–45 s (tools/new_short.py + shorts/defs/*.json). Approved re-cuts swapped into Metricool (media only):
  throne Sat 19:00 (now post 435639476), Uwais Mon 10:00 (436042529, final 40 s cut, approved 20 Nov), two answers Mon 16:00 (435639640),
  jar of gold Tue 10:00 (435639723), calf Wed 10:00 (435639828). Still to approve: Urdu throne (Sun 19:00),
  staff, dua, dinars. Renders: a second/third HYPERFRAMES_CACHE_DIR lets Shorts render beside a film.
- Ibrahim EN film rendered (15:35) but 120 MB: re-encoding at ~700 kbps to get under 100 MB. UR film rendering.
- The garden Short was posted twice (19 Nov 23:37 and 23:57): user to set the copy with fewer views to Private.
- 20 Nov night: approved + scheduled: Urdu throne re-cut (Sun 22 19:00, post 435843153), staff (Tue 24 16:00, 435843304),
  dua (Wed 25 16:00, 435843383), dinars (Thu 26 10:00, 435843481). Sat 18:38 reminder swaps the EN film link into every
  Short whose description still has the channel URL; Sun 18:38 reminder does the Urdu throne.
- Ibrahim EN + UR films re-rendering (8 scenes regenerated: no figure that could be read as a prophet/Hajar/Ismail/angel).
  Reminder trig_01VjayWR19wBDhrVAghWAyAW checks them at 01:30 PKT. Still to make for 26–29 Nov: Thu 16:00, Fri, Sat, Sun Shorts.
- 20 Nov late: ALL Shorts through Sun 29 Nov approved + scheduled (35–45 s each):
  Thu 26 16:00 gift (435976283), 17:00 hope 39:53 (435976373); Fri 27 10:00 Pharaoh body (435976467), 16:00 stars (435976549);
  Sat 28 10:00 Khidr boat (435976658), 16:00 father (435976752), 19:00 fire EN (435976903);
  Sun 29 10:00 Dawud (435977052), 16:00 valley (435977159), 19:00 fire UR (435977260).
  Film links: Sat 21 18:38 reminder swaps the Sulaiman link (all Shorts with the channel URL next to "Prophet Sulaiman");
  Sat 28 18:38 (trig_01PmuHD38cHTpXrHsNKZWvX1) Ibrahim EN link into fire EN + valley; Sun 29 18:38 (trig_01Mgd56Lyqi7Va5LYhnGxTn5) Urdu link into fire UR.
- New weekly format: a hope-verse Short (user approved 20 Nov). Next ones: 2:286, 40:60, 13:28.
- yt-retention (Musa EN film): 45% gone by 0:30 because of the spoken title section; rule now: no spoken titles (channel-plan.md).
- Ibrahim EN + UR films rendering (opening cut to 0:26, 19 scenes regenerated people-free). Not yet in Metricool: send links,
  get approval, then swap into posts 434202929 (Sat 28 18:30) / 434203028 (Sun 29 18:30) with EP 4 titles + seo text.
- **Friday 27 Nov review (user, 20 Nov):** yt-viral → yt-plan as usual, PLUS: update scripts/ypp-tracker.md (ask the user for the
  Studio Earn-tab screenshot: subscribers, public watch hours, valid Shorts views; and the Ibrahim film's average view); check the 39:53 hope Short (Thu 26 17:00):
  shares and likes per 1,000 views vs "Ease With Every Hardship"; then make next week's two hope Shorts
  (scripts/hope-shorts-plan.md: Mon 30 26:61–62 Musa → Musa film; Thu 3 Dec 2:286 → Ibrahim film), adjusted to what the data says.
  Also compare: film Shorts (16:00) vs channel Shorts (10:00); the Dawud and Khidr test Shorts (pick the 5–6 Dec film).

## 21 Nov: approved and swapped into Metricool (media pinned to commit a6ea3ea)
- Tue–Thu Shorts: gold jar 436355895, staff 436355944, calf 436355969, dua 436356009, dinars 436356038,
  gift 436356071, hope 39:53 436356097.
- Ibrahim EP 4 films with new thumbnails, titles, chapters and AI box: EN 436356359 (Sat 28 18:30),
  UR 436356457 (Sun 29 18:30). Link swaps after publishing: Sat 28 / Sun 29 18:38 reminders.
- Fri–Sun Shorts: all sent and approved (see below).
- 21 Nov: Fri–Sun Shorts approved and swapped (media pinned to commit 52245e1): pharaoh 436361700,
  stars 436361740, boat 436361776, father 436361818, fire EN 436361847, dawud 436361877, valley 436361914,
  fire UR 436361968. The whole week 23–29 Nov is now final and scheduled.
- Ibrahim film links in the Sat 28 19:00 and Sun 29 16:00/19:00 Shorts point to the channel page: swap to the
  real film URLs at the Sat 28 / Sun 29 18:38 reminders.
- 21 Nov 10:12 PKT: idols Short published early at the user's request (was 11:00): https://www.youtube.com/shorts/rTCmDLREy4s
- 21 Nov: Sulaiman EN film moved 18:30 → 17:00 PKT at the user's request (post 436393722); link-swap reminder moved to 17:08, after-upload reminder to 17:15.
- 21 Nov: weekend moved at the user's request: Sat 21 film 17:00 (436393722) + throne Short 17:30 (436394476); Sun 22 sacrifice Short 10:00 (436394453), Urdu film 17:00 (436394469), Urdu throne Short 17:30 (436394492). Link-swap reminders 17:05, after-upload reminders 17:15.
- 21 Nov: reminders for already-published Shorts (Related video + pinned comment + description link in Studio, since Metricool can't edit live videos): Sat 21 17:20 (hoopoe, Qarun x2, ant), Sun 22 17:20 (Urdu ant, Urdu throne), Sat 28 18:50 (idols, fire, four birds x2, why-idols, sacrifice, stars, father), Sun 29 18:50 (Urdu fire, valley).
- 21 Nov 17:28: Sulaiman EN film LIVE https://youtu.be/rdLEJPHlQi8 (17:00 post failed: Metricool free-plan limit; user upgraded, re-published 17:28). Throne Short moved to 17:50.
  Film link swapped into 13 scheduled posts (throne, Uwais, two-answers, gold, staff, dua, dinars, gift, hope, stars, father, dawud, Ibrahim EN film). FILM_EN filled in UPLOAD.md files.
- 21 Nov 17:50: throne Short live https://www.youtube.com/shorts/To-gOslcAvM (film link in description + first comment). All 22 remaining posts PENDING, none rejected after the upgrade.
- 21 Nov: yt-audit shipped (reports/Channel audit 21 Nov.md). One fix = Shorts → film conversion: Related video + pinned film link on every Short; judge Fri 27 (Sulaiman >300 views).
- 22 Nov 12:00 PKT: Metricool per-video/traffic/country analytics still EMPTY after reconnect (only subs + daily views; subs 174 on 21 Nov). Public counts: Sulaiman EN film 12 views (18.5 h) vs throne Short 513, idols Short 643, sacrifice Short 132 (2 h). Conversion problem confirmed.
- 22 Nov 17:00: Sulaiman UR film LIVE https://youtu.be/s_Ja6UvoWRQ; link swapped into Urdu throne Short (17:30) and Ibrahim UR film first line; FILM_UR filled. Sacrifice Short live 10:00 https://youtube.com/shorts/6yWxmGqPHTA. User setting Related video on 17 published Shorts (16 done by 17:05).
- 22 Nov: user finished Related video + pinned film comment on all 17 published Shorts (Sulaiman EN x4, Musa x2+5 channel Shorts, Yusuf x5 incl. Ayyub, Urdu ant → Urdu film, fire → Musa until Ibrahim is live). Switch fire/idols/sacrifice/four-birds to the Ibrahim film on Sat 28.
- 22 Nov: end screens set by user: Sulaiman EN → Yusuf EN film; Sulaiman UR → Yusuf UR film (+Subscribe). Rule going forward: each new film's end screen → the weakest earlier film in the same language.
- 22 Nov 17:30: Urdu throne Short live https://youtube.com/shorts/NECuXKBGCFA; Related video → Urdu film + pinned comment done by user. Weekend complete.
- 22 Nov: English + Hindi subtitles made for Urdu films (tools/srt_ur_film.py; EN = source-checked English script per line, HI = Devanagari transliteration of the Urdu, cached in subtitles/hi_lines.json). Sulaiman UR: user uploads now; Ibrahim UR: upload after it goes live Sun 29.
- 22–23 Nov (user, Studio): Urdu Sulaiman film video language fixed English → Urdu; EN + HI subtitles published (Hindi title not addable on iPhone, skipped). Malay title + description added to Musa EN, Sulaiman EN, Yusuf EN.
- 23 Nov: Urdu Ibrahim film title → "Hazrat Ibrahim AS Ka Waqia: Aag Thandi Kaise Hui? | Qasas ul Anbiya EP 4 | Full Movie Urdu/Hindi" (post 437904091). Audience (28 d): India 33.5%, Pakistan 12.1%, Malaysia 5.2%; 63% male. Next: Hindustani 19:00 test Shorts Tue–Fri (Urdu voice, Hindi + English captions, no Urdu script), user approves each.
- 23 Nov: Hindustani test (Urdu voice, Hindi + English captions, no Urdu script; tools/build_short.py "hi" field + Devanagari font) approved and scheduled at 19:00 PKT:
  Tue 24 staff 437912279 · Wed 25 dua 437949733 · Thu 26 gift 437949996 · Fri 27 stars 437950341 (ends "Itwar ki shaam" → Urdu Ibrahim film).
  Judge Fri 27: avg > 300 views or Urdu film +50% → keep; else stop. Sun 29 Urdu fire Short still in the old Urdu-script style.
- 23 Nov: Sun 29 19:00 Urdu fire Short replaced by Hindustani 48-fire-hi (no spoken Arabic; post 438341074, same uuid 8528820876309056952; link swap by the Sun 29 Ibrahim UR reminder).
- 23 Nov: packaging rule applied to all 19 Shorts Tue 24–Sun 29: cover frame = 2.0 s (videoCoverMilliseconds 2000) on every post;
  11 titles re-scored to 94–98 (title.py): staff-hi "1 Chhote Se Keede Ne Jinnaat Ko Bataya…", dua "His 1st Dua Wasn't for a Kingdom…",
  dua-hi "1 Dua Pehle, Phir Badshahat…", gift "1 Queen, 1 Fortune…", gift-hi "Malika Saba Ka Tohfa 1 Jawab Mein Wapas!",
  pharaoh "Yunus 10:92: Why Was Pharaoh's Body Kept?", stars "Star, Moon, Sun: All 3 Set…", stars-hi "Sitara, Chaand, Suraj… 3 Doob Gaye!",
  boat "1 Hole in a Poor Man's Boat…", father "Maryam 19:47: How Ibrahim (AS) Answered His Father", valley "1 Mother, 1 Baby, No Water…".
  Post ids changed (uuids same); always getScheduledPosts before editing.
- 23 Nov: covers corrected — English Shorts at end of hook (gold 4.17 s, staff 3.17, calf 3.81, dua 3.68, dinars 4.98, gift 3.34, hope 2.88,
  pharaoh 3.3, stars 2.62, boat 2.98, father 3.77, fire 2.87, dawud 1.5, valley 3.97). Hindustani Shorts had a defect (highlighted *words*
  never resolved, stayed as tiny chips): fixed by plain hook text, re-rendered (commit a24d153), swapped into all 5 posts, covers 3.0 s (stars 2.0 s).
  Rule for future Hindustani Shorts: no *highlight* markup in the English "text" line (word timing comes from the Urdu voice).
- 23 Nov: Ibrahim films moved 18:30 → 17:00 (EN Sat 28 post 438640045, UR Sun 29 post 438640104); fire Shorts 19:00 → 17:30 (EN 438640165,
  Hindustani 438640238). Father + stars Shorts re-rendered with "5 PM" on screen (commit e9364cc; posts 438646341, 438646422); stars-hi text
  "sham 5 baje". Reminders: link swaps 17:05, published-Shorts checklists 17:20; four stale EP 3 thumbnail/translation reminders disabled.
  Weekend film slot is now 17:00 (16:00 = Short teaser, 17:30 = Short after the film).
- 23 Nov 21:50: gold jar rebuilt (hook 'You'd never return found gold. 2 men did. Why?', plain text, 38.7 s, scorecard 92) and swapped into Tue 24 10:00 post 439089615, title 'Who Owns 1 Jar Under Sold Land? 🏺', cover 4.8 s. Lesson: on-screen hook must match spoken words (2 vs 'two' broke the highlight) — keep hook text plain.
- 23 Nov: 29-staff rebuilt (hook "You think jinn know your future? They never knew their king had died.", 39.0 s, scorecard 89, kept over a shorter 92 version, user approved). Swapped into Metricool post 439105406 (uuid 2023529755483783648), Tue 24 16:00, title "1 Staff, 1 Insect: Who Noticed First? 🪵", cover 4950 ms. Next: staff-hi (Tue 19:00).
- 23 Nov: 44-staff-hi rebuilt (hook "جن آپ کا مستقبل جانتے ہیں؟ بادشاہ کی موت تک نہ جان سکے!", 40.4 s, hook ends 5.4 s (v3 Urdu is slow), scorecard 88, approved). Post 439122160 (uuid -886434383434920596), Tue 19:00, title "1 Keeda, 1 Asa: Jinnaat Se Pehle Kisne Jaana? 🪵", cover 5270 ms. Next: calf (Wed 10:00).
- 23 Nov: 31-calf: full hook on screen from frame 0, plain captions, matching Urdu line (voice unchanged, hook 3.96 s), 37.5 s, scorecard 92, approved. Post 439154174 (uuid 3730832418400390064), Wed 10:00, title "1 Idol, 40 Nights: Who Made It? 🐄", cover 3800 ms. 29-staff re-rendering with plain captions (chip defect on Prophet/(AS)); swap file into post 439105406 after. Next: dua (Wed 16:00).
- 23 Nov: 29-staff plain-caption file swapped in (post now 439158156, commit 1eefe17). 32-dua-kingdom: hook 'Before you ask Allah for more, ask this first.' (4.07 s; the old 'first dua' claim was not in the Quran), lesson line lengthened, 37.0 s, rendering; title to be '38:35: The Dua That Got Sulaiman (AS) the Wind 🤲'.
- 23 Nov: 32-dua-kingdom approved, post 439171664 (uuid 2132286735951416163), Wed 16:00, title '38:35: The Dua That Got Sulaiman (AS) the Wind 🤲', cover 3950 ms. Next: dua-hi (Wed 19:00).
- 23 Nov: 45-dua-hi approved, post 439179364 (uuid -3832382285876540682), Wed 19:00, cover 4150 ms. 33-dinars rebuilt (hook 'He threw a thousand dinars into the sea. And it arrived.', title '1 Loan, 0 Witnesses: Only Allah Saw It 🌊'), rendering. Next: gift (Thu 16:00).
- Lesson: 34-gift was 32.2 s (under 35) when approved earlier; check LENGTH on every rebuild.
- 23 Nov: 33-dinars approved, post 439197464 (uuid -3492304906221172532), Thu 10:00, title '1 Loan, 0 Witnesses: Only Allah Saw It 🌊', cover 4050 ms, description line fixed (two men shown close; not prophets). 34-gift (39.1 s, title '1 Royal Gift Refused: What Did Sulaiman (AS) Say? 👑') and 43-hope-mercy (36.8 s, title '39:53: ALL Sins? Even Mine? 🤲') rendering.
- 23 Nov: 34-gift approved, post 439200677 (uuid -2162989109603381851), Thu 16:00, cover 3550 ms. Rendering: hope, then gift-hi. Next: pharaoh (Fri 10:00).
- 23 Nov: 43-hope-mercy approved, post 439209364 (uuid 680823038147841556), Thu 17:00, title '39:53: ALL Sins? Even Mine? 🤲', cover 3150 ms, 35.9 s, named-films ending. Queued renders: gift-hi, pharaoh, stars, stars-hi, boat (title '18:79: Why Did Khidr (AS) Break the Ship? ⛵'), father (title '1 Harsh Threat, 1 Gentle Reply: Ibrahim (AS) 🤲'). Next: fire (Sat 17:30).
- 23 Nov: 46-gift-hi approved, post 439221682 (uuid -1935161179783148220), Thu 19:00, cover 4550 ms.
- 23 Nov: 35-pharaoh-body approved, post 439223577 (uuid 2494877274946356218), Fri 10:00, cover 3350 ms. Queue restarted after worker restart: stars, stars-hi, boat, father, fire (scratchpad q.log).
- 23 Nov: 36-stars approved, post 439235418 (uuid 1759010585170887159), Fri 16:00, title '3 Lights Vanished… Then Ibrahim (AS) Said This ✨', cover 3450 ms. 42-dawud (title '99 Ewes, 1 Ewe: What Did Dawud (AS) Realise? 🐑') and 40-valley (title '14:37: The Valley That Became Makkah 🏜️') rebuilt, queued (q2.log).
- 23 Nov: 47-stars-hi approved, post 439237146 (uuid -3937698609835587191), Fri 19:00, cover 3750 ms. 48-fire-hi rebuilt: hook 'آگ میں پھینکے جائیں… آپ کیا کہیں گے؟', dua spoken with v3 (STT YES ×2), 37.8 s, title '1 Dua Aag Se Pehle: Hazrat Ibrahim AS 🔥' (post uuid 8528820876309056952, Sun 17:30); queued (q3.log).
- 23 Nov: 48-fire-hi approved, post 439253602 (uuid 8528820876309056952), Sun 17:30, title '1 Dua Aag Se Pehle: Hazrat Ibrahim AS 🔥', cover 3650 ms. Boat (cac4173) and father (afd9b05) swaps were DENIED in the permission prompt; still old files in posts 438600754 / 438646341. Ask user.
- 23 Nov: 37-father approved, post 439255335 (uuid 4829974501000432931), Sat 16:00, title '1 Harsh Threat, 1 Gentle Reply: Ibrahim (AS) 🤲', cover 3650 ms. Boat: s4 regenerated with no people (robed figure on the 18:79 card removed, user said do as recommended); re-render queued (q5.log), then swap into post 438600754 (uuid 1418743501483429230), title '18:79: Why Did Khidr (AS) Break the Ship? ⛵', cover 2950 ms.
- 23 Nov: 38-fire approved, post 439256939 (uuid -8991910444640089845), Sat 17:30, title '1 Dua Before the Flames: Ibrahim (AS) 🔥', cover 3850 ms. Remaining: dawud, valley, boat renders → approval → swap.
- 23 Nov: user pre-approved dawud, valley, boat ('Approve them as well') before render; swap each only if my frame check passes clean, else hold and ask. Posts: dawud 438601042 (uuid -5290177016666110690) Sun 10:00 title '99 Ewes, 1 Ewe: What Did Dawud (AS) Realise? 🐑'; valley 438601203 (uuid -7427149286567821287) Sun 16:00 title '14:37: The Valley That Became Makkah 🏜️'; boat 438600754 (uuid 1418743501483429230) Sat 10:00.
- 23 Nov: 42-dawud swapped (frame check clean), post 439260052, cover 4050 ms.
- 23 Nov: 40-valley swapped (frame check clean), post 439264712, cover 4050 ms. Boat re-render (no-people s4) in progress (q5.log).
- 23 Nov: 41-boat swapped (both s1 hook image and s4 regenerated with no people; frame check clean), post 439279358, Sat 10:00, title '18:79: Why Did Khidr (AS) Break the Ship? ⛵', cover 2950 ms.
- WEEK DONE (24–29 Nov): all 18 Shorts rebuilt under the hook rule and swapped into Metricool. Lessons: (1) check LENGTH ≥ 35 on every rebuild (gift, hope, pharaoh, father, fire were under); (2) full hook on screen from frame 0, no highlight markup; (3) Gemini prompts must say ABSOLUTELY NO PEOPLE for any scene tied to a holy figure's action; (4) v3 Urdu hooks run ~4–4.5 s, keep them short.
- 24 Nov: Ibrahim EP 4 films approved and swapped (film-guidelines.md check): EN post 439752935 (Sat 28 17:00) title "1 Blazing Furnace, 0 Burns: Prophet Ibrahim (AS) | EP 4", thumbnail thumbnail-en-v4.jpg, new chapters; UR post 439753044 (Sun 29 17:00) title "1 Bhadakti Aag, 0 Zakhm: Hazrat Ibrahim AS | EP 4", thumbnail-ur-v4.jpg (mirrored), new chapters. Media pinned to 4df6a76. Changes: thumbnails EP 3→4 one-subject; ch00 accuracy (crime = broke idols, 21:56–68); re-hook end of ch02; EN dua via v3 (STT YES). UR film re-encoded at 620k (92 MB). Next films: aim 10–12 min (film-guidelines Rule 5).
- 24 Nov: user changed Studio settings: automatic dubbing OFF (accuracy risk on Quran/duas), third-party AI training OFF. Clips ON, likes shown, not made for kids, no product tagging (decided as channel owner).
- 24 Nov: yt-viral run (reports/Viral niche 24 Nov.md); user shipped the plan: 2 Shorts/day from 30 Nov, 10:00 comfort-verse + 16:00 one-moment miracle. Drafting the 7 comfort Shorts for approval.
- 24 Nov: 49-sea-comfort approved and scheduled Mon 30 10:00 (title '26:62: 1 Sentence Facing a Dead End 🌊', cover 4050 ms). 50-near-comfort (Tue 1 Dec 10:00, 2:186) rendering.
- 24 Nov: 50-near-comfort approved and scheduled Tue 1 Dec 10:00 (title '2:186: How Close Is Your Lord, Really? 🤲', cover 3850 ms). User: do NOT build Wed onward until the Friday 27 Nov review; the remaining comfort Shorts (65:3, 2:286, 13:28, 93:3, 12:87) are approved drafts only.
- 24 Nov: growth plan approved (scripts/channel-plan.md 'Growth plan'). Friday 27 Nov: check Metricool has Instagram/Facebook connected before cross-posting; start daily comment drafts once Shorts have comments; create the 'Stories of the Prophets' playlist (user).
- 24 Nov: follow-button TEST on 29-staff + 44-staff-hi only (re-rendering, swap into today's posts). Removed from all other Shorts at the user's request; decide after seeing the response.
- 24 Nov: follow-button test swapped in: 29-staff post 440010130 (16:00), 44-staff-hi post 440010203 (19:00), media e70d881. Compare their subscribers-gained / stayed-to-watch with the other Shorts this week at the Friday review, then decide.
- 24 Nov: posting times confirmed by user: Shorts at 10:00 and 16:00 PKT (Metricool best-time data: 16:00 is the top hour every day, 10:00 the morning peak; 19:00 ~35–40% lower; weekends ~half). No 15:30 test.
- 24 Nov (user asked if EN + Hindustani twins look identical): Friday decision. If the Hindustani Shorts continue, never same-day twins; space ≥ 5–7 days and give them different scenes + own hook image (avoid self-competition and 'inauthentic/repetitive content' risk at YPP review). Films EN/UR on Sat/Sun are fine.
- 24 Nov (low comments): user keeps first comments as they are (question + film link). User pins the first comment manually after each Short goes live (API can't pin) and checks Studio → Comments → 'Held for review' + Settings → Community defaults. I draft replies to every comment (yt-comment).
- 24 Nov: user keeps all scheduled titles as they are (title.py-scored style). The two live Shorts (gold jar XTofvvKdjgQ, staff C74JJWhj4uE) show different titles on YouTube; left alone (24 h rule).
- 24 Nov 18:35: owner decision (user delegated): keep 44-staff-hi at 19:00 tonight (completes the Hindustani test; no real effect on the English Short's reach).
- 24 Nov: first audience request (comment on the staff Short): viewer asked for 'the ones who struggle and ease by Allah' → supports the comfort-Short plan; replied promising Mon 30 sea Short.
- 24 Nov: comfort-verse Shorts get Related video = 'Ease With Every Hardship' https://youtube.com/shorts/wSX3fbkqLwo (to re-surface it); story Shorts keep the film. Daily 20:47 reminder (trig_01XLLkNEZn59tEPvcyXsdzom) updated.
- 25 Nov ~01:30 PKT: user deleted the 4 Hindustani Short posts (Hindustani test ended). Plan for Wed 25 → Tue 1 (user): story Shorts 10:00 (→ film), comfort Shorts 16:00:
  Wed calf | dua 38:35 · Thu gift | 39:53 · Fri Pharaoh | stars · Sat father | boat + film EN 17:00 + fire 17:30 ·
  Sun Dawud | valley + film UR 17:00 · Mon dinars | sea 26:62 · Tue (Friday review) | near 2:186.
  All rebuilt with template v2 (hook ≤10 words/≤3.5 s, 1 verse card ~6 s, punch line, transformation at the turn,
  change every ≤4 s, humming from the verse, sound event 8–18 s, ending ≤3 s, 30–35 s); each sent for approval, then
  swapped (with its new time) into Metricool. Until swapped, the current versions stay scheduled as the fallback.
- 25 Nov 01:38 PKT: time moves done in Metricool (existing videos): dinars → Mon 30 10:00 (post 440871181), gift → Thu 10:00 (440871301), 39:53 → Thu 16:00 (440871411), father → Sat 10:00 (440871527), boat → Sat 16:00 (440871609), sea → Mon 30 16:00 (440871745), near → Tue 1 16:00 (440871832). Calf Wed 10, dua Wed 16, Pharaoh Fri 10, stars Fri 16, Dawud Sun 10, valley Sun 16 were already right.
- 25 Nov: dua (Wed 16:00) title changed to '38:35: 1 Dua That Began With Forgiveness 🤲' (post 440885287); v2 video swap pending approval.
- 25 Nov ~02:00 PKT: user gave ADVANCE permission to replace all scheduled Shorts with their FORMAT v2 rebuilds overnight (calf, dua, gift, 39:53, Pharaoh, stars, father, boat, fire, Dawud, valley, dinars, sea, near). Swap only if the frame check + scorecard pass; otherwise keep the current version and report.
- 25 Nov: neutral grade (option A) applied; all 14 v2 Shorts rebuilt with build_short and rendering in two queues (scratchpad v2/A.log, B.log). Swap each after frame check + scorecard under the overnight advance permission.
- 25 Nov: user chose A+B: 28 hook + lesson pictures relit to neutral daylight with Gemini image edit (originals in scratchpad relight/orig); fire hook keeps flames in daylight; near hook and 39:53 lesson rooms get morning sun. Re-rendering all 14.
- 25 Nov: daylight-picture rule saved (CLAUDE.md #4, shorts-plan Brightness, gen_scenes.py DAY prompt by default; dark_keys for the hardship beat).
- 25 Nov: picture rule approved (owner version): daylight default, one dark hardship picture, sunrise only at the turn (gen_scenes dark_keys/dawn_keys). From the next Short on; this week's 14 keep their daylight lessons.
- 25 Nov: user: apply the picture rule to this week too. Verse-card pictures relit to daylight, turn pictures (beat 3) relit to sunrise; story hardship picture (beat 1) kept. Boat/Dawud turn pictures split to s5t/s4t. Contact sheet reports/week-pictures-sunrise.jpg. Re-rendering 14.
- 25 Nov 02:20 PKT: v2 calf swapped (post 440918395, cover 4100, commit 27a1f49) and v2 dua swapped (post 440918474, cover 4150). Frame check clean (daylight, sunrise turn, no new figures). Hook ends 4.08/4.10 s (guide 3.5; voice unchanged).
- 25 Nov 02:31 PKT: template tint removed (warm overlay 0, no extra saturation; renders now match source colours). Calf re-swapped (post 440930442) and dua (440930575), media commit 50a805d. Remaining 12 rendering.
- 25 Nov 10:32 PKT: v2 swapped (media 06c10c6/93b6352): gift 441213319, 39:53 441280694, pharaoh 441280866, stars 441281013, father 441281120, boat 441281248. Remaining: fire, dawud, valley, dinars, sea, near.
- 25 Nov 10:37 PKT: ALL 14 v2 Shorts swapped. Fire 441283169, Dawud 441283283, valley 441283379, dinars 441283474, sea 441283571, near 441283647 (media 93b6352). Frames: reports/week-v2-frames.jpg.
- 25 Nov: gift lesson picture redrawn (g5: sunlit garden spring, gold chest set aside in shade, no people); re-rendered 26.5 s; awaiting user approval to swap into post 441213319 (Thu 10:00).
- 25 Nov 10:51 PKT: user approved; new gift swapped, post 441291442 (Thu 26 10:00), media 6323fb3.
- 25 Nov: scorecard run on all 14 v2 Shorts (reports/Scorecard v2 25 Nov.md): 83–98; weakest Dawud 83, valley 85, dinars 87, dua 89.
- 25 Nov: Dawud/valley hook fix BLOCKED: ElevenLabs quota exhausted (49 credits left of 121,124; need ~130 per Short). Dawud re-voice tries gave 4.7/5.5 s hooks (worse). Both restored to the scheduled versions (unchanged in Metricool). New hooks ready: Dawud 'One case of 99 ewes… and a king fell down bowing.' / valley 'No water. No one. Would you trust Allah here?' — redo when credits refill. API key lacks user_read, so the reset date can't be read.
- 25 Nov: credits topped up ($20). Dawud re-voiced: hook 'A king fell down bowing… over one ewe.' (3.54 s, 26.7 s); valley: 'No water. No one. Would you trust Allah here?' (4.17 s, 25.7 s). new_short.py now keeps existing crop stills (a re-voice had reverted valley's relit pictures). Awaiting approval to swap (Dawud 441283283 Sun 10:00, valley 441283379 Sun 16:00).
- 25 Nov 14:43 PKT: user approved; Dawud swapped (post 441470795, title '99 to 1: What Did Dawud (AS) Realise? 🐑', cover 3550) and valley (post 441471022, cover 4200), media 763d13f.
- 25 Nov: dinars re-voiced: hook 'A thousand dinars into the sea… and they arrived.' (9 words, 3.74 s, was 11 words/4.19 s), 29.2 s, score ≈91 (was 87). Awaiting approval to swap into post 441283474 (Mon 30 10:00).
- 25 Nov 15:45 PKT: user approved; dinars swapped, post 441543471 (Mon 30 10:00), cover 3750, media c379e7b.
- 25 Nov: user: the comfort ending 'Send this to someone who needs it' drives WhatsApp shares (analytics). Saved in CLAUDE.md #10; Friday review adds shares per Short.
- 25 Nov: dua Short (38:35) after ~3 h: above the typical-views curve, 94% Shorts feed, WhatsApp = half of 1% external; stayed-to-watch 27% (target 50%). Leak = first 1–2 s; check avg % viewed + shares. Compare with calf at the Friday review.
- 25 Nov: YouTube analysis of dua Short (6 h): 877 views (typical 210–400), avg viewed 60% (typical 47.5–52.4), stayed 28.7% (typical 28.8–34.5). Leak = first frame: thin serif hook on a light beige background = low contrast at feed size; 24–28 s lesson drags. Proposed template fixes (await approval): bolder/high-contrast hook text with a soft dark band, closer first shot; tighter lesson (shorter '…' pause, end right after the lesson).
- 25 Nov: user approved both template fixes: (1) hook text thicker + larger with a dark band, first picture starts closer (build_short HOOK_CSS, #ph0 scale 1.14); (2) tighter lesson: tts_eleven trims model silence around EN/Arabic parts, new_short caps the pause before the last line at 0.3 s (v2). Before/after: reports/hook-v2-before-after.jpg. From next week's Shorts; this week's stay.
- 26 Nov 13:35 PKT: covers moved to 1000 ms on all 11 scheduled Shorts (39:53 442799700, pharaoh 442799848, stars 442799972, father 442800097, boat 442800172, fire 442800337, Dawud 442800414, valley 442800500, dinars 442800620, sea 442800685, near 442800759). Calf/dua/gift already live: user changes the cover in Studio. Rule saved CLAUDE.md #11.
- 26 Nov 13:55 PKT: user approved; 39:53 with new hook style swapped (post 442818356, 16:00, cover 1000, media 445228c). Other 10 re-rendering with the new hook (scratchpad v2 A.log/B.log); each goes to the user for approval before swap.
- 26 Nov 13:56 PKT: batch 1 new-hook swaps approved: pharaoh 442819606, stars 442819714, father 442819820, boat 442819912 (media 80a1e7e, cover 1000).
- 26 Nov 14:10 PKT: batch 2 new-hook swaps approved: fire 442832212, Dawud 442832353, valley 442832399, dinars 442832811, sea 442832993, near 442833082 (media ec71eb0, cover 1000). All 11 remaining Shorts now carry the new hook style. Compare stayed-to-watch vs dua 28.9% / gift 29.3% at the Friday review.
- 26 Nov: Tue 1 Dec 10:00 slot stays empty until the Friday 27 Nov review (user). Build it Sat 28 from the review's findings (story vs comfort, hook type), send for approval.
- 26 Nov: Earn tab (data as of 21 Nov): 187 subs, 8 watch hours (12 mo), 8.5k Shorts views (90 d; target 10M). Logged in ypp-tracker.md.
- 26 Nov: 39:53 (new hook) after ~4 h: ~300+ views, 31 likes (~10%), stayed 24.6%, +7 subscribers (user). Comfort/'you' Shorts convert to subs; add subs-per-Short to the Friday review.
- 26 Nov (later): 39:53 = 858 views, 70 likes (8%), +7 subs, avg viewed 71% (best yet), stayed 28% (same as old-style dua 28.9%/gift 29.3% → bolder hook text alone did NOT lift stayed-to-watch). Next: test motion-first hook (A/B) next week; bring cost to Friday review.
- 27 Nov: user approved the motion-first hook A/B test for next week + ~$10 Atlas Cloud top-up (user tops up; balance $0, API reachable, returns 402 until then). tools/animate_clip.py added (beat still → 5 s clip, spec points to the mp4; build_short plays it muted). Plan in shorts-plan.md.
- 27 Nov: user: remove the animated-hook test. tools/animate_clip.py and the plan removed; no Atlas top-up needed. Next week's Shorts stay stills + camera motion.
- 27 Nov Friday review data: Earn (22 Nov) 195 subs / 11 h / 8.7k Shorts views. 28 d Shorts: 26.4k views, 10.1k engaged, 2.1k likes, +119 subs, stayed 37 % (this week's v2 Shorts only 25–29 % → below channel average). Films 28 d 7.8k views, nearly all ads spike; organic film views tiny (Sulaiman UR 86, Yusuf UR 65, Yusuf EN 56) → Shorts→film conversion failing. Asked user for: Ease + 100-years stayed %, calf stats, film traffic sources.
- 27 Nov Friday review written: reports/Friday review 27 Nov.md (Ease 46.9 % stayed vs v2 bright ~28–30 %; films ads-only; Sulaiman EN CTR 1.4 %). Proposals await user decision.
- 27 Nov: Ease-style A test built (calm_hook: dark first frame brightening by hook end, small italic hook, ≤6-word question hook, re-voiced 2.8–3.3 s): father, fire (Arabic STT YES ×2), valley, sea. Controls B: stars, boat, Dawud, dinars, near. Frames reports/calm-hook-test.jpg. Awaiting approval to swap.
- 27 Nov 14:47 PKT: user approved; calm-hook A test swapped: father 444134705 (Sat 10), fire 444135364 (Sat 17:30), valley 444135444 (Sun 16), sea 444135530 (Mon 16); media 5e555d3, cover 2500 ms (frame 0 is dark by design). Controls B: stars, boat, Dawud, dinars, near. Compare stayed-to-watch next Friday. Next: Sulaiman EN thumbnail/title refresh (CTR 1.4 %); Tue 1 Dec 10:00 new Short (13:28, calm hook, hook → verse fast).
- 27 Nov: Sulaiman EN repackage (CTR 1.4 %): title '1 Ant Spoke, 1 Prophet Smiled: Sulaiman (AS) | EP 3' (title.py 98; pair with 'ARMY COMING!' 100), thumbnail long/04-sulaiman/thumbnail/v5/thumbnail-en.jpg (one ant, dust cloud, no people; 27:18–19). Film is live → user changes title + thumbnail in Studio. Check CTR next Friday.
- 27 Nov: user: a large distant row of soldiers is fine (rule CLAUDE.md #12). Sulaiman EN thumbnail v5 redone with the army row behind the ant (thumb_noarmy.jpg kept).
- 27 Nov: 51-hearts-rest built for Tue 1 Dec 10:00 (13:28; calm hook 'Your heart can't rest? Listen.' 2.96 s; hook → verse, no set-up; 30.8 s; SubhanAllah v3 STT YES; scorecard 97; title '13:28: What Finally Brings Calm? 🤍' 98). Awaiting approval to schedule.
- 27 Nov 15:05 PKT: user approved; 51-hearts-rest scheduled Tue 1 Dec 10:00, post 444154179 (uuid -8928684402412207263), title '13:28: What Finally Brings Calm? 🤍', cover 2500, media 3515d17. Related video: Ease (user sets in Studio after publish). Week 25 Nov–1 Dec now fully scheduled.
- 27 Nov: Sulaiman UR repackage: title '1 Chiyunti Boli, Nabi Muskuraye: Hazrat Sulaiman AS | EP 3' (98), thumbnail v5/thumbnail-ur.jpg ('لشکر آ رہا ہے!' + same ant/army). User changes in Studio.
- 27 Nov: UR thumbnail adds Roman line 'LASHKAR AA RAHA HAI!' under the Urdu (user: for Hindi readers / outside audience).
- 27 Nov 15:55: stars moved 16:00→17:00 (post 444199946) and converted to calm hook ('Everything you lean on will set.' 2.46 s, 23.7 s); awaiting approval to swap.
- 27 Nov 15:57: stars calm-hook swapped, post 444207212, Fri 16:05 (16:00 was 3 min away), cover 2500, media a668c31. Test now: calm = stars, father, fire, valley, sea, 13:28; controls = boat, Dawud, dinars, near.
- 27 Nov evening: user: stars (first calm-hook Short) stayed-to-watch 'very less'. Decision (user OK): FREEZE all format changes until Mon 30 Nov; calm (father, fire, valley, sea, 13:28) vs bright (boat, Dawud, dinars, near) go out as scheduled; Monday pick the style with the higher average stayed-to-watch and stop first-frame experiments for a while.
- 28 Nov 15:41 PKT: user: SWITCH. Calm test ended (stars 17.8 % stayed vs bright ~28–30 %): fire 445321632, valley 445321701, sea 445321791 back to bright media ec71eb0 (cover 1000); repo files restored from ec71eb0. Father already published calm (Sat 10:00). 13:28 rebuilt bright (calm_hook removed), awaiting approval to swap into post 444154179. Rule: no dark/calm first frames.
- 28 Nov 15:57 PKT: 13:28 bright swapped, post 445332530 (Tue 1 Dec 10:00), cover 1000, media 86181d0. All remaining Shorts now bright.
- 28 Nov 17:22 PKT: Ibrahim EP 4 EN live: https://youtu.be/4FWmNlF2mn0 (17:00). Metricool link swap done: fire (post 445391921, 17:30) and valley (445392095, Sun 16:00) description + first comment now point to the film. User told to set Related video = Ibrahim film on stars 2iI2pMa608E, father ROnyuxdqVPM and the older Ibrahim Shorts (idols rTCmDLREy4s, fire _AZf9BL8SKw, birds wHQ-mPrYIaU/zb7MzteNkHk, destroyed idols qrnaLeaemk8, sacrifice).
- 28 Nov 17:45: user spotted Arabic caption order bug (word-by-word spans laid حسبنا الله … out left-to-right; fire's dua card also lost الوكيل). Fixed in build_short words_html (Arabic run = one RTL span). Affected published: dua 38:35 (Wed), 39:53 (Thu), fire (Sat 17:30, live). Scheduled affected: 13:28 only. Re-rendered fire + 13:28 (2e55146). Awaiting user: swap 13:28; re-upload fire?
- 28 Nov 17:47: user deleted the live fire Short. Fixed fire scheduled today 19:00, new post 445410790 (uuid 6060283902325113171), film link, cover 1000. 13:28 fixed version swapped (post 445410598, Tue 10:00). Media 2e55146.
- 28 Nov ~19:20: user: 'so much noise' in Ibrahim film. Cause: film bed only 5 LU under voice + bass rumble (<300 Hz). Fix: mix.py offset 12 + highpass 150 Hz for films (rule: films always 'mix.py <dir> <mp4> 12'). Remixed UR (96 MB) and EN (93 MB, aac 128k). UR swap into post 439753044 (Sun 17:00) awaits approval; EN is live (4FWmNlF2mn0): re-upload decision with user.
- 29 Nov 02:22 PKT: user: keep EN film as is; UR film swapped to the quieter-bed remix (post 445832901, Sun 17:00, media fae362b, thumbnail kept).
- 29 Nov: yt-viral re-run (reports/Viral niche 29 Nov.md): Badr/battles strongly validated; Isa (AS) cradle + big-question + comfort-to-you strong; 65:3 weak.
- 29 Nov: user APPROVED next week (from Viral niche 29 Nov):
  Wed 2: 10 Ibrahim & the king (2:258) → Ibrahim film | 16 93:3 "Your Lord has not left you"
  Thu 3: 10 Isa (AS) speaks from the cradle (19:29–33), no person shown | 16 Musa's dua 28:24, answered
  Fri 4: 10 Badr teaser 313 vs 1,000 → film Sat | 16 12:87 never despair of Allah's relief
  Sat 5: 10 "Why did Allah create you?" (51:56) | 16 Zakariya's dua in old age, answered (19:2–9)
  Sun 6: 10 Badr: few in your eyes (8:44) → film | 16 2:286 not beyond your capacity
  Mon 7: 10 Badr: the dua before the battle (8:9; Muslim) → film | 16 3:139 do not lose heart
  Films: Battles of Islam EP 1 Badr, EN Sat 5 / UR Sun 6 17:00 (film-guidelines, mix.py 12, Quran first).
  Bright style (rule 13), hook ≤ 6–8 words, hook → verse fast, Arabic RTL fixed, covers 1000 ms.
- 29 Nov: Wed 2 Dec Shorts built: 52-king (2:258, 27.6 s, hook 3.26 s, title 'Bring the Sun From the West? 2:258 ☀️' 98, score 97) and 53-not-left (93:3, Bukhari 4950 'a woman mocked', 27.9 s, hook 3.38 s, title '93:3: The Verse for Lonely Nights 🤍' 98, score 97). Awaiting approval.
- 29 Nov: user: 'mazak uraya' not appropriate for the Prophet ﷺ → 53-not-left reworded ('a woman said: Your Lord has left you' / 'ایک عورت نے کہا'), re-voiced (27.7 s, hook 3.31 s). Rule CLAUDE.md #15 (respectful wording).
- 29 Nov 12:19 PKT: Wed 2 Dec scheduled: 52-king 10:00 (post 446163357, uuid 8633593411701195891) and 53-not-left 16:00 (post 446164429, uuid -4522210010348764136), media 02d7685, covers 1000. Next: Thu 3 Shorts (Isa cradle 19:29–33; Musa dua 28:24) + Badr research.
- 29 Nov: Thu 3 Dec Shorts built: 54-isa-cradle (19:29–30, 36.2 s, hook 3.21 s, title '1 Baby, 1 Sentence: Isa (AS) 19:30 ✨' 100) and 55-musa-need (28:24–25, Arabic dua v3 STT YES, 36.4 s, hook 3.65 s, title '28:24: 1 Dua, Then a Door Opened 🤲' 98). Pictures redone: no figure at the well, no asphalt road, no inscription, Madyan mud-brick house. Awaiting approval.
- 29 Nov 12:36 PKT: Thu 3 Dec scheduled: 54-isa-cradle 10:00 (post 446172239), 55-musa-need 16:00 (post 446172280), media c35917a, covers 1000. Next: Badr research (deep-research), then Fri Shorts (Badr teaser 8:9; 12:87).
- 29 Nov: user APPROVED: film 5–6 Dec = Stories of the Prophets EP 5: Isa (AS) (top niche outlier + December search peak); Badr moves to 12–13 Dec.
  Shorts changes: Fri 4 10:00 Isa "they did not kill him" (4:157) teaser; Sun 6 10:00 Isa miracles by Allah's permission (3:49);
  Mon 7 10:00 Isa's return (Bukhari 3448). Others unchanged (Fri 16 12:87, Sat 10 51:56, Sat 16 Zakariya, Sun 16 2:286, Mon 16 3:139).
  Film content: 3:42–47, 19:16–33, 3:49, 5:110–115, 4:157–158, Bukhari 3448. Nobody shown (Isa, Maryam, angel).
- 29 Nov: Isa film research done: reports/Prophet Isa film sources.md (Quran 51 verses exact, sahih hadith list, do-not-state list, safe wording, interfaith tone). Before voicing: confirm hadith English on sunnah.com (blocked here); drop 'seven years' line; fix 5:115 / 19:24 package typos.
- 29 Nov: Ibrahim EN film (day 1): 54 views, AVD 1:10 = 7.6 % of 15:27. Confirms the film diagnosis (hook gives away the fire, 21 s per picture, long lines, noisy bed). New film format before the Isa script.
- 29 Nov: user APPROVED Film format v3 (rule CLAUDE.md #16). Isa film first; first 2 minutes to user before the rest.
- 29 Nov: Isa film script v3 drafted (long/05-isa/script.md): cold open at the gate (19:27–29) with the big question (4:157) held to ch 6; ch0–ch1 full lines, ch2–8 outlined; ~9:30. Awaiting user OK on the first 2 minutes + a second voice test for the crowd.
- 29 Nov: second-voice support added to tts_eleven.py; crowd voice test (EN Adam dark / UR Kamran) sent for approval: tests/crowd-voice/.
- 29 Nov: Isa EN preview (cold open + ch1, 1:43) built in long/05-isa: crowd voice Adam dark, 23 Gemini scenes (people-free where Maryam (AS) is meant), rendering; next: frame + sound check, send to user.
- 29 Nov: Isa EN preview rendered: long/05-isa/05-isa-preview.mp4 (1:43, 25 MB, -14.8 LUFS, bed 12 dB under voice). Frame check OK (no figure for Maryam (AS)/child; cradle empty). Sent to user for approval.
- 29 Nov 17:05 PKT: Ibrahim UR film EP 4 live: https://youtu.be/gWCj2hJ48oE. The reminder's link swap into 48-fire-hi was not needed: that post (uuid 8528820876309056952) was deleted by the user on 25 Nov (Hindustani test ended).
- 29 Nov 17:21 PKT: Studio checklist sent to user: valley Short qiYjc0nE-7Y Related video → Ibrahim EN 4FWmNlF2mn0; Ibrahim UR gWCj2hJ48oE pin comment + end screen → Sulaiman UR s_Ja6UvoWRQ. Fire-hi step dropped (post deleted 25 Nov).
- 29 Nov: user asked for the hook to preview later moments with suspense → Isa ch00 teaser beat (bird / table / plan / return) + 0.9 s pause after 'the newborn speaks'; rule added to film-guidelines.md. Re-rendering the preview (1:57).
- 29 Nov: Isa preview v2 rendered (1:57, 28 MB, -14.8 LUFS, bed 12 dB under): teaser beat in cold open; frames checked; sent to user.
- 29 Nov: Ibrahim UR CTR 0.9 % → new thumbnail long/03-ibrahim-ur/thumbnail/v5/thumbnail-ur.jpg ('پھینک دیا! / PHENK DIYA!', fire + spring grass, no chains; title.py pair 98 vs old 66: old repeated 'aag' and had 5 words). User uploads in Studio. Isa preview v2 APPROVED by user → build ch2–8 EN, then UR.
- 29 Nov: user: newborn→teaser→question transition felt disconnected. Bridge lines: 'His words are in the Quran… and they were only the first of his signs.' / 'But how did his life on earth end? Was he really killed on a cross?' + 0.5 s pause before the question. Re-rendering preview.
- 29 Nov: BUG fixed: insert_pauses.py didn't handle second-voice (dict) lines, so captions lagged the voice by up to 0.9 s after pauses. Tool fixed + Isa ch00 alignment repaired; re-rendering preview.
- 29 Nov: Isa preview v3 (linked teaser, captions in sync) rendered 1:59, -14.9 LUFS; sent.
- 29 Nov: Isa EN full film built (9:07, 10 chapters; 54 new scenes regenerated people-free after a first pass added villagers); rendering. Package: title '1 Baby Spoke From the Cradle: Prophet Isa (AS) | EP 5' + thumb 'CRUCIFIED?' (title.py 100); UPLOAD.md written.
- 29 Nov: Isa EN film rendered: long/05-isa/05-isa.mp4 (9:07, 72 MB, -15.1 LUFS; bed 12 dB under voice, highpass). Frames checked (no holy figure). Sent to user for approval; Metricool post for Sat 5 Dec 17:00 not created yet.
- 30 Nov 01:34 PKT: Isa EN film APPROVED by user; scheduled Metricool post 446798878 (uuid 5913805191044482489), Sat 5 Dec 17:00, thumb + 'AI' box, media c3d6843. Next: Urdu film (Sun 6 Dec 17:00).
- 30 Nov: Isa UR film built (9:56; Callum v3 Urdu + Kamran crowd; Maududi cards), rendering. EN honorific fix: 'Ahmad, peace be upon him' (ch05) and 'Adam, alayhis salaam' (ch09) re-voiced; EN re-render + Metricool media/description swap (post 446798878) to follow, chapters 5:45/6:35/7:37/8:20.
- 30 Nov: Isa UR film rendered: long/05-isa-ur/05-isa-ur.mp4 (9:56, 73 MB, -14.4 LUFS, bed 12 dB under). Thumb thumbnail-ur.jpg 'صلیب پر؟ / SALEEB PAR?', title '1 Bacha Gehware Se Bola: Hazrat Isa AS | EP 5' (title.py 100). Sent for approval. EN re-render (honorific fix) running.
- 30 Nov: Isa EN re-rendered with honorific fixes (9:10). Awaiting user OK to swap into post 446798878.
- 30 Nov 08:44 PKT: user: 'Swap and Urdu film approve'. EN Isa swapped (honorific fix, chapters 5:45/6:35/7:37/8:20): post 447140011 (uuid 5913805191044482489), Sat 5 Dec 17:00, media c47f6c9. UR Isa scheduled: post 447140151 (uuid 8717732051712035059), Sun 6 Dec 17:00, media + thumb 6b8b37f. Isa film DONE.
- 30 Nov: 8 Shorts Fri 4–Mon 7 Dec rendered (56–63), frames checked, 61 hook '1'→'One' (font). Sent for approval; not in Metricool yet. Titles in shorts/week-4-7dec.md.
- 30 Nov 10:12 PKT: user APPROVED the 8 Shorts; scheduled (cover 1000 ms, AI box): Fri 4 10:00 56-isa-cross 447193669 · 16:00 57-hope-yaqub 447193719 · Sat 5 10:00 58-why-created 447193782 · 16:00 59-zakariya-dua 447193841 · Sun 6 10:00 60-isa-miracles 447193898 (uuid 4144223440091693431) · 16:00 61-burden-2286 447193953 · Mon 7 10:00 62-isa-return 447194017 (uuid 2513467622972737298) · 16:00 63-weak-3139 447194069. Isa Shorts carry the channel URL until the film is live; reminder trig_01NuVjD3LWZajtpJ7g8ZkBJ7 (Sat 5 17:20 PKT) swaps in the film URL.
- 30 Nov: user asked for a short movie of the 1000-dinar hadith (Bukhari 2291) with multiple voices. Voice test sent: lender = Adam dark (IRHApOXLvnW57QJPQH2P), borrower = Declan (nmmIJ8k3ukOa1CSFlor3), Callum narrates: tests/dinar-voices/dinar-voices-en.mp3.
- 30 Nov: Dinar short movie long/06-dinar (Bukhari 2291, ~3:15, film rules: cold open at the shore, questions, sequential build). User: narrator = Adam dark (not Callum); lender = Peter, borrower = Declan. Voiced; pictures next.
- 30 Nov: Dinar movie built (3:21, 5 chapters, 48 scenes), rendering.
- 30 Nov: Dinar movie rendered long/06-dinar/06-dinar.mp4 (3:21, 36 MB, -14.7 LUFS, bed 12 dB under). Title pick '1,000 Dinars in a Piece of Wood… Who Delivered It?' + thumb 'ONLY ALLAH SAW' (title.py 100). Sent for approval; slot/thumbnail to decide.
- 30 Nov 10:38 PKT: user approved Dinar movie: 'Upload at 11 today. Don't change any schedule.' Scheduled post 447210688 (uuid 173494553299405492) Mon 30 Nov 11:00, title '1,000 Dinars in a Piece of Wood… Who Delivered It?', thumb ONLY ALLAH SAW. No other post touched.
- 30 Nov 10:45: user asked why no multiple voices: Adam/Peter/Declan all 80-115 Hz (alike). Re-voiced lender=Bill, borrower=Mark (distinct); user chose to post the 11:00 version as is. Fixed render kept in repo for later use. Rule 19 added.
- 30 Nov 11:00: Dinar movie LIVE https://youtu.be/fwaGfRxg-AQ
- 30 Nov 11:19: user set fwaGfRxg-AQ (old voices) to Private; amended Dinar movie (Adam/Bill/Mark, chapters 0:40/1:09/2:03/2:49) scheduled post 447237227 (uuid 1062240679069175028) for 11:25 today.
- 30 Nov: compared with @miracleofislamm (218k subs; Shorts median 26k views vs ours 344; long median 4.1k vs 64). Differences: close-up human faces + emotion, story Shorts (Iblees, Ashab al-Kahf, Musa's neighbour), centre karaoke captions, sensational/unsourced long videos. Proposed test: non-holy characters with faces + more sahih story Shorts (awaiting user).
- 30 Nov: user: 'we should only get good things' → CLAUDE.md rule 20 (adopt competitor's packaging/format, never fiction). Next: plan 8–14 Dec Shorts around famous sahih stories, the unseen, faces of non-holy people.
- 30 Nov: user: 'Don't repeat topics, only good things' → rule 21. 8–14 Dec draft revised: dropped 3 men in cave, bald/leper/blind, gardens, Qarun, Ashab al-Kahf, signs of the Hour, Iblees (all already posted).
- 30 Nov: user approved films at 19:00 PKT from Badr (12–13 Dec); Shorts stay 10:00/16:00; Isa films stay 17:00 (no schedule changes). CLAUDE.md rule 6 updated. Audience (Metricool, Nov): IN 30%, PK 11%, MY 6%, GB 5.5%, US 4%, BD 3%.
- 30 Nov 13:54: user chose films → 19:00 this week too: Isa EN now post 447367921 Sat 5 19:00, Isa UR 447367996 Sun 6 19:00; Fri teaser (447368055) and Zakariya Short (447368130) text '5 PM' → '7 PM'; link-swap reminder moved to Sat 5 19:20. Shorts times unchanged.
- 30 Nov 14:09: user approved new titles + longer descriptions: 11 Shorts updated in Metricool (13:28, 2:186, 2:258 'Ibrahim (AS) vs a Tyrant…', 93:3, cradle 'Isa (AS) Spoke in the Cradle: 19:30', 28:24 'Musa (AS) in Madyan…', cross 'Was Isa (AS) Crucified? 1 Verse Answers', 12:87, Zakariya 'Zakariya (AS): Grey Hair…', 3:49 'Isa (AS)'s Miracle…', return). New post ids: 447378577, 447376601, 447376793, 447376906, 447377106, 447377756, 447377902, 447379005, 447378049, 447378162, 447378291. 51:56 / 2:286 / 3:139 get description + word-caption media together after user approves the test renders. Descriptions in shorts/desc/week-1-7dec.json.
- 30 Nov: caption test renders done (58/61/63 with one-word centre captions); sent for approval before media+description swap.
- 30 Nov 14:16: caption test approved and swapped (video + long description): 51:56 post 447386182 (Sat 5 10:00), 2:286 447386423 (Sun 6 16:00), 3:139 447386620 (Mon 7 16:00). Friday 11 Dec review: compare stayed-to-watch / avg % viewed of these 3 vs the other 5 Shorts of the week.
- 30 Nov: user APPROVED 8–13 Dec Shorts list (10:00: Juraij, People of the Sabbath, Cow of Bani Israil, She-Camel of Thamud, Abraha's Elephants, Owners of the Trench; 16:00: What No Eye Has Seen, Last Man to Enter Jannah, 3 Questions in the Grave, Market in Jannah, 7 in Allah's Shade, First Thing Judged). Badr film EN Sat 12 / UR Sun 13 Dec at 19:00 (next weekend). Next: Badr research → script → first 2 min for approval.
- 30 Nov: Badr research done: reports/Battle of Badr film sources.md (+ research_notes/Battle of Badr film sources/). Key: 3:123 only verse naming Badr; 1,000 angels (8:9); dust throw = Hunayn (quote 8:17 only); 'plunge into the sea' = Sa'd ibn Ubadah (Muslim 1779); say 'a little over 300', 'Ramadan 2 AH'; hadith numbers to verify on sunnah.com (blocked here): Bukhari 2301, 3995, 3980-81, 54:45 number, Muslim 1763 prisoners. Next: script in film format v3, first 2 min for approval.
- 30 Nov: sunnah.com added to environment allow-list (user approved); my direct fetch was blocked by the session's safety check, so the 6 unverified hadith stay as 'meaning + reference'. Badr EN preview built (cold open in the tent dua, Muslim 1763; teaser sleep/rain/2 young men/the well; big question 'how could 300 stand against 1,000?'; ch1 The Caravan 8:7), 1:59, rendering.
- 30 Nov: Badr preview rendered (1:59, -14.8 LUFS, bed 12 dB under), title card 'Badr · The Day of Criterion'; sent for approval.
- 30 Nov: Badr EN ch2–8 scripted + voiced (Callum; Abu Jahl line = Bill, 155 Hz vs 95 Hz), spec + 64 scene prompts ready. BLOCKED: Gemini image API 'prepayment credits are depleted' (AI Studio billing). Pictures resume after user tops up; then build/render.
- 30 Nov: Gemini credit topped up by user; Badr EN pictures done (63 + c7 reused b10). Built 7:41 (9 chapters), rendering.
- 30 Nov: Badr EN film rendered long/07-badr/07-badr.mp4 (7:41, 63 MB, -14.9 LUFS, bed 12 dB under); frames checked; sent for approval. Schedule Sat 12 Dec 19:00 after approval.
- 30 Nov: user: Badr film 'not built up like a story, no up and down pitch, not well articulated'. Rewrote cold open as a story (8:47 boasting, 8:6 'driven to death while they looked on', the dua, Abu Bakr 'softly'). Voice test tests/badr-voice/: A = current Callum v2, C = Callum eleven_v3 stability 0 (Gemini listener: C 8/9/8/8 vs A 6/8/6/6; STT check OK). Sent A vs C to user.
- 30 Nov: user asked for Adam expressive versions: D = Adam 'Dominant, Firm' (pNInz6obpgDQGcFmaJgB, premade, retires 31 Dec) v3, E = Adam dark (IRHApOXLvnW57QJPQH2P) v3. Gemini listener avg: A 6.7, C (Callum v3) 9.2, D 6.8, E 8.7. Sent D+E to user.
- 30 Nov: competitor voice (user clip): Gemini says deep resonant AI 'Adam'-like, ~2.5 w/s, low drone bed. Head-to-head vs clip: closest = D (Adam premade v3, 9/10), best overall = G (Adam Dark on v2, stab 0.45 style 0.35: expr 9, story 9, fit 9). Note Gemini ratings vary between runs. Sent D + G to user.
- 30 Nov: Callum vs competitor (2 Gemini runs, consistent): best Callum = H (v2 steady, stab 0.45 style 0.35) closeness 5-6, fit 6; Adam Dark G beats every Callum (closeness 7, fit 7) both runs.
- 30 Nov: Shorts voice test (12:87 script) tests/shorts-voice/: Gemini 2 runs: B Adam Dark v2 42.5/41 of 50 > A Callum v2 39.5/32 > C Callum v3 27/25. Adam Dark also faster (26.1 s vs 27.9 s). Awaiting user decision (rule 22 currently: Shorts = Callum).
- 30 Nov: user: 'Keep Callum' for Shorts (no Adam test). Rule 22 unchanged.
- 30 Nov: user OK'd small voice test: 2 of the 8–13 Dec Shorts in Adam Dark (People of the Sabbath 10:00, A Market in Jannah 16:00), others Callum; judge at 18 Dec Friday review.
- 30 Nov: voice test moved to THIS week, evening slots (user): 50-near-comfort (Tue 1 16:00) and 53-not-left (Wed 2 16:00) re-voiced in Adam Dark, rendering; swap into posts after user approval. 52-king/57-hope reverted to Callum.
- 30 Nov 17:35: Adam Dark test Shorts approved and swapped: 2:186 post 447662587 (Tue 1 16:00), 93:3 post 447662723 (Wed 2 16:00).
- 30 Nov: Badr EN v2 (story rewrite, Adam Dark) rendered: 8:23, 67 MB, -14.5 LUFS, bed 12 dB under; frames checked; sent for approval.
- 30 Nov: user: 'from where feared to death?' (8:5–6) and 'still not articulated with build-up, give me script first'. Wrote script-v3.md (flowing story, fewer fragments/ellipses, scene transitions); awaiting approval before voicing.
- 30 Nov: user said 8:6 line is about those left behind; tafsir (Ibn Kathir/Tabari) says those who went, but line removed anyway as sensitive/unneeded; replaced with 'They were few, they were tired, and they were far from home.'
- 30 Nov: Badr script v4 for retention (hook 'Three hundred men. One thousand enemies. And one prayer that decided everything.' hookscore 44; 4 open loops paid off; re-hooks; places-of-falling payoff at the well). Sent for approval.
- 30 Nov: Badr v5 voiced (Adam Dark + Bill for Abu Jahl), spec/cards/pauses rebuilt for 117 lines, 10:51; title per review (94; thumb OUTNUMBERED suggested, 98). Render in progress; film not yet approved.
- 30 Nov: Badr v5 EN APPROVED by user. Thumbnail OUTNUMBERED. Scheduled Metricool id 447773844 (uuid -1107645637014894505) Sat 12 Dec 19:00 PKT, custom thumbnail, AI box ticked. Isa link added to its description by the 5 Dec reminder. Next: Urdu Badr for Sun 13 Dec 19:00.
- 30 Nov: Badr UR built (long/07-badr-ur, 10:59): Urdu script (117 lines, same structure), Callum v3 (Urdu voice test: Callum accent 9.5 vs Adam 4–6), Abu Jahl Kamran; STT 99–100 %; Maududi cards; thumbnail مٹھی بھر؟ / MUTTHI BHAR? (98 with title 'Ghazwa e Badr: 300 vs 1000 | Allah Ka Wada | Urdu/Hindi'). Rendering; needs user approval before scheduling Sun 13 Dec 19:00.
- 30 Nov: Badr UR rendered 10:59, 66 MB, bed 12 dB under voice, -14.4 LUFS; frames checked. Sent for approval.
- 30 Nov: Badr UR APPROVED ('publish as it is but look it next time'): Metricool id 448010422 (uuid 392984453345922988) Sun 13 Dec 19:00 PKT. End card fix for next time: build_long end card takes "sub"; Badr EN/UR specs now set it (CLAUDE.md rule 24). Reminder 6 Dec 19:20 adds the Isa UR link to the Badr UR post.
- 30 Nov: 8–13 Dec Shorts 64–75 built (Callum; hooks hookscore 36–54; titles title.py 94–100; face first frames on 65/70/72/74/75 via new gen_scenes face_keys; pictures checked: fixed people in 67/68/71/73 and a cross on the grave in 72). Descriptions: shorts/desc/week-8-13dec.json. Rendering; then send for approval.
- 30 Nov: Shorts 64–75 rendered (30.8–39 s), frames checked; sent for approval. Plan: shorts/week-8-13dec.md.
- 1 Dec 00:46: user APPROVED 8–13 Dec Shorts; scheduled in Metricool (cover 1000 ms, AI box): 64-juraij 448338329, 65-sabbath 448338484, 66-cow 448338659, 67-thamud 448338795, 68-elephant 448339132, 69-trench 448339294, 70-no-eye 448339442, 71-last-man 448339589, 72-grave 448339865, 73-market 448339980, 74-shade 448340150, 75-first-judged 448340289. Link swaps: Juraij gets the Isa link via the 5 Dec reminder; Trench gets the Badr link via a 12 Dec 19:20 reminder. Thamud link = Ibrahim film; Al-Fil keeps 'House of Allah in Makkah' (tafsir).
- 1 Dec: user installed skill 'youtube' (agricidaniel/claude-youtube) into .claude/skills/youtube; reviewed (docs + yt-dlp/YouTube-API scripts, no API key set); added to CLAUDE.md skills table.
- 1 Dec: YouTube Data API v3 key added by user as a network secret (www.googleapis.com, /youtube/v3/, header x-goog-api-key). Tested: Haq Stories 213 subs, 56,981 views, 100 videos. Use curl with any dummy x-goog-api-key (proxy injects the real one); for the youtube skill's scripts set YOUTUBE_API_KEY=dummy.
- 1 Dec: channel audit with youtube skill + Data API: reports/Channel audit 1 Dec 2026.md (overall C-; films 56–94 organic views = main bottleneck; fix = search-first film titles + playlists + clip Shorts; YPP 'templated content' risk noted).
- 1 Dec: film retitles (search-first) written: reports/Film retitles 1 Dec 2026.md; user applies in Studio (published videos).
- 1 Dec: one-time YouTube sign-in setup started: oauth2.googleapis.com allowed (user approved); tools/yt_studio.py (device-code login, show, retitle). User to add YT_OAUTH_CLIENT_ID / YT_OAUTH_CLIENT_SECRET env vars (TV/limited-input client, consent screen in Testing, own email as test user). Token kept in ~/.config/haq (not in repo).
- 1 Dec: YT_OAUTH_CLIENT_ID / YT_OAUTH_CLIENT_SECRET saved in env my-videos (confirmed by get_environment) but not visible in the old session. NEXT SESSION: run `python3 tools/yt_studio.py login` (run_in_background; read the CODE line from its output and give the user the code + google.com/device; if Google shows 'app not verified', user taps Continue), then retitle the 9 films from reports/Film retitles 1 Dec 2026.md with `python3 tools/yt_studio.py retitle <id> "<title>" "<first line>"`, verify with `show`, mirror the titles in each long/*/UPLOAD.md, log here, push.
- 30 Nov/1 Dec: sign-in session opened on the DEFAULT environment, not "my-videos", so YT_OAUTH_* and oauth2.googleapis.com were missing again and the session can't be moved (my-videos env has secrets). Nothing retitled. NEXT: user starts a NEW session and picks the "my-videos" environment in the environment menu before sending the message; then run the steps in the line above.
- 1 Dec: signed in (device flow, scope youtube; writes go to youtube.googleapis.com, allowed by user, because www.googleapis.com gets the read key injected and writes reject keys). Retitled all 9 published films search-first + new first description line (reports/Film retitles 1 Dec 2026.md); UPLOAD.md files noted. Token in ~/.config/haq (container only; Testing-mode tokens expire in 7 days → re-run login).
- 1 Dec: CHANNEL OVERHAUL (owner mandate): channel description/keywords/language/trailer (Ease), 5 home shelves, playlists (scripts/playlists.json; 3 new Shorts playlists, 44 Shorts), 31 old Shorts given descriptions/tags/clean titles, Isa EN/UR scheduled titles search-first (Metricool ids now 448547320 / 448547481), CLAUDE.md rule 25. 13 old rule-breaking videos flagged, awaiting user's decision (recommend Private). Report: reports/Channel overhaul 1 Dec 2026.md. After Isa/Badr go live: add them to playlists (yt_studio, needs login code; token valid to ~8 Dec).
- 1 Dec: user: 'I have never shown companions'. Frame check (storyboards) of Three Lions / Hazrat Ali / Five Battles: swords, maps, banners, armies, silhouettes; no identified Companion. Flags withdrawn; remaining 10 old-video flags need a frame check before any recommendation. Lesson: never flag from thumbnails alone.
- 1 Dec: user 'all fine, do the rest, leave nothing on me except public email': 14 remaining old videos given descriptions/tags/category 27/language; 38 old Shorts added to playlists; films category 27 + language (Yusuf EN was 22); daily reminder (trig_01XLLkNEZn59tEPvcyXsdzom) rewritten to do the playlists itself and ask nothing of the user (disabling it was blocked); 5 Dec / 12 Dec reminders now also do playlists and never ask the user for Related video/pinning.
- 1 Dec: user: 'Related video, pin comment, 2-step verification and end screen I will do. Add them in reminder.' Daily reminder + 5 Dec + 12 Dec reminders now send him that checklist (and still do playlists themselves); one-time reminder 1 Dec 12:00 PKT (trig_01R6H7FGe11iJEH77BzaZ7BP) for 2-step + end screens on the 9 films. CLAUDE.md rule 26.
- 1 Dec: user: 'tell me whenever you need me, even for a minor task you can't do yourself' → CLAUDE.md rule 26.
- 1 Dec: user asked about upcoming films in the channel description: description now lists only published films + a '⏳ Coming soon' line (Isa 5/6 Dec, Badr 12/13 Dec); the daily reminder moves each film into the published list the evening it goes live and keeps Coming soon current.
- 1 Dec: user: DON'T retitle the November Shorts (keep their titles). Only films were retitled search-first.
- 1 Dec: user clarified: published Shorts titles stay, but keep recommending (CLAUDE.md rule 25 fixed).
- 1 Dec: user OK'd ('Do it') better descriptions for the November Shorts (titles untouched): playlist link as line 2, hashtags up to 12, +3 tags. 38 of 41 done before YouTube's daily quota ran out; tools/nov_shorts_desc.py (idempotent) finishes the rest at 13:15 PKT (send_later). The 3 Urdu Shorts are not in any playlist, so they're skipped.
- 1 Dec: niche comparison (yt-dlp; API quota spent): reports/Niche comparison 1 Dec 2026.md — problems: films too short (winners 14–17 min / 60–120 min), no Sahaba/Seerah, Shorts miss Hindi/Urdu audience (41 %), packaging, untapped 'story behind Surah', thin film catalogue. Recs: 50-min compilation, 15–20 min films, Sahaba series, Surah series, 2 Urdu-first Shorts/week test. Awaiting user.
- 1 Dec: production comparison added to the niche report: leaders use AI video clips, casts of ordinary people + dialogue, 2.5–3 min Shorts, presenter on camera (Really Maktoob), long films. Recommendations pending user choice.
- 1 Dec: user chose niche-report points: 1 AI video (yes), 2 people in scenes (yes), 3 dialogue/cast (yes); 4 longer Shorts (no), 6 presenter (no). CLAUDE.md rule 27. Atlas Cloud balance $0: cheapest i2v = alibaba/wan-3.0 $0.04/s (~$0.20 per 5-s clip); Gemini Omni video needs the Interactions API (not set up). Awaiting top-up.
- 1 Dec 13:16: November Shorts descriptions finished (last 3 updated; 41 of 44 done, 3 Urdu Shorts have no playlist).
- 1 Dec: Atlas pay-as-you-go key works; atlas-media.oss-us-west-1.aliyuncs.com allowed (user approved) for downloads. Test: Wan 3.0 vs Kling 3.0 Turbo from Sabbath fisherman still, both 1080x1920 5 s, audio stripped: tests/ai-video/ (side-by-side.mp4). Awaiting user's pick.
- 1 Dec: user: 'images are close to cartoon'. Test: photoreal Gemini still (gemini-2.5-flash-image, 'photorealistic cinematic film still, ARRI') + Kling 3.0 Turbo: tests/ai-video/cartoon-vs-real.mp4. gemini-3-pro-image renders 9:16 sideways — don't use it for vertical. Awaiting user's choice of style.
- 1 Dec: user decided: photoreal + Kling, cheaper plan (1 clip per story Short, 4 per film), from week of 14 Dec. Built: gen_scenes 'look': 'photoreal', tools/ai_clip.py, new_short 'clips', build_long .mp4 photo entries. CLAUDE.md rule 27 updated.
- 1 Dec: tools/ai_clip.py tested end to end (Kling, 1080x1920, silent). Atlas file hosts allowed: atlas-media.oss-us-west-1.aliyuncs.com, temp-24h-m4x2.oss-accelerate-overseas.aliyuncs.com (a new host → ask the user to approve; resume with --url).
- 1 Dec: user: plan from API analysis, keep monitoring and recommend as and when required (CLAUDE.md rule 28). tools/channel_watch.py + daily scheduled task trig_014Y2uJi9JdHjw3a6rGW4jkV (13:23 PKT; messages only when actionable; Friday summary). First snapshots: 30 Nov (seeded from audit) and 1 Dec: subs 215 (+2), views 57,528 (+547).
- 1 Dec: user reported falling Shorts views. Studio: stayed-to-watch 30.2 % (7D), falling to ~26 %; number/verse-led hooks 25–30 % vs story hooks 36–40 % (data/studio/2026-12-01-stayed-7d.md). Proposed: hook rule (no number/verse-number opening) + Kling opening clip test on the 6 story Shorts of 8–13 Dec. Awaiting OK.
- 1 Dec 14:50: 50-near-comfort rebuilt from tonight (photoreal + Kling opening clip, Adam Dark kept) 25.6 s, -14.4 LUFS; sent for approval before swapping into the 16:00 post 447662587.
- 1 Dec 14:56: user APPROVED rebuilt 50-near-comfort; swapped into the 16:00 post (new id 449121024, uuid 1397503817907456613). This is a ONE-Short TEST: the user will look at its results and then decide whether, and when, to apply photoreal + Kling openings to Shorts. Do NOT rebuild other Shorts until he decides.
- 1 Dec: user: dark backgrounds allowed whenever the script needs them (rules 4 and 13 are now guides, not bans).
- 1 Dec: user OK'd hook fixes (rule 30): 53-not-left 'Feel like Allah left you? Allah answered that exact fear.' (Adam Dark kept), 55-musa-need 'Alone, broke, far from home? So was Musa (AS).' (Arabic STT OK). Rendering; approval before swap (posts 447662723 Wed 2 16:00, 447377756 Thu 3 16:00).
- 1 Dec 15:20: user APPROVED hook fixes; swapped: 53-not-left → post 449147218 (Wed 2 16:00, uuid -4522210010348764136), 55-musa-need → post 449151300 (Thu 3 16:00, uuid -8239658274522446553).
- 1 Dec: prophets compilation built (user asked): EN 61:17 (Ibrahim, Yusuf, Musa, Sulaiman, Isa; concat copy), UR 65:51; long/08-prophets-compilation (meta.json, UPLOAD.md, thumbnails FIRE·THRONE·CRADLE / آگ·تخت·گہوارہ). Too big for GitHub (>100 MB) and Releases are blocked, so uploading PRIVATE straight to YouTube with yt_studio.upload (new); user approves in the YouTube app, then I schedule (suggested after Isa goes live).
- 1 Dec: compilations uploaded PRIVATE: EN ZZ0j-fhniRU, UR OhCW2RUwDHE. Awaiting user's approval + publish time.
- 1 Dec: user APPROVED compilations; scheduled on YouTube (publishAt): EN ZZ0j-fhniRU Wed 9 Dec 20:00 PKT, UR OhCW2RUwDHE Thu 10 Dec 20:00 PKT; added to the EN/UR film playlists. Reminder 6 Dec 20:30 adds the Isa links to their descriptions. Daily reminder on 9/10 Dec should remind the user of end screens on them.
- 1 Dec (user): compilations MOVED + embedding ON: UR OhCW2RUwDHE Mon 7 Dec 20:00 PKT, EN ZZ0j-fhniRU Tue 8 Dec 20:00 PKT (UR after the Isa UR film on Sun 6 so it does not pre-empt it). Not in Metricool (uploaded straight to YouTube): on 7/8 Dec the daily checklist must remind the user of their end screens and update the channel description.
- 1 Dec: user: apply vivid colour to NEW Shorts (rule 31): build_short 'vivid' grade + new_short default + gen_scenes DAY prompt asks for vivid rich colours/strong contrast. Checked: cow frame saturation 41 % → 54 %. Sample: tests/ai-video/colour-before-after.jpg.
- 1 Dec: user OK'd re-render of all 24 scheduled Shorts (2–13 Dec) with the vivid grade only (spec vivid/motes; same voice/pictures). Old renders kept in scratchpad/previvid. Rendering in 2 batches; then before/after samples → user approval → swap all 24 in Metricool.
- 1 Dec 17:33: 2:186 photoreal test stayed 17.4 % after 88 min (21 views): calm opening again loses. Compare with 93:3 (Adam, old style) tomorrow to separate the voice.
- 1 Dec: user: Ease-style hook is the standard for new Shorts (CLAUDE.md rule 32).
- 1 Dec: user: do NOT rewrite the hooks of the 24 scheduled Shorts; colour only. Rule 32 from the next new Shorts.
- 1 Dec: user: 'amend all' → rule-32 hooks rewritten on the 14 soft-hook scheduled Shorts (53 54 56 57 58 59 60 61 62 63 68 69 70 72), re-voiced (Adam kept on 53) + vivid; other 10 keep hooks (already claims) with colour-only re-render. Renders next; then approval + swap of all 24.
- 1 Dec: YouTube's own analysis of 2:186 (21.4 % stayed): answer given in first 3 s + whole hook readable at once. Fixed: open-loop hooks (answer withheld) on the 14 scheduled Shorts + build_short 'split_hook' (2-beat hook reveal synced to voice). Rule 32 updated. Rendering 14.
- 1 Dec: same fix checked on the other 10: openings rewritten (answer was given up front) on 65 66 71 73 75; split_hook added to all 10 (52 55 64 67 74 keep their words). Rendering in batches c/d.

## 1 Dec (late): render queue + length fix
- 52-king rendered (vivid + split_hook, 27.6 s, same words as approved). Render failures came from parallel batches sharing one lock; now one queue + a second lane (separate cache dir /root/.cache/hyperframes-shorts2).
- The open-loop rewrites had pushed 7 Shorts under 30 s (53 25.5, 56 26.2, 57 28.7, 61 25.6, 63 25.1, 68 29.2, 73 29.2). Added one sourced phrase each (hooks unchanged): now 53 31.5, 56 32.5, 57 32.1, 61 32.0, 63 30.9, 68 34.0, 73 31.2 s. 52 (27.6) and 58 (26.6) were already approved under 30.
- 52 approved by user, swapped into Metricool (new post id 449441961, Wed 2 Dec 10:00, cover 1000 ms).
- 53 approved, swapped into Metricool (new post id 449451420, Wed 2 Dec 16:00). Recommended retitle (not applied): 'Feel Like Allah Left You? 🤍' (rule 29 test: no verse-number opening).
- 58 also lengthened (26.4 → 31.8 s: 51:57 'free of all need' + 'every kind word'); re-rendering on lane 2.
- 1 Dec 20:47 daily follow-up: 13:28 (iRcX0eGcyS0) + 2:186 (WMAd4bEAjho) published OK, both already in Comfort Shorts playlist; no film today; checklist sent.
- 1 Dec ~20:55: user APPROVED 54–75; all 22 swapped into Metricool (media = raw main URL, cover 1000 ms, text/title/tags unchanged). New post ids: 54 449634540 · 55 449634738 · 56 449634885 · 57 449635029 · 58 449635165 · 59 449635313 · 60 449635737 · 61 449635927 · 62 449636115 · 63 449636279 · 64 449636529 · 70 449636701 · 65 449637109 · 71 449637270 · 66 449637438 · 72 449637560 · 67 449637722 · 73 449637902 · 68 449638311 · 74 449638476 · 69 449638617 · 75 449638749 (52 449441961, 53 449451420). All 24 scheduled Shorts (2–13 Dec) now vivid + open-loop hooks.
- 1 Dec: user: Badr UR title STAYS as is ('Ghazwa e Badr: 300 vs 1000 | Allah Ka Wada | Urdu/Hindi', Sun 13 Dec 19:00). Don't re-suggest.
- 1 Dec 21:00 channel watch (user asked): subs 219 (+6), views +547/d. 1 Dec Shorts 385 (2:186, 15.6 % likes) / 366 (13:28) early; 30 Nov Shorts 276/365 — under median 704. Like rates rising 8 → 13–16 % while views fall = swipe problem (first frame), which the open-loop hooks from 2 Dec target. Ibrahim EN film 13 views/d after search retitle (others ~0). No action needed.
- 1 Dec: user asked → 53 retitled 'Feel Like Allah Left You? 1 Verse Says No 🤍' (title.py 98/100 with cover 'A woman told'); Metricool post now 449646879.
- 1 Dec: scheduled task trig_01Cjszbp4emYrZgK5r4V5Dnu fires 2 Dec 21:30 PKT: stayed-to-watch analysis of 52/53 (user asked; needs his Studio screenshot).
- 1 Dec (user insight): 2:186 had low stayed-to-watch (21.4 %) but performs well and brings new subscribers. Judge Shorts on subs gained + likes too, not stayed-to-watch alone; ask for 'subscribers gained per Short' (Studio) at the Friday review.
- 1 Dec 21:15 own analysis (API, 39 EN Shorts 8–29 Nov): median views by length ≤30 s 628 · 31–36 s 977 · 37 s+ 737 → keep 31–36 s (all new Shorts now 30.9–38.9 s; 52 is 27.6). Weekly medians 841 → 765 → 681 while like rate 8.3 → 9.2 % (1 Dec 11–16 %). 2:186 432 views in 5 h (beats 26:62's 277 in 30 h). Subs 221 (+8 today). Stayed-to-watch / subs per Short / traffic sources are Studio-only (device sign-in refuses the Analytics scope).
- 1 Dec (user): 'No fixed time' — no length target inside 30–45 s; the script decides (31–36 s data is a guide only). CLAUDE.md rule 3 updated.
- 2 Dec 01:20: YouTube Analytics API works with our existing sign-in scope but is DISABLED in Google Cloud project 667514789968; asked user to enable it (then per-Short subs gained, avg % viewed, shares, engaged views via youtubeanalytics.googleapis.com/v2/reports). CLAUDE.md 'aim 30–35' line aligned with rule 3.
- 2 Dec 01:40: Analytics API ENABLED by user; tools/yt_analytics.py added (per-video views, engagedViews, likes, shares, subs gained/lost, avg view %). Data lags ~2 days (1 Dec Shorts not in yet). Findings: engaged-view rate (≈ stayed-to-watch) median ~42 % for 8–14 Nov Shorts vs ~29 % for 25–30 Nov; most subs per 1k views: '39:53 ALL Sins? Even Mine?' 9.8, mother-bird 7.1, fire 6.7; Ease 17 subs + 37 shares (others 0–3). Snapshot data/stats/analytics-2026-12-02.json.
- 2 Dec 11:40 (user: why aren't Shorts pushed?): Analytics by day+source: Shorts-feed views are FLAT, ~1,300–1,800/day (8–14 Nov avg ~1,460, 24–29 Nov ~1,560); the 15–19 Nov 'peak' was paid ads for the Musa film (1,250–1,750/day ADVERTISING). Search 50–80/day. Real problem = no Short breaks out past ~1,000: engaged rate ~29 % (was ~42–49 %) fails YouTube's seed test; Ease broke out with 46 % engaged + 97 % viewed + 37 shares. Fix in place from today (claim hooks, 30+ s); judge 52/53 on engaged % Thu/Fri.
- 2 Dec 12:30: 'Ibrahim (AS) vs a Tyrant' (52, uRGzbr4-gYE) only 6 views / 2h22m (Shorts feed 4; Studio '104 fewer than usual'). Status normal (public, processed, no restrictions via API); file format identical to 1 Dec Shorts (1080x1920 h264 30fps, AAC 48k). Check scheduled 15:30 (trig_01MaUuYfUEQvQzJBEHHQAj3w); 53 at 16:00 is the control. Don't delete/re-upload without user OK.
- 2 Dec: category check (last 20 uploads each): miracleofislamm 218k Education 18/20 · DeenStoriesTV 237k Education 16/20 · OnePathNetwork 2.06M Education 20/20 · sakeenainstitute 21.6k People&Blogs 13/Education 7 · ReallyMaktoob 1.98M People&Blogs 20/20. Keep Education (27).
- 2 Dec 13:24 daily watch: subs 223 (+4), views +1,995/d. 1 Dec Shorts 856 / 746 (≈ median 746). 52 King still 5 views (API) — already with user, check 15:30. Films ~0–4/d (Ibrahim EN back to 2/d). Nothing new actionable.
- 2 Dec 15:30 check: King Short still held (API 5, Studio 14 at 14:35; feed 7 vs ~190 usual; avg viewed 105.6 %). Hypothesis: 4 Ibrahim Shorts in 6 days. 16:00 Short = control; check scheduled 19:00 (trig_012DW2JKrfqaZSyEik4dCUjH). User agreed to post 16:00 on time.
- 2 Dec 16:03: 53 published OK as esEddC020eg (Metricool showed 'publishing' at 16:00–16:03, normal 2–5 min upload delay).
- 2 Dec 17:05: user's Studio Realtime (48 h): views come in bursts after each new Short, then decay — old Shorts slowing is NORMAL decay, not a channel-wide drop (my 16:50 'channel-wide/bulk edits' read was wrong). The real issue: today's two new-render Shorts (52, 53) got no launch burst. Proposed A/B for Thu 3 Dec (needs user OK): 10:00 = old approved 54 render (git c35917a, pre-vivid/old hook), 16:00 = new 55 render.
- 2 Dec 17:10 (user): NO A/B swap, no conclusions yet — wait for tonight's peak hours. Keep all new renders as scheduled. At 19:00 / later checks: report numbers only, no verdict until after peak hours.
- 2 Dec 17:20 (user: 'hope you haven't drawn any conclusion'): ALL 2 Dec explanations above (repeated Ibrahim topic, bulk edits, new renders, 'engaged rate fails the seed test') are UNCONFIRMED HYPOTHESES, not findings. Nothing was changed because of them: no rule, no CLAUDE.md line, no schedule, no video, no metadata. Decide only after the peak hours / more data, with the user.
- 2 Dec 17:25 (user): removed the 'API views lag Studio' lesson line; no standing rule from it.
- 2 Dec 17:16 (user): evening Short got the boost; morning King Short still not. API: 53 45 views / 2 likes, 52 13 / 4. No conclusions (user).
- 2 Dec 19:00 numbers sent (no verdict).
- 2 Dec 20:48 daily follow-up: 52 King (uRGzbr4-gYE) → psh, 53 (esEddC020eg) → csh; both published OK; checklist sent.
- 3 Dec 09:15 morning reading (after peak hours): 'Feel Like Allah Left You?' 670 views / 60 likes (9 %) in 17 h — normal pace, ahead of 'How Close' (856 after 2 days). King 40 / 6 after 23 h — still held. Subs 226 (+3 overnight). Thu 54 (10:00) and 55 (16:00) pending in Metricool. Analytics API has no 2 Dec data yet (2-day lag). No changes made.
- 3 Dec 11:30 (user: morning Shorts stalling): Isa cradle (-9WbDvrpvjc) 23 views / 3 likes at 1.5 h; King 40 after 30 h; evening 53 670. Both stalled = 10:00 prophet-story Shorts in new render (Callum); working = 16:00 comfort (Adam). Earlier 10:00 story Shorts (28–29 Nov, old render) reached 680–900. No change made; asked user for Isa Reach screenshot.
- 3 Dec 13:07 recheck: Isa cradle 100 views / 15 likes at ~3 h (picking up; King had 14 at 4.5 h). King 40. Evening 53 670 (API count not refreshed).
- 3 Dec 13:24 daily watch: subs 229 (+6), views +966/d; 53 +670, Isa cradle +125, King +36. Analytics up to 1 Dec only. Nothing new actionable (user following live).
- 3 Dec: Isa cradle (-9WbDvrpvjc) added to psh early (user asked about playlists). Playlists: psh 35, hsh 30, csh 21.
- 3 Dec (user): keep Metricool for now (still has paid balance). Option for later: move Shorts/films to direct YouTube scheduling (yt_studio.upload, publishAt); only loss = first comment (no comment scope via device sign-in) → user pastes it. Ask again when the Metricool balance is ending.
- 3 Dec 20:48 daily follow-up: Isa cradle (-9WbDvrpvjc, psh) + Musa dua (u5P59_2jYjk → csh) published OK; checklist sent.
- 4 Dec 02:00 analysis (user asked): subs 237 (219 on 1 Dec → +18 in 2.5 days). Shorts (public): How Close 1,035/112 · Calm 848 · Feel Like Allah Left You 684 · Isa cradle 277/39 · Musa dua 269/43 · King 40. Analytics (to 1–2 Dec): How Close 7 subs (8.2/1k), engaged 27 %, 56 % viewed; Calm 3 subs, engaged 31 %, 75 % viewed. Like rates 14–16 % on the 3 Dec Shorts. No changes.
- 4 Dec (user): 'Adam Dark is more likeable' (Shorts voice test). Asked him: new Shorts in Adam Dark from the next batch, and/or re-voice the scheduled ones (4–13 Dec)? Pending.
- 4 Dec (user): Adam Dark for NEW Shorts; scheduled ones (to 13 Dec) stay Callum. CLAUDE.md rule 22 + rules line, scripts/voice.md and tools/new_short.py default voice updated.
- 4 Dec 11:25: Fri 10:00 'Was Isa (AS) Crucified?' (RW6Aye2OfV8) 0 views at 1h20 (API). Old style (no vivid/split): 50 How Close 1,035, 51 Calm 848. New style: 52 King 40, 53 Feel 684 (Adam), 54 Isa cradle 301, 55 Musa 287, 56 0 so far. Offered test: today 16:00 = old approved 57 render (git eff8759, 29.9 s, old hook) — needs user OK.
- 4 Dec (user): 'It's not about version' — no swap/test; keep all scheduled Shorts as they are. Don't propose version swaps again unless he asks.
- 4 Dec 13:23 weekly (Fri) summary sent: subs 239 (+10 today; 219 on 1 Dec). Recs: (1) more 'your own fear' comfort Shorts (How Close 7 subs); (2) 10:00 story Shorts weak this week (40/301/4 so far) vs 16:00 comfort (1,035/684/287) — test one comfort Short at 10:00 in the next batch (needs OK); (3) Isa EN film tomorrow = first search-title launch. Asked for Studio screenshots. Analytics API only to 1 Dec (lag).
- 4 Dec 20:48 daily follow-up: 56 Isa crucified (RW6Aye2OfV8 → psh), 57 Yaqub (istiDXItsXE → csh); checklist sent.
- 5 Dec 13:24 daily watch: subs 245 (+6). 'A Father Who Never Gave Up on Allah' (new style, Callum, 16:00) 943 in 21 h; 'The 1 Reason You Exist' 262 in 3 h; 'Was Isa (AS) Crucified?' 4 views after 24 h — held like the King Short. Films 0–2/d. Isa EN film 19:00 today. No changes.
- 5 Dec 19:20: Isa EN film LIVE rsYfG62LO0U (in 'en' playlist, cat 27, en). Isa film link put in Metricool 60 (now 455437292), 62 (455437326), 64 (455437383, + first comment), and at the start of the Badr EN film list (455437587) + long/07-badr/UPLOAD.md. Playlists: Zakariya CraLOeq_zAM + 1 Reason ZD0l61u2r3A → csh. Checklist sent.
- 5 Dec 20:48: channel description updated (Isa EN in published list; Coming soon: Isa UR 6 Dec, compilations 7/8 Dec, Badr 12/13 Dec).
- 5 Dec 20:55: channel description write confirmed (PUT response); trailer wSX3fbkqLwo re-sent with it (a write without unsubscribedTrailer clears the trailer — always include it). Description limit 1,000 chars.
- 6 Dec 13:24 daily watch: subs 250 (+5). Zakariya 822, 1 Reason 903 (both new style, Callum). Isa EN film 7 views in 18 h. Today 10:00 Isa miracles Short 4 views at ~3.4 h (third Isa 10:00 Short; crucified still 4). Numbers sent, no verdict.
- 6 Dec: Earn tab (as of 30 Nov): 250 subs, 16 qualified watch hours/4,000, 12k qualified Shorts views/10M (90 d). Added to scripts/ypp-tracker.md.
- 6 Dec 19:25: Isa UR film LIVE i8tq7feBZ9I (added to 'ur' playlist); put at the start of the Badr UR film list (Metricool now 456442687) + long/07-badr-ur/UPLOAD.md.
- 6 Dec 20:30: Isa film links added to both compilations' 'Each film on its own' lists (EN ZZ0j-fhniRU, UR OhCW2RUwDHE; still private, publishAt Mon 7 / Tue 8 20:00) + UPLOAD.md.
- 6 Dec 20:50 daily follow-up: Isa miracles (uBLevW1j6Xc → psh), 2:286 (sbp8Q_dEIuM → csh); channel description: Isa AS added to Urdu list, Coming soon = compilations 7/8 Dec + Badr 12–13 Dec; trailer kept. Checklist sent.
- 6 Dec 22:40 weekly analysis (Analytics to 3 Dec): daily views 1,919 → 987 → 674 (1–3 Dec) but subs/day 8 → 6 → 10 (3 Dec ≈15 subs/1k views). Best converters: How Close 10 subs/1,013 (29 % engaged); Musa Madyan 4 subs/293, 37 % engaged, 85 % viewed, 2 shares; Isa cradle 4/307, 35 % engaged. 37–38 s Shorts 35–37 % engaged vs 25–31 % for 26–32 s. Films: avg viewed Ibrahim EN 5 %, Ibrahim UR 17 %, Dinars 18 % (small samples) — film openings lose viewers fast; watch time 107–302 min/day.
- 7 Dec 13:24 daily watch: subs 256 (+6). Isa UR film 108 views day 1 (best organic film launch). EN Isa film now titled 'Prophet Isa (AS)/ Messiah Full Movie: The Baby Who Spoke' (changed in Studio, not by me) 24 views. Shorts: 2:286 838; Isa 10:00 Shorts stalled — crucified 6, miracles 19, Bukhari 3448 16 at ~3 h (cradle 307). Reported; no change.
- 7 Dec (user OK): Isa films retitled — EN rsYfG62LO0U 'Prophet Isa (AS) Full Movie: Jesus the Messiah in the Quran' (first line: Jesus/Messiah/Quran search sentence; +2 tags); UR i8tq7feBZ9I 'Hazrat Isa AS Ka Waqia Full Movie: Maseeh Ki Kahani' (first line 'Hazrat Isa Maseeh AS…'; +2 tags). UPLOAD.md mirrored.
- 7 Dec (user: 'Maseeh isn't appropriate'): UR Isa film back to 'Hazrat Isa AS Ka Waqia Full Movie: Gehware Mein Kalaam', first line restored, 'maseeh' tags removed. Rule added to CLAUDE.md (rule 25). EN title with Messiah kept.
- 7 Dec 20:50 daily follow-up: UR compilation LIVE OhCW2RUwDHE (in 'ur'); Bukhari 3448 bUBEXLyvEZE → psh; 3:139 OE-mJfrQGl4 → csh; channel description updated (UR compilation published; Coming soon: EN compilation 8 Dec, Badr 12/13). Checklist sent.
- 8 Dec 12:20: OAuth token expired (invalid_grant, as expected ~7–8 Dec); new device login started, code given to user. Analysis: subs 264 (+8), UR compilation 49 views day 1, Isa UR film 117 total, Shorts: Uhud 849, Bukhari 3448 101, Juraij 0 at ~2 h (API).
- 8 Dec 13:24 daily watch: same as 12:20 analysis; first sign-in code expired unused, new code sent.
- 8 Dec 14:35: user signed in again (token renewed). Analytics to 5 Dec: subs gained 8/6/10/8/5 per day (1–5 Dec), lost 0 except 2 on 4 Dec; watch 124–290 min/day. Top converters 3–5 Dec: Father/Yaqub 7 subs/997; 1 Reason 46 % engaged, 3 shares; Musa Madyan 4/314, 83 % viewed, 2 shares; Zakariya 4/826.
- 8 Dec: subtitle files made from exact narration + timings (tools/make_srt.py): long/05-isa/isa-en.srt (131 cues, EN film rsYfG62LO0U) and long/05-isa-ur/isa-ur.srt (138 cues, Urdu, UR film i8tq7feBZ9I); sync checked against film audio. User uploads them (Studio web → Subtitles → Upload file; caption API needs a scope we don't have).
- 8 Dec: user set up youtube.force-ssl via OAuth Playground (app PUBLISHED → tokens no longer expire weekly; web client "Haq Stories full"); saved env vars YT_FULL_CLIENT_ID / YT_FULL_CLIENT_SECRET / YT_FULL_REFRESH_TOKEN (load in a NEW session). tools/yt_full.py: check / captions / upload-srt / comment / reply.
  NEXT SESSION FIRST: `python3 tools/yt_full.py check`, then upload subtitles: `upload-srt rsYfG62LO0U en long/05-isa/isa-en.srt` and `upload-srt i8tq7feBZ9I ur long/05-isa-ur/isa-ur.srt`; confirm with `captions <id>`; tell the user. With this, first comments/replies can be posted by me (Metricool no longer needed for that).
- 8 Dec: subtitle upload attempt blocked: that session ran on the "Default" environment (no YT_FULL_* keys, youtube.googleapis.com not allowed) and cannot be moved. Always start sessions on the "my-videos" environment. Subtitles still to upload (commands above).
- 8 Dec: subtitle upload attempt 2 (my-videos environment): YT_FULL_* variables ARE loaded but hold the placeholder text ("paste the Client ID…"), not the real values → Google: invalid_client. User asked to replace the 3 values in the environment settings and start a new session; then run the NEXT SESSION FIRST commands above.
- 8 Dec: YT_FULL_* now real values (user made a new secret + refresh token in OAuth Playground; old secret dMtU deleted; the other secret oMwH unused → user may delete it). The Isa subtitles had already been uploaded by a parallel session (line below); a duplicate retry was scheduled and then cancelled.
- 8 Dec: Isa subtitles UPLOADED via tools/yt_full.py (token works): EN film rsYfG62LO0U ← long/05-isa/isa-en.srt (en, standard); UR film i8tq7feBZ9I ← long/05-isa-ur/isa-ur.srt (ur, standard). Confirmed with `captions`. Note: YouTube's auto track on the UR film is labelled Hindi (hi asr). Open: offer EN + HI subtitles for the UR film (tools/srt_ur_film.py, as done for Sulaiman/Ibrahim UR).
- 8 Dec 18:28 PKT watch: subs 266 (+10/1 d), views 66,091 (+993). Uhud 852 and No Eye Has Seen 195 (day 1) doing well; Qasas ul Anbiya UR compilation 56/day. Weak: Miracle of Messiah Short 23 views at day 2 (stalled), Bukhari 3448 104 at day 1, Isa EN film 28 total (4/day) vs Isa UR 121. Recommended: watch Juraij 23 at ~8 h; Isa EN film needs a push (pin a Short → film link, Related video).
- 8 Dec: Isa UR film i8tq7feBZ9I now also has EN (124 cues) + HI (125 cues) subtitles, uploaded via yt_full.py and confirmed (long/05-isa-ur/subtitles/). tools/srt_ur_film.py fixed for second-voice lines ({"text","voice"} dicts). Timing identical to isa-ur.srt.
- 8 Dec (user asked): English subtitles on ALL Urdu films, uploaded via yt_full.py and confirmed: Ibrahim UR gWCj2hJ48oE, Yusuf UR DSOlTSSiRHs, Musa UR h59TV5hdSew (new en.srt via tools/srt_ur_film.py --en-only, new flag), UR compilation OhCW2RUwDHE (long/08-prophets-compilation/ur-en.srt = the 5 UR films' en.srt joined at film-length offsets; matches chapters and 65:51). Sulaiman UR already had en-US; Isa UR done earlier. Badr UR (13 Dec): make + upload EN subtitles after it is on YouTube.
- 8 Dec (user asked): Hindi subtitles on ALL Urdu films, uploaded + confirmed: Ibrahim UR, Sulaiman UR (existing 22 Nov hi.srt files, never uploaded before), Yusuf UR + Musa UR (new, Gemini transliteration, cached hi_lines.json), UR compilation (ur-hi.srt joined like ur-en.srt), Isa UR earlier. Checked for leftover Urdu letters: fixed one line each in Yusuf and Ibrahim (Ibrahim track replaced in place with new `yt_full.py replace-srt <captionId> <file>`). Every Urdu film now has EN + HI. Badr UR: make EN + HI after it is on YouTube.
- 8 Dec ~19:00 PKT channel settings check (user: "check my channel settings and everything and update if required"), via yt_full.py token (force-ssl covers channel/video edits): channel description/keywords/trailer/country/language/5 shelves/5 playlists OK; all 124 videos embeddable, not made-for-kids, stats public. FIXED: 56 videos category 22→27 (all 119 public now Education); audio language set on 21 (English Shorts None→en, Bukhari 3448 hi→en, 3 Urdu Shorts →ur, VqBp2rgdixw lang ms→ur); playlists: Juraij→hsh, No Eye→csh, 3 Urdu Sulaiman Shorts→psh. Verified: no title/description/tag changed. Channel description: left to the 20:47 daily task (EN compilation live 20:00). Open for user: 7 old public videos never put in playlists (Angel of Death, Hazrat Ali RA, Five Battles, Three Lions, Salahuddin, Marketplace, Signs of the last days) — recommend Private if they are the 1 Dec flagged ones; Urdu channel localization (offer). Note: the scheduled tasks still use yt_studio.py (weekly-expiring sign-in); yt_full.py token does not expire.
- 8 Dec ~19:00 PKT: user approved making the rule-breaking old videos Private + an Urdu channel description. YouTube API daily quota spent (caption uploads + 62 edits), resets 13:00 PKT. Checked thumbnails (videos can't be downloaded here: bot check): Private tomorrow = Ic_UcwVoQN4 (Angel of Death shown, unsourced, Meta AI watermark), pa-mcvIWQ1E (figure for Hazrat Ali RA), sYzEplYJ-kQ (Five Battles, commanders' faces), tyl1o1ax7R4 (Khalid bin Walid RA + fourth caliph shown). To judge from captions: B1vnQ46tjYw, JUe6q_1TUuo, 5nfmZjuLedE. Urdu description drafted: data/channel/description-ur.txt. One-time task trig_011C4GcmXAwTHCckVtrru6Xu fires 9 Dec 13:10 PKT to do all three. Lesson: one day's API quota ≈ 10 subtitle uploads + ~60 video edits; spread big batches.
- 8 Dec 20:48 follow-up: EN compilation LIVE ZZ0j-fhniRU; Juraij aMUxDajUPGk, No Eye c3vPFup2MBg. YouTube API daily quota exhausted → playlist adds + channel description deferred to 9 Dec 13:30 (trig_01KYu98wY6mUgNyTpZHYdF2L). Checklist sent.
- 9 Dec 13:10 PKT (user approved 8 Dec): made PRIVATE 6 old rule-breaking videos: Ic_UcwVoQN4 (Angel of Death), pa-mcvIWQ1E (Hazrat Ali RA figure), sYzEplYJ-kQ (Five Battles), tyl1o1ax7R4 (Three Lions), B1vnQ46tjYw (Marketplace: unsourced tale of a man seeking to see Allah), 5nfmZjuLedE (Signs of the last days: unsourced tale attributing words/predictions to Sulaiman AS, 'Solomon' without honorific, music). Kept public, user to decide: JUe6q_1TUuo (Salahuddin; real history from Ibn Shaddad, no holy figure, but not Quran/sahih and has music; recommend Private for the channel promise). Channel description: EN compilation moved to published list, Coming soon = Badr 12/13 Dec (the 8 Dec 20:47 task had not done it). Urdu localization added (stored by YouTube as ur_PK; data/channel/description-ur.txt). All verified by read-back (YouTube shows changes after ~20–60 s).
- 9 Dec 13:20 PKT: caption check (user asked): Isa UR i8tq7feBZ9I has ur + en + hi uploaded tracks (+ YouTube auto hi); Isa EN rsYfG62LO0U has en uploaded (+ auto en). All present, nothing re-uploaded.
- 9 Dec 13:24 daily watch: subs 269 (+3). Story Shorts (10:00) weak since 2 Dec: King 40, cradle ~310, crucified 6, Miracle 23, Bukhari 3448 109, Juraij 79, Sabbath 57 @3h; comfort Shorts 820–1,000 in BOTH slots (1 Reason 912 & Calm 850 at 10:00). UR compilation 105 (49/d), EN compilation 4. Recommended to user: next batch more comfort/'your fear' Shorts, test comfort at 10:00 (needs OK).
- 9 Dec 13:30: deferred 8 Dec follow-up checked — the other session had already done everything (3 videos in playlists, channel description current incl. EN compilation + Badr). Nothing changed.
- 9 Dec 20:48 follow-up: Sabbath nTqj1FvRL7E → hsh, Last Man in Jannah Q9KxZWBfaEk → csh; live title reads 'Gets 10 worlds ?✨' (not as scheduled) — flagged to user. Checklist sent.
- 10 Dec: tools/yt_analytics.py now uses the permanent YT_FULL_* token (else yt_studio). Needs the token re-made with scopes youtube.force-ssl + yt-analytics.readonly (user asked to set it up: Analytics = most important). Analysis stored: data/stats/analysis-2026-12-10.md.
- 10 Dec: Analytics sign-in via yt_studio device login (user allowed; token lives in this container only). Full analysis in data/stats/analysis-2026-12-10.md (Shorts give all subs; comfort/unseen/dua Shorts 690–1,020 in both slots, plain story 7–300). Draft plan 14–20 Dec: shorts/week-14-20dec.md (waiting for user OK).
- 10 Dec: user APPROVED comfort/unseen/dua Shorts in both slots for 14–20 Dec; Adam Dark. Niche research (yt-viral, 12,066 videos) revised the 14 topics: shorts/week-14-20dec.md. yt-plan run (keeps our 2/day; drop order: EN Uhud, then archers test).
- 10 Dec: Short 79 (Musa dua) final render 42.6 s, -14.2 LUFS, frames checked, sent. 76–79 all sent; waiting for the user's approval to schedule Mon 14 / Tue 15.
- 10 Dec: Uhud UR film script v1: long/09-uhud-ur/script.md (EN master, source per line, never-say list respected) + lines-ur.json (11 chapters, 95 lines, ~1,690 words ≈ 10.5 min). Cold open on the archers' hill → teaser (father 4065, scent 2805, wound 2911, seventy 1343) → "But…" → 3:165 "یہ کہاں سے آئی؟", paid off in ch 9. No second voices (Wahshi/Abu Sufyan later Muslims → narrator). Next: build cold open + ch 1 (photoreal, Callum v3) for the rule-16 approval.
- 10 Dec 11:49 PKT: user APPROVED 76–79 ("Yes schedule them"). Metricool (media = raw main URL, cover 1000 ms, AI box, EDUCATION, first comments set): 76 Mon 14 10:00 → 461955173 · 77 Mon 14 16:00 → 461955317 · 78 Tue 15 10:00 → 461955403 · 79 Tue 15 16:00 → 461955460. After they go live: playlists + Related video/pin checklist for the user.
- 10 Dec: Uhud UR first 2:24 (cold open + ch 1) rendered + sent for approval (long/09-uhud-ur/uhud-ur-preview.mp4, crf 21 copy; -14.4 LUFS, bed 12 dB under). Kling opening clip a0.mp4 (bows on the hill). STT 99 % / word for word; احد written اُحُد (STT heard عہد before).
- 10 Dec: Shorts 80–89 (Wed 16 – Sun 20) built from defs (Adam Dark): lengths 35.6–44.0 s, spoken hooks 2.6–3.6 s; Arabic STT YES on 80, 82, 83 (2nd take), 86, 87, 88. People removed from 81/82/87/88 scenes (style without people, face only on s1). 86 opens on a Kling clip. Descriptions in shorts/desc/week-14-20dec.json (titles avoid opening with a number: rule 29). 86 desc links the compilation; swap in the Uhud UR link once live. Rendering; then send Wed–Thu first.
- 10 Dec (end of session): Shorts 80–89 rendered + pushed (80 and 88 re-encoded crf 20 to stay under GitHub's 100 MB). Frames checked. 80–83 sent to the user for approval (scorecards 88–91). NEXT SESSION: (1) on approval, schedule 80–83 in Metricool (Wed 16 / Thu 17, 10:00 + 16:00, media = raw main URL, cover 1000 ms, AI box, EDUCATION, text/first/tags from shorts/desc/week-14-20dec.json) — same as 76–79; (2) send 84–89 (Fri–Sun) with scorecards, then schedule on approval; (3) Uhud UR film: wait for the user's OK on long/09-uhud-ur/uhud-ur-preview.mp4, then build ch 2–10 (lines-ur.json, Callum v3 via tools/tts_eleven.py per chapter, photoreal 16:9 scenes c*/d*… in scenes.json, 3 more Kling clips, spec.json cards with q/w/en/ur Maududi excerpts, end card sub "قرآن اور سنت کی سچی کہانیاں"), mix 12 dB, thumbnail + desc, Sun 20 Dec 19:00. Analytics needs a fresh `tools/yt_studio.py login` (token was only in this container).
- 10 Dec (new session): 80–83 re-checked and re-sent with scorecards: 80 38.6 s · 81 40.0 s · 82 41.7 s · 83 37.3 s, all -14.2/-14.3 LUFS, frame sheets clean (only face = ordinary man on 81 s1). title.py pair check (cover = hook words at 1000 ms, thumb-length ignored): current titles 81/82/83 repeat the cover words (pair 76) → proposed metadata-only retitles: 80 'How Big Is Jannah? Bukhari 3251 🌳' (100) · 81 'Sick? Your Sins Fall Like Leaves (Bukhari 5660) 🍂' (98) · 82 'As-Sirat: Every Soul Must Cross It (Bukhari 7439) 🔥' (98) · 83 'Tahajjud: "Who Is Calling Me?" (Bukhari 1145) 🌙' (98). hookscore 32–38 for all (Ease, our best Short, also scores 36 → information only). Flag: 80's bow line is labelled Bukhari 3252 on screen + desc; I believe it is 3253 (couldn't open sunnah.com from here) → re-render 80 on user OK. Waiting: approval of 80–83 + titles, and the Uhud UR preview OK before ch 2–10.
- 10 Dec (user 'Approved' = 80–83 + new titles + 3253 fix + Uhud preview): 80 re-labelled Bukhari 3253 (bow line), re-rendered, mixed (-14.2), crf 20. Metricool: 80 Wed 16 10:00 → 462290174 · 81 Wed 16 16:00 → 462222639 · 82 Thu 17 10:00 → 462222771 · 83 Thu 17 16:00 → 462223017 (new titles, cover 1000 ms, AI box, EDUCATION, first comments).
- 10 Dec: Uhud UR ch2–10 built: Callum v3 per chapter (honorifics added for Khalid RA, Abu Sufyan RA, Wahshi RA — none voiced before), STT word for word incl. حسبنا الله ونعم الوكيل; 70 photoreal scenes c0–k7 (bars trimmed / 12 regenerated, no holy figure; distant tiny armies only); Kling clips d3 (footprints down the hill), d6 (cavalry round the hill), k6 (Uhud golden hour) — Atlas ≈ $1.44, balance was $20.86; Maududi + Sahih Intl cards all verified word for word; 10 chapter sound beds; total 11:13. Thumbnail 'پہاڑی خالی کیوں؟ / KHALI KYUN?'; UPLOAD.md title 'Jang e Uhud Ka Waqia Full Movie: 50 Teer Andaz | Urdu/Hindi' (98). Full render running (segmented, --resume): long/09-uhud-ur/renders/uhud-ur-raw.mp4 → mix.py 12 → crf 27 → frames check → send for approval → schedule Sun 20 Dec 19:00 (add Badr UR link to the description after 13 Dec; EN + HI subtitles after it is live).
- 10 Dec: Uhud UR FINAL render 11:13 → mix 12 dB (bed 12 dB under voice, -14.4 LUFS) → 2-pass 950k (97.4 MB) long/09-uhud-ur/09-uhud-ur.mp4; frames checked (captions, 17 verse + 9 hadith cards, end card); chapters in UPLOAD.md. Sent for approval; on OK schedule Sun 20 Dec 19:00 (custom thumbnail, AI box, EDUCATION, ur).
- 10 Dec 18:41: Uhud UR film SCHEDULED Metricool 462426916 (Sun 20 Dec 19:00, custom thumbnail, AI box, EDUCATION); add Badr UR link after 13 Dec. User: 'most watch hours came from Anbiya Qissay (Qasas ul Anbiya UR compilation OhCW2RUwDHE); watch YouTube analytics'. YT_FULL token lacks yt-analytics.readonly → device login code sent to user.
- 10 Dec: watch-time analysis (data/stats/watchtime-2026-12-10.md): Qasas UR compilation = top organic watch-time source (~7–8 h/day, suggested traffic, PK+IN); EN long-form weak. CLAUDE.md rule 28 now includes long-form watch minutes in every watch/review. Recs sent (Urdu compilations, link Qasas everywhere, fix the 4-min drop, drop EN Uhud). Permanent token needs yt-analytics.readonly (steps sent).
- 10 Dec: user says the permanent token was re-made (with yt-analytics.readonly?). NEXT SESSION FIRST: run one report via tools/yt_analytics.py with ~/.config/haq/yt_token.json absent (permanent YT_FULL token) to confirm; if 'insufficient scopes', ask the user to redo the OAuth Playground steps with both scopes. Pending user answer: Ghazwat UR compilation, Qasas link in Badr UR desc + UR end screens, compilation opening fix (4-min drop), drop EN Uhud.
- 10 Dec (user, Studio): Qasas ul Anbiya UR compilation TODAY 116 views, 21 watch hours (~10.9 min/view; up from ~8.6 h on day 1). At this pace alone ≈ 630 h/month → 4,000 h in ~6 months (YPP: 16 h as of 30 Nov).
- 10 Dec (user: 'go ahead with all four'): (1) Ghazwat UR compilation Badr+Uhud 22:12 uploaded PRIVATE -xyc_1-1Xfg (cat 27, ur, AI true, thumbnail بدر|اُحُد · JEET YA SABAQ?, title 98; meta long/10-ghazwat-ur/meta.json); 21 Dec: fill BADR_UR_LINK/UHUD_UR_LINK in its description, ask user to publish (suggest Tue 22 Dec 20:00). (2) Badr UR Metricool post now 462439961, first line = Qasas link; end-screen checklist sent to user for Urdu films. (3) Qasas Vol. 2 plan in channel-plan.md (Nuh 27 Dec, Yunus 3 Jan, Adam 10 Jan, Dawud 17 Jan, Ayyub 24 Jan, compilation ~27 Jan). (4) EN Uhud dropped. Note: www.googleapis.com gets a proxy-injected API key → private videos invisible there; use youtube.googleapis.com with the owner token.
- 10 Dec (user): ONE English film a week continues for the UK audience (Sat 19:00, English twin of the Urdu film, same pictures). EN Uhud RESTORED for Sat 19 Dec (script.md = EN master; reuse long/09-uhud-ur scenes + Kling clips; Adam Dark). Data: GB 3rd country by views (1,159, Shorts) but EN films only ~14 organic views 21 Nov–10 Dec. CLAUDE.md rule 6 + channel-plan updated.
- 10 Dec (user 'Yes start English Uhud'): long/09-uhud = EN twin of 09-uhud-ur (same scenes.json, gen pictures, Kling clips a0/d3/d6/k6, line-for-line with lines-ur.json → lines-en.json). Adam Dark, Badr EN settings. spec.json: English chapter titles, hadith cards in English (meaning), Quran cards en only, title card "Uhud", end sub "True stories from the Quran and Sunnah". ch00–01 voiced, STT 99 % / 94 % (only number/spelling forms). Preview long/09-uhud/uhud-en-preview.mp4 (2:27, -14.3 LUFS, bed 12 dB under, crf 21, frames clean) sent for approval (rule 16) before voicing ch 2–10. Thumbnail thumbnail/thumbnail-en.jpg ("WHY EMPTY? / 50 ARCHERS"). UPLOAD.md drafted; title rec "Battle of Uhud Full Movie: Why 70 Muslims Fell After Winning" (98) vs "Battle of Uhud (3 AH) Full Movie: The Order They Broke" (100). Slot Sat 19 Dec 19:00.
- 10 Dec (user approved the EN Uhud preview + title 'Battle of Uhud Full Movie: Why 70 Muslims Fell After Winning'): ch 2–10 voiced (Adam Dark), STT 96–100 % (only spelling/number forms; حسبنا الله ونعم الوكيل heard right). Built 11 chapters (chapters.txt, ~12:07). Full render + mix 12 + 2-pass 950k running → 09-uhud.mp4, then frame check and send for approval.
- 10 Dec: EN Uhud final long/09-uhud/09-uhud.mp4 (12:07, -14.5 LUFS, bed 12 dB under, 2-pass 870k = 94.8 MB; 950k was 102 MB). Frames every 40 s + end card clean. Sent for approval; on OK → Metricool Sat 19 Dec 19:00 with thumbnail-en.jpg + UPLOAD.md text.
- 10 Dec (user 'Schedule'): EN Uhud scheduled in Metricool 462604315 (uuid -7977821124936119458), Sat 19 Dec 19:00 PKT, title 'Battle of Uhud Full Movie: Why 70 Muslims Fell After Winning', custom thumbnail, AI box, EDUCATION, first comment. TODO after Badr EN goes live (Sat 12 Dec): add the Badr EN link to the front of this post's description (updateScheduledPost: youtube only, no twitterData/instagramData). Playlist after it goes live.
- 10 Dec: 84–89 sent for approval. 86 ending fixed 'this Sunday' → 'tonight' (EN Uhud film now Sat 19:00, same day; respeak_last_short.py + rebuild, 43.5 s, -14.3). Proposed retitles (pair 84 with thumb-length penalty = 100 without, like 80–83): 84 'Who Enters Jannah Without Account? (Bukhari 5705) 🌅' · 85 'Will Animals Be Judged? (Sahih Muslim 2582) 🐑' · 86 'Battle of Uhud: 50 Archers, 1 Order (Bukhari 3039) 🏹' · 87 'Umm Salamah's (RA) Dua for Loss (Sahih Muslim 918) 🤍' · 88 'Rabbana Atina Fid Dunya Hasanah (Bukhari 6389) 🤲' · 89 'Your Reward After You Die (Sahih Muslim 1631) ⏳'. After EN Uhud goes live: add its link to 86's description (approved change).
- 10 Dec 20:50 (this session): next-week plan request — already done by the other session (Shorts 76–89 built; 76–83 scheduled Mon 14–Thu 17; 84–89 built, awaiting approval/scheduling; Uhud EN Sat 19 + UR Sun 20 scheduled). Daily follow-up: Grave V_q9wmG4sbo → csh, Cow vNMsPBLJ3L0 → hsh; my script wrongly added the private Ghazwat compilation -xyc_1-1Xfg to csh → removed at once. Subs 275.
- 10 Dec (user 'Approve' = 84–89 + new titles): scheduled in Metricool: 84 Fri 18 10:00 → 462732190 · 85 Fri 18 16:00 → 462732498 · 86 Sat 19 10:00 → 462732678 (desc: EN Uhud tonight 19:00, UR Sunday) · 87 Sat 19 16:00 → 462742711 · 88 Sun 20 10:00 → 462743211 · 89 Sun 20 16:00 → 462743338. Cover 1000 ms, AI box, EDUCATION, first comments. Week 14–20 Dec fully scheduled (Shorts 76–89 + Uhud EN Sat + UR Sun).
- 10 Dec (user: "Don't start, will start after analytics"): HOLD all new production (Qasas Vol 2 / Nuh film, next week's Shorts) until the analytics review of the Uhud week. Next session: do NOT build anything new; only the scheduled follow-ups (Badr EN link into EN Uhud desc after 12 Dec, 21 Dec Ghazwat reminder, playlists, daily watch). Then run the analytics review and wait for the user's go.
- 11 Dec (Fri) weekly summary sent: subs 276 (239 on 4 Dec → +37/week; +1 today). Watch time (Analytics to 8 Dec): Qasas UR compilation 13.3 h/120 views (14 % avg), Isa UR film 5.0 h (25 %); channel 156 → 812 min/day after the Urdu long-form launches. Recs: (1) Urdu long-form = watch-hour engine (Vol 2 after the Uhud-week review, user's HOLD respected); (2) comfort/unseen in both slots from 14 Dec (done); (3) fix the compilation's early drop (retention chart needed). Asked for Studio screenshots.
- 11 Dec (user asked 'today analysis'): last 24 h views +1,073 (67,737 → 68,810), subs 276 (+1). Top: Grave V_q9wmG4sbo +258 (537, 9.3 % likes), Cow +95 (346), She-Camel (new) 57, Last Man +41 (932), Qasas UR +18 only (202 total; was ~116/day on launch). Analytics (lags to 8 Dec): watch min/day 156 → 239 → 396 → 812 (7 Dec) → 475 (8 Dec); Qasas UR 799 min / 120 views 7–8 Dec (13.5 % avg viewed). Flag: Qasas suggested traffic fading → Badr UR (13 Dec) + Uhud UR (20 Dec) + Ghazwat compilation are the next watch-hour pushes; retention chart of Qasas still wanted.
- 11 Dec: Qasas UR retention chart (user screenshot, lifetime): 130 engaged views, 22.7 h, AVD 9:21 (14.2 %). 52 % at 0:30 (YouTube: typical), steep fall to ~22 % by ~3–4 min, small bump ~4 min, then flat 13–15 % for the whole hour (those who pass minute 4 stay). Cause: the compilation opens with the old-format Ibrahim film, whose cold open answers its own question by 0:18 ('O fire, be coolness…') and has no teaser/big question. RECOMMENDATION (for Vol 2 compilation, no build while on HOLD): a new 60–90 s compilation cold open (rule-17 teaser: one moment + one line per prophet, no answers, one big question), then open with the strongest film; YouTube can't swap the video file of the live Qasas, so leave it.
- 11 Dec 20:49 follow-up: Thamud F0nGIPZMe_s → psh, Market of Jannah NYuSNCFDB10 → csh (private videos now skipped by the script). Checklist sent.
