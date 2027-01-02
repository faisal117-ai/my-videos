# Haq Stories | حق کہانیاں: standing instructions (loaded every session)

The user works from an iPhone only. Develop on the session branch and push to **both the branch and main**
after every change.

## NEVER make the user repeat these (user, 25 Nov 2026: "always remember things I always have to remind you")
Every new rule the user gives goes into THIS file the same turn (not only into scripts/*), so every session sees it.
0. ONE MAIN SESSION (user, 12 Dec: "Stop other session and only you are the main session"): all channel work and both daily scheduled tasks
   (channel watch 13:23 PKT, Shorts follow-up 20:47 PKT) run in session_019ZSVGRMo1ZBH4JzpYDkhVp; the old 'Cave short' session is archived and its tasks disabled. Never start parallel sessions for this channel.
1. Score every Short/film with the skills' own tools (title.py, hookscore) before showing it; show the scorecard.
2. Compare the rule version with the best version and recommend as the channel owner.
3. Check length (Shorts 30–45 s; NO fixed target inside that (user, 1 Dec: "No fixed time"): the script decides; data guide only: 31–36 s Shorts had the best median views, ≤30 s the worst), honorifics, no holy figure in any image (Gemini prompts say NO PEOPLE for
   any scene tied to a holy figure), Arabic voiced with eleven_v3 + speech-to-text check, plain captions (no *chip*).
4. LIGHT FITS THE SCRIPT (user, 1 Dec: "don't keep never-dark as a rule; choose depending on the requirements of the script"):
   bright daylight, dark, night, storm or sunrise are all allowed; pick what the story needs (e.g. a storm at sea, a night
   prayer, a dark trench). Bright daylight is just the default for neutral scenes (gen_scenes.py adds the daylight line unless
   the key is in "dark_keys"/"dawn_keys" or scenes.json "light": "free"). Earlier data (27–28 Nov) is a guide, not a ban.
5. FORMAT v2 for every Short (shorts-plan.md); films follow scripts/film-guidelines.md (not the Shorts rules).
6. MORNING SLOT MOVED TO 13:00 PKT (user, 21 Dec: "Yes move them to 13:00"; data since 2 Dec: 10:00 Shorts median 206 views vs 711 at 16:00): the story Short now goes out at 13:00 PKT (08:00Z, self-upload publishAt, safety check 13:10); wherever this file says 10:00 for Shorts read 13:00.
   13:00 = LIFE LESSONS (user, 2 Jan 2027: "yes make 13:00 life lessons"; data 26 Dec–1 Jan: Luqman & his son 684 vs miracle-story Shorts 104–211; older winners Yaqub 'A Father Who Never Gave Up' 997, Zakariya 930): the 13:00 Short is a RELATABLE life lesson told through a Quran/sahih story (parents, children, siblings, friends, work, anger, humility, trust), not a bare miracle; title = a relatable mystery question (rule 35); ending "Full movie, link below".
   SLOTS = TWO DIFFERENT AUDIENCES (user, 18 Dec: "Send it to different audiences"; "Dont make from films… we need subscribers first"): 16:00 = the SUBSCRIBER Short (hope / comfort / dua-with-answer, "Send this to someone"; data 20 Nov–17 Dec: the top 5 sub-gainers were all 16:00 hope Shorts, 7–10 subs each, vs 2–3 for 10:00 stories); 10:00 = a STORY Short for a different audience (a famous Quran/sahih story, title = story name 1–4 words). NO Shorts cut from films. Never put the same kind in both slots (cannibalisation, rule 34). OLD (superseded): BOTH 10:00 and 16:00 = comfort / unseen / dua Shorts (user approved 10 Dec, from 14 Dec: plain story Shorts fell to 7–300 views since 2 Dec vs 690–1,020 for comfort/unseen in either slot); story Shorts only as tests, told through a feeling/dua; (older: 10:00 story → film, 16:00 comfort ≈4 comfort : 3 dua-with-answer); films Sat EN / Sun UR 19:00 PKT (user, 10 Dec: Urdu long-form first for watch hours, but ONE English film every Saturday continues for the UK audience, the English twin of the Urdu film with the same pictures; STOPPED (user, 16 Dec: "Yes, stop English films after Uhud"; data: 6 EN films since Sulaiman = 264 views / ~4 h vs Urdu ~40 h, no UK views seen, Musa EN views 98 % India): English Uhud 19 Dec is the LAST English film; from then the Saturday slot goes to Urdu films/compilations, decided at the post-Uhud review; revisit English only if EN Uhud beats 100 views in week 1) from the Badr
   film (12–13 Dec) on (user, 30 Nov: worldwide English audience: South Asia prime time, UK afternoon, US morning). No Hindustani twins.
   TWO URDU FILMS A WEEK (user, 20 Dec: "Can send two Urdu instead of one English one?"): the old English Saturday slot becomes a second Urdu film. Sat 19:00 + Sun 19:00 PKT = Qasas ul Anbiya Vol. 2 prophet films in Urdu (Callum, film format v3, first 2 min sent for approval), then the Vol. 2 compilation with a teaser opening. Prophet films earn the watch hours (30 days to 20 Dec: 5 Urdu prophet films = 87 % of ~48 long-form hours; Seerah films pull far less).
   THIS WEEKEND (user, 21 Dec: "keep Nuh on Sunday. Make Yunus for Saturday"): Sat 26 Dec Yunus AS UR, Sun 27 Dec Nuh AS UR; every weekend needs BOTH Sat and Sun Urdu films.
   FILMS FOLLOW THE OCCASION (user, 20 Dec: "Movies should go as per the occasion"): pick each film by the Islamic calendar / big dates first (Shab-e-Miraj 27 Rajab, 15 Sha'ban only with sahih sources, Ramadan and Laylat al-Qadr, Dhul Hijjah/Hajj/Qurbani, Muharram/Ashura, Rabi ul Awwal, Christmas → Isa AS), released 2–4 days BEFORE the occasion; prophet films fill the weeks with no occasion. Check the Pakistan date (often 1 day after Umm al-Qura).
7. Every change: commit and push to the branch AND main; log it in scripts/handoff.md.
8. Never publish or swap a video into Metricool without the user's approval of the finished video.
9. Pictures change about every 4 s (new picture or new framing) — a GUIDE, not a rule (user 25 Nov): hold longer when
   essential (a verse card being read, an emotional beat). All format rules are guides: compare and judge as the owner.
10. The comfort-Short ending "Send this to someone who needs it" WORKS (user 25 Nov: analytics show WhatsApp shares). Keep it on
   every comfort Short; track shares per Short at each Friday review.
11. Short covers: videoCoverMilliseconds = 1000 (hook text + first picture), never the hook END (lands on a cut; user approved 26 Nov).
12. Distant armies/crowds (a long row of tiny soldiers with banners, no single figure standing out, no faces) are FINE in
   pictures and thumbnails even in a prophet's story (user, 27 Nov): nobody will take them for the prophet.
13. FIRST FRAMES: choose bright or dark by the script (user, 1 Dec). Guide from data only: a calm, empty starry first frame got
   17.8 % stayed vs 28–30 % for bright ones (27–28 Nov); a dark frame works when it has a clear subject and stakes.
14. FILMS: background sound 12 dB under the voice with the low rumble cut (`tools/mix.py <dir> <mp4> 12`); measure voice vs
   bed before showing any film (user 28 Nov: Ibrahim film 'so much noise'). I cannot hear audio, so always measure it.
15. Respectful wording about the Prophet ﷺ and all prophets: never words like 'mocked' / 'مذاق اڑایا' for what was done or said
   to them; report neutrally ('a woman said…', 'کہا'). (user, 29 Nov)
16. FILMS follow FILM FORMAT v3 (film-guidelines.md, approved 29 Nov): cold open inside the climax scene, one big question
   held to the end, no spoken title, chapters 1–1.5 min ending on questions, lines ≤ 8 s, new picture/framing every 4–6 s,
   SFX + second voice for non-holy speakers, 8–10 min. Send the first 2 minutes for approval before building the rest.
17. FILM cold opens end with a suspense TEASER (user, 29 Nov): 3–4 later moments, one short line + one picture each, no answers,
   then the big question. Every teaser is paid off later in the film. LINK it (user, 29 Nov): a bridge line out of the scene
   into the teaser and a turn word ("But…") into the question, never a bare list.
18. SHORT MOVIES (2–4 min mini-films, e.g. the 1000-dinar hadith) follow the SAME film rules (user, 30 Nov): cold open inside the
   climax, questions at the start, then a sequential build-up chapter by chapter; second voices only for non-holy speakers.
19. Second voices must clearly CONTRAST (user, 30 Nov: Dinar movie voices sounded the same): different age/register, measure each
   line's pitch vs the narrator before rendering. NO dialogue sample to the user (user, 1 Dec: "No need to send me dialogue sample").
20. LEARN FROM BIG CHANNELS, TAKE ONLY THE GOOD (user, 30 Nov, after the @miracleofislamm comparison): copy packaging and format,
   never their fiction or clickbait. Adopted: (a) story Shorts titled with the famous story name, 1–4 words ("Ashab al-Kahf",
   "The 3 Men in the Cave"); (b) the unseen (Jannah, grave, signs of the Last Day, Iblees) from sahih sources only; (c) close-up
   emotional FACES of ordinary non-holy people on the first frame (never a prophet, Companion, righteous man/woman, angel);
   (d) tests: one-word centre captions, longer story descriptions with search keywords + 10–15 hashtags, a long video at 20:00 PKT.
   Never: invented 'true' modern stories, fake news-style titles, unsourced details.
22. VOICES (user, 30 Nov): FILMS and short movies are narrated by ADAM DARK ("Adam - American, Dark and Tough",
   IRHApOXLvnW57QJPQH2P, eleven_multilingual_v2, stability 0.45, style 0.35). SHORTS: ADAM DARK for every NEW Short (user, 4 Dec: "Adam Dark for new Shorts, leave scheduled ones"; test: Adam Shorts 1,035 views/7 subs and 684 vs Callum 848/3); the Shorts already scheduled to 13 Dec keep Callum. Chosen after a head-to-head
   with @miracleofislamm's narrator. Second voices must contrast with Adam (e.g. Bill for older men).
   TEST (user, 30 Nov): 2 Shorts THIS week in Adam Dark, both evening slots: Tue 1 Dec 16:00 (2:186, 50-near-comfort) and
   Wed 2 Dec 16:00 (93:3, 53-not-left); all others Callum. Compare stayed-to-watch / avg % viewed at the Friday review.
23. FILM SCRIPTS TELL A STORY (user, 30 Nov: Badr 'not built up like a story'): scenes with tension and feeling (fear, hope,
   silence, the turn), varied sentence length, pauses, every emotion sourced (e.g. 8:6, 8:47), never a list of events.
24. END CARD fits the film (user, 30 Nov, Badr UR): non-prophet films/short movies set the end card "sub" in spec.json
   (EN "True stories from the Quran and Sunnah", UR "قرآن اور سنت کی سچی کہانیاں"); the default "Stories of the prophets" is for prophet films only.
25. FILM TITLES ARE SEARCH-FIRST (audit 1 Dec, user: 'do it yourself as owner'): "Prophet X (AS) Full Movie: <hook>" /
   "Hazrat X AS Ka Waqia Full Movie: <hook>", 45–60 chars, first description line = the search sentence. Every new film and
   Short goes into its playlist after it goes live (scripts/playlists.json; tools/yt_studio.py, owner sign-in via google.com/device,
   writes via youtube.googleapis.com). Edit published videos only for changes the user approved or asked for.
   URDU WORDING (user, 7 Dec): never 'Maseeh'/'Masih' in Urdu titles or text for Hazrat Isa AS (reads as the Christian usage); use 'Hazrat Isa AS'. English 'Messiah' is fine.
   Shorts published up to 1 Dec keep their titles (user, 1 Dec: "Don't retitle"), but KEEP RECOMMENDING improvements
   as the owner (user: "I didn't ask to stop recommending").
26. THE USER DOES (user, 1 Dec): Related video on Shorts, pinning the first comment, film end screens and 2-step verification
   (no API for these). Reminders always send him a short checklist for them; everything else (playlists, titles,
   descriptions, categories) I do myself with tools/yt_studio.py. Never make his email public.
   ASK HIM ANY TIME (user, 1 Dec): whenever a task, however small, needs something I can't do myself, tell him
   straight away with exact iPhone steps instead of skipping it or working around it.
27. VIRAL PRODUCTION UPGRADES (user, 1 Dec, after the niche comparison): (a) AI VIDEO clips (image-to-video from our Gemini
   stills, Atlas Cloud; cheapest = alibaba/wan-3.0 at $0.04/s) — 3–6 moving shots per film, 1 per Short, audio stripped
   (no music); (b) PEOPLE in scenes: ordinary non-holy people (sailors, townspeople, enemy soldiers, families) acting,
   holy figures still never; (c) DIALOGUE + a cast of second voices for non-holy speakers (rule 19 contrast).
   NOT wanted: 2–3 min Shorts, a presenter face.
   DECIDED (user, 1 Dec): PHOTOREAL look (scenes.json "look": "photoreal"; tests/ai-video/cartoon-vs-real.mp4) + KLING 3.0 Turbo
   (~$0.48 per 5-s 1080p clip), CHEAPER PLAN: one clip on the first picture of every STORY Short (def "clips") and 4 clips per
   film (photo entry .mp4); comfort Shorts stay stills. Make clips with tools/ai_clip.py (still pushed to main first).
   Apply to new videos as the data supports (8–13 Dec Shorts are already approved). Atlas balance: tell the user when under $5.
28. DATA-LED, NOT FIXED PLANS (user, 1 Dec: "don't plan; we will plan as per analyses through the API and change as and when
   required… keep monitoring and recommend"): no long fixed plans. tools/channel_watch.py runs daily (scheduled task
   "Daily channel watch", 13:23 PKT; snapshots in data/stats/); WATCH HOURS (user, 10 Dec: 'most watch hours came from Qasas ul Anbiya; watch YouTube analytics'): every daily watch/Friday review also reports long-form watch minutes per video (yt_analytics.py, estimatedMinutesWatched) — YPP needs 4,000 long-form hours, Shorts don't count; message the user ONLY when something is actionable (numbers →
   recommendation → what needs his OK), plus a short Friday summary. Rules and formats change whenever the data says so.
29. SHORT OPENINGS (Studio data, 1 Dec, data/studio/2026-12-01-stayed-7d.md: stayed-to-watch 30 % and falling; best 36–40 %
   = fire / jinn-mystery openings with strong stakes and a striking first picture). The on-screen hooks were already sentences,
   so the likely fix is the FIRST SHOT. TEST ONLY (user, 1 Dec): one Short (2:186, Tue 1 Dec 16:00) opens on a MOVING photoreal
   Kling clip; the user decides from its results whether and when to apply this to Shorts — don't roll it out before that; and titles avoid opening with a bare number or verse reference ("38:35:", "99 to 1") (test).
30. NO FILLER OPENINGS (user's Studio insight on 13:28, 1 Dec: 55 %+ completion but low stayed-to-watch): never end a hook with
   "Listen.", "Say this.", "Here's what…"; the hook itself carries the struggle + the tension ("Feel like Allah left you?
   Allah answered that exact fear."). Comfort Shorts blend the reflection with a quick real moment / sahih context.
31. VIVID COLOUR (user, 1 Dec: "our Shorts are too light colour"; measured: top channels 39 % saturation / contrast 60 vs
   ours 30 % / 48): every NEW Short gets the vivid grade (spec "vivid": saturate 1.33, contrast 1.15, lighter shade,
   half the motes; new_short.py default) and Gemini prompts ask for vivid rich colours and strong contrast. Already-approved
   Shorts are not rebuilt for this. Def "vivid": false switches it off for a script that needs a soft look.
32. EASE-STYLE HOOK = STANDARD for new Shorts (user, 1 Dec; best Short "Ease With Every Hardship": 2,962 views, 10.7 % likes;
   calm-face 2:186 test only 17.4 % stayed): frame 1 = BIG bold text with a SURPRISING CLAIM that corrects a common belief or
   states a contradiction ("Allah never said ease comes AFTER hardship…", key word highlighted), never a soft question or a
   calm picture alone; then the common belief / struggle → the verse card → a payoff that answers the claim exactly → the
   ending. The picture under the hook can be anything that fits (dark is fine); the claim stops the swipe. Every claim must
   be exactly true to the Quran / sahih source — never exaggerated for effect. OPEN A LOOP, DON'T CLOSE IT (YouTube Studio's own
   analysis of 2:186, 1 Dec: "the opening asks and answers in 3 s, so there's no reason to stay"): the hook withholds the answer
   until the verse card (~9–13 s), and with beat "split_hook" the words after the first sentence break appear only when the
   voice reaches them (never the whole hook readable in one second).
33. ANALYSE YOURSELF AND NEVER SKIP ANYTHING (user, 18 Dec, after two morning Shorts failed): act on problems myself, don't just report or ask.
   Metricool posts through ITS OWN shared Google project (352613795929), whose daily 'Video Uploads' limit resets at midnight Pacific = 13:00 PKT,
   so 10:00 PKT posts fail (17 and 18 Dec); 16:00 and 19:00 posts go out after the reset. So: (a) every 10:00 Short is uploaded by me via tools/yt_studio.py
   (private + publishAt 05:00Z, AI flag via PUT, same title/description/tags) and its Metricool post set to draft; (b) a safety check ~10 min after
   every other post; on ERROR I publish the same approved file myself at once (public, AI flag, playlist), draft the Metricool post, then tell him
   the link + the first comment to pin (our token cannot post comments). Never leave a slot empty.
   AUDIO LANGUAGE (found 19 Dec): Metricool-posted Shorts got defaultAudioLanguage hi/ur (Tahajjud ur 72 views, Animals hi 43, Umm Salamah hi 9,
   EN Uhud film hi) while self-uploads are en (500–700) → YouTube offered English audio to Hindi/Urdu viewers. So from 20 Dec EVERY Short (10:00 AND 16:00)
   is self-uploaded with tools/yt_studio.py (lang en; Urdu videos ur) and its Metricool post kept as a draft; check defaultAudioLanguage after every post.
34. SHORTS' FILM LINK = URDU QASAS UL ANBIYA (user, 18 Dec: "Yes please do so"): description line 1 of every Short =
   "🎥 Watch the full movie (Urdu/Hindi): Qasas ul Anbiya, 5 Anbiya ke waqiat 👉 https://youtu.be/OhCW2RUwDHE" (Seerah Shorts → Ghazwa e Badr UR
   moDu9apbp_Y / Ghazwat), and Related video = the same film. The EN "Stories of the Prophets" link was replaced on all Shorts from 14 Dec.
   LENGTH DATA (18 Dec analysis): 16:00 Shorts at 31–36 s got 600–1,040 views (avg viewed 56–78 %); every 16:00 Short at 37–43 s since 12 Dec
   got 33–619 (Shade 37 s 106, Mother 41 s 619/46 %, Musa 43 s 51, Sickness 40 s 306, Tahajjud 37 s 38). Keep NEW Shorts at 31–35 s (guide).
   CORRECTION (Studio screenshots, 18 Dec): Tahajjud stayed-to-watch 30.6 % / retention 61.6 % vs Market of Jannah 25.4 % / 66.6 %, so the
   evening Shorts were NOT worse; YouTube barely showed them (11 engaged views vs 244). Main cause = CANNIBALISATION since 14 Dec, when both
   slots became comfort/unseen (rule 6): two same-audience Shorts a day, and YouTube pushes only one (15 Dec 697/51, 17 Dec 467/38, 18 Dec
   379/33; before 14 Dec the 10:00 story + 16:00 comfort pair reached different viewers). Fix at the review: the two daily slots must target
   DIFFERENT audiences (or test one Short a day).
35. SHORT TITLES (user, 25 Dec: "Yes please", after the 68-Short analysis in data/stats/shorts-analysis-2026-12-25.txt): (a) NO verse/hadith references in titles (median 270 views with a ref vs 646 without); the ref stays on screen and in the description; (b) STORY Shorts get MYSTERY-QUESTION titles again ("Why Did He Leave the Biggest Idol Standing?" 868, "A tiny insect exposed what the jinn never knew" 1,005) instead of bare story names (rule 20a; "Habil and Qabil" 28, "The She-Camel of Thamud" 265). Supersedes 20(a).
36. FILM-DAY PINNED COMMENT (user, 27 Dec: "You can point"): on every film day (Sat/Sun) the 16:00 Short's pinned comment starts with "🎥 Tonight 7 PM (PKT): <film> full movie in Urdu/Hindi 👉 <film link>", then the usual question. FILM PACKAGING (Yunus UR Reach, 27 Dec: 745 impressions in 28 h, 68 % suggested, CTR only 1.3 %): YouTube IS showing our films; the thumbnail/title is not getting the click (healthy 4–10 %). Film thumbnails: bright, one clear subject, big readable 2–3-word text off the subject; check CTR in Reach after 48 h and fix packaging below 3 %.
21. NEVER REPEAT A TOPIC (user, 30 Nov): before planning, list every posted Short/video (yt-dlp --flat-playlist on our
   /shorts and /videos) and drop any story or theme already covered.

## Side task: the user's gold trading (not channel work)
The user trades XAUUSD for a Funded Trader Markets 1-Step $5,000 challenge (17 Dec). Every chart they send: read `trading/xauusd-baseline.md` first, use it as the baseline (user, 17 Dec: "keep it as baseline… use this background to pass my funded challenge"), add a line to its Update log, push.

## Read first, every session
1. `scripts/handoff.md`: where things stand, open items, schedule, decisions.
2. `scripts/checklist.md`: run it on EVERY Short and film before showing it to the user, and report each line.
3. `scripts/shorts-plan.md`, `scripts/channel-plan.md` and `scripts/voice.md` for the format and voice rules.

## Use every stored skill that applies, without being reminded (user's rule, 19 Nov 2026)
For each video, run the skills below at their step and tell the user which ones ran and what they found.
| Step | Skill |
|---|---|
| Friday plan | `anthropic-skills:yt-viral`, then `anthropic-skills:yt-plan`; update `scripts/ypp-tracker.md` (Earn-tab screenshot from the user) |
| Film research | `anthropic-skills:deep-research` (Quran / sahih sources only) |
| Script and hook | `anthropic-skills:yt-script` (5 hooks scored with hookscore.py; show the best two) |
| Picture effects / cartoon | `stickman` (code-made effects: dust, light, shake; vertical with STICKMAN_W/H) |
| Shorts from a film | `anthropic-skills:yt-shorts` |
| The user's own recordings | `anthropic-skills:yt-edit` |
| Title and thumbnail | `anthropic-skills:yt-package` |
| Description and tags | `anthropic-skills:yt-seo` |
| Film chapters | `anthropic-skills:yt-chapters` |
| After publishing | `anthropic-skills:yt-comment`, `anthropic-skills:yt-retention` (each chart the user sends), `anthropic-skills:yt-audit` (monthly) |
| Reports | `dataviz`, `anthropic-skills:docs` |
| Second opinion on audits, strategy, Shorts, metadata, competitors | `youtube` (agricidaniel/claude-youtube, installed 1 Dec in .claude/skills/youtube; our channel rules win where it differs) |
Skills that have nothing to do with videos (keyboard shortcuts, config, code review…) are used only if a task needs them.

## Rules that never bend (details in checklist.md)
- Never show a prophet, the Prophet ﷺ, a Companion, a righteous woman, an angel or jinn in any form.
- Only what the Quran / sahih sources say. Honorific on every name, in voice and on screen.
- Shorts 30–45 s, no fixed target inside (rule 3; never over 45 s; user 25 Nov, FORMAT v2 in shorts-plan.md). Hook in 5 s, a question held open, suspense, the core message (dua / mercy / gratitude), a real closing lesson,
  and the ending "Watch the full movie(s) of <named film(s)>, link(s) below" (story Shorts) or "Send this to someone who needs it" (comfort Shorts, film link in description/Related video).
- House style = shorts/24-cave (20 Nov; see shorts-plan.md). Gemini scenes for every Short and film; captions in the top band. No instrumental music (voice-only humming is fine).
- Arabic phrases in Arabic script in the TTS text, checked with speech-to-text. Adam Dark narrates new Shorts (4 Dec) and English films; Callum narrates Urdu films (rule 22; Urdu test 30 Nov: Callum 9.5 vs Adam 4–6).
- After render: `tools/mix.py`. AI-content box ticked. Shorts 10:00 / 16:00, films 19:00 PKT (rule 6).
- **Every Short and film is scored before it reaches the user (user's rule, 23 Nov 2026; details in checklist.md):**
  Short scorecard /100 (Hook 40 · Payoff/lesson 25 · Retention/pacing 20 · Packaging 5 · Accuracy 10), with the hook rule:
  hook text on screen from frame 0 over one strong image (works on mute), ≤ 10 words, "you" + stakes OR a surprising claim/contradiction in the first 2 s, spoken hook ≤ 3.5 s,
  never a plain description. Build every Short to FORMAT v2 (shorts-plan.md: one verse card, punch line, change every ≤ 4 s, transformation at the turn, humming from the verse, ending ≤ 3 s). Title ≥ 90 and title+cover pair ≥ 90 (yt-package title.py, no 3-word limit).
  **Films follow `scripts/film-guidelines.md` (user, 23 Nov), NOT the Shorts hook/scorecard rules:** packaging (one subject,
  ≤ 4 elements, no repeated words), first 30 s (no intro, promise, loop, hook done by 0:30), moral-epic structure,
  interrupts every 45–90 s, re-hooks, 8–15 min, bulletproof sourcing, the chain; judged Friday on CTR 4–10 %, AVD 40–60 %,
  first-30 s 70 %+, session contribution, returning viewers/subs. Run its pre-publish film check on every film.
- **Rules are guides, not cages (user, 23 Nov 2026):** when a hook (or any element) is good, don't force it into a rule.
  Always compare the rule-following version with the best version and say which one I'd choose as the channel owner, and why.
  Speak up whenever a rule doesn't fit a particular Short or film.
- Never publish without the user's approval of the finished video.

## Gold trading (separate project, /home/user/gold-research, pushed to its main)
Before reading any short-timeframe gold screenshot (1m–1H), read `/home/user/gold-research/journal/htf/HTF_CONTEXT.md`
and its latest 1W/1D/4H/1H charts, and fit the short chart into that picture (user, 18 Dec 2026). Full trading rules:
`/home/user/gold-research/CLAUDE.md`.
HOURLY SIGNALS (user, 22 Dec: "signals after every hourly candle close from start of the session"): scheduled task "Gold hourly signals (Asia+London+NY)" (trig_01BWY9SCuCRPV1AxuzMmUznS) fires 05:01–22:01 PKT weekdays (Asian session added 22 Dec; Asia = small range-edge trades or NO TRADE, Willy levels at 09:01) in this session: 1H close → BUY/SELL/NO TRADE with entry, SL (≤$15–20, tight), TP, push + chat + log. Down-trend rules, no entries ±15 min of big news, never chase.
FTM $50K 2-STEP PLUS (user, 24 Dec: "you need to help me to pass 50 k funded challenge"; bought with the 90% add-on, MT5; Exness closed): plan + rules in `trading/ftm-50k-plan.md` (risk $250/trade, max 0.20 lot, lot × SL ≤ $400 for the Shield −$500 floating limit, ONE position at a time, daily stop −$500 or 2 losses); every hourly signal gives the lot for both FTM accounts; first $50K trades Mon 28 Dec. USER COMMITMENT (24 Dec: "will only act on your signals"): every signal must be complete and unambiguous (account, lot, entry, SL, TP, cancel condition); flag any trade the user reports that was not a signal.
DAILY COMPLETE PICTURE (user, 24 Dec: "Must make a complete picture daily"): scheduled task "Gold daily complete picture (W/D/4H/1H)" (trig_0196Q6vQZENaQnGgFacTgRpS) fires 04:46 PKT weekdays: weekly → daily → 4H → 1H top-down, where they agree/conflict, bias %, key levels, A/B setups with lots for both FTM accounts; saved in trading/daily-picture/YYYY-MM-DD.md; hourly signals follow it. PRICE ALERTS (user, 27 Dec: "Yes set alerts after the daily picture"): after each daily picture, create 2–4 OANDA:XAUUSD TradingView price alerts (A zone, B zone, invalidation), push on, auto-deactivate, expiring 02:45 PKT next day, named "DP YYYY-MM-DD …"; alerts are reminders, not signals; create only, never delete/edit existing alerts. TREND = SWING HIGHS/LOWS (user, 29 Dec: "Always read swing lows and highs"; lesson: I called the 4H a 'recovery' from the last 3–4 candles while its swings were lower highs 3,854→3,720→3,715→3,655): every daily picture, hourly signal and 15m check reads W/D/4H/1H trend ONLY from the sequence of the last 3–4 swing highs and swing lows (HH+HL = up, LH+LL = down, mixed = range) and states them with prices; never from the last few candles' colour or closes. The TF-agree point uses this. NEWS WINDOWS = HIGH-IMPACT ONLY (user, 29 Dec: "Trade during case chiller release"): the no-entry window (±15 min) applies only to high-impact news (CPI, NFP, FOMC, PCE, GDP, Fed speakers); medium news (Case-Shiller, home sales, bond auctions) does not block entries. RETEST ENTRY = NEAR EDGE (user, 29 Dec: "Then you should have placed entry near edge"; lesson: both A+ sells missed fills by $1–2 at 3,584.5 / 3,561 while price retested 3,583.3 / 3,559.2): retest sell limits go at the NEAR edge of the broken level (the first price the pullback reaches), buy limits likewise. SL RULE UNCHANGED (user, 29 Dec: "Rule for SL was fine and just entry need to be amended"): SL stays where the normal rule puts it (beyond S/R/structure, ~$6–8 as in the 29 Dec signals, max ~$15–20); only the entry moves. Lot from the $250 formula on the new (slightly wider) SL; R:R measured from the actual entry and must still be ≥ 2. A+ ONLY + LIMIT ENTRIES (user, 30 Dec: "Ok will follow A+ only and limit entries"; audit: A trades with the TF point 0 all lost on paper, market entries cost $3–4 each, wins cut at +0.1–0.7R): from 30 Dec every real-account signal (both FTM) must be A+ 4/4 (W/D/4H/1H swings agree + key S/R with rejection + no high-impact news ±30 min + R:R ≥ 2); A/B setups are named in one line as "not A+, no trade" (paper may still take A for the review data); every entry is a LIMIT at the signal price (no market chasing; unfilled = fine); management: half at +1R, SL to entry, rest to TP; $5K always 0.02 → CHANGED (user, 30 Dec: "Yes change"): from 31 Dec the $5K 374855 takes 0.04 lot on A+ signals only (max-loss floor locked at $5,000, $354 cushion; loss ≈ $28 at a $7 SL; max 2 trades/day; keep every day below ≈ $229 so the consistency ratio passes at the $500 target). REVERSAL RULE (24 Dec lesson): a daily/4H reversal pattern at a key level cancels trades against it; trend vs fresh reversal conflict = NO TRADE.
SETUP GRADES (user, 24 Dec: "Yes start grading from Monday"): from Mon 28 Dec every signal (daily picture, hourly, 5m) is graded A+ / A / B with fixed criteria (all TFs agree; entry at a key S/R with a clear rejection; no news within 30 min; R:R ≥ 2), and each trade's grade + result is logged (trading/setup-grades.md). Risk stays $250 ($50K) / 0.02 ($5K) for ALL grades until ~20 graded trades show A+ clearly outperforms; only then A+ may rise to $350–400 / 0.03 (never above $400: Shield −$500). B setups = no $50K trade.
S/R DURING TRADES (user, 24 Dec: "Must look for support resistance as well during the trade"): every hourly signal and every in-trade check names the nearest support and resistance, how price is reacting there (rejection wick / break / retest), and what to do with the open trade at each level.
5-MIN IN-TRADE CHECKS (user, 24 Dec: "With ongoing trade check after every 5 minutes"): whenever a trade is open, a send_later chain checks every 5 min (skip :01) until it closes: one chat line (price, P/L, nearest S/R + reaction), push only when action is needed (SL to entry, rejection at resistance, break of support, close time).
5M WATCH ON OPPORTUNITY (user, 30 Dec: "Whenever there's an opportunity start seeing 5 minute chart"): whenever a setup is close (price within ~$3–5 of an entry zone or a trigger level, or a trigger candle nearly formed), start a send_later chain every 5 min on the 5m chart (runs at :x1/:x6, skipping times the 15m watch :16/:31/:46 and hourly :01 already cover; those runs also read the 5m), report each 5m close (push), and give the signal as soon as the 5m shows a clear rejection AT the zone (wick into the zone + 5m close back out) or the 15m trigger confirms; stop the chain when the setup triggers (then in-trade 5-min checks) or is invalidated/price moves away. EARLY CHECKS (user, 28 Dec: "Yes add 04:16 and 04:31 checks daily"): scheduled task "Gold early checks 04:16 + 04:31" (trig_01JjTDdNTJS7LfxrhRxxHbJY) weekdays; quiet line unless a clean setup triggers.
PUSH CADENCE (user, 28 Dec: "Push every 15 minutes and when action needed" + "Trade is also open so every 5 minutes"): every 15m watch run (:16/:31/:46) and every hourly signal sends a phone push even when nothing happens; while a trade is open every 5-min in-trade check pushes too; action items always push at once. Chat-only updates are not enough (the user only sees pushes).
15M SETUP WATCH (user, 28 Dec: "Start analysing from now on so that we didn't miss any setup"): scheduled task "Gold 15m setup watch 05:16–17:46" (trig_016SHduqver3WHT5BW8bHwzg) chains send_later at :16/:31/:46 between the hourly signals until the 18:06 5m chain; full graded signal + push only when a setup triggers, else one quiet chat line.
TV PAPER TRIAL (user, 27 Dec: "Yes start on TradingView paper"; replaces the Exness/MetaApi demo, MetaApi is paid): from Mon 28 Dec I place every A+/A gold signal MYSELF on TradingView paper account 41883041 "Gold signals trial" ($50K), OANDA:XAUUSD, oz = lot × 100, SL+TP on every order, one position, $50K risk rules, daily stop, flat 02:45 PKT; rules + log in trading/tv-paper-trial.md; FTM stays manual; real money only after the ~20-trade review and a new explicit yes; never touch Main paper account 41883037.
BTC WEEKEND PAPER PICTURE (user, 25 Dec: "Yes start BTC paper picture on Saturday"): scheduled task "BTC weekend paper picture" (trig_01FPyWhnVXsc7rQ6UdGEU6yX) fires Sat + Sun 14:12 PKT: BINANCE:BTCUSDT W/D/4H/1H top-down, A/B setups graded like gold, paper risk $50; PAPER ONLY (never real money, never on FTM); log in trading/crypto-paper/btc-paper.md; review after ~20 paper trades.
5-MIN EVENING REPORTS (user, 23 Dec: "At 1800 hours at every 5 minute candle close" + "Make it every evening"): scheduled task "Gold 5m reports 18:00–22:00 (daily start)" (trig_01AuFinoL2NW8bjwZs5A8w47) fires 18:06 PKT weekdays and chains send_later every 5 min to 21:56 (the hourly task covers :01); push + chat each candle; "Stop" ends that day's chain.
