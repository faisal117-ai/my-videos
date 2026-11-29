# Our films: why viewers leave (script and structure diagnosis)

Method: read the narration (`long/<film>/narration/chNN.json`), the real line timings ElevenLabs returned
(`long/<film>/assets/chNN/timings.json`, timestamps below are film time = chapter WAV lengths + spec `gap`), `spec.json`
(pictures per chapter `photos`/`photo_at`, cards, shakes, glows) and `chapters.txt`, then compared each against
`scripts/film-guidelines.md`. English versions analysed in full; Urdu openings checked (same scripts, translated).

## 1. What the first 30 s to 2 min actually say, per film, against the guidelines

### Takeaway
Every film opens on a strong, concrete scene, but each then breaks one guideline before 2:00. Musa and Sulaiman still
speak a title section, which the guidelines ban. Ibrahim gives away its own climax at 0:16. Sulaiman spends about
2:45 listing gifts before any story event. Musa (the film with data) loses 45 % by 0:30, and the 0:28–0:39 title lines
sit exactly where it bleeds.

### Cited Findings
**Known data.** Musa EN: average view 3:26 of 11:30 (29.9 %), 45 % gone by 0:30 ("healthy: under 25 %"), the leak put
down to "the spoken title section after the hook". Rule since 20 Nov: "hook → one open question → straight into the
story. No spoken title lines" — [channel-plan.md](scripts/channel-plan.md) (lines 242–245); [handoff.md](scripts/handoff.md) l.232.
Urdu Yusuf: "about 60 % of viewers left in the first 30–45 s; almost everyone still there at 1:00 watched to the end
(flat ~35 % line)" — [channel-plan.md](scripts/channel-plan.md) l.236–240. Target: first 30 s ≥ 70 % — [film-guidelines.md](scripts/film-guidelines.md) Rule 2/7.

**Musa EN (11:30, 13 chapters)** — [long/02-musa/assets/ch00–01/timings.json](long/02-musa/assets/ch00/timings.json)
| Time | Line |
|---|---|
| 0:00.3–0:04.5 | "Behind them, the army of Pharaoh. In front of them, the sea." |
| 0:04.8–0:11.3 | "Thousands of people, with nowhere left to run. And they cried out: 'We are going to be overtaken!'" |
| 0:11.9–0:21.0 | "But one man did not panic. Musa, alayhis salaam, said: 'No! Indeed, with me is my Lord. He will guide me.'" (9.1 s) |
| 0:21.6–0:27.9 | "How did a baby who was meant to be killed... end up standing here, between a tyrant and the sea?" (open loop, good) |
| 0:28.3–0:35.9 | "This is the story of Prophet Musa, alayhis salaam, the prophet the Quran speaks of more than any other." (spoken title) |
| 0:36.5–0:38.8 | "From the river... to the sea." (spoken title + title card `spec.json` card line 5) |
| 0:40.1–1:24.6 | ch01 "The Tyrant of Egypt": exposition (Pharaoh, classes, two verse quotes, one 11.1 s line at 1:07) |
| 1:25.9 | Story proper starts: "In one of those homes, a mother gave birth to a son." |
- The hook is complete by 0:28, then 11 s of title lines and 45 s of background. Real story at **1:26**.
- The 0:21 open loop is held until ch10 at 9:25 ("And now we are back where we began"), which is good long-loop structure.
- Promise: clear *scene* (cornered at the sea), but no stated *payoff* for the viewer (what will I get / learn?).

**Ibrahim EN (15:25, 15 chapters, the longest)** — [long/03-ibrahim/assets/ch00–01/timings.json](long/03-ibrahim/assets/ch00/timings.json)
| Time | Line |
|---|---|
| 0:00.3–0:05.7 | "What would you say, if they threw you into a fire? He said: Allah is enough for us." (asks and answers the question in one line) |
| 0:05.9–0:16.0 | "They threw him into a blazing furnace. His crime? He told them: your Lord is the Lord of the heavens and the earth... and he broke their idols." (10.1 s line) |
| 0:16.4–0:21.2 | "But Allah said: 'O fire, be coolness and safety upon Ibrahim.'" (**the climax given away at 0:16**) |
| 0:22.0–0:27.3 | "Who was this man, who stood alone against his father, his people, and a king?" (loop = a biography question, weak stakes) |
| 0:29.0–0:37.2 | "Long ago, among a people devoted to statues, there lived a young man named Ibrahim, alayhis salaam." (fairy-tale start) |
| 0:37.4–0:47.7 | "His people carved statues with their own hands, and stayed devoted to them…" (10.3 s description) |
| 0:59.2 | First event: "One day he said to his father: 'Do you take idols as gods?…'" |
| 1:21.8–2:30 | ch02 star/moon/sun: reasoning, not plot; re-hook at 2:17 "was about to cost him his home, and nearly his life" (good, added 24 Nov per [handoff.md](scripts/handoff.md) l.309) |
- No spoken title line (fixed), hook done by 0:27.
- But the hook answers its own question twice (dua at 0:05, fire made cool at 0:16), so the strongest open loop the
  film has, "what happened in the fire?", is closed before 0:30. Its pay-off returns at 5:23 as a repeat.
- First conflict with stakes: father's stoning threat at **3:12**.

**Sulaiman EN (11:00, 13 chapters)** — [long/04-sulaiman/assets/ch00–02/timings.json](long/04-sulaiman/assets/ch00/timings.json)
| Time | Line |
|---|---|
| 0:00.3–0:05.1 | "A queen's throne came from a far-off land... before an eye could blink." |
| 0:05.7–0:09.0 | "Who could do that? And what would you say, if it were yours?" (good double loop) |
| 0:09.4–0:13.2 | "This is the story of Prophet Sulaiman, alayhis salaam." (**spoken title, breaks the 20 Nov rule**) |
| 0:13.7–0:15.7 | "The King Who Was Grateful." (spoken title, also gives away the answer to "what would you say") |
| 0:17.4–0:22.6 | "Who was Prophet Sulaiman, alayhis salaam, and what did Allah give him?" (encyclopaedia question) |
| 0:23.0–0:37.8 | genealogy + verse, one **14.8 s** line |
| 0:38.3–1:08 | sheep-in-the-field case: "Dawud judged, and Sulaiman judged too" — the case is never resolved for the viewer (what was the judgement?) |
| 1:10–2:22 | ch02 list of gifts: wind, copper, jinn (one 14.4 s list line at 1:49.9) |
| 3:02 / 3:14 | First story event with stakes: the army and the ant |
- Hook is the shortest (16 s), but ~2:45 of "credentials" before the first event. The guidelines' "first major payoff
  before 2:00" is not met.

**Urdu openings** (same structure): Yusuf UR ch00 runs 43.6 s with the spoken title line at 33.4–40.8 ("یہ حضرت یوسف علیہ السلام کی مکمل کہانی ہے…") and "اس کی ابتدا... ایک خواب سے ہوتی ہے" to 43.6 s — this is the film that lost ~60 % in 30–45 s; Musa UR keeps the title lines (28.5–37.3 s); Sulaiman UR keeps "یہ حضرت سلیمان علیہ السلام کا قصہ ہے۔ شکر گزار بادشاہ۔" (10.3–16.1 s); Ibrahim UR has none — [long/*-ur/assets/ch00/timings.json](long/01-yusuf-ur/assets/ch00/timings.json).
- Yusuf EN ch00 (43.6 s) has the same shape: hook to 30.7 s, then "This is the complete story of Hazrat Yusuf…" 31.3–40.5 s — [long/01-yusuf/assets/ch00/timings.json](long/01-yusuf/assets/ch00/timings.json).

### Inferences
- In all three films where we have a drop at 0:30–0:45 (Musa EN, Yusuf UR, and the ~56–58 % Ibrahim/Musa intros the caller quoted), the drop
  lines up with the moment the hook ends and the narration switches from scene to "this is the story of…" or to
  "long ago…/who was…". Viewers hear the trailer end and the lecture begin.
- Ibrahim is free of the title section but spoils its payoff. That fits a ~56–58 % at 0:30 rather than a better number. (This is an inference: there is no separate Ibrahim curve in the repo.)
- Fix pattern (from our own rules): end the hook on an unanswered question, drop every spoken title, and start ch01
  on an event with a person wanting something (Musa: the soldiers at the door at 1:01; Sulaiman: the army
  marching toward the ant valley; Ibrahim: "Do you take idols as gods?" at 0:59).

### Gaps
- No retention curves for Ibrahim or Sulaiman (EN or UR) in the repo. The ~56–58 % figure came from the caller, not from a file.
- Can't confirm the uploaded Musa EN is identical to the current repo ch00 (it appears unchanged since the 20 Nov diagnosis).

## 2. Open loops, re-hooks and the mid-film structure

### Takeaway
Musa has one strong held loop (0:21 to 9:25). Sulaiman plants two loops; one pays off well (the throne, 7:32/7:38)
and one is **broken**: the Qarun set-up is never told in the film. Re-hooks exist as chapter-end teasers but come every
50–90 s with the same "…and then" shape, so they stop working as surprises. None of the films has a re-hook at 2:00
that raises new stakes.

### Cited Findings
- Guideline: "Re-hook at 2:00 and every 3–4 min after"; "First major payoff before 2:00"; "Open loops early, resolve
  late" — [film-guidelines.md](scripts/film-guidelines.md) Rule 4.
- Musa chapter-end teasers: 1:18 "the one who would bring Pharaoh down... was about to be born"; 2:23 "The child Pharaoh feared most... grew up in Pharaoh's own house"; 8:28 "They came that morning as magicians. They left as believers." Loop return: 9:24.9 "And now we are back where we began." — [long/02-musa timings](long/02-musa/assets/ch10/timings.json).
- Musa ch04 (3:28–4:29, Madyan) and ch09 (8:33, plagues) have no forward hook; ch09 is a summary of five signs in 40 s ("So We sent upon them the flood, and locusts, and lice, and frogs, and blood"). Musa's spoken ending still asks people to "subscribe to Haq Stories" (11:20.3), which the 24 Nov CTA policy replaces with a comment question — [long/02-musa/narration/ch12.json](long/02-musa/narration/ch12.json); [film-guidelines.md](scripts/film-guidelines.md) CTA policy.
- Ibrahim teasers: 2:17 "…was about to cost him his home, and nearly his life"; 5:52.5 "But the fire was not his hardest test. That one would come years later... in a dream." (strong); 8:48.5 "that baby would grow up... to become the son in his father's dream". Ch06 king (5:59–6:43), ch09 birds (8:54–9:40) and ch11 guests (10:43–12:15, with one **20.6 s** genealogy line at 11:54 and a 17.3 s line at 11:36) are episodic with no loop. Then ch12–ch14 (12:16–15:25 ≈ 3 min) are House, Dua, Lesson: three reflective chapters in a row after the climax (the sacrifice, 10:13–10:30). The climax therefore sits at 66–68 % of runtime; the remaining 32 % is mostly prayer and lesson, above the guideline's "final 15–25 %" — [long/03-ibrahim timings](long/03-ibrahim/assets/ch11/timings.json); [film-guidelines.md](scripts/film-guidelines.md) Rule 3.
- Sulaiman loops: 2:43.9 "Remember those words. Because later in this film, a man who was given wealth will say the opposite... and we will see where each one ended." Paid off only at 10:00.3: "Remember Qarun? He was given treasure and said… The earth swallowed him." Qarun is **never introduced or told** anywhere in ch03–ch11 (checked all narration lines) — [long/04-sulaiman/narration/ch12.json](long/04-sulaiman/narration/ch12.json), [ch03.json](long/04-sulaiman/narration/ch03.json).
- Sulaiman good loop: 7:38.8 "Now remember the question from the start: what does a man say when Allah gives him everything?" → 7:46 answer — [long/04-sulaiman/assets/ch09/timings.json](long/04-sulaiman/assets/ch09/timings.json).
- Sulaiman chapter-end teasers are frequent and well made: 3:02 "…and one tiny ant spoke", 4:15.6 "But one bird in his army... was missing", 4:49 "What news could a bird bring to a prophet?", 6:20 "How would he answer?", 6:52 "…something that sounds impossible".

### Inferences
- A promised payoff that never comes ("we will see where each one ended") damages trust near the end, and the end
  is when the end screen asks for the next click.
- Ibrahim at 15:25 is past the 8–15 min band. Its weakest stretches (11:36–12:15 lists, 12:16–14:17 two prayer
  chapters) are where to cut 2–3 min. Rule 5 says "Cutting length 30–40 % is often the highest-leverage fix."

### Gaps
- Without per-film retention exports we can't see whether viewers leave at these specific mid-film stretches.

## 3. Pacing numbers: words per line, line length, picture hold, chapter length

### Takeaway
The narration is dense and even: lines average 16–26 words, median 5.6–7.7 s, with 5–25 lines longer than 10 s per
film. Pictures hold far longer than in the Shorts: Ibrahim **21.5 s per picture** on average (up to 31 s), Sulaiman
15.8 s, and Musa/Yusuf use one code-drawn scene per 40–86 s chapter. Every chapter ends with the same 0.7–1.1 s pause.

### Cited Findings (computed from timings.json, WAV lengths and spec.json)
| Film | Length | Chapters (s) | Lines | Words/line by chapter | Median line | Lines > 10 s | Pictures | Avg s per picture |
|---|---|---|---|---|---|---|---|---|
| Yusuf EN | 14:07 | 35–86 | 134 | 13.5–19.4 | 5.6 s | 10 | 1 code scene/chapter | ~60 s per scene |
| Musa EN | 11:29 | 39–73 | 93 | 15.7–21.9 | 6.8 s | 5 | 1 code scene/chapter (`scene_module: scenes_musa`) | ~53 s per scene |
| Ibrahim EN | 15:26 | 28–92 | 107 | 15.6–26.2 | 7.7 s | 25 | 43 Gemini stills | 21.5 s (ch03 31.0 s, ch11 30.8 s) |
| Sulaiman EN | 11:02 | 16–73 | 85 | 10.0–22.3 | 6.5 s | 15 | 42 Gemini stills | 15.8 s (ch03 22 s, ch09 24 s) |
Sources: [long/*/spec.json](long/03-ibrahim/spec.json), [long/*/assets/chNN/timings.json](long/03-ibrahim/assets/ch00/timings.json).
- Speaking rate: 2.24–2.98 words/s per chapter. Ibrahim slows to 2.28–2.44 w/s in ch11–ch13 (the last third). Sulaiman's first 2 min run at 2.40 w/s against 2.73–2.85 for the others.
- Longest single lines: Ibrahim 20.6 s (11:54, prophet lineage), 17.3 s (11:36), 16.6 s (5:30), 15.9 s (14:17); Sulaiman 19.5 s (5:38.9, the letter), 19.2 s (7:46), 18.7 s (10:42 ending), 18.3 s (3:52 dua), 14.8 s (0:23).
- Musa scenes are vector silhouettes drawn in code ("Pharaoh, soldiers, magicians and crowds are small faceless silhouettes") — [tools/scenes_musa.py](tools/scenes_musa.py) header. In Musa the only changes inside a chapter are 2–5 verse cards per chapter (spec `cards`). Musa has **no** shakes/glows; Ibrahim/Sulaiman have 0–2 shakes and 0–2 glows per chapter.
- Direct quotation in double quotes takes 27–55 % of speech time (Sulaiman 55 %, Musa 44 %, Yusuf 45 %, Ibrahim 27 %; a lower bound, since many quotes are written after a colon without quote marks).
- Guideline: pattern interrupt every 45–90 s; Shorts rule is "pictures change about every 4 s" — [film-guidelines.md](scripts/film-guidelines.md) Rule 4; [CLAUDE.md](CLAUDE.md) item 9.

### Inferences
- By the letter of Rule 4 (an interrupt every 45–90 s) the films pass, since every chapter has a title, a card or a new still.
  In practice a 20–30 s still under a 10–20 s verse line is the slowest visual pace on the channel. Our Shorts
  audience is used to changes every ~4 s, and Shorts are where film viewers are meant to come from.
- Musa's one-scene-per-chapter silhouettes (40–73 s each) plus the spoken title section probably compound the
  first-minute leak: at 0:40–1:25 the viewer gets exposition over one palace scene.
- Long verse lines read as one block. Splitting a quote into 2–3 shorter lines, each on its own picture or framing, would cut the hold time without changing a word of the verse.

### Gaps
- Camera moves (push-in/drift per still, `photo_scene` in [tools/build_long.py](tools/build_long.py) l.711) add some motion. Their size isn't in spec, so the felt pace can only be judged by watching.

## 4. The AI voice delivery

### Takeaway
One voice (Callum, multilingual v2, stability 0.35, style 0.55) narrates 11–15 min with no second voice, no music,
and the same pause after every line and chapter. In the repo's own voice test Callum was the **flattest voice measured (3.3 semitones)**. Our guidelines already warn that AI narration can cause a drop in the first 45 s.

### Cited Findings
- Settings: `eleven_multilingual_v2`, `{"stability": 0.35, "similarity_boost": 0.8, "style": 0.55, "use_speaker_boost": True}`; Arabic runs on `eleven_v3` (stability 0.5), joined with 0.12 s gaps — [tools/tts_eleven.py](tools/tts_eleven.py) l.24–29; [scripts/voice.md](scripts/voice.md).
- Voice test (librosa): "Callum (current) | 107 Hz | 3.3 st (flattest) | 2.46 w/s" vs Adam dramatic 5.3 st; the user's Urdu clone on v3 6.3 st, but the user chose to keep Callum — [scripts/voice-samples/RESULTS.md](scripts/voice-samples/RESULTS.md); [scripts/voice.md](scripts/voice.md).
- All films use voice_id N2lVS1w4EtoT3dr4eOWO (default Callum, retires 31 Dec 2026) — [long/*/narration/ch00.json](long/02-musa/narration/ch00.json).
- "AI video retains less than human-fronted; TTS must sound natural… (AI narration can trigger a drop-off in the first 45 s)" — [film-guidelines.md](scripts/film-guidelines.md) Rule 6.
- Rhythm: line-to-line pauses are mostly 0.2–0.6 s. Only 1–3 pauses per chapter go over 1.2 s (e.g. Sulaiman 7:16–7:29 "Before you stand up…" / "Before your eye can blink", 1.4–1.5 s). Chapter gaps are fixed at 0.7 s (Musa, Ibrahim, Yusuf) or 1.1 s (Sulaiman) — `gap` in spec.json; computed from timings.json.
- Dialogue: Callum voices everyone, including Pharaoh, the king and the Queen's chiefs. The rules allow a distinct voice for rulers and ordinary people "only when a Short or film has real back-and-forth dialogue", and no film uses one yet — [scripts/voice.md](scripts/voice.md).
- Background sound: ElevenLabs SFX beds at −11 to −16 dB (Ibrahim `sound` in spec.json), no instrumental music by rule. The 28 Nov complaint ("so much noise") led to the 12 dB-under-voice rule — [CLAUDE.md](CLAUDE.md) item 14.

### Inferences
- Long monotone stretches are most likely where the script is a list or a long quote at one register:
  Musa ch01 (0:40–1:25), Ibrahim ch11–ch13 (10:43–14:17, 2.28–2.44 w/s), Sulaiman ch01–ch02 (0:17–2:22). In the same voice and rhythm these are the parts with no event.
- Low-cost fixes inside the current voice: split long quote lines; vary pause length deliberately (a 1.5–2 s beat
  before each turn, shorter elsewhere); voice the opening 30 s and the key turns on eleven_v3 with audio tags (v3 was
  already approved for Arabic); a second male voice for Pharaoh / the king / the chiefs.

### Gaps
- I tried a pitch measure here (numpy autocorrelation, no librosa in this sandbox). It gave octave errors (5–6 st SD,
  not comparable with the 3.3 st librosa figure), so I don't report a per-chapter monotony number. A librosa run on
  each chapter WAV would give one.
- I can't hear the audio, so artefacts, mispronunciations and naturalness are not checked here.

## Line-level fix list (highest leverage first)
1. Musa EN/UR ch00: cut 0:28.3–0:38.8 ("This is the story of Prophet Musa…", "From the river... to the sea."), and move the title card to silent on-screen text.
2. Sulaiman EN/UR ch00: cut 0:09.4–0:15.7 ("This is the story of…", "The King Who Was Grateful.", which also answers the hook's question).
3. Yusuf EN/UR ch00: cut 31.3–43.4 s ("This is the complete story…", "It begins... with a dream.").
4. Ibrahim ch00: keep "What would you say…" open; drop "O fire, be coolness…" (0:16–0:21) from the hook, so the fire's outcome stays unknown until 5:23.
5. Sulaiman ch01: replace "Who was Prophet Sulaiman… and what did Allah give him?" (0:17) and the unresolved sheep case with an event start; tighten ch01–ch02 (0:17–2:22) so the ant arrives before 2:00.
6. Sulaiman: either tell Qarun briefly in the build, or rewrite 2:43.9 and 10:00.3 so they don't promise a story the film never tells.
7. Split every line > 10 s (Ibrahim 25, Sulaiman 15, Yusuf 10, Musa 5), each part on its own picture or framing; aim at most ~8–10 s per still in Ibrahim/Sulaiman.
8. Ibrahim: cut 2–3 min from ch11–ch13 (lineage list 11:54, two prayer chapters) to reach ≤ 13 min, which puts the climax nearer 75 %.
9. Musa ch12: replace the spoken "subscribe to Haq Stories" (11:20) with the comment question + next film (CTA policy).
