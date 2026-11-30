# Haq Stories: channel audit (1 Dec 2026)

Made with the `youtube` skill (audit), using live YouTube Data API data for all 100 videos.
Benchmarks come from the skill's reference files. Studio-only numbers (CTR, retention, traffic
sources, watch hours) are estimates until the Friday screenshots.

## Executive summary
The Shorts engine works: since 8 Nov, 40 Shorts have a median of **756 views** and an **8.3 % like rate**, with a consistent daily schedule.
The biggest bottleneck is the **films**: without paid ads each film gets **56–94 views**, and films are the only source of the watch hours YPP needs.
The highest-leverage change: make the films **findable in Search** (search-first titles and playlists) and feed them from the Shorts with clips, not only links.

## Score card
| Area | Score | Why (benchmark) |
|---|---|---|
| Technical SEO | **C** | New uploads have full descriptions and 8–15 tags. But film titles are clever instead of searchable, only 2 playlists (7 videos), the 45 April–May videos have empty descriptions and 0 tags, and the channel description is only 235 characters. Shorts titles should stay within about 40 characters (seo/shorts playbook). |
| Performance | **D** | The films average 72 views organic. Subscriber conversion is 0.37 % (213 subscribers from 57k views). Shorts are healthy: 756 median, 8.3 % likes. Urdu Shorts get 90–279 views against about 1,000 for the English twin. |
| Content strategy | **B** | One clear niche, a consistent schedule (12+ uploads a month beats 4: about 8× view growth, algorithm guide) and a film series. Weak points: 3 Shorts on some days hits the 3-notification cap, Urdu Shorts drag, and old off-format uploads remain. |
| Monetisation | **D–** | 213 of 1,000 subscribers (Expanded tier needs 500). Estimated about 400 of 4,000 public watch hours. Shorts are about 130k views per 90 days against 3M–10M. Also a risk: YouTube's July 2025 "inauthentic, mass-produced or templated content" policy is checked at YPP review. |
| **Overall** | **C–** | Strong Shorts base; the long-form side and monetisation path are not working yet. |

## Top 3 critical fixes

### 1. Make the films findable in Search (Critical)
- **Problem:** the films' organic views are Ibrahim EN 62, Sulaiman EN 63, Yusuf EN 56, Urdu films 65–94, and the Dinar movie 24 on its first day. Only Musa (4,662 / 2,887) had views, and those came from paid ads.
- **Benchmark:** home-feed reach for long-form fell up to 80 % in 2025 (algorithm guide). Search CTR runs about 12.5 % against 3.5 % for Browse, and Shorts "Related video" links convert under 1 % (Shorts playbook). So new long-form must come from **Search**.
- **Action:**
  - Retitle every film with the search phrase first, then the hook. For example: *"Prophet Ibrahim (AS) Story | Thrown Into the Fire | Full Movie"* and *"Hazrat Ibrahim AS Ka Waqia | Full Movie Urdu"*. The Badr title already does this.
  - Make the first description line the search phrase.
  - Add one playlist per series in both languages.
- **Expected:** films start collecting steady search views (evergreen) within 2–4 weeks.

### 2. Shorts → film: add clips, not only links (High)
- **Problem:** Related-video links send under 1 %, and Shorts and long-form audiences overlap only about 10 % (playbook).
- **Action:**
  - For each film, cut 3–4 **clip Shorts** from its strongest moments, using the `yt-shorts` / `repurpose` step. End each one with "the rest of the story is in the full movie".
  - Pin the film link as the first comment.
  - Add a "Full Movies" end screen on every film.
- **Expected:** the Musa film showed what views to the films can do. Clips are the organic way to get them.

### 3. Protect the channel for the YPP review (High)
- **Problem:** about 2–3 Shorts a day from one template could be read as "mass-produced/templated" under the July 2025 policy, which YouTube checks at the YPP review (monetisation guide).
- **Action:**
  - Keep each Short clearly original: its own script, sourced claims, our narrator and its own pictures. We already do this.
  - Vary the formats: story, verse, hadith and one-word captions.
  - Cut to **2 Shorts a day**, which we already do. Stop any extra third Short.
  - Stop Urdu **Shorts**. Our "No Hindustani twins" rule already does; the old Urdu Shorts got 8× fewer views.
- **Expected:** a cleaner review when we reach the threshold.

## Other findings
- **Best performers:**
  - "Ease With Every Hardship": 2,962 views, 10.7 % likes.
  - "Have you heard… Cave" (1,294), "Allah made him die for 100 years" (1,477) and "Can a man who killed 100 be forgiven?" (1,209).
  - Hope, mercy and miracle hooks win.
- **Comments:** about 1 per video, mostly our pinned comment. Ask a question people can answer in one word, for example "Which prophet next? 👇".
- **Old April–May uploads (45 videos):** no tags or descriptions and quote-marked titles. They get little traffic, so this is low priority. Bulk-add a short description and the film links later.
- **Channel description:** expand it to 600–1,000 characters with the search phrases: Stories of the Prophets, Qasas ul Anbiya, Quran stories, Islamic stories in Urdu/Hindi, Battle of Badr.

## 30-day plan
**Week 1 (quick wins)**
- [ ] Retitle the 6 existing films search-first (EN and UR) and rewrite their first description lines.
- [ ] Create playlists: "Stories of the Prophets: Full Movies (EN)", "Qasas ul Anbiya: Full Movies (UR)", "Comfort Verses (Shorts)", "Jannah & the Hereafter (Shorts)", "Stories from Hadith (Shorts)".
- [ ] Expand the channel description and add a channel trailer (the Badr cold open).

**Week 2 (foundation)**
- [ ] 3–4 clip Shorts from Isa and Badr, scheduled in the 10:00 story slot.
- [ ] End screen with "Full Movies" on every film, and pinned film comments.

**Week 3 (optimise)**
- [ ] Friday review (11 Dec): click rate, retention and traffic sources per film. Keep or drop the search titles depending on search share.
- [ ] Test one-word captions against normal captions, and Adam Dark against Callum.

**Week 4 (measure)**
- [ ] Compare film views per week before and after the search titles.
- [ ] Decide film length: keep 9–11 minutes (above 8 minutes allows mid-roll ads later).

## 90-day target (if the plan holds; Studio needed to confirm the baselines)
| Metric | Now | 30 days | 60 days | 90 days |
|---|---|---|---|---|
| Subscribers | 213 | 350 | 500 (Expanded tier) | 750 |
| Organic film views a month | ~400 | 1,500 | 3,500 | 6,000 |
| Public watch hours (12 months) | ~400 (est.) | 700 | 1,100 | 1,600 |
| Shorts views a month | ~45k | 50k | 60k | 70k |

## Next steps
1. `/youtube seo` for the 6 film retitles (search-first). I can run it now.
2. `/youtube competitor` on 2–3 Islamic story channels, with the API, at the Friday review.
