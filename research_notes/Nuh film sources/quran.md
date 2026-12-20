# Prophet Nuh (AS) film: every Quran passage, in story order (Quran only)

Compiled 20 Dec 2026. All quotes were printed by script from the LOCAL packages in the repo (no hand-typing), the same method as the Isa notes:
- Arabic: `node_modules/quran-json/dist/quran.json` (quran-json 3.1.2, Uthmani script)
- English: `node_modules/quran-json/dist/quran_en.json` field `translation` = Saheeh International (tanzil.net en.sahih, the same text quran.com shows as "Saheeh International")
- Urdu: `node_modules/quran-cloud/dist/quran_ur.json` field `translation` = Abul A'la Maududi (tanzil.net ur.maududi)

Online check links follow the pattern https://quran.com/11/44 (surah/ayah). The live API hosts (api.alquran.cloud) are blocked in this session, so the local tanzil copies were used; they match quran.com's Sahih International wording except that the package drops the closing quote mark / final full stop (add closing punctuation on screen if needed; never change words). Square brackets in Sahih are the translators' additions, not Quran words.

Scope: Quran only. No Isra'iliyyat, no tafsir stories. Where the Quran is silent it says "the Quran does not say". Hadith are for a separate note. Full Arabic + Sahih + Maududi texts for every verse are in the appendix at the end of this file.

## 1. Which passages mention Nuh (AS)?

### Takeaway
A script search of the whole Sahih International text finds Noah named in 48 verses across 28 surahs. The STORY is told in 11 passages (7:59-64, 10:71-73, 11:25-49, 21:76-77, 23:23-30, 26:105-122, 29:14-15, 37:75-82, 54:9-17, 71:1-28, plus 69:11-12 which tells the flood without naming him); the rest are one-line mentions useful for framing.

### Cited Findings
- Every verse whose Sahih International text contains "Noah" (script search, local package): 3:33, 4:163, 6:84, 7:59, 7:61, 7:69, 9:70, 10:71, 11:25, 11:32, 11:36, 11:41, 11:42, 11:43, 11:45, 11:46, 11:47, 11:48, 11:89, 14:9, 17:3, 17:17, 19:58, 21:76, 22:42, 23:23, 23:26, 25:37, 26:105, 26:106, 26:116, 29:14, 33:7, 37:75, 37:79, 38:12, 40:5, 40:31, 42:13, 50:12, 51:46, 53:52, 54:9, 57:26, 66:10, 71:1, 71:21, 71:26 — [Sahih Intl via tanzil](https://tanzil.net/trans/en.sahih)
- Story passages (the verses around these mentions refer to him by "he"): 7:59-64 (Al-A'raf), 10:71-73 (Yunus), 11:25-49 (Hud, the longest and most detailed), 21:76-77 (Al-Anbiya), 23:23-30 (Al-Mu'minun), 26:105-122 (Ash-Shu'ara), 29:14-15 (Al-'Ankabut), 37:75-82 (As-Saffat), 54:9-17 (Al-Qamar), 66:10 (At-Tahrim, his wife), 71:1-28 (the whole of Surah Nuh) — [quran.com/11/25](https://quran.com/11/25), [quran.com/71/1](https://quran.com/71/1)
- The flood without his name: 69:11 "Indeed, when the water overflowed, We carried your ancestors in the sailing ship"; 69:12 "That We might make it for you a reminder and [that] a conscious ear would be conscious of it" — [quran.com/69/11](https://quran.com/69/11)
- One-line mentions and what each adds:
  - 3:33 "Indeed, Allah chose Adam and Noah and the family of Abraham and the family of 'Imran over the worlds" — [quran.com/3/33](https://quran.com/3/33)
  - 4:163 "We have revealed to you, [O Muhammad], as We revealed to Noah and the prophets after him" — [quran.com/4/163](https://quran.com/4/163)
  - 6:84 "And Noah, We guided before; and among his descendants, David and Solomon and Job and Joseph and Moses and Aaron" — [quran.com/6/84](https://quran.com/6/84)
  - 7:69 (Hud AS to 'Aad) "He made you successors after the people of Noah" — [quran.com/7/69](https://quran.com/7/69)
  - 9:70, 14:9, 22:42, 38:12, 40:5, 40:31, 50:12, 51:46, 53:52 list "the people of Noah" first among nations that denied; 53:52 "Indeed, it was they who were [even] more unjust and oppressing"; 51:46 "indeed, they were a people defiantly disobedient" — [quran.com/53/52](https://quran.com/53/52), [quran.com/51/46](https://quran.com/51/46)
  - 11:89 (Shu'ayb AS) warns his people of "that similar to what struck the people of Noah" — [quran.com/11/89](https://quran.com/11/89)
  - 17:3 "O descendants of those We carried [in the ship] with Noah. Indeed, he was a grateful servant" — [quran.com/17/3](https://quran.com/17/3)
  - 17:17 "And how many have We destroyed from the generations after Noah" — [quran.com/17/17](https://quran.com/17/17)
  - 19:58 prophets "of those We carried [in the ship] with Noah… When the verses of the Most Merciful were recited to them, they fell in prostration and weeping" — [quran.com/19/58](https://quran.com/19/58)
  - 25:37 "when they denied the messengers, We drowned them, and We made them for mankind a sign" — [quran.com/25/37](https://quran.com/25/37)
  - 33:7 the covenant taken "from you and from Noah and Abraham and Moses and Jesus, the son of Mary" (one of the five named) — [quran.com/33/7](https://quran.com/33/7)
  - 42:13 "He has ordained for you of religion what He enjoined upon Noah" — [quran.com/42/13](https://quran.com/42/13)
  - 57:26 "We have already sent Noah and Abraham and placed in their descendants prophethood and scripture" — [quran.com/57/26](https://quran.com/57/26)
  - 36:41 "We carried their forefathers in a laden ship" (does not name Noah; commonly linked to the ark, but the verse itself does not say so) — [quran.com/36/41](https://quran.com/36/41)

### Inferences
- Surah Hud 11:25-49 is the spine for the flood act (ark, oven, boarding, son, "O earth", Judi, disembarking); Surah Nuh 71 is the spine for the 950 years of calling (methods, duas, idols); 23:23-30 and 26:105-122 fill in the chiefs' arguments and his duas; 54:9-17 gives the most visual flood lines.
- 26:105 says "The people of Noah denied the messengers" (plural) though only Nuh AS was sent to them: denying one messenger is treated as denying all. Useful as a narrator line only if explained simply.

### Gaps
- None for the list itself. Arabic name count (traditionally 43 times) was not checked; the 48 above are English-text hits, which also include verses where "Noah" is a translator's insertion in brackets (7:61 "[Noah] said", 11:41, 11:47, 23:26).

## 2. The story in order: event list for the scriptwriter

### Takeaway
The Quran never tells the story in one continuous chronology; the order below is assembled from the passages (my reconstruction, marked where it is an inference). Every step has an exact verse.

### Cited Findings

**A. The mission and the message**
1. Sent to his own people: "We had certainly sent Noah to his people, and he said, 'O my people, worship Allah; you have no deity other than Him. Indeed, I fear for you the punishment of a tremendous Day'" (7:59); "Indeed, I am to you a clear warner" (11:25; 71:2); "Warn your people before there comes to them a painful punishment" (71:1) — [quran.com/7/59](https://quran.com/7/59), [quran.com/71/1](https://quran.com/71/1)
2. "Their brother Noah": "When their brother Noah said to them, 'Will you not fear Allah? Indeed, I am to you a trustworthy messenger'" (26:106-107) — [quran.com/26/106](https://quran.com/26/106)
3. No payment: "I do not ask you for it any payment. My payment is only from the Lord of the worlds" (26:109; also 10:72, 11:29) — [quran.com/26/109](https://quran.com/26/109)
4. The promise of forgiveness and blessings: "Allah will forgive you of your sins and delay you for a specified term" (71:4); "Ask forgiveness of your Lord. Indeed, He is ever a Perpetual Forgiver. He will send [rain from] the sky upon you in [continuing] showers. And give you increase in wealth and children and provide for you gardens and provide for you rivers" (71:10-12) — [quran.com/71/10](https://quran.com/71/10)
5. His argument from creation: "while He has created you in stages" (71:14); "seven heavens in layers… made the moon therein a [reflected] light and made the sun a burning lamp" (71:15-16); "Allah has caused you to grow from the earth… Then He will return you into it and extract you [another] extraction" (71:17-18); "made for you the earth an expanse" (71:19) — [quran.com/71/13](https://quran.com/71/13)
6. Humility: "I do not tell you that I have the depositories [containing the provision] of Allah or that I know the unseen, nor do I tell you that I am an angel" (11:31) — [quran.com/11/31](https://quran.com/11/31)

**B. How long he called**
7. "He remained among them a thousand years minus fifty years, and the flood seized them while they were wrongdoers" (29:14) — [quran.com/29/14](https://quran.com/29/14). Arabic: فَلَبِثَ فِيهِمۡ أَلۡفَ سَنَةٍ إِلَّا خَمۡسِينَ عَامٗا. Maududi: "وہ پچاس کم ایک ہزار برس اُن کے درمیان رہا". The Quran does not say his age at the start or end; 950 years is how long he stayed among them.

**C. What the chiefs and the people said (report neutrally: "they said")**
8. "Indeed, we see you in clear error" (7:60); his answer: "there is not error in me, but I am a messenger from the Lord of the worlds" (7:61) — [quran.com/7/60](https://quran.com/7/60)
9. "We do not see you but as a man like ourselves, and we do not see you followed except by those who are the lowest of us [and] at first suggestion. And we do not see in you over us any merit; rather, we think you are liars" (11:27) — [quran.com/11/27](https://quran.com/11/27)
10. "Should we believe you while you are followed by the lowest [class of people]?" (26:111) — his answer: "And what is my knowledge of what they used to do? Their account is only upon my Lord, if you [could] perceive. And I am not one to drive away the believers" (26:112-114); "who would protect me from Allah if I drove them away?" (11:30) — [quran.com/26/111](https://quran.com/26/111)
11. "This is not but a man like yourselves who wishes to take precedence over you; and if Allah had willed [to send a messenger], He would have sent down angels. We have not heard of this among our forefathers" (23:24) — [quran.com/23/24](https://quran.com/23/24)
12. 23:25 and 54:9: they called him "possessed with madness" / "a madman", and 54:9 adds "and he was repelled" — [quran.com/54/9](https://quran.com/54/9). SENSITIVE (rule 15): report as "they said hurtful words / they turned him away", not the insult itself in a big caption.
13. "O Noah, you have disputed us and been frequent in dispute of us. So bring us what you threaten us, if you should be of the truthful" (11:32); his answer: "Allah will only bring it to you if He wills" (11:33) — [quran.com/11/32](https://quran.com/11/32)
14. The threat: "If you do not desist, O Noah, you will surely be of those who are stoned" (26:116) — [quran.com/26/116](https://quran.com/26/116)
15. Their idols, by name: "Never leave your gods and never leave Wadd or Suwa' or Yaghuth and Ya'uq and Nasr" (71:23); "they conspired an immense conspiracy" (71:22) — [quran.com/71/23](https://quran.com/71/23)
16. His courage: "if my residence and my reminding of the signs of Allah has become burdensome upon you - then I have relied upon Allah. So resolve upon your plan and [call upon] your associates… Then carry it out upon me and do not give me respite" (10:71) — [quran.com/10/71](https://quran.com/10/71)

**D. His methods (Surah Nuh, told by him to Allah)**
17. "My Lord, indeed I invited my people [to truth] night and day. But my invitation increased them not except in flight" (71:5-6) — [quran.com/71/5](https://quran.com/71/5)
18. "Every time I invited them that You may forgive them, they put their fingers in their ears, covered themselves with their garments, persisted, and were arrogant with [great] arrogance" (71:7). Maududi: "انہوں نے کانوں میں انگلیاں ٹھونس لیں اور اپنے کپڑوں سے منہ ڈھانک لیے" — [quran.com/71/7](https://quran.com/71/7). Visual: crowds (non-holy people) doing this is filmable; never show Nuh AS.
19. "Then I invited them publicly. Then I announced to them and [also] confided to them secretly" (71:8-9) — [quran.com/71/8](https://quran.com/71/8)
20. "They have disobeyed me and followed him whose wealth and children will not increase him except in loss" (71:21); "already they have misled many" (71:24) — [quran.com/71/21](https://quran.com/71/21)

**E. The turning point and his duas**
21. Revelation: "No one will believe from your people except those who have already believed, so do not be distressed by what they have been doing" (11:36) — [quran.com/11/36](https://quran.com/11/36)
22. Duas (the Quran does not give their order; grouped here):
   - "My Lord, support me because they have denied me" (23:26) — [quran.com/23/26](https://quran.com/23/26)
   - "My Lord, indeed my people have denied me. Then judge between me and them with decisive judgement and save me and those with me of the believers" (26:117-118) — [quran.com/26/117](https://quran.com/26/117)
   - "So he invoked his Lord, 'Indeed, I am overpowered, so help'" (54:10); Arabic أَنِّي مَغۡلُوبٞ فَٱنتَصِرۡ; Maududi in appendix — [quran.com/54/10](https://quran.com/54/10)
   - "My Lord, do not leave upon the earth from among the disbelievers an inhabitant. Indeed, if You leave them, they will mislead Your servants and not beget except [every] wicked one and [confirmed] disbeliever" (71:26-27) — [quran.com/71/26](https://quran.com/71/26)
   - "My Lord, forgive me and my parents and whoever enters my house a believer and the believing men and believing women" (71:28) — [quran.com/71/28](https://quran.com/71/28)
23. The answer: "And [mention] Noah, when he called [to Allah] before [that time], so We responded to him and saved him and his family from the great flood" (21:76); "Noah had certainly called Us, and [We are] the best of responders" (37:75) — [quran.com/21/76](https://quran.com/21/76), [quran.com/37/75](https://quran.com/37/75)

**F. Building the ark**
24. Command: "And construct the ship under Our observation and Our inspiration and do not address Me concerning those who have wronged; indeed, they are [to be] drowned" (11:37; also 23:27) — [quran.com/11/37](https://quran.com/11/37). Arabic: وَٱصۡنَعِ ٱلۡفُلۡكَ بِأَعۡيُنِنَا وَوَحۡيِنَا
25. Material: "We carried him on a [construction of] planks and nails" (54:13); Arabic ذَاتِ أَلۡوَٰحٖ وَدُسُرٖ — [quran.com/54/13](https://quran.com/54/13)
26. The chiefs passing by: "whenever an assembly of the eminent of his people passed by him, they ridiculed him. He said, 'If you ridicule us, then we will ridicule you just as you ridicule. And you are going to know who will get a punishment that will disgrace him…'" (11:38-39) — [quran.com/11/38](https://quran.com/11/38). SENSITIVE (rule 15): Sahih says "ridiculed" and Maududi says "مذاق اڑاتا تھا". Do NOT use these words in narration or captions. Neutral wording: "Whenever the chiefs passed by, they said things about him and his ship. He answered: 'Soon you will know…'" (11:39). Show the chiefs walking past the half-built hull (non-holy people), never Nuh AS.

**G. The flood begins**
27. "Until when Our command came and the oven overflowed" (11:40; 23:27 "when Our command comes and the oven overflows") — Arabic وَفَارَ ٱلتَّنُّورُ — [quran.com/11/40](https://quran.com/11/40). The Quran does not explain which oven or where.
28. Sky and earth: "We opened the gates of the heaven with rain pouring down. And caused the earth to burst with springs, and the waters met for a matter already predestined" (54:11-12); "when the water overflowed" (69:11) — [quran.com/54/11](https://quran.com/54/11)

**H. Who boarded**
29. "Load upon the ship of each [creature] two mates and your family, except those about whom the word has preceded, and [include] whoever has believed. But none had believed with him, except a few" (11:40) — [quran.com/11/40](https://quran.com/11/40)
30. Words at boarding: "Embark therein; in the name of Allah is its course and its anchorage. Indeed, my Lord is Forgiving and Merciful" (11:41) — [quran.com/11/41](https://quran.com/11/41)
31. Dua taught for boarding: "And when you have boarded the ship, you and those with you, then say, 'Praise to Allah who has saved us from the wrongdoing people.' And say, 'My Lord, let me land at a blessed landing place, and You are the best to accommodate [us]'" (23:28-29) — [quran.com/23/28](https://quran.com/23/28)

**I. The waves and the son (emotional climax)**
32. "And it sailed with them through waves like mountains, and Noah called to his son who was apart [from them], 'O my son, come aboard with us and be not with the disbelievers'" (11:42) — [quran.com/11/42](https://quran.com/11/42)
33. "[But] he said, 'I will take refuge on a mountain to protect me from the water.' [Noah] said, 'There is no protector today from the decree of Allah, except for whom He gives mercy.' And the waves came between them, and he was among the drowned" (11:43) — [quran.com/11/43](https://quran.com/11/43)

**J. The water stops; the ark rests**
34. "And it was said, 'O earth, swallow your water, and O sky, withhold [your rain].' And the water subsided, and the matter was accomplished, and the ship came to rest on the [mountain of] Judiyy. And it was said, 'Away with the wrongdoing people'" (11:44) — [quran.com/11/44](https://quran.com/11/44). Maududi: "حکم ہوا 'اے زمین، اپنا سارا پانی نگل جا اور اے آسمان، رک جا' چنانچہ پانی زمین میں بیٹھ گیا، فیصلہ چکا دیا گیا، کشتی جودی پر ٹک گئی"
35. "Sailing under Our observation as reward for he who had been denied" (54:14) — [quran.com/54/14](https://quran.com/54/14)

**K. Nuh's plea for his son and Allah's answer** (in the Hud passage this comes after 11:44)
36. "And Noah called to his Lord and said, 'My Lord, indeed my son is of my family; and indeed, Your promise is true; and You are the most just of judges'" (11:45) — [quran.com/11/45](https://quran.com/11/45)
37. "He said, 'O Noah, indeed he is not of your family; indeed, he is [one whose] work was other than righteous, so ask Me not for that about which you have no knowledge. Indeed, I advise you, lest you be among the ignorant'" (11:46) — [quran.com/11/46](https://quran.com/11/46)
38. "[Noah] said, 'My Lord, I seek refuge in You from asking that of which I have no knowledge. And unless You forgive me and have mercy upon me, I will be among the losers'" (11:47) — [quran.com/11/47](https://quran.com/11/47)

**L. Descent with peace**
39. "It was said, 'O Noah, disembark in security from Us and blessings upon you and upon nations [descending] from those with you. But other nations [of them] We will grant enjoyment; then there will touch them from Us a painful punishment'" (11:48) — [quran.com/11/48](https://quran.com/11/48)
40. Saved: "So We saved him and those who were with him in the ship. And We drowned those who denied Our signs. Indeed, they were a blind people" (7:64); "made them successors" (10:73); "We saved him and those with him in the laden ship. Then We drowned thereafter the remaining ones" (26:119-120); "We drowned them, all together" (21:77); "Because of their sins they were drowned and put into the Fire" (71:25) — [quran.com/7/64](https://quran.com/7/64), [quran.com/71/25](https://quran.com/71/25)
41. His descendants remain: "And We made his descendants those remaining [on the earth]" (37:77) — [quran.com/37/77](https://quran.com/37/77)

**M. The legacy (ending lines)**
42. Sign for the worlds: "We saved him and the companions of the ship, and We made it a sign for the worlds" (29:15); "And We left it as a sign, so is there any who will remember?" (54:15) — [quran.com/29/15](https://quran.com/29/15), [quran.com/54/15](https://quran.com/54/15)
43. "And left for him [favorable mention] among later generations: Peace upon Noah among the worlds. Indeed, We thus reward the doers of good. Indeed, he was of Our believing servants" (37:78-81); Arabic سَلَٰمٌ عَلَىٰ نُوحٖ فِي ٱلۡعَٰلَمِينَ — [quran.com/37/79](https://quran.com/37/79)
44. "Indeed, he was a grateful servant" (17:3); Arabic إِنَّهُۥ كَانَ عَبۡدٗا شَكُورٗا — [quran.com/17/3](https://quran.com/17/3)
45. Chosen: "Allah chose Adam and Noah and the family of Abraham and the family of 'Imran over the worlds" (3:33) — [quran.com/3/33](https://quran.com/3/33)
46. Closing to the Prophet ﷺ: "That is from the news of the unseen which We reveal to you… So be patient; indeed, the [best] outcome is for the righteous" (11:49) — [quran.com/11/49](https://quran.com/11/49)

**N. The wife (separate lesson)**
47. "Allah presents an example of those who disbelieved: the wife of Noah and the wife of Lot. They were under two of Our righteous servants but betrayed them, so those prophets did not avail them from Allah at all, and it was said, 'Enter the Fire with those who enter'" (66:10) — [quran.com/66/10](https://quran.com/66/10)

### Inferences
- The best film climax (rule 16 cold open) is 11:42-43: the waves "like mountains", the father's call "O my son, come aboard with us", the answer "a mountain will protect me", and "the waves came between them". The big held question could be: "Why did Allah tell Nuh AS: he is not of your family?" — paid off by 11:46 (his deeds, not his blood) and 11:47 (Nuh AS at once seeks refuge and asks forgiveness).
- Hud places 11:44 (water stops, ark on Judi) BEFORE 11:45-47 (the plea for the son). A script may show the plea after the storm, following the Quran's order.
- 54:10 "Indeed, I am overpowered, so help" is the shortest, strongest dua line. Maududi renders it "میں مغلوب ہو چکا، اب تو اِن سے انتقام لے" (Arabic فَٱنتَصِرۡ = "so help / take victory"); quote Maududi exactly on screen or narrate in plain Urdu without quote marks.
- 71:10-12 (forgiveness brings rain, wealth, children, gardens, rivers) is a natural closing lesson for the audience today.
- The "lowest of us" objection (11:27, 26:111) and his refusal to drive the poor believers away (11:29-30, 26:114) is a strong scene for the "trust" theme.

### Gaps
- The Quran does not give a single chronology; the placement of the duas (23:26, 26:117-118, 54:10, 71:26-28) relative to each other and to 11:36 is a reconstruction.

## 3. Exact Arabic for key phrases (verified substrings of the Uthmani text)

### Takeaway
Each phrase below was copied by script from the Uthmani Arabic in quran.json and checked to be an exact substring of its verse; use these strings for eleven_v3 TTS and on-screen Arabic, then check with speech-to-text (CLAUDE.md rule 3).

### Cited Findings
(Arabic table is generated by script below; Sahih / Maududi follow each line.)
- 11:44: يَـٰٓأَرۡضُ ٱبۡلَعِي مَآءَكِ وَيَٰسَمَآءُ أَقۡلِعِي — "O earth, swallow your water, and O sky, withhold [your rain]" — Maududi (whole verse): حکم ہوا "اے زمین، اپنا سارا پانی نگل جا اور اے آسمان، رک جا" چنانچہ پانی زمین میں بیٹھ گیا، فیصلہ چکا دیا گیا، کشتی جودی پر ٹک گئی، اور کہہ دیا گیا کہ دور ہوئی ظالموں کی قو م — [quran.com/11/44](https://quran.com/11/44)
- 11:44: وَٱسۡتَوَتۡ عَلَى ٱلۡجُودِيِّ — "and the ship came to rest on the [mountain of] Judiyy" — Maududi (whole verse): حکم ہوا "اے زمین، اپنا سارا پانی نگل جا اور اے آسمان، رک جا" چنانچہ پانی زمین میں بیٹھ گیا، فیصلہ چکا دیا گیا، کشتی جودی پر ٹک گئی، اور کہہ دیا گیا کہ دور ہوئی ظالموں کی قو م — [quran.com/11/44](https://quran.com/11/44)
- 54:10: أَنِّي مَغۡلُوبٞ فَٱنتَصِرۡ — "Indeed, I am overpowered, so help" — Maududi (whole verse): آخر کار اُس نے اپنے رب کو پکارا کہ "میں مغلوب ہو چکا، اب تو اِن سے انتقام لے — [quran.com/54/10](https://quran.com/54/10)
- 11:41: بِسۡمِ ٱللَّهِ مَجۡرٜىٰهَا وَمُرۡسَىٰهَآ — "in the name of Allah is its course and its anchorage" — Maududi (whole verse): نوحؑ نے کہا "سوار ہو جاؤ اِس میں، اللہ ہی کے نام سے ہے اس کا چلنا بھی اور اس کا ٹھیرنا بھی، میرا رب بڑا غفور و رحیم ہے — [quran.com/11/41](https://quran.com/11/41)
- 71:10: ٱسۡتَغۡفِرُواْ رَبَّكُمۡ إِنَّهُۥ كَانَ غَفَّارٗا — "Ask forgiveness of your Lord. Indeed, He is ever a Perpetual Forgiver" — Maududi (whole verse): میں نے کہا اپنے رب سے معافی مانگو، بے شک وہ بڑا معاف کرنے والا ہے — [quran.com/71/10](https://quran.com/71/10)
- 11:42: يَٰبُنَيَّ ٱرۡكَب مَّعَنَا وَلَا تَكُن مَّعَ ٱلۡكَٰفِرِينَ — "O my son, come aboard with us and be not with the disbelievers" — Maududi (whole verse): کشتی ان لوگوں کو لیے چلی جا رہی تھی اور ایک ایک موج پہاڑ کی طرح اٹھ رہی تھی نوحؑ کا بیٹا دور فاصلے پر تھا نوحؑ نے پکار کر کہا "بیٹا، ہمارے ساتھ سوار ہو جا، کافروں کے ساتھ نہ رہ — [quran.com/11/42](https://quran.com/11/42)
- 11:42: فِي مَوۡجٖ كَٱلۡجِبَالِ — "through waves like mountains" — Maududi (whole verse): کشتی ان لوگوں کو لیے چلی جا رہی تھی اور ایک ایک موج پہاڑ کی طرح اٹھ رہی تھی نوحؑ کا بیٹا دور فاصلے پر تھا نوحؑ نے پکار کر کہا "بیٹا، ہمارے ساتھ سوار ہو جا، کافروں کے ساتھ نہ رہ — [quran.com/11/42](https://quran.com/11/42)
- 11:43: لَا عَاصِمَ ٱلۡيَوۡمَ مِنۡ أَمۡرِ ٱللَّهِ إِلَّا مَن رَّحِمَ — "There is no protector today from the decree of Allah, except for whom He gives mercy" — Maududi (whole verse): اُس نے پلٹ کر جواب دیا "میں ابھی ایک پہاڑ پر چڑھا جاتا ہوں جو مجھے پانی سے بچا لے گا" نوحؑ نے کہا، آج کوئی چیز اللہ کے حکم سے بچانے والی نہیں ہے سوائے اِس کے کہ اللہ ہی کسی پر رحم فرمائے" اتنے میں ایک موج دونوں کے درمیان حائل ہو گئی اور وہ بھی ڈوبنے والوں میں شامل ہو گیا — [quran.com/11/43](https://quran.com/11/43)
- 11:43: وَحَالَ بَيۡنَهُمَا ٱلۡمَوۡجُ — "And the waves came between them" — Maududi (whole verse): اُس نے پلٹ کر جواب دیا "میں ابھی ایک پہاڑ پر چڑھا جاتا ہوں جو مجھے پانی سے بچا لے گا" نوحؑ نے کہا، آج کوئی چیز اللہ کے حکم سے بچانے والی نہیں ہے سوائے اِس کے کہ اللہ ہی کسی پر رحم فرمائے" اتنے میں ایک موج دونوں کے درمیان حائل ہو گئی اور وہ بھی ڈوبنے والوں میں شامل ہو گیا — [quran.com/11/43](https://quran.com/11/43)
- 11:40: وَفَارَ ٱلتَّنُّورُ — "and the oven overflowed" — Maududi (whole verse): یہاں تک کہ جب ہمارا حکم آگیا اور وہ تنو ر ابل پڑا تو ہم نے کہا "ہر قسم کے جانوروں کا ایک ایک جوڑا کشتی میں رکھ لو، اپنے گھر والوں کو بھی سوائے اُن اشخاص کے جن کی نشان دہی پہلے کی جا چکی ہے اس میں سوار کرا دو اور ان لوگوں کو بھی بٹھا لو جو ایمان لائے ہیں" اور تھوڑے ہی لوگ تھے جو نوحؑ کے ساتھ ایمان لائے تھے — [quran.com/11/40](https://quran.com/11/40)
- 29:14: أَلۡفَ سَنَةٍ إِلَّا خَمۡسِينَ عَامٗا — "a thousand years minus fifty years" — Maududi (whole verse): ہم نے نوحؑ کو اس کی قوم کی طرف بھیجا اور وہ پچاس کم ایک ہزار برس اُن کے درمیان رہا آخر کار اُن لوگوں کو طوفان نے آ گھیرا اس حال میں کہ وہ ظالم تھے — [quran.com/29/14](https://quran.com/29/14)
- 23:28: ٱلۡحَمۡدُ لِلَّهِ ٱلَّذِي نَجَّىٰنَا مِنَ ٱلۡقَوۡمِ ٱلظَّـٰلِمِينَ — "Praise to Allah who has saved us from the wrongdoing people" — Maududi (whole verse): پھر جب تو اپنے ساتھیوں سمیت کشتی پر سوار ہو جائے تو کہہ، شکر ہے اُس خدا کا جس نے ہمیں ظالم لوگوں سے نجات دی — [quran.com/23/28](https://quran.com/23/28)
- 23:29: رَّبِّ أَنزِلۡنِي مُنزَلٗا مُّبَارَكٗا وَأَنتَ خَيۡرُ ٱلۡمُنزِلِينَ — "My Lord, let me land at a blessed landing place, and You are the best to accommodate [us]" — Maududi (whole verse): اور کہہ، پروردگار، مجھ کو برکت والی جگہ اتار اور تُو بہترین جگہ دینے والا ہے — [quran.com/23/29](https://quran.com/23/29)
- 71:28: رَّبِّ ٱغۡفِرۡ لِي وَلِوَٰلِدَيَّ — "My Lord, forgive me and my parents" — Maududi (whole verse): میرے رب، مجھے اور میرے والدین کو اور ہر اس شخص کو جو میرے گھر میں مومن کی حیثیت سے داخل ہوا ہے، اور سب مومن مردوں اور عورتوں کو معاف فرما دے، اور ظالموں کے لیے ہلاکت کے سوا کسی چیز میں اضافہ نہ کر — [quran.com/71/28](https://quran.com/71/28)
- 37:79: سَلَٰمٌ عَلَىٰ نُوحٖ فِي ٱلۡعَٰلَمِينَ — "Peace upon Noah among the worlds" — Maududi (whole verse): سلام ہے نوحؑ پر تمام دنیا والوں میں — [quran.com/37/79](https://quran.com/37/79)
- 17:3: إِنَّهُۥ كَانَ عَبۡدٗا شَكُورٗا — "Indeed, he was a grateful servant" — Maududi (whole verse): تم اُن لوگوں کی اولاد ہو جنہیں ہم نے نوحؑ کے ساتھ کشتی پر سوار کیا تھا، اور نوحؑ ایک شکر گزار بندہ تھا — [quran.com/17/3](https://quran.com/17/3)
- 11:46: إِنَّهُۥ لَيۡسَ مِنۡ أَهۡلِكَ — "indeed he is not of your family" — Maududi (whole verse): جواب میں ارشاد ہوا "اے نوحؑ، وہ تیرے گھر والوں میں سے نہیں ہے، وہ تو ایک بگڑا ہوا کام ہے، لہٰذا تو اُس بات کی مجھ سے درخواست نہ کر جس کی حقیقت تو نہیں جانتا، میں تجھے نصیحت کرتا ہوں کہ اپنے آپ کو جاہلوں کی طرح نہ بنا لے — [quran.com/11/46](https://quran.com/11/46)

### Inferences
- 11:41 carries a small high-alif mark in مَجۡرٜىٰهَا (Hafs reading "majreeha" with imalah). TTS may misread it; consider the simpler spelling بِسْمِ اللَّهِ مَجْرَاهَا وَمُرْسَاهَا for voice only and keep the Uthmani text on screen, then verify with speech-to-text.

### Gaps
- None.

## 4. What the Quran does NOT say (so the script must not claim it)

### Takeaway
Many popular details come from Isra'iliyyat or the Bible, not the Quran; leave them out or say "the Quran does not say".

### Cited Findings
- Son's name: the Quran only says "his son" (ٱبۡنَهُۥ, 11:42) and "my son is of my family" (11:45); it gives no name — [quran.com/11/42](https://quran.com/11/42)
- Size or shape of the ark: not given; only "planks and nails" (54:13), "the ship" / "the laden ship" (26:119) — [quran.com/54/13](https://quran.com/54/13)
- Number aboard: not given; only "none had believed with him, except a few" (11:40) — [quran.com/11/40](https://quran.com/11/40)
- Animals: only "of each [creature] two mates" (11:40; 23:27); which animals and how many kinds is not stated — [quran.com/23/27](https://quran.com/23/27)
- The oven: "the oven overflowed" (11:40); which oven, whose, or where is not stated — [quran.com/11/40](https://quran.com/11/40)
- Al-Judi: "the ship came to rest on the [mountain of] Judiyy" (11:44); the Quran does not say where Judi is ("mountain of" is a translator's bracket) — [quran.com/11/44](https://quran.com/11/44)
- How long the flood lasted, how high the water rose, whether it covered the whole earth: not stated.
- No raven, dove or olive branch (those are from Genesis), no rainbow covenant: not in the Quran.
- Where he built the ark, how long building took, the people's children, the name of his people's land: not stated.
- The wife (66:10): the Quran says she "betrayed" and will enter the Fire; it does not say how she betrayed, nor that she was left behind in the flood. 11:40 "except those about whom the word has preceded" does not name who they were — [quran.com/66/10](https://quran.com/66/10)
- His total age: not stated; 29:14 gives only the time "among them" (950 years).
- What the idols Wadd, Suwa', Yaghuth, Ya'uq and Nasr looked like or where they came from: names only (71:23). (A Bukhari report about them belongs in the hadith note, not here.)

### Inferences
- Visuals: the ark can be shown as a large wooden ship of planks and nails, with no claimed size; animals in pairs are fine (11:40); never show Nuh AS, his family members who believed, or any believer as an identifiable holy figure; drowning crowds, distant chiefs, the empty dark sea and the mountain-like waves are all usable.
- RESPECT WORDING (CLAUDE.md rule 15) applies to 11:38 (ridiculed / مذاق اڑاتا), 23:25 and 54:9 (madness / madman / دیوانہ), 26:116 (stoned), 7:60 (clear error), 11:27 (liars). Narrate as "the chiefs said…", "they turned away", "they threatened him", without putting the insult on screen as a headline.

### Gaps
- Urdu Maududi references beyond those printed in the appendix were not checked against a printed Tafheem edition; the tanzil ur.maududi text is the translation only (no Tafheem commentary).

## Appendix: full texts of every verse (Arabic, Sahih International, Maududi Urdu)

### Takeaway
Printed by script from the local packages; copy from here for on-screen text and TTS. 11:35 is a parenthetical address about the Prophet Muhammad ﷺ inside the Nuh passage, not part of the Nuh story.

### Cited Findings

#### 3:33-34 (Ali 'Imran)

**3:33**
- AR: ۞إِنَّ ٱللَّهَ ٱصۡطَفَىٰٓ ءَادَمَ وَنُوحٗا وَءَالَ إِبۡرَٰهِيمَ وَءَالَ عِمۡرَٰنَ عَلَى ٱلۡعَٰلَمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Indeed, Allah chose Adam and Noah and the family of Abraham and the family of 'Imran over the worlds — [Sahih Intl](https://quran.com/3/33)
- UR: اللہ نے آدمؑ اور نوحؑ اور آل ابراہیم اور آل عمران کو تمام دنیا والوں پر ترجیح دے کر (اپنی رسالت کے لیے) منتخب کیا تھا — [Maududi](https://tanzil.net/trans/ur.maududi)

**3:34**
- AR: ذُرِّيَّةَۢ بَعۡضُهَا مِنۢ بَعۡضٖۗ وَٱللَّهُ سَمِيعٌ عَلِيمٌ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Descendants, some of them from others. And Allah is Hearing and Knowing — [Sahih Intl](https://quran.com/3/34)
- UR: یہ ایک سلسلے کے لوگ تھے، جو ایک دوسرے کی نسل سے پیدا ہوئے تھے اللہ سب کچھ سنتا اور جانتا ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 4:163 (An-Nisa)

**4:163**
- AR: ۞إِنَّآ أَوۡحَيۡنَآ إِلَيۡكَ كَمَآ أَوۡحَيۡنَآ إِلَىٰ نُوحٖ وَٱلنَّبِيِّـۧنَ مِنۢ بَعۡدِهِۦۚ وَأَوۡحَيۡنَآ إِلَىٰٓ إِبۡرَٰهِيمَ وَإِسۡمَٰعِيلَ وَإِسۡحَٰقَ وَيَعۡقُوبَ وَٱلۡأَسۡبَاطِ وَعِيسَىٰ وَأَيُّوبَ وَيُونُسَ وَهَٰرُونَ وَسُلَيۡمَٰنَۚ وَءَاتَيۡنَا دَاوُۥدَ زَبُورٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Indeed, We have revealed to you, [O Muhammad], as We revealed to Noah and the prophets after him. And we revealed to Abraham, Ishmael, Isaac, Jacob, the Descendants, Jesus, Job, Jonah, Aaron, and Solomon, and to David We gave the book [of Psalms] — [Sahih Intl](https://quran.com/4/163)
- UR: اے محمدؐ! ہم نے تمہاری طرف اُسی طرح وحی بھیجی ہے جس طرح نوحؑ اور اس کے بعد کے پیغمبروں کی طرف بھیجی تھی ہم نے ابراہیمؑ، اسماعیلؑ، اسحاقؑ، یعقوبؑ اور اولاد یعقوبؑ، عیسیٰؑ، ایوبؑ، یونسؑ، ہارونؑ اور سلیمانؑ کی طرف وحی بھیجی ہم نے داؤدؑ کو زبور دی — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 6:84 (Al-An'am)

**6:84**
- AR: وَوَهَبۡنَا لَهُۥٓ إِسۡحَٰقَ وَيَعۡقُوبَۚ كُلًّا هَدَيۡنَاۚ وَنُوحًا هَدَيۡنَا مِن قَبۡلُۖ وَمِن ذُرِّيَّتِهِۦ دَاوُۥدَ وَسُلَيۡمَٰنَ وَأَيُّوبَ وَيُوسُفَ وَمُوسَىٰ وَهَٰرُونَۚ وَكَذَٰلِكَ نَجۡزِي ٱلۡمُحۡسِنِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We gave to Abraham, Isaac and Jacob - all [of them] We guided. And Noah, We guided before; and among his descendants, David and Solomon and Job and Joseph and Moses and Aaron. Thus do We reward the doers of good — [Sahih Intl](https://quran.com/6/84)
- UR: پھر ہم نے ابراہیمؑ کو اسحاقؑ اور یعقوبؑ جیسی اولاد دی اور ہر ایک کو راہ راست دکھائی (وہی راہ راست جو) اس سے پہلے نوحؑ کو دکھائی تھی اور اُسی کی نسل سے ہم نے داؤدؑ، سلیمانؑ، ایوبؑ، یوسفؑ، موسیٰؑ اور ہارونؑ کو (ہدایت بخشی) اِس طرح ہم نیکو کاروں کو ان کی نیکی کا بدلہ دیتے ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 7:59-64 (Al-A'raf)

**7:59**
- AR: لَقَدۡ أَرۡسَلۡنَا نُوحًا إِلَىٰ قَوۡمِهِۦ فَقَالَ يَٰقَوۡمِ ٱعۡبُدُواْ ٱللَّهَ مَا لَكُم مِّنۡ إِلَٰهٍ غَيۡرُهُۥٓ إِنِّيٓ أَخَافُ عَلَيۡكُمۡ عَذَابَ يَوۡمٍ عَظِيمٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: We had certainly sent Noah to his people, and he said, "O my people, worship Allah; you have no deity other than Him. Indeed, I fear for you the punishment of a tremendous Day — [Sahih Intl](https://quran.com/7/59)
- UR: ہم نے نوحؑ کو اُس کی قوم کی طرف بھیجا اس نے کہا "اے برادران قوم، اللہ کی بندگی کرو، اُس کے سوا تمہارا کوئی خدا نہیں ہے میں تمہارے حق میں ایک ہولناک دن کے عذاب سے ڈرتا ہوں — [Maududi](https://tanzil.net/trans/ur.maududi)

**7:60**
- AR: قَالَ ٱلۡمَلَأُ مِن قَوۡمِهِۦٓ إِنَّا لَنَرَىٰكَ فِي ضَلَٰلٖ مُّبِينٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Said the eminent among his people, "Indeed, we see you in clear error — [Sahih Intl](https://quran.com/7/60)
- UR: اس کی قوم کے سرداروں نے جواب دیا "ہم کو تو یہ نظر آتا ہے کہ تم صریح گمراہی میں مبتلا ہو — [Maududi](https://tanzil.net/trans/ur.maududi)

**7:61**
- AR: قَالَ يَٰقَوۡمِ لَيۡسَ بِي ضَلَٰلَةٞ وَلَٰكِنِّي رَسُولٞ مِّن رَّبِّ ٱلۡعَٰلَمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [Noah] said, "O my people, there is not error in me, but I am a messenger from the Lord of the worlds — [Sahih Intl](https://quran.com/7/61)
- UR: نوحؑ نے کہا "اے برادران قوم، میں کسی گمراہی میں نہیں پڑا ہو ں بلکہ، میں رب العالمین کا رسول ہوں — [Maududi](https://tanzil.net/trans/ur.maududi)

**7:62**
- AR: أُبَلِّغُكُمۡ رِسَٰلَٰتِ رَبِّي وَأَنصَحُ لَكُمۡ وَأَعۡلَمُ مِنَ ٱللَّهِ مَا لَا تَعۡلَمُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: I convey to you the messages of my Lord and advise you; and I know from Allah what you do not know — [Sahih Intl](https://quran.com/7/62)
- UR: تمہیں اپنے رب کے پیغامات پہنچاتا ہوں، تمہارا خیر خواہ ہوں اور مجھے اللہ کی طرف سے وہ کچھ معلوم ہے جو تمھیں معلوم نہیں ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

**7:63**
- AR: أَوَعَجِبۡتُمۡ أَن جَآءَكُمۡ ذِكۡرٞ مِّن رَّبِّكُمۡ عَلَىٰ رَجُلٖ مِّنكُمۡ لِيُنذِرَكُمۡ وَلِتَتَّقُواْ وَلَعَلَّكُمۡ تُرۡحَمُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Then do you wonder that there has come to you a reminder from your Lord through a man from among you, that he may warn you and that you may fear Allah so you might receive mercy — [Sahih Intl](https://quran.com/7/63)
- UR: کیا تمہیں اس بات پر تعجب ہوا کہ تمہارے پاس خود تمہاری اپنی قوم کے ایک آدمی کے ذریعہ سے تمہارے رب کی یاد دہانی آئی تاکہ تمہیں خبردار کرے اور تم غلط روی سے بچ جاؤ اور تم پر رحم کیا جائے؟ — [Maududi](https://tanzil.net/trans/ur.maududi)

**7:64**
- AR: فَكَذَّبُوهُ فَأَنجَيۡنَٰهُ وَٱلَّذِينَ مَعَهُۥ فِي ٱلۡفُلۡكِ وَأَغۡرَقۡنَا ٱلَّذِينَ كَذَّبُواْ بِـَٔايَٰتِنَآۚ إِنَّهُمۡ كَانُواْ قَوۡمًا عَمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: But they denied him, so We saved him and those who were with him in the ship. And We drowned those who denied Our signs. Indeed, they were a blind people — [Sahih Intl](https://quran.com/7/64)
- UR: مگر انہوں نے اس کو جھٹلا دیا آخر کار ہم نے اسے اور اس کے ساتھیوں کو ایک کشتی میں نجات دی اور اُن لوگوں کو ڈبو دیا جنہوں نے ہماری آیات کو جھٹلایا تھا، یقیناً وہ اندھے لوگ تھے — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 7:69 (Al-A'raf)

**7:69**
- AR: أَوَعَجِبۡتُمۡ أَن جَآءَكُمۡ ذِكۡرٞ مِّن رَّبِّكُمۡ عَلَىٰ رَجُلٖ مِّنكُمۡ لِيُنذِرَكُمۡۚ وَٱذۡكُرُوٓاْ إِذۡ جَعَلَكُمۡ خُلَفَآءَ مِنۢ بَعۡدِ قَوۡمِ نُوحٖ وَزَادَكُمۡ فِي ٱلۡخَلۡقِ بَصۜۡطَةٗۖ فَٱذۡكُرُوٓاْ ءَالَآءَ ٱللَّهِ لَعَلَّكُمۡ تُفۡلِحُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Then do you wonder that there has come to you a reminder from your Lord through a man from among you, that he may warn you? And remember when He made you successors after the people of Noah and increased you in stature extensively. So remember the favors of Allah that you might succeed — [Sahih Intl](https://quran.com/7/69)
- UR: کیا تمہیں اس بات پر تعجب ہوا کہ تمہارے پاس خود تمہاری اپنی قوم کے ایک آدمی کے ذریعہ سے تمہارے رب کی یاد دہانی آئی تاکہ وہ تمھیں خبردار کرے؟ بھول نہ جاؤ کہ تمہارے رب نے نوحؑ کی قوم کے بعد تم کو اُس کا جانشین بنایا اور تمہیں خوب تنو مند کیا، پس اللہ کی قدرت کے کرشموں کو یاد رکھو، امید ہے کہ فلاح پاؤ گے — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 9:70 (At-Tawbah)

**9:70**
- AR: أَلَمۡ يَأۡتِهِمۡ نَبَأُ ٱلَّذِينَ مِن قَبۡلِهِمۡ قَوۡمِ نُوحٖ وَعَادٖ وَثَمُودَ وَقَوۡمِ إِبۡرَٰهِيمَ وَأَصۡحَٰبِ مَدۡيَنَ وَٱلۡمُؤۡتَفِكَٰتِۚ أَتَتۡهُمۡ رُسُلُهُم بِٱلۡبَيِّنَٰتِۖ فَمَا كَانَ ٱللَّهُ لِيَظۡلِمَهُمۡ وَلَٰكِن كَانُوٓاْ أَنفُسَهُمۡ يَظۡلِمُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Has there not reached them the news of those before them - the people of Noah and [the tribes of] 'Aad and Thamud and the people of Abraham and the companions of Madyan and the towns overturned? Their messengers came to them with clear proofs. And Allah would never have wronged them, but they were wronging themselves — [Sahih Intl](https://quran.com/9/70)
- UR: کیا اِن لوگوں کو اپنے پیش روؤں کی تاریخ نہیں پہنچی؟ نوحؑ کی قوم، عاد، ثمود، ابراہیمؑ کی قوم، مدین کے لوگ اور وہ بستیاں جنہیں الٹ دیا گیا اُن کے رسول ان کے پاس کھلی کھلی نشانیاں لے کر آئے، پھر یہ اللہ کا کام نہ تھا کہ ان پر ظلم کرتا مگر وہ آپ ہی اپنے اوپر ظلم کرنے والے تھے — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 10:71-73 (Yunus)

**10:71**
- AR: ۞وَٱتۡلُ عَلَيۡهِمۡ نَبَأَ نُوحٍ إِذۡ قَالَ لِقَوۡمِهِۦ يَٰقَوۡمِ إِن كَانَ كَبُرَ عَلَيۡكُم مَّقَامِي وَتَذۡكِيرِي بِـَٔايَٰتِ ٱللَّهِ فَعَلَى ٱللَّهِ تَوَكَّلۡتُ فَأَجۡمِعُوٓاْ أَمۡرَكُمۡ وَشُرَكَآءَكُمۡ ثُمَّ لَا يَكُنۡ أَمۡرُكُمۡ عَلَيۡكُمۡ غُمَّةٗ ثُمَّ ٱقۡضُوٓاْ إِلَيَّ وَلَا تُنظِرُونِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And recite to them the news of Noah, when he said to his people, "O my people, if my residence and my reminding of the signs of Allah has become burdensome upon you - then I have relied upon Allah. So resolve upon your plan and [call upon] your associates. Then let not your plan be obscure to you. Then carry it out upon me and do not give me respite — [Sahih Intl](https://quran.com/10/71)
- UR: اِن کو نوحؑ کا قصہ سناؤ، اُس وقت کا قصہ جب اُس نے اپنی قوم سے کہا تھا کہ “اے برادران قوم، اگر میرا تمہارے درمیان رہنا اور اللہ کی آیات سنا سنا کر تمہیں غفلت سے بیدار کرنا تمہارے لیے ناقابل برداشت ہو گیا ہے تو میرا بھروسہ اللہ پر ہے، تم اپنے ٹھیرائے ہوئے شریکوں کو ساتھ لے کر ایک متفقہ فیصلہ کر لو اور جو منصوبہ تمہارے پیش نظر ہو اس کو خوب سوچ سمجھ لو تاکہ اس کا کو ئی پہلو تمہاری نگاہ سے پوشیدہ نہ رہے، پھر میرے خلاف اس کو عمل میں لے آؤ اور مجھے ہرگز مہلت نہ دو — [Maududi](https://tanzil.net/trans/ur.maududi)

**10:72**
- AR: فَإِن تَوَلَّيۡتُمۡ فَمَا سَأَلۡتُكُم مِّنۡ أَجۡرٍۖ إِنۡ أَجۡرِيَ إِلَّا عَلَى ٱللَّهِۖ وَأُمِرۡتُ أَنۡ أَكُونَ مِنَ ٱلۡمُسۡلِمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And if you turn away [from my advice] then no payment have I asked of you. My reward is only from Allah, and I have been commanded to be of the Muslims — [Sahih Intl](https://quran.com/10/72)
- UR: تم نے میری نصیحت سے منہ موڑا (تو میرا کیا نقصان کیا) میں تم سے کسی اجر کا طلب گار نہ تھا، میرا اجر تو اللہ کے ذمہ ہے اور مجھے حکم دیا گیا ہے کہ (خواہ کوئی مانے یا نہ مانے) میں خود مسلم بن کر رہوں — [Maududi](https://tanzil.net/trans/ur.maududi)

**10:73**
- AR: فَكَذَّبُوهُ فَنَجَّيۡنَٰهُ وَمَن مَّعَهُۥ فِي ٱلۡفُلۡكِ وَجَعَلۡنَٰهُمۡ خَلَـٰٓئِفَ وَأَغۡرَقۡنَا ٱلَّذِينَ كَذَّبُواْ بِـَٔايَٰتِنَاۖ فَٱنظُرۡ كَيۡفَ كَانَ عَٰقِبَةُ ٱلۡمُنذَرِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And they denied him, so We saved him and those with him in the ship and made them successors, and We drowned those who denied Our signs. Then see how was the end of those who were warned — [Sahih Intl](https://quran.com/10/73)
- UR: انہوں نے اسے جھٹلایا اور نتیجہ یہ ہوا کہ ہم نے اسے اور اُن لوگوں کو جو اس کے ساتھ کشتی میں تھے، بچا لیا اور انہی کو زمین میں جانشین بنایا اور ان سب لوگوں کو غرق کر دیا جنہوں نے ہماری آیات کو جھٹلایا تھا پس دیکھ لو کہ جنہیں متنبہ کیا گیا تھا (اور پھر بھی انہوں نے مان کر نہ دیا) اُن کا کیا انجام ہوا — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 11:25-49 (Hud)

**11:25**
- AR: وَلَقَدۡ أَرۡسَلۡنَا نُوحًا إِلَىٰ قَوۡمِهِۦٓ إِنِّي لَكُمۡ نَذِيرٞ مُّبِينٌ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We had certainly sent Noah to his people, [saying], "Indeed, I am to you a clear warner — [Sahih Intl](https://quran.com/11/25)
- UR: (اور ایسے ہی حالات تھے جب) ہم نے نوحؑ کو اُس کی قوم کی طرف بھیجا تھا (اُس نے کہا) "میں تم لوگوں کو صاف صاف خبردار کرتا ہوں — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:26**
- AR: أَن لَّا تَعۡبُدُوٓاْ إِلَّا ٱللَّهَۖ إِنِّيٓ أَخَافُ عَلَيۡكُمۡ عَذَابَ يَوۡمٍ أَلِيمٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: That you not worship except Allah. Indeed, I fear for you the punishment of a painful day — [Sahih Intl](https://quran.com/11/26)
- UR: کہ اللہ کے سوا کسی کی بندگی نہ کرو ورنہ مجھے اندیشہ ہے کہ تم پر ایک روز دردناک عذاب آئے گا — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:27**
- AR: فَقَالَ ٱلۡمَلَأُ ٱلَّذِينَ كَفَرُواْ مِن قَوۡمِهِۦ مَا نَرَىٰكَ إِلَّا بَشَرٗا مِّثۡلَنَا وَمَا نَرَىٰكَ ٱتَّبَعَكَ إِلَّا ٱلَّذِينَ هُمۡ أَرَاذِلُنَا بَادِيَ ٱلرَّأۡيِ وَمَا نَرَىٰ لَكُمۡ عَلَيۡنَا مِن فَضۡلِۭ بَلۡ نَظُنُّكُمۡ كَٰذِبِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: So the eminent among those who disbelieved from his people said, "We do not see you but as a man like ourselves, and we do not see you followed except by those who are the lowest of us [and] at first suggestion. And we do not see in you over us any merit; rather, we think you are liars — [Sahih Intl](https://quran.com/11/27)
- UR: جواب میں اُس کی قوم کے سردار، جنہوں نے اس کی بات ماننے سے انکار کیا تھا، بولے "ہماری نظر میں تو تم اس کے سوا کچھ نہیں ہو کہ بس ایک انسان ہو ہم جیسے اور ہم دیکھ رہے ہیں کہ ہماری قوم میں سے بس اُن لوگوں نے جو ہمارے ہاں اراذل تھے بے سوچے سمجھے تمہاری پیروی اختیار کر لی ہے اور ہم کوئی چیز بھی ایسی نہیں پاتے جس میں تم لوگ ہم سے کچھ بڑھے ہوئے ہو، بلکہ ہم تو تمہیں جھوٹا سمجھتے ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:28**
- AR: قَالَ يَٰقَوۡمِ أَرَءَيۡتُمۡ إِن كُنتُ عَلَىٰ بَيِّنَةٖ مِّن رَّبِّي وَءَاتَىٰنِي رَحۡمَةٗ مِّنۡ عِندِهِۦ فَعُمِّيَتۡ عَلَيۡكُمۡ أَنُلۡزِمُكُمُوهَا وَأَنتُمۡ لَهَا كَٰرِهُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He said, "O my people have you considered: if I should be upon clear evidence from my Lord while He has given me mercy from Himself but it has been made unapparent to you, should we force it upon you while you are averse to it — [Sahih Intl](https://quran.com/11/28)
- UR: اس نے کہا "اے برادران قوم، ذرا سوچو تو سہی کہ اگر میں اپنے رب کی طرف سے ایک کھلی شہادت پر قائم تھا اور پھر اس نے مجھ کو اپنی خاص رحمت سے بھی نواز دیا مگر وہ تم کو نظر نہ آئی تو آخر ہمارے پاس کیا ذریعہ ہے کہ تم ماننا نہ چاہو اور ہم زبردستی اس کو تمہارے سر چپیک دیں؟ — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:29**
- AR: وَيَٰقَوۡمِ لَآ أَسۡـَٔلُكُمۡ عَلَيۡهِ مَالًاۖ إِنۡ أَجۡرِيَ إِلَّا عَلَى ٱللَّهِۚ وَمَآ أَنَا۠ بِطَارِدِ ٱلَّذِينَ ءَامَنُوٓاْۚ إِنَّهُم مُّلَٰقُواْ رَبِّهِمۡ وَلَٰكِنِّيٓ أَرَىٰكُمۡ قَوۡمٗا تَجۡهَلُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And O my people, I ask not of you for it any wealth. My reward is not but from Allah. And I am not one to drive away those who have believed. Indeed, they will meet their Lord, but I see that you are a people behaving ignorantly — [Sahih Intl](https://quran.com/11/29)
- UR: اور اے برادران قوم، میں اِس کام پر تم سے کوئی مال نہیں مانگتا، میرا اجر تو اللہ کے ذمہ ہے اور میں اُن لوگوں کو دھکے دینے سے بھی رہا جنہوں نے میری بات مانی ہے، وہ آپ ہی اپنے رب کے حضور جانے والے ہیں مگر میں دیکھتا ہوں کہ تم لوگ جہالت برت رہے ہو — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:30**
- AR: وَيَٰقَوۡمِ مَن يَنصُرُنِي مِنَ ٱللَّهِ إِن طَرَدتُّهُمۡۚ أَفَلَا تَذَكَّرُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And O my people, who would protect me from Allah if I drove them away? Then will you not be reminded — [Sahih Intl](https://quran.com/11/30)
- UR: اور اے قوم، اگر میں اِن لوگوں کو دھتکار دوں تو خدا کی پکڑ سے کون مجھے بچانے آئے گا؟ تم لوگوں کی سمجھ میں کیا اتنی بات بھی نہیں آتی؟ — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:31**
- AR: وَلَآ أَقُولُ لَكُمۡ عِندِي خَزَآئِنُ ٱللَّهِ وَلَآ أَعۡلَمُ ٱلۡغَيۡبَ وَلَآ أَقُولُ إِنِّي مَلَكٞ وَلَآ أَقُولُ لِلَّذِينَ تَزۡدَرِيٓ أَعۡيُنُكُمۡ لَن يُؤۡتِيَهُمُ ٱللَّهُ خَيۡرًاۖ ٱللَّهُ أَعۡلَمُ بِمَا فِيٓ أَنفُسِهِمۡ إِنِّيٓ إِذٗا لَّمِنَ ٱلظَّـٰلِمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And I do not tell you that I have the depositories [containing the provision] of Allah or that I know the unseen, nor do I tell you that I am an angel, nor do I say of those upon whom your eyes look down that Allah will never grant them any good. Allah is most knowing of what is within their souls. Indeed, I would then be among the wrongdoers — [Sahih Intl](https://quran.com/11/31)
- UR: اور میں تم سے نہیں کہتا کہ میرے پاس اللہ کے خزانے ہیں، نہ یہ کہتا ہوں کہ میں غیب کا علم رکھتا ہوں، نہ یہ میرا دعویٰ ہے کہ میں فرشتہ ہوں اور یہ بھی میں نہیں کہہ سکتا کہ جن لوگوں کو تمہاری آنکھیں حقارت سے دیکھتی ہیں انہیں اللہ نے کوئی بھلائی نہیں دی ان کے نفس کا حال اللہ ہی بہتر جانتا ہے اگر میں ایسا کہوں تو ظالم ہوں گا — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:32**
- AR: قَالُواْ يَٰنُوحُ قَدۡ جَٰدَلۡتَنَا فَأَكۡثَرۡتَ جِدَٰلَنَا فَأۡتِنَا بِمَا تَعِدُنَآ إِن كُنتَ مِنَ ٱلصَّـٰدِقِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: They said, "O Noah, you have disputed us and been frequent in dispute of us. So bring us what you threaten us, if you should be of the truthful — [Sahih Intl](https://quran.com/11/32)
- UR: آخر کار ان لوگوں نے کہا کہ "اے نوحؑ، تم نے ہم سے جھگڑا کیا اور بہت کر لیا اب تو بس وہ عذاب لے آؤ جس کی تم ہمیں دھمکی دیتے ہو اگر سچے ہو — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:33**
- AR: قَالَ إِنَّمَا يَأۡتِيكُم بِهِ ٱللَّهُ إِن شَآءَ وَمَآ أَنتُم بِمُعۡجِزِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He said, "Allah will only bring it to you if He wills, and you will not cause [Him] failure — [Sahih Intl](https://quran.com/11/33)
- UR: نوحؑ نے جواب دیا "وہ تو اللہ ہی لائے گا، اگر چاہے گا، اور تم اتنا بل بوتا نہیں رکھتے کہ اسے روک دو — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:34**
- AR: وَلَا يَنفَعُكُمۡ نُصۡحِيٓ إِنۡ أَرَدتُّ أَنۡ أَنصَحَ لَكُمۡ إِن كَانَ ٱللَّهُ يُرِيدُ أَن يُغۡوِيَكُمۡۚ هُوَ رَبُّكُمۡ وَإِلَيۡهِ تُرۡجَعُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And my advice will not benefit you - although I wished to advise you - If Allah should intend to put you in error. He is your Lord, and to Him you will be returned — [Sahih Intl](https://quran.com/11/34)
- UR: اب اگر میں تمہاری کچھ خیر خواہی کرنا بھی چاہوں تو میری خیر خواہی تمہیں کوئی فائدہ نہیں دے سکتی جبکہ اللہ ہی نے تمہیں بھٹکا دینے کا ارادہ کر لیا ہو، وہی تمہارا رب ہے اور اُسی کی طرف تمہیں پلٹنا ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:35**
- AR: أَمۡ يَقُولُونَ ٱفۡتَرَىٰهُۖ قُلۡ إِنِ ٱفۡتَرَيۡتُهُۥ فَعَلَيَّ إِجۡرَامِي وَأَنَا۠ بَرِيٓءٞ مِّمَّا تُجۡرِمُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Or do they say [about Prophet Muhammad], "He invented it"? Say, "If I have invented it, then upon me is [the consequence of] my crime; but I am innocent of what [crimes] you commit — [Sahih Intl](https://quran.com/11/35)
- UR: اے محمدؐ، کیا یہ لوگ کہتے ہیں کہ اِس شخص نے یہ سب کچھ خود گھڑ لیا ہے؟ ان سے کہو "اگر میں نے یہ خود گھڑا ہے تو مجھ پر اپنے جرم کی ذمہ داری ہے، اور جو جرم تم کر رہے ہو اس کی ذمہ داری سے میں بری ہوں — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:36**
- AR: وَأُوحِيَ إِلَىٰ نُوحٍ أَنَّهُۥ لَن يُؤۡمِنَ مِن قَوۡمِكَ إِلَّا مَن قَدۡ ءَامَنَ فَلَا تَبۡتَئِسۡ بِمَا كَانُواْ يَفۡعَلُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And it was revealed to Noah that, "No one will believe from your people except those who have already believed, so do not be distressed by what they have been doing — [Sahih Intl](https://quran.com/11/36)
- UR: نوحؑ پر وحی کی گئی کہ تمہاری قوم میں سے جو لوگ ایمان لا چکے بس وہ لا چکے، اب کوئی ماننے والا نہیں ہے ان کے کرتوتوں پر غم کھانا چھوڑو — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:37**
- AR: وَٱصۡنَعِ ٱلۡفُلۡكَ بِأَعۡيُنِنَا وَوَحۡيِنَا وَلَا تُخَٰطِبۡنِي فِي ٱلَّذِينَ ظَلَمُوٓاْ إِنَّهُم مُّغۡرَقُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And construct the ship under Our observation and Our inspiration and do not address Me concerning those who have wronged; indeed, they are [to be] drowned — [Sahih Intl](https://quran.com/11/37)
- UR: اور ہماری نگرانی میں ہماری وحی کے مطابق ایک کشتی بنانی شروع کر دو اور دیکھو، جن لوگوں نے ظلم کیا ہے اُن کے حق میں مجھ سے کوئی سفارش نہ کرنا، یہ سارے کے سارے اب ڈوبنے والے ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:38**
- AR: وَيَصۡنَعُ ٱلۡفُلۡكَ وَكُلَّمَا مَرَّ عَلَيۡهِ مَلَأٞ مِّن قَوۡمِهِۦ سَخِرُواْ مِنۡهُۚ قَالَ إِن تَسۡخَرُواْ مِنَّا فَإِنَّا نَسۡخَرُ مِنكُمۡ كَمَا تَسۡخَرُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And he constructed the ship, and whenever an assembly of the eminent of his people passed by him, they ridiculed him. He said, "If you ridicule us, then we will ridicule you just as you ridicule — [Sahih Intl](https://quran.com/11/38)
- UR: نوحؑ کشتی بنا رہا تھا اور اس کی قوم کے سرداروں میں سے جو کوئی اس کے پاس سے گزرتا تھا وہ اس کا مذاق اڑاتا تھا اس نے کہا "اگر تم ہم پر ہنستے ہو تو ہم بھی تم پر ہنس رہے ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:39**
- AR: فَسَوۡفَ تَعۡلَمُونَ مَن يَأۡتِيهِ عَذَابٞ يُخۡزِيهِ وَيَحِلُّ عَلَيۡهِ عَذَابٞ مُّقِيمٌ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And you are going to know who will get a punishment that will disgrace him [on earth] and upon whom will descend an enduring punishment [in the Hereafter] — [Sahih Intl](https://quran.com/11/39)
- UR: عنقریب تمہیں خود معلوم ہو جائے گا کہ کس پر وہ عذاب آتا ہے جو اُسے رسوا کر دے گا اور کس پر وہ بلا ٹوٹ پڑتی ہے جو ٹالے نہ ٹلے گی — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:40**
- AR: حَتَّىٰٓ إِذَا جَآءَ أَمۡرُنَا وَفَارَ ٱلتَّنُّورُ قُلۡنَا ٱحۡمِلۡ فِيهَا مِن كُلّٖ زَوۡجَيۡنِ ٱثۡنَيۡنِ وَأَهۡلَكَ إِلَّا مَن سَبَقَ عَلَيۡهِ ٱلۡقَوۡلُ وَمَنۡ ءَامَنَۚ وَمَآ ءَامَنَ مَعَهُۥٓ إِلَّا قَلِيلٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [So it was], until when Our command came and the oven overflowed, We said, "Load upon the ship of each [creature] two mates and your family, except those about whom the word has preceded, and [include] whoever has believed." But none had believed with him, except a few — [Sahih Intl](https://quran.com/11/40)
- UR: یہاں تک کہ جب ہمارا حکم آگیا اور وہ تنو ر ابل پڑا تو ہم نے کہا "ہر قسم کے جانوروں کا ایک ایک جوڑا کشتی میں رکھ لو، اپنے گھر والوں کو بھی سوائے اُن اشخاص کے جن کی نشان دہی پہلے کی جا چکی ہے اس میں سوار کرا دو اور ان لوگوں کو بھی بٹھا لو جو ایمان لائے ہیں" اور تھوڑے ہی لوگ تھے جو نوحؑ کے ساتھ ایمان لائے تھے — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:41**
- AR: ۞وَقَالَ ٱرۡكَبُواْ فِيهَا بِسۡمِ ٱللَّهِ مَجۡرٜىٰهَا وَمُرۡسَىٰهَآۚ إِنَّ رَبِّي لَغَفُورٞ رَّحِيمٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And [Noah] said, "Embark therein; in the name of Allah is its course and its anchorage. Indeed, my Lord is Forgiving and Merciful — [Sahih Intl](https://quran.com/11/41)
- UR: نوحؑ نے کہا "سوار ہو جاؤ اِس میں، اللہ ہی کے نام سے ہے اس کا چلنا بھی اور اس کا ٹھیرنا بھی، میرا رب بڑا غفور و رحیم ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:42**
- AR: وَهِيَ تَجۡرِي بِهِمۡ فِي مَوۡجٖ كَٱلۡجِبَالِ وَنَادَىٰ نُوحٌ ٱبۡنَهُۥ وَكَانَ فِي مَعۡزِلٖ يَٰبُنَيَّ ٱرۡكَب مَّعَنَا وَلَا تَكُن مَّعَ ٱلۡكَٰفِرِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And it sailed with them through waves like mountains, and Noah called to his son who was apart [from them], "O my son, come aboard with us and be not with the disbelievers — [Sahih Intl](https://quran.com/11/42)
- UR: کشتی ان لوگوں کو لیے چلی جا رہی تھی اور ایک ایک موج پہاڑ کی طرح اٹھ رہی تھی نوحؑ کا بیٹا دور فاصلے پر تھا نوحؑ نے پکار کر کہا "بیٹا، ہمارے ساتھ سوار ہو جا، کافروں کے ساتھ نہ رہ — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:43**
- AR: قَالَ سَـَٔاوِيٓ إِلَىٰ جَبَلٖ يَعۡصِمُنِي مِنَ ٱلۡمَآءِۚ قَالَ لَا عَاصِمَ ٱلۡيَوۡمَ مِنۡ أَمۡرِ ٱللَّهِ إِلَّا مَن رَّحِمَۚ وَحَالَ بَيۡنَهُمَا ٱلۡمَوۡجُ فَكَانَ مِنَ ٱلۡمُغۡرَقِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [But] he said, "I will take refuge on a mountain to protect me from the water." [Noah] said, "There is no protector today from the decree of Allah, except for whom He gives mercy." And the waves came between them, and he was among the drowned — [Sahih Intl](https://quran.com/11/43)
- UR: اُس نے پلٹ کر جواب دیا "میں ابھی ایک پہاڑ پر چڑھا جاتا ہوں جو مجھے پانی سے بچا لے گا" نوحؑ نے کہا، آج کوئی چیز اللہ کے حکم سے بچانے والی نہیں ہے سوائے اِس کے کہ اللہ ہی کسی پر رحم فرمائے" اتنے میں ایک موج دونوں کے درمیان حائل ہو گئی اور وہ بھی ڈوبنے والوں میں شامل ہو گیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:44**
- AR: وَقِيلَ يَـٰٓأَرۡضُ ٱبۡلَعِي مَآءَكِ وَيَٰسَمَآءُ أَقۡلِعِي وَغِيضَ ٱلۡمَآءُ وَقُضِيَ ٱلۡأَمۡرُ وَٱسۡتَوَتۡ عَلَى ٱلۡجُودِيِّۖ وَقِيلَ بُعۡدٗا لِّلۡقَوۡمِ ٱلظَّـٰلِمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And it was said, "O earth, swallow your water, and O sky, withhold [your rain]." And the water subsided, and the matter was accomplished, and the ship came to rest on the [mountain of] Judiyy. And it was said, "Away with the wrongdoing people — [Sahih Intl](https://quran.com/11/44)
- UR: حکم ہوا "اے زمین، اپنا سارا پانی نگل جا اور اے آسمان، رک جا" چنانچہ پانی زمین میں بیٹھ گیا، فیصلہ چکا دیا گیا، کشتی جودی پر ٹک گئی، اور کہہ دیا گیا کہ دور ہوئی ظالموں کی قو م — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:45**
- AR: وَنَادَىٰ نُوحٞ رَّبَّهُۥ فَقَالَ رَبِّ إِنَّ ٱبۡنِي مِنۡ أَهۡلِي وَإِنَّ وَعۡدَكَ ٱلۡحَقُّ وَأَنتَ أَحۡكَمُ ٱلۡحَٰكِمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And Noah called to his Lord and said, "My Lord, indeed my son is of my family; and indeed, Your promise is true; and You are the most just of judges — [Sahih Intl](https://quran.com/11/45)
- UR: نوحؑ نے اپنے رب کو پکارا کہا "اے رب، میرا بیٹا میرے گھر والوں میں سے ہے اور تیرا وعدہ سچا ہے اور تو سب حاکموں سے بڑا اور بہتر حاکم ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:46**
- AR: قَالَ يَٰنُوحُ إِنَّهُۥ لَيۡسَ مِنۡ أَهۡلِكَۖ إِنَّهُۥ عَمَلٌ غَيۡرُ صَٰلِحٖۖ فَلَا تَسۡـَٔلۡنِ مَا لَيۡسَ لَكَ بِهِۦ عِلۡمٌۖ إِنِّيٓ أَعِظُكَ أَن تَكُونَ مِنَ ٱلۡجَٰهِلِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He said, "O Noah, indeed he is not of your family; indeed, he is [one whose] work was other than righteous, so ask Me not for that about which you have no knowledge. Indeed, I advise you, lest you be among the ignorant — [Sahih Intl](https://quran.com/11/46)
- UR: جواب میں ارشاد ہوا "اے نوحؑ، وہ تیرے گھر والوں میں سے نہیں ہے، وہ تو ایک بگڑا ہوا کام ہے، لہٰذا تو اُس بات کی مجھ سے درخواست نہ کر جس کی حقیقت تو نہیں جانتا، میں تجھے نصیحت کرتا ہوں کہ اپنے آپ کو جاہلوں کی طرح نہ بنا لے — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:47**
- AR: قَالَ رَبِّ إِنِّيٓ أَعُوذُ بِكَ أَنۡ أَسۡـَٔلَكَ مَا لَيۡسَ لِي بِهِۦ عِلۡمٞۖ وَإِلَّا تَغۡفِرۡ لِي وَتَرۡحَمۡنِيٓ أَكُن مِّنَ ٱلۡخَٰسِرِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [Noah] said, "My Lord, I seek refuge in You from asking that of which I have no knowledge. And unless You forgive me and have mercy upon me, I will be among the losers — [Sahih Intl](https://quran.com/11/47)
- UR: نوحؑ نے فوراً عرض کیا "اے میرے رب، میں تیری پناہ مانگتا ہوں اِس سے کہ وہ چیز تجھ سے مانگوں جس کا مجھے علم نہیں اگر تو نے مجھ معاف نہ کیا اور رحم نہ فرمایا تو میں برباد ہو جاؤں گا — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:48**
- AR: قِيلَ يَٰنُوحُ ٱهۡبِطۡ بِسَلَٰمٖ مِّنَّا وَبَرَكَٰتٍ عَلَيۡكَ وَعَلَىٰٓ أُمَمٖ مِّمَّن مَّعَكَۚ وَأُمَمٞ سَنُمَتِّعُهُمۡ ثُمَّ يَمَسُّهُم مِّنَّا عَذَابٌ أَلِيمٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: It was said, "O Noah, disembark in security from Us and blessings upon you and upon nations [descending] from those with you. But other nations [of them] We will grant enjoyment; then there will touch them from Us a painful punishment — [Sahih Intl](https://quran.com/11/48)
- UR: حکم ہوا "اے نوحؑ اتر جا، ہماری طرف سے سلامتی اور برکتیں ہیں تجھ پر اور ان گروہوں پر جو تیرے ساتھ ہیں، اور کچھ گروہ ایسے بھی ہیں جن کو ہم کچھ مدت سامان زندگی بخشیں گے پھر انہیں ہماری طرف سے درد ناک عذاب پہنچے گا — [Maududi](https://tanzil.net/trans/ur.maududi)

**11:49**
- AR: تِلۡكَ مِنۡ أَنۢبَآءِ ٱلۡغَيۡبِ نُوحِيهَآ إِلَيۡكَۖ مَا كُنتَ تَعۡلَمُهَآ أَنتَ وَلَا قَوۡمُكَ مِن قَبۡلِ هَٰذَاۖ فَٱصۡبِرۡۖ إِنَّ ٱلۡعَٰقِبَةَ لِلۡمُتَّقِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: That is from the news of the unseen which We reveal to you, [O Muhammad]. You knew it not, neither you nor your people, before this. So be patient; indeed, the [best] outcome is for the righteous — [Sahih Intl](https://quran.com/11/49)
- UR: اے محمدؐ، یہ غیب کی خبریں ہیں جو ہم تمہاری طرف وحی کر رہے ہیں اس سے پہلے نہ تم ان کو جانتے تھے اور نہ تمہاری قوم، پس صبر کرو، ا نجام کار متقیوں ہی کے حق میں ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 11:89 (Hud)

**11:89**
- AR: وَيَٰقَوۡمِ لَا يَجۡرِمَنَّكُمۡ شِقَاقِيٓ أَن يُصِيبَكُم مِّثۡلُ مَآ أَصَابَ قَوۡمَ نُوحٍ أَوۡ قَوۡمَ هُودٍ أَوۡ قَوۡمَ صَٰلِحٖۚ وَمَا قَوۡمُ لُوطٖ مِّنكُم بِبَعِيدٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And O my people, let not [your] dissension from me cause you to be struck by that similar to what struck the people of Noah or the people of Hud or the people of Salih. And the people of Lot are not from you far away — [Sahih Intl](https://quran.com/11/89)
- UR: اور اے برادران قوم، میرے خلاف تمہاری ہٹ دھرمی کہیں یہ نوبت نہ پہنچا دے کہ آخر کار تم پر بھی وہی عذاب آ کر رہے جو نوحؑ یا ہودؑ یا صالحؑ کی قوم پر آیا تھا اور لوطؑ کی قوم تو تم سے کچھ زیادہ دور بھی نہیں ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 14:9 (Ibrahim)

**14:9**
- AR: أَلَمۡ يَأۡتِكُمۡ نَبَؤُاْ ٱلَّذِينَ مِن قَبۡلِكُمۡ قَوۡمِ نُوحٖ وَعَادٖ وَثَمُودَ وَٱلَّذِينَ مِنۢ بَعۡدِهِمۡ لَا يَعۡلَمُهُمۡ إِلَّا ٱللَّهُۚ جَآءَتۡهُمۡ رُسُلُهُم بِٱلۡبَيِّنَٰتِ فَرَدُّوٓاْ أَيۡدِيَهُمۡ فِيٓ أَفۡوَٰهِهِمۡ وَقَالُوٓاْ إِنَّا كَفَرۡنَا بِمَآ أُرۡسِلۡتُم بِهِۦ وَإِنَّا لَفِي شَكّٖ مِّمَّا تَدۡعُونَنَآ إِلَيۡهِ مُرِيبٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Has there not reached you the news of those before you - the people of Noah and 'Aad and Thamud and those after them? No one knows them but Allah. Their messengers brought them clear proofs, but they returned their hands to their mouths and said, "Indeed, we disbelieve in that with which you have been sent, and indeed we are, about that to which you invite us, in disquieting doubt — [Sahih Intl](https://quran.com/14/9)
- UR: کیا تمہیں اُن قوموں کے حالات نہیں پہنچے جو تم سے پہلے گزر چکی ہیں؟ قوم نوحؑ، عاد، ثمود اور اُن کے بعد آنے والی بہت سی قومیں جن کا شمار اللہ ہی کو معلوم ہے؟ اُن کے رسول جب اُن کے پاس صاف صاف باتیں اور کھلی کھلی نشانیاں لیے ہوئے آئے تو اُنہوں نے اپنے منہ میں ہاتھ دبا لیے اور کہا کہ "جس پیغام کے ساتھ تم بھیجے گئے ہو ہم اس کو نہیں مانتے اور جس چیز کی تم ہمیں دعوت دیتے ہو اُس کی طرف سے ہم سخت خلجان آمیز شک میں پڑے ہوئے ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 17:3 (Al-Isra)

**17:3**
- AR: ذُرِّيَّةَ مَنۡ حَمَلۡنَا مَعَ نُوحٍۚ إِنَّهُۥ كَانَ عَبۡدٗا شَكُورٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: O descendants of those We carried [in the ship] with Noah. Indeed, he was a grateful servant — [Sahih Intl](https://quran.com/17/3)
- UR: تم اُن لوگوں کی اولاد ہو جنہیں ہم نے نوحؑ کے ساتھ کشتی پر سوار کیا تھا، اور نوحؑ ایک شکر گزار بندہ تھا — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 17:17 (Al-Isra)

**17:17**
- AR: وَكَمۡ أَهۡلَكۡنَا مِنَ ٱلۡقُرُونِ مِنۢ بَعۡدِ نُوحٖۗ وَكَفَىٰ بِرَبِّكَ بِذُنُوبِ عِبَادِهِۦ خَبِيرَۢا بَصِيرٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And how many have We destroyed from the generations after Noah. And sufficient is your Lord, concerning the sins of His servants, as Acquainted and Seeing — [Sahih Intl](https://quran.com/17/17)
- UR: دیکھ لو، کتنی ہی نسلیں ہیں جو نوحؑ کے بعد ہمارے حکم سے ہلاک ہوئیں تیرا رب اپنے بندوں کے گناہوں سے پوری طرح باخبر ہے اور سب کچھ دیکھ رہا ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 19:58 (Maryam)

**19:58**
- AR: أُوْلَـٰٓئِكَ ٱلَّذِينَ أَنۡعَمَ ٱللَّهُ عَلَيۡهِم مِّنَ ٱلنَّبِيِّـۧنَ مِن ذُرِّيَّةِ ءَادَمَ وَمِمَّنۡ حَمَلۡنَا مَعَ نُوحٖ وَمِن ذُرِّيَّةِ إِبۡرَٰهِيمَ وَإِسۡرَـٰٓءِيلَ وَمِمَّنۡ هَدَيۡنَا وَٱجۡتَبَيۡنَآۚ إِذَا تُتۡلَىٰ عَلَيۡهِمۡ ءَايَٰتُ ٱلرَّحۡمَٰنِ خَرُّواْۤ سُجَّدٗاۤ وَبُكِيّٗا۩ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Those were the ones upon whom Allah bestowed favor from among the prophets of the descendants of Adam and of those We carried [in the ship] with Noah, and of the descendants of Abraham and Israel, and of those whom We guided and chose. When the verses of the Most Merciful were recited to them, they fell in prostration and weeping — [Sahih Intl](https://quran.com/19/58)
- UR: یہ وہ پیغمبر ہیں جن پر اللہ نے انعام فرمایا آدمؑ کی اولاد میں سے، اور اُن لوگوں کی نسل سے جنہیں ہم نے نوحؑ کے ساتھ کشتی پر سوار کیا تھا، ا ور ابراہیمؑ کی نسل سے اور اسرائیلؑ کی نسل سے اور یہ ان لوگوں میں سے تھے جن کو ہم نے ہدایت بخشی اور برگزیدہ کیا ان کا حال یہ تھا کہ جب رحمان کی آیات ان کو سنائی جاتیں تو روتے ہوئے سجدے میں گر جاتے تھے — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 21:76-77 (Al-Anbya)

**21:76**
- AR: وَنُوحًا إِذۡ نَادَىٰ مِن قَبۡلُ فَٱسۡتَجَبۡنَا لَهُۥ فَنَجَّيۡنَٰهُ وَأَهۡلَهُۥ مِنَ ٱلۡكَرۡبِ ٱلۡعَظِيمِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And [mention] Noah, when he called [to Allah] before [that time], so We responded to him and saved him and his family from the great flood — [Sahih Intl](https://quran.com/21/76)
- UR: اور یہی نعمت ہم نے نوحؑ کو دی یاد کرو جبکہ اِن سب سے پہلے اُس نے ہمیں پکارا تھا ہم نے اس کی دعا قبول کی اور اسے اور اس کے گھر والوں کو کرب عظیم سے نجات دی — [Maududi](https://tanzil.net/trans/ur.maududi)

**21:77**
- AR: وَنَصَرۡنَٰهُ مِنَ ٱلۡقَوۡمِ ٱلَّذِينَ كَذَّبُواْ بِـَٔايَٰتِنَآۚ إِنَّهُمۡ كَانُواْ قَوۡمَ سَوۡءٖ فَأَغۡرَقۡنَٰهُمۡ أَجۡمَعِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We saved him from the people who denied Our signs. Indeed, they were a people of evil, so We drowned them, all together — [Sahih Intl](https://quran.com/21/77)
- UR: اور اُس قوم کے مقابلے میں اُس کی مدد کی جس نے ہماری آیات کو جھٹلا دیا تھا وہ بڑے بُرے لوگ تھے، پس ہم نے ان سب کو غرق کر دیا — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 22:42 (Al-Hajj)

**22:42**
- AR: وَإِن يُكَذِّبُوكَ فَقَدۡ كَذَّبَتۡ قَبۡلَهُمۡ قَوۡمُ نُوحٖ وَعَادٞ وَثَمُودُ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And if they deny you, [O Muhammad] - so, before them, did the people of Noah and 'Aad and Thamud deny [their prophets] — [Sahih Intl](https://quran.com/22/42)
- UR: اے نبیؐ، اگر وہ تمہیں جھٹلاتے ہیں تو اُن سے پہلے قوم نوحؑ اور عاد اور ثمود — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 23:23-30 (Al-Mu'minun)

**23:23**
- AR: وَلَقَدۡ أَرۡسَلۡنَا نُوحًا إِلَىٰ قَوۡمِهِۦ فَقَالَ يَٰقَوۡمِ ٱعۡبُدُواْ ٱللَّهَ مَا لَكُم مِّنۡ إِلَٰهٍ غَيۡرُهُۥٓۚ أَفَلَا تَتَّقُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We had certainly sent Noah to his people, and he said, "O my people, worship Allah; you have no deity other than Him; then will you not fear Him — [Sahih Intl](https://quran.com/23/23)
- UR: ہم نے نوحؑ کو اس کی قوم کی طرف بھیجا اس نے کہا "اے میری قوم کے لوگو، اللہ کی بندگی کرو، اس کے سوا تمہارے لیے کوئی اور معبود نہیں ہے، کیا تم ڈرتے نہیں ہو؟ — [Maududi](https://tanzil.net/trans/ur.maududi)

**23:24**
- AR: فَقَالَ ٱلۡمَلَؤُاْ ٱلَّذِينَ كَفَرُواْ مِن قَوۡمِهِۦ مَا هَٰذَآ إِلَّا بَشَرٞ مِّثۡلُكُمۡ يُرِيدُ أَن يَتَفَضَّلَ عَلَيۡكُمۡ وَلَوۡ شَآءَ ٱللَّهُ لَأَنزَلَ مَلَـٰٓئِكَةٗ مَّا سَمِعۡنَا بِهَٰذَا فِيٓ ءَابَآئِنَا ٱلۡأَوَّلِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: But the eminent among those who disbelieved from his people said, "This is not but a man like yourselves who wishes to take precedence over you; and if Allah had willed [to send a messenger], He would have sent down angels. We have not heard of this among our forefathers — [Sahih Intl](https://quran.com/23/24)
- UR: اس کی قوم کے جن سرداروں نے ماننے سے انکار کیا وہ کہنے لگے کہ "یہ شخص کچھ نہیں ہے مگر ایک بشر تم ہی جیسا اِس کی غرض یہ ہے کہ تم پر برتری حاصل کرے اللہ کو اگر بھیجنا ہوتا تو فرشتے بھیجتا یہ بات تو ہم نے کبھی اپنے باپ دادا کے وقتوں میں سنی ہی نہیں (کہ بشر رسول بن کر آئے) — [Maududi](https://tanzil.net/trans/ur.maududi)

**23:25**
- AR: إِنۡ هُوَ إِلَّا رَجُلُۢ بِهِۦ جِنَّةٞ فَتَرَبَّصُواْ بِهِۦ حَتَّىٰ حِينٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He is not but a man possessed with madness, so wait concerning him for a time — [Sahih Intl](https://quran.com/23/25)
- UR: کچھ نہیں، بس اس آدمی کو ذرا جنون لاحق ہو گیا ہے کچھ مدت اور دیکھ لو (شاید افاقہ ہو جائے) — [Maududi](https://tanzil.net/trans/ur.maududi)

**23:26**
- AR: قَالَ رَبِّ ٱنصُرۡنِي بِمَا كَذَّبُونِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [Noah] said, "My Lord, support me because they have denied me — [Sahih Intl](https://quran.com/23/26)
- UR: نوحؑ نے کہا "پروردگار، ان لوگوں نے جو میری تکذیب کی ہے اس پر اب تو ہی میری مدد فرما — [Maududi](https://tanzil.net/trans/ur.maududi)

**23:27**
- AR: فَأَوۡحَيۡنَآ إِلَيۡهِ أَنِ ٱصۡنَعِ ٱلۡفُلۡكَ بِأَعۡيُنِنَا وَوَحۡيِنَا فَإِذَا جَآءَ أَمۡرُنَا وَفَارَ ٱلتَّنُّورُ فَٱسۡلُكۡ فِيهَا مِن كُلّٖ زَوۡجَيۡنِ ٱثۡنَيۡنِ وَأَهۡلَكَ إِلَّا مَن سَبَقَ عَلَيۡهِ ٱلۡقَوۡلُ مِنۡهُمۡۖ وَلَا تُخَٰطِبۡنِي فِي ٱلَّذِينَ ظَلَمُوٓاْ إِنَّهُم مُّغۡرَقُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: So We inspired to him, "Construct the ship under Our observation, and Our inspiration, and when Our command comes and the oven overflows, put into the ship from each [creature] two mates and your family, except those for whom the decree [of destruction] has proceeded. And do not address Me concerning those who have wronged; indeed, they are to be drowned — [Sahih Intl](https://quran.com/23/27)
- UR: ہم نے اس پر وحی کی کہ "ہماری نگرانی میں اور ہماری وحی کے مطابق کشتی تیار کر پھر جب ہمارا حکم آ جائے اور تنور ابل پڑے تو ہر قسم کے جانوروں میں سے ایک ایک جوڑا لے کر اس میں سوار ہو جا، اور اپنے اہل و عیال کو بھی ساتھ لے سوائے اُن کے جن کے خلاف پہلے ہی فیصلہ ہو چکا ہے، اور ظالموں کے معاملہ میں مجھ سے کچھ نہ کہنا، یہ اب غرق ہونے والے ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

**23:28**
- AR: فَإِذَا ٱسۡتَوَيۡتَ أَنتَ وَمَن مَّعَكَ عَلَى ٱلۡفُلۡكِ فَقُلِ ٱلۡحَمۡدُ لِلَّهِ ٱلَّذِي نَجَّىٰنَا مِنَ ٱلۡقَوۡمِ ٱلظَّـٰلِمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And when you have boarded the ship, you and those with you, then say, 'Praise to Allah who has saved us from the wrongdoing people — [Sahih Intl](https://quran.com/23/28)
- UR: پھر جب تو اپنے ساتھیوں سمیت کشتی پر سوار ہو جائے تو کہہ، شکر ہے اُس خدا کا جس نے ہمیں ظالم لوگوں سے نجات دی — [Maududi](https://tanzil.net/trans/ur.maududi)

**23:29**
- AR: وَقُل رَّبِّ أَنزِلۡنِي مُنزَلٗا مُّبَارَكٗا وَأَنتَ خَيۡرُ ٱلۡمُنزِلِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And say, 'My Lord, let me land at a blessed landing place, and You are the best to accommodate [us] — [Sahih Intl](https://quran.com/23/29)
- UR: اور کہہ، پروردگار، مجھ کو برکت والی جگہ اتار اور تُو بہترین جگہ دینے والا ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

**23:30**
- AR: إِنَّ فِي ذَٰلِكَ لَأٓيَٰتٖ وَإِن كُنَّا لَمُبۡتَلِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Indeed in that are signs, and indeed, We are ever testing [Our servants] — [Sahih Intl](https://quran.com/23/30)
- UR: اِس قصے میں بڑی نشانیاں ہیں اور آزمائش تو ہم کر کے ہی رہتے ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 25:37 (Al-Furqan)

**25:37**
- AR: وَقَوۡمَ نُوحٖ لَّمَّا كَذَّبُواْ ٱلرُّسُلَ أَغۡرَقۡنَٰهُمۡ وَجَعَلۡنَٰهُمۡ لِلنَّاسِ ءَايَةٗۖ وَأَعۡتَدۡنَا لِلظَّـٰلِمِينَ عَذَابًا أَلِيمٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And the people of Noah - when they denied the messengers, We drowned them, and We made them for mankind a sign. And We have prepared for the wrongdoers a painful punishment — [Sahih Intl](https://quran.com/25/37)
- UR: یہی حال قوم نوحؑ کا ہوا جب انہوں نے رسولوں کی تکذیب کی ہم نے اُن کو غرق کر دیا اور دنیا بھر کے لوگوں کے لیے ایک نشان عبرت بنا دیا اور ان ظالموں کے لیے ایک دردناک عذاب ہم نے مہیا کر رکھا ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 26:105-122 (Ash-Shu'ara)

**26:105**
- AR: كَذَّبَتۡ قَوۡمُ نُوحٍ ٱلۡمُرۡسَلِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: The people of Noah denied the messengers — [Sahih Intl](https://quran.com/26/105)
- UR: قوم نوحؑ نے رسولوں کو جھٹلایا — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:106**
- AR: إِذۡ قَالَ لَهُمۡ أَخُوهُمۡ نُوحٌ أَلَا تَتَّقُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: When their brother Noah said to them, "Will you not fear Allah — [Sahih Intl](https://quran.com/26/106)
- UR: یاد کرو جبکہ ان کے بھائی نوحؑ نے ان سے کہا تھا "کیا تم ڈرتے نہیں ہو؟ — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:107**
- AR: إِنِّي لَكُمۡ رَسُولٌ أَمِينٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Indeed, I am to you a trustworthy messenger — [Sahih Intl](https://quran.com/26/107)
- UR: میں تمہارے لیے ایک امانت دار رسول ہوں — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:108**
- AR: فَٱتَّقُواْ ٱللَّهَ وَأَطِيعُونِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: So fear Allah and obey me — [Sahih Intl](https://quran.com/26/108)
- UR: لہٰذا تم اللہ سے ڈرو اور میری اطاعت کرو — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:109**
- AR: وَمَآ أَسۡـَٔلُكُمۡ عَلَيۡهِ مِنۡ أَجۡرٍۖ إِنۡ أَجۡرِيَ إِلَّا عَلَىٰ رَبِّ ٱلۡعَٰلَمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And I do not ask you for it any payment. My payment is only from the Lord of the worlds — [Sahih Intl](https://quran.com/26/109)
- UR: میں اس کام پر تم سے کسی اجر کا طالب نہیں ہوں میرا اجر تو رب العالمین کے ذمہ ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:110**
- AR: فَٱتَّقُواْ ٱللَّهَ وَأَطِيعُونِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: So fear Allah and obey me — [Sahih Intl](https://quran.com/26/110)
- UR: پس تم اللہ سے ڈرو اور (بے کھٹکے) میری اطاعت کرو — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:111**
- AR: ۞قَالُوٓاْ أَنُؤۡمِنُ لَكَ وَٱتَّبَعَكَ ٱلۡأَرۡذَلُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: They said, "Should we believe you while you are followed by the lowest [class of people] — [Sahih Intl](https://quran.com/26/111)
- UR: انہوں نے جواب دیا "“کیا ہم تجھے مان لیں حالانکہ تیری پیروی رذیل ترین لوگوں نے اختیار کی ہے؟ — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:112**
- AR: قَالَ وَمَا عِلۡمِي بِمَا كَانُواْ يَعۡمَلُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He said, "And what is my knowledge of what they used to do — [Sahih Intl](https://quran.com/26/112)
- UR: نوحؑ نے کہا "میں کیا جانوں کہ ان کے عمل کیسے ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:113**
- AR: إِنۡ حِسَابُهُمۡ إِلَّا عَلَىٰ رَبِّيۖ لَوۡ تَشۡعُرُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Their account is only upon my Lord, if you [could] perceive — [Sahih Intl](https://quran.com/26/113)
- UR: ان کا حساب تو میرے رب کے ذمہ ہے، کاش تم کچھ شعور سے کام لو — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:114**
- AR: وَمَآ أَنَا۠ بِطَارِدِ ٱلۡمُؤۡمِنِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And I am not one to drive away the believers — [Sahih Intl](https://quran.com/26/114)
- UR: میرا یہ کام نہیں ہے کہ جو ایمان لائیں ان کو میں دھتکار دوں — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:115**
- AR: إِنۡ أَنَا۠ إِلَّا نَذِيرٞ مُّبِينٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: I am only a clear warner — [Sahih Intl](https://quran.com/26/115)
- UR: میں تو بس ایک صاف صاف متنبہ کر دینے والا آدمی ہوں — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:116**
- AR: قَالُواْ لَئِن لَّمۡ تَنتَهِ يَٰنُوحُ لَتَكُونَنَّ مِنَ ٱلۡمَرۡجُومِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: They said, "If you do not desist, O Noah, you will surely be of those who are stoned — [Sahih Intl](https://quran.com/26/116)
- UR: انہوں نے کہا "اے نوحؑ، اگر تو باز نہ آیا تو پھٹکارے ہوئے لوگوں میں شامل ہو کر رہے گا — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:117**
- AR: قَالَ رَبِّ إِنَّ قَوۡمِي كَذَّبُونِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He said, "My Lord, indeed my people have denied me — [Sahih Intl](https://quran.com/26/117)
- UR: نوحؑ نے دعا کی "“اے میرے رب، میری قوم نے مجھے جھٹلا دیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:118**
- AR: فَٱفۡتَحۡ بَيۡنِي وَبَيۡنَهُمۡ فَتۡحٗا وَنَجِّنِي وَمَن مَّعِيَ مِنَ ٱلۡمُؤۡمِنِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Then judge between me and them with decisive judgement and save me and those with me of the believers — [Sahih Intl](https://quran.com/26/118)
- UR: اب میرے اور ان کے درمیان دو ٹوک فیصلہ کر دے اور مجھے اور جو مومن میرے ساتھ ہیں ان کو نجات دے — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:119**
- AR: فَأَنجَيۡنَٰهُ وَمَن مَّعَهُۥ فِي ٱلۡفُلۡكِ ٱلۡمَشۡحُونِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: So We saved him and those with him in the laden ship — [Sahih Intl](https://quran.com/26/119)
- UR: آخرکار ہم نے اس کو اور اس کے ساتھیوں کو ایک بھری ہوئی کشتی میں بچا لیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:120**
- AR: ثُمَّ أَغۡرَقۡنَا بَعۡدُ ٱلۡبَاقِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Then We drowned thereafter the remaining ones — [Sahih Intl](https://quran.com/26/120)
- UR: اور اس کے بعد باقی لوگوں کو غرق کر دیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:121**
- AR: إِنَّ فِي ذَٰلِكَ لَأٓيَةٗۖ وَمَا كَانَ أَكۡثَرُهُم مُّؤۡمِنِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Indeed in that is a sign, but most of them were not to be believers — [Sahih Intl](https://quran.com/26/121)
- UR: یقیناً اس میں ایک نشانی ہے، مگر ان میں سے اکثر لوگ ماننے والے نہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

**26:122**
- AR: وَإِنَّ رَبَّكَ لَهُوَ ٱلۡعَزِيزُ ٱلرَّحِيمُ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And indeed, your Lord - He is the Exalted in Might, the Merciful — [Sahih Intl](https://quran.com/26/122)
- UR: اور حقیقت یہ ہے کہ تیرا رب زبردست بھی ہے اور رحیم بھی — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 29:14-15 (Al-'Ankabut)

**29:14**
- AR: وَلَقَدۡ أَرۡسَلۡنَا نُوحًا إِلَىٰ قَوۡمِهِۦ فَلَبِثَ فِيهِمۡ أَلۡفَ سَنَةٍ إِلَّا خَمۡسِينَ عَامٗا فَأَخَذَهُمُ ٱلطُّوفَانُ وَهُمۡ ظَٰلِمُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We certainly sent Noah to his people, and he remained among them a thousand years minus fifty years, and the flood seized them while they were wrongdoers — [Sahih Intl](https://quran.com/29/14)
- UR: ہم نے نوحؑ کو اس کی قوم کی طرف بھیجا اور وہ پچاس کم ایک ہزار برس اُن کے درمیان رہا آخر کار اُن لوگوں کو طوفان نے آ گھیرا اس حال میں کہ وہ ظالم تھے — [Maududi](https://tanzil.net/trans/ur.maududi)

**29:15**
- AR: فَأَنجَيۡنَٰهُ وَأَصۡحَٰبَ ٱلسَّفِينَةِ وَجَعَلۡنَٰهَآ ءَايَةٗ لِّلۡعَٰلَمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: But We saved him and the companions of the ship, and We made it a sign for the worlds — [Sahih Intl](https://quran.com/29/15)
- UR: پھر نوحؑ کو اور کشتی والوں کو ہم نے بچا لیا اور اُسے دنیا والوں کے لیے ایک نشان عبرت بنا کر رکھ دیا — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 33:7 (Al-Ahzab)

**33:7**
- AR: وَإِذۡ أَخَذۡنَا مِنَ ٱلنَّبِيِّـۧنَ مِيثَٰقَهُمۡ وَمِنكَ وَمِن نُّوحٖ وَإِبۡرَٰهِيمَ وَمُوسَىٰ وَعِيسَى ٱبۡنِ مَرۡيَمَۖ وَأَخَذۡنَا مِنۡهُم مِّيثَٰقًا غَلِيظٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And [mention, O Muhammad], when We took from the prophets their covenant and from you and from Noah and Abraham and Moses and Jesus, the son of Mary; and We took from them a solemn covenant — [Sahih Intl](https://quran.com/33/7)
- UR: اور (اے نبیؐ) یاد رکھو اُس عہد و پیمان کو جو ہم نے سب پیغمبروں سے لیا ہے، تم سے بھی اور نوحؑ اور ابراہیمؑ اور موسیٰؑ اور عیسیٰؑ ابن مریم سے بھی سب سے ہم پختہ عہد لے چکے ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 36:41 (Ya-Sin)

**36:41**
- AR: وَءَايَةٞ لَّهُمۡ أَنَّا حَمَلۡنَا ذُرِّيَّتَهُمۡ فِي ٱلۡفُلۡكِ ٱلۡمَشۡحُونِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And a sign for them is that We carried their forefathers in a laden ship — [Sahih Intl](https://quran.com/36/41)
- UR: اِن کے لیے یہ بھی ایک نشانی ہے کہ ہم نے اِن کی نسل کو بھری ہوئی کشتی میں سوار کر دیا — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 37:75-82 (As-Saffat)

**37:75**
- AR: وَلَقَدۡ نَادَىٰنَا نُوحٞ فَلَنِعۡمَ ٱلۡمُجِيبُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And Noah had certainly called Us, and [We are] the best of responders — [Sahih Intl](https://quran.com/37/75)
- UR: ہم کو (اِس سے پہلے) نوحؑ نے پکارا تھا، تو دیکھو کہ ہم کیسے اچھے جواب دینے والے تھے — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:76**
- AR: وَنَجَّيۡنَٰهُ وَأَهۡلَهُۥ مِنَ ٱلۡكَرۡبِ ٱلۡعَظِيمِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We saved him and his family from the great affliction — [Sahih Intl](https://quran.com/37/76)
- UR: ہم نے اُس کو اور اس کے گھر والوں کو کرب عظیم سے بچا لیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:77**
- AR: وَجَعَلۡنَا ذُرِّيَّتَهُۥ هُمُ ٱلۡبَاقِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We made his descendants those remaining [on the earth] — [Sahih Intl](https://quran.com/37/77)
- UR: اور اسی کی نسل کو باقی رکھا — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:78**
- AR: وَتَرَكۡنَا عَلَيۡهِ فِي ٱلۡأٓخِرِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And left for him [favorable mention] among later generations — [Sahih Intl](https://quran.com/37/78)
- UR: اور بعد کی نسلوں میں اس کی تعریف و توصیف چھوڑ دی — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:79**
- AR: سَلَٰمٌ عَلَىٰ نُوحٖ فِي ٱلۡعَٰلَمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Peace upon Noah among the worlds — [Sahih Intl](https://quran.com/37/79)
- UR: سلام ہے نوحؑ پر تمام دنیا والوں میں — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:80**
- AR: إِنَّا كَذَٰلِكَ نَجۡزِي ٱلۡمُحۡسِنِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Indeed, We thus reward the doers of good — [Sahih Intl](https://quran.com/37/80)
- UR: ہم نیکی کرنے والوں کو ایسی ہی جزا دیا کرتے ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:81**
- AR: إِنَّهُۥ مِنۡ عِبَادِنَا ٱلۡمُؤۡمِنِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Indeed, he was of Our believing servants — [Sahih Intl](https://quran.com/37/81)
- UR: در حقیقت وہ ہمارے مومن بندوں میں سے تھا — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:82**
- AR: ثُمَّ أَغۡرَقۡنَا ٱلۡأٓخَرِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Then We drowned the disbelievers — [Sahih Intl](https://quran.com/37/82)
- UR: پھر دوسرے گروہ کو ہم نے غرق کر دیا — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 38:12 (Sad)

**38:12**
- AR: كَذَّبَتۡ قَبۡلَهُمۡ قَوۡمُ نُوحٖ وَعَادٞ وَفِرۡعَوۡنُ ذُو ٱلۡأَوۡتَادِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: The people of Noah denied before them, and [the tribe of] 'Aad and Pharaoh, the owner of stakes — [Sahih Intl](https://quran.com/38/12)
- UR: اِن سے پہلے نوحؑ کی قوم، اور عاد، اور میخوں والا فرعون — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 40:5 (Ghafir)

**40:5**
- AR: كَذَّبَتۡ قَبۡلَهُمۡ قَوۡمُ نُوحٖ وَٱلۡأَحۡزَابُ مِنۢ بَعۡدِهِمۡۖ وَهَمَّتۡ كُلُّ أُمَّةِۭ بِرَسُولِهِمۡ لِيَأۡخُذُوهُۖ وَجَٰدَلُواْ بِٱلۡبَٰطِلِ لِيُدۡحِضُواْ بِهِ ٱلۡحَقَّ فَأَخَذۡتُهُمۡۖ فَكَيۡفَ كَانَ عِقَابِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: The people of Noah denied before them and the [disbelieving] factions after them, and every nation intended [a plot] for their messenger to seize him, and they disputed by [using] falsehood to [attempt to] invalidate thereby the truth. So I seized them, and how [terrible] was My penalty — [Sahih Intl](https://quran.com/40/5)
- UR: اِن سے پہلے نوحؑ کی قوم بھی جھٹلا چکی ہے، اور اُس کے بعد بہت سے دوسرے جتھوں نے بھی یہ کام کیا ہے ہر قوم اپنے رسول پر جھپٹی تاکہ اُسے گرفتار کرے اُن سب نے باطل کے ہتھیاروں سے حق کو نیچا دکھانے کی کوشش کی مگر آخر کار میں نے ان کو پکڑ لیا، پھر دیکھ لو کہ میری سزا کیسی سخت تھی — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 40:31 (Ghafir)

**40:31**
- AR: مِثۡلَ دَأۡبِ قَوۡمِ نُوحٖ وَعَادٖ وَثَمُودَ وَٱلَّذِينَ مِنۢ بَعۡدِهِمۡۚ وَمَا ٱللَّهُ يُرِيدُ ظُلۡمٗا لِّلۡعِبَادِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Like the custom of the people of Noah and of 'Aad and Thamud and those after them. And Allah wants no injustice for [His] servants — [Sahih Intl](https://quran.com/40/31)
- UR: جیسا دن قوم نوحؑ اور عاد اور ثمود اور ان کے بعد والی قوموں پر آیا تھا اور یہ حقیقت ہے کہ اللہ اپنے بندوں پر ظلم کا کوئی ارادہ نہیں رکھتا — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 42:13 (Ash-Shuraa)

**42:13**
- AR: ۞شَرَعَ لَكُم مِّنَ ٱلدِّينِ مَا وَصَّىٰ بِهِۦ نُوحٗا وَٱلَّذِيٓ أَوۡحَيۡنَآ إِلَيۡكَ وَمَا وَصَّيۡنَا بِهِۦٓ إِبۡرَٰهِيمَ وَمُوسَىٰ وَعِيسَىٰٓۖ أَنۡ أَقِيمُواْ ٱلدِّينَ وَلَا تَتَفَرَّقُواْ فِيهِۚ كَبُرَ عَلَى ٱلۡمُشۡرِكِينَ مَا تَدۡعُوهُمۡ إِلَيۡهِۚ ٱللَّهُ يَجۡتَبِيٓ إِلَيۡهِ مَن يَشَآءُ وَيَهۡدِيٓ إِلَيۡهِ مَن يُنِيبُ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He has ordained for you of religion what He enjoined upon Noah and that which We have revealed to you, [O Muhammad], and what We enjoined upon Abraham and Moses and Jesus - to establish the religion and not be divided therein. Difficult for those who associate others with Allah is that to which you invite them. Allah chooses for Himself whom He wills and guides to Himself whoever turns back [to Him] — [Sahih Intl](https://quran.com/42/13)
- UR: اُس نے تمہارے لیے دین کا وہی طریقہ مقرر کیا ہے جس کا حکم اُس نے نوحؑ کو دیا تھا، اور جسے (اے محمدؐ) اب تمہاری طرف ہم نے وحی کے ذریعہ سے بھیجا ہے، اور جس کی ہدایت ہم ابراہیمؑ اور موسیٰؑ اور عیسیٰؑ کو دے چکے ہیں، اِس تاکید کے ساتھ کہ قائم کرو اِس دین کو اور اُس میں متفرق نہ ہو جاؤ یہی بات اِن مشرکین کو سخت ناگوار ہوئی ہے جس کی طرف اے محمدؐ تم انہیں دعوت دے رہے ہو اللہ جسے چاہتا ہے اپنا کر لیتا ہے، اور وہ اپنی طرف آنے کا راستہ اُسی کو دکھاتا ہے جو اُس کی طرف رجوع کرے — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 50:12 (Qaf)

**50:12**
- AR: كَذَّبَتۡ قَبۡلَهُمۡ قَوۡمُ نُوحٖ وَأَصۡحَٰبُ ٱلرَّسِّ وَثَمُودُ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: The people of Noah denied before them, and the companions of the well and Thamud — [Sahih Intl](https://quran.com/50/12)
- UR: اِن سے پہلے نوحؑ کی قوم، اور اصحاب الرس، اور ثمود — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 51:46 (Adh-Dhariyat)

**51:46**
- AR: وَقَوۡمَ نُوحٖ مِّن قَبۡلُۖ إِنَّهُمۡ كَانُواْ قَوۡمٗا فَٰسِقِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And [We destroyed] the people of Noah before; indeed, they were a people defiantly disobedient — [Sahih Intl](https://quran.com/51/46)
- UR: اور ان سب سے پہلے ہم نے نوحؑ کی قوم کو ہلاک کیا کیونکہ وہ فاسق لوگ تھے — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 53:52 (An-Najm)

**53:52**
- AR: وَقَوۡمَ نُوحٖ مِّن قَبۡلُۖ إِنَّهُمۡ كَانُواْ هُمۡ أَظۡلَمَ وَأَطۡغَىٰ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And the people of Noah before. Indeed, it was they who were [even] more unjust and oppressing — [Sahih Intl](https://quran.com/53/52)
- UR: اور اُن سے پہلے قوم نوحؑ کو تباہ کیا کیونکہ وہ تھے ہی سخت ظالم و سرکش لوگ — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 54:9-17 (Al-Qamar)

**54:9**
- AR: ۞كَذَّبَتۡ قَبۡلَهُمۡ قَوۡمُ نُوحٖ فَكَذَّبُواْ عَبۡدَنَا وَقَالُواْ مَجۡنُونٞ وَٱزۡدُجِرَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: The people of Noah denied before them, and they denied Our servant and said, "A madman," and he was repelled — [Sahih Intl](https://quran.com/54/9)
- UR: اِن سے پہلے نوحؑ کی قوم جھٹلا چکی ہے اُنہوں نے ہمارے بندے کو جھوٹا قرار دیا اور کہا کہ یہ دیوانہ ہے، اور وہ بری طرح جھڑکا گیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**54:10**
- AR: فَدَعَا رَبَّهُۥٓ أَنِّي مَغۡلُوبٞ فَٱنتَصِرۡ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: So he invoked his Lord, "Indeed, I am overpowered, so help — [Sahih Intl](https://quran.com/54/10)
- UR: آخر کار اُس نے اپنے رب کو پکارا کہ "میں مغلوب ہو چکا، اب تو اِن سے انتقام لے — [Maududi](https://tanzil.net/trans/ur.maududi)

**54:11**
- AR: فَفَتَحۡنَآ أَبۡوَٰبَ ٱلسَّمَآءِ بِمَآءٖ مُّنۡهَمِرٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Then We opened the gates of the heaven with rain pouring down — [Sahih Intl](https://quran.com/54/11)
- UR: تب ہم نے موسلا دھار بارش سے آسمان کے دروازے کھول دیے اور زمین کو پھاڑ کر چشموں میں تبدیل کر دیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**54:12**
- AR: وَفَجَّرۡنَا ٱلۡأَرۡضَ عُيُونٗا فَٱلۡتَقَى ٱلۡمَآءُ عَلَىٰٓ أَمۡرٖ قَدۡ قُدِرَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And caused the earth to burst with springs, and the waters met for a matter already predestined — [Sahih Intl](https://quran.com/54/12)
- UR: اور یہ سارا پانی اُس کام کو پورا کرنے لیے مل گیا جو مقدر ہو چکا تھا — [Maududi](https://tanzil.net/trans/ur.maududi)

**54:13**
- AR: وَحَمَلۡنَٰهُ عَلَىٰ ذَاتِ أَلۡوَٰحٖ وَدُسُرٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We carried him on a [construction of] planks and nails — [Sahih Intl](https://quran.com/54/13)
- UR: اور نوحؑ کو ہم نے ایک تختوں اور کیلوں والی پر سوار کر دیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**54:14**
- AR: تَجۡرِي بِأَعۡيُنِنَا جَزَآءٗ لِّمَن كَانَ كُفِرَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Sailing under Our observation as reward for he who had been denied — [Sahih Intl](https://quran.com/54/14)
- UR: جو ہماری نگرانی میں چل رہی تھی یہ تھا بدلہ اُس شخص کی خاطر جس کی نا قدری کی گئی تھی — [Maududi](https://tanzil.net/trans/ur.maududi)

**54:15**
- AR: وَلَقَد تَّرَكۡنَٰهَآ ءَايَةٗ فَهَلۡ مِن مُّدَّكِرٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We left it as a sign, so is there any who will remember — [Sahih Intl](https://quran.com/54/15)
- UR: اُس کشتی کو ہم نے ایک نشانی بنا کر چھوڑ دیا، پھر کوئی ہے نصیحت قبول کرنے والا؟ — [Maududi](https://tanzil.net/trans/ur.maududi)

**54:16**
- AR: فَكَيۡفَ كَانَ عَذَابِي وَنُذُرِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And how [severe] were My punishment and warning — [Sahih Intl](https://quran.com/54/16)
- UR: دیکھ لو، کیسا تھا میرا عذاب اور کیسی تھیں میری تنبیہات — [Maududi](https://tanzil.net/trans/ur.maududi)

**54:17**
- AR: وَلَقَدۡ يَسَّرۡنَا ٱلۡقُرۡءَانَ لِلذِّكۡرِ فَهَلۡ مِن مُّدَّكِرٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We have certainly made the Qur'an easy for remembrance, so is there any who will remember — [Sahih Intl](https://quran.com/54/17)
- UR: ہم نے اِس قرآن کو نصیحت کے لیے آسان ذریعہ بنا دیا ہے، پھر کیا ہے کوئی نصیحت قبول کرنے والا؟ — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 57:26 (Al-Hadid)

**57:26**
- AR: وَلَقَدۡ أَرۡسَلۡنَا نُوحٗا وَإِبۡرَٰهِيمَ وَجَعَلۡنَا فِي ذُرِّيَّتِهِمَا ٱلنُّبُوَّةَ وَٱلۡكِتَٰبَۖ فَمِنۡهُم مُّهۡتَدٖۖ وَكَثِيرٞ مِّنۡهُمۡ فَٰسِقُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We have already sent Noah and Abraham and placed in their descendants prophethood and scripture; and among them is he who is guided, but many of them are defiantly disobedient — [Sahih Intl](https://quran.com/57/26)
- UR: ہم نے نوحؑ اور ابراہیمؑ کو بھیجا اور اُن دونوں کی نسل میں نبوت اور کتاب رکھ دی پھر ان کی اولاد میں سے کسی نے ہدایت اختیار کی اور بہت سے فاسق ہو گئے — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 66:10 (At-Tahrim)

**66:10**
- AR: ضَرَبَ ٱللَّهُ مَثَلٗا لِّلَّذِينَ كَفَرُواْ ٱمۡرَأَتَ نُوحٖ وَٱمۡرَأَتَ لُوطٖۖ كَانَتَا تَحۡتَ عَبۡدَيۡنِ مِنۡ عِبَادِنَا صَٰلِحَيۡنِ فَخَانَتَاهُمَا فَلَمۡ يُغۡنِيَا عَنۡهُمَا مِنَ ٱللَّهِ شَيۡـٔٗا وَقِيلَ ٱدۡخُلَا ٱلنَّارَ مَعَ ٱلدَّـٰخِلِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Allah presents an example of those who disbelieved: the wife of Noah and the wife of Lot. They were under two of Our righteous servants but betrayed them, so those prophets did not avail them from Allah at all, and it was said, "Enter the Fire with those who enter — [Sahih Intl](https://quran.com/66/10)
- UR: اللہ کافروں کے معاملے میں نوحؑ اور لوطؑ کی بیویوں کو بطور مثال پیش کرتا ہے وہ ہمارے دو صالح بندوں کی زوجیت میں تھیں، مگر انہوں نے اپنے ان شوہروں سے خیانت کی اور وہ اللہ کے مقابلہ میں ان کے کچھ بھی نہ کام آ سکے دونوں سے کہہ دیا گیا کہ جاؤ آگ میں جانے والوں کے ساتھ تم بھی چلی جاؤ — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 69:11-12 (Al-Haqqah)

**69:11**
- AR: إِنَّا لَمَّا طَغَا ٱلۡمَآءُ حَمَلۡنَٰكُمۡ فِي ٱلۡجَارِيَةِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Indeed, when the water overflowed, We carried your ancestors in the sailing ship — [Sahih Intl](https://quran.com/69/11)
- UR: جب پانی کا طوفان حد سے گزر گیا تو ہم نے تم کو کشتی میں سوار کر دیا تھا — [Maududi](https://tanzil.net/trans/ur.maududi)

**69:12**
- AR: لِنَجۡعَلَهَا لَكُمۡ تَذۡكِرَةٗ وَتَعِيَهَآ أُذُنٞ وَٰعِيَةٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: That We might make it for you a reminder and [that] a conscious ear would be conscious of it — [Sahih Intl](https://quran.com/69/12)
- UR: تاکہ اِس واقعہ کو تمہارے لیے ایک سبق آموز یادگار بنا دیں اور یاد رکھنے والے کان اس کی یاد محفوظ رکھیں — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 71:1-28 (Nuh)

**71:1**
- AR: إِنَّآ أَرۡسَلۡنَا نُوحًا إِلَىٰ قَوۡمِهِۦٓ أَنۡ أَنذِرۡ قَوۡمَكَ مِن قَبۡلِ أَن يَأۡتِيَهُمۡ عَذَابٌ أَلِيمٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Indeed, We sent Noah to his people, [saying], "Warn your people before there comes to them a painful punishment — [Sahih Intl](https://quran.com/71/1)
- UR: ہم نے نوحؑ کو اس کی قوم کی طرف بھیجا (اس ہدایت کے ساتھ) کہ اپنی قوم کے لوگوں کو خبردار کر دے قبل اس کے کہ ان پر ایک دردناک عذاب آئے — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:2**
- AR: قَالَ يَٰقَوۡمِ إِنِّي لَكُمۡ نَذِيرٞ مُّبِينٌ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He said, "O my people, indeed I am to you a clear warner — [Sahih Intl](https://quran.com/71/2)
- UR: ا س نے کہا "اے میری قوم کے لوگو، میں تمہارے لیے ایک صاف صاف خبردار کردینے والا (پیغمبر) ہوں — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:3**
- AR: أَنِ ٱعۡبُدُواْ ٱللَّهَ وَٱتَّقُوهُ وَأَطِيعُونِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [Saying], 'Worship Allah, fear Him and obey me — [Sahih Intl](https://quran.com/71/3)
- UR: (تم کو آگاہ کرتا ہوں) کہ اللہ کی بندگی کرو اور اس سے ڈرو اور میری اطاعت کرو — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:4**
- AR: يَغۡفِرۡ لَكُم مِّن ذُنُوبِكُمۡ وَيُؤَخِّرۡكُمۡ إِلَىٰٓ أَجَلٖ مُّسَمًّىۚ إِنَّ أَجَلَ ٱللَّهِ إِذَا جَآءَ لَا يُؤَخَّرُۚ لَوۡ كُنتُمۡ تَعۡلَمُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Allah will forgive you of your sins and delay you for a specified term. Indeed, the time [set by] Allah, when it comes, will not be delayed, if you only knew — [Sahih Intl](https://quran.com/71/4)
- UR: اللہ تمہارے گناہوں سے درگزر فرمائے گا اور تمہیں ایک وقت مقرر تک باقی رکھے گا حقیقت یہ ہے کہ اللہ کا مقرر کیا ہوا وقت جب آ جاتا ہے تو پھر ٹالا نہیں جاتا کاش تمہیں اِس کا علم ہو — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:5**
- AR: قَالَ رَبِّ إِنِّي دَعَوۡتُ قَوۡمِي لَيۡلٗا وَنَهَارٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He said, "My Lord, indeed I invited my people [to truth] night and day — [Sahih Intl](https://quran.com/71/5)
- UR: اُس نے عرض کیا "اے میرے رب، میں نے اپنی قوم کے لوگوں کو شب و روز پکارا — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:6**
- AR: فَلَمۡ يَزِدۡهُمۡ دُعَآءِيٓ إِلَّا فِرَارٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: But my invitation increased them not except in flight — [Sahih Intl](https://quran.com/71/6)
- UR: مگر میری پکار نے اُن کے فرار ہی میں اضافہ کیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:7**
- AR: وَإِنِّي كُلَّمَا دَعَوۡتُهُمۡ لِتَغۡفِرَ لَهُمۡ جَعَلُوٓاْ أَصَٰبِعَهُمۡ فِيٓ ءَاذَانِهِمۡ وَٱسۡتَغۡشَوۡاْ ثِيَابَهُمۡ وَأَصَرُّواْ وَٱسۡتَكۡبَرُواْ ٱسۡتِكۡبَارٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And indeed, every time I invited them that You may forgive them, they put their fingers in their ears, covered themselves with their garments, persisted, and were arrogant with [great] arrogance — [Sahih Intl](https://quran.com/71/7)
- UR: اور جب بھی میں نے اُن کو بلایا تاکہ تو اُنہیں معاف کر دے، انہوں نے کانوں میں انگلیاں ٹھونس لیں اور اپنے کپڑوں سے منہ ڈھانک لیے اور اپنی روش پر اڑ گئے اور بڑا تکبر کیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:8**
- AR: ثُمَّ إِنِّي دَعَوۡتُهُمۡ جِهَارٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Then I invited them publicly — [Sahih Intl](https://quran.com/71/8)
- UR: پھر میں نے ان کو ہانکے پکارے دعوت دی — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:9**
- AR: ثُمَّ إِنِّيٓ أَعۡلَنتُ لَهُمۡ وَأَسۡرَرۡتُ لَهُمۡ إِسۡرَارٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Then I announced to them and [also] confided to them secretly — [Sahih Intl](https://quran.com/71/9)
- UR: پھر میں نے علانیہ بھی ان کو تبلیغ کی اور چپکے چپکے بھی سمجھایا — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:10**
- AR: فَقُلۡتُ ٱسۡتَغۡفِرُواْ رَبَّكُمۡ إِنَّهُۥ كَانَ غَفَّارٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And said, 'Ask forgiveness of your Lord. Indeed, He is ever a Perpetual Forgiver — [Sahih Intl](https://quran.com/71/10)
- UR: میں نے کہا اپنے رب سے معافی مانگو، بے شک وہ بڑا معاف کرنے والا ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:11**
- AR: يُرۡسِلِ ٱلسَّمَآءَ عَلَيۡكُم مِّدۡرَارٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He will send [rain from] the sky upon you in [continuing] showers — [Sahih Intl](https://quran.com/71/11)
- UR: وہ تم پر آسمان سے خوب بارشیں برسائے گا — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:12**
- AR: وَيُمۡدِدۡكُم بِأَمۡوَٰلٖ وَبَنِينَ وَيَجۡعَل لَّكُمۡ جَنَّـٰتٖ وَيَجۡعَل لَّكُمۡ أَنۡهَٰرٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And give you increase in wealth and children and provide for you gardens and provide for you rivers — [Sahih Intl](https://quran.com/71/12)
- UR: تمہیں مال اور اولاد سے نوازے گا، تمہارے لیے باغ پیدا کرے گا اور تمہارے لیے نہریں جاری کر دے گا — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:13**
- AR: مَّا لَكُمۡ لَا تَرۡجُونَ لِلَّهِ وَقَارٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: What is [the matter] with you that you do not attribute to Allah [due] grandeur — [Sahih Intl](https://quran.com/71/13)
- UR: تمہیں کیا ہو گیا ہے کہ اللہ کے لیے تم کسی وقار کی توقع نہیں رکھتے؟ — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:14**
- AR: وَقَدۡ خَلَقَكُمۡ أَطۡوَارًا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: While He has created you in stages — [Sahih Intl](https://quran.com/71/14)
- UR: حالانکہ اُس نے طرح طرح سے تمہیں بنایا ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:15**
- AR: أَلَمۡ تَرَوۡاْ كَيۡفَ خَلَقَ ٱللَّهُ سَبۡعَ سَمَٰوَٰتٖ طِبَاقٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Do you not consider how Allah has created seven heavens in layers — [Sahih Intl](https://quran.com/71/15)
- UR: کیا دیکھتے نہیں ہو کہ اللہ نے کس طرح سات آسمان تہ بر تہ بنائے — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:16**
- AR: وَجَعَلَ ٱلۡقَمَرَ فِيهِنَّ نُورٗا وَجَعَلَ ٱلشَّمۡسَ سِرَاجٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And made the moon therein a [reflected] light and made the sun a burning lamp — [Sahih Intl](https://quran.com/71/16)
- UR: اور اُن میں چاند کو نور اور سورج کو چراغ بنایا؟ — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:17**
- AR: وَٱللَّهُ أَنۢبَتَكُم مِّنَ ٱلۡأَرۡضِ نَبَاتٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And Allah has caused you to grow from the earth a [progressive] growth — [Sahih Intl](https://quran.com/71/17)
- UR: اور اللہ نے تم کو زمین سے عجیب طرح اگایا — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:18**
- AR: ثُمَّ يُعِيدُكُمۡ فِيهَا وَيُخۡرِجُكُمۡ إِخۡرَاجٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Then He will return you into it and extract you [another] extraction — [Sahih Intl](https://quran.com/71/18)
- UR: پھر وہ تمہیں اِسی زمین میں واپس لے جائے گا اور اِس سے یکایک تم کو نکال کھڑا کرے گا — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:19**
- AR: وَٱللَّهُ جَعَلَ لَكُمُ ٱلۡأَرۡضَ بِسَاطٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And Allah has made for you the earth an expanse — [Sahih Intl](https://quran.com/71/19)
- UR: اور اللہ نے زمین کو تمہارے لیے فرش کی طرح بچھا دیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:20**
- AR: لِّتَسۡلُكُواْ مِنۡهَا سُبُلٗا فِجَاجٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: That you may follow therein roads of passage — [Sahih Intl](https://quran.com/71/20)
- UR: تاکہ تم اس کے اندر کھلے راستوں میں چلو — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:21**
- AR: قَالَ نُوحٞ رَّبِّ إِنَّهُمۡ عَصَوۡنِي وَٱتَّبَعُواْ مَن لَّمۡ يَزِدۡهُ مَالُهُۥ وَوَلَدُهُۥٓ إِلَّا خَسَارٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Noah said, "My Lord, indeed they have disobeyed me and followed him whose wealth and children will not increase him except in loss — [Sahih Intl](https://quran.com/71/21)
- UR: نوحؑ نے کہا، "میرے رب، اُنہوں نے میری بات رد کر دی اور اُن (رئیسوں) کی پیروی کی جو مال اور اولاد پا کر اور زیادہ نامراد ہو گئے ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:22**
- AR: وَمَكَرُواْ مَكۡرٗا كُبَّارٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And they conspired an immense conspiracy — [Sahih Intl](https://quran.com/71/22)
- UR: اِن لوگوں نے بڑا بھاری مکر کا جال پھیلا رکھا ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:23**
- AR: وَقَالُواْ لَا تَذَرُنَّ ءَالِهَتَكُمۡ وَلَا تَذَرُنَّ وَدّٗا وَلَا سُوَاعٗا وَلَا يَغُوثَ وَيَعُوقَ وَنَسۡرٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And said, 'Never leave your gods and never leave Wadd or Suwa' or Yaghuth and Ya'uq and Nasr — [Sahih Intl](https://quran.com/71/23)
- UR: اِنہوں نے کہا ہرگز نہ چھوڑو اپنے معبودوں کو، اور نہ چھوڑو وَدّ اور سُواع کو، اور نہ یَغُوث اور یَعُوق اور نَسر کو — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:24**
- AR: وَقَدۡ أَضَلُّواْ كَثِيرٗاۖ وَلَا تَزِدِ ٱلظَّـٰلِمِينَ إِلَّا ضَلَٰلٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And already they have misled many. And, [my Lord], do not increase the wrongdoers except in error — [Sahih Intl](https://quran.com/71/24)
- UR: انہوں نے بہت لوگوں کو گمراہ کیا ہے، اور تو بھی اِن ظالموں کو گمراہی کے سوا کسی چیز میں ترقی نہ دے — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:25**
- AR: مِّمَّا خَطِيٓـَٰٔتِهِمۡ أُغۡرِقُواْ فَأُدۡخِلُواْ نَارٗا فَلَمۡ يَجِدُواْ لَهُم مِّن دُونِ ٱللَّهِ أَنصَارٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Because of their sins they were drowned and put into the Fire, and they found not for themselves besides Allah [any] helpers — [Sahih Intl](https://quran.com/71/25)
- UR: اپنی خطاؤں کی بنا پر ہی وہ غرق کیے گئے اور آگ میں جھونک دیے گئے، پھر انہوں نے اپنے لیے اللہ سے بچانے والا کوئی مددگار نہ پایا — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:26**
- AR: وَقَالَ نُوحٞ رَّبِّ لَا تَذَرۡ عَلَى ٱلۡأَرۡضِ مِنَ ٱلۡكَٰفِرِينَ دَيَّارًا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And Noah said, "My Lord, do not leave upon the earth from among the disbelievers an inhabitant — [Sahih Intl](https://quran.com/71/26)
- UR: اور نوحؑ نے کہا، "میرے رب، اِن کافروں میں سے کوئی زمین پر بسنے والا نہ چھوڑ — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:27**
- AR: إِنَّكَ إِن تَذَرۡهُمۡ يُضِلُّواْ عِبَادَكَ وَلَا يَلِدُوٓاْ إِلَّا فَاجِرٗا كَفَّارٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Indeed, if You leave them, they will mislead Your servants and not beget except [every] wicked one and [confirmed] disbeliever — [Sahih Intl](https://quran.com/71/27)
- UR: اگر تو نے اِن کو چھوڑ دیا تو یہ تیرے بندوں کو گمراہ کریں گے اور اِن کی نسل سے جو بھی پیدا ہوگا بدکار اور سخت کافر ہی ہوگا — [Maududi](https://tanzil.net/trans/ur.maududi)

**71:28**
- AR: رَّبِّ ٱغۡفِرۡ لِي وَلِوَٰلِدَيَّ وَلِمَن دَخَلَ بَيۡتِيَ مُؤۡمِنٗا وَلِلۡمُؤۡمِنِينَ وَٱلۡمُؤۡمِنَٰتِۖ وَلَا تَزِدِ ٱلظَّـٰلِمِينَ إِلَّا تَبَارَۢا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: My Lord, forgive me and my parents and whoever enters my house a believer and the believing men and believing women. And do not increase the wrongdoers except in destruction — [Sahih Intl](https://quran.com/71/28)
- UR: میرے رب، مجھے اور میرے والدین کو اور ہر اس شخص کو جو میرے گھر میں مومن کی حیثیت سے داخل ہوا ہے، اور سب مومن مردوں اور عورتوں کو معاف فرما دے، اور ظالموں کے لیے ہلاکت کے سوا کسی چیز میں اضافہ نہ کر — [Maududi](https://tanzil.net/trans/ur.maududi)

### Inferences
- None beyond the sections above.

### Gaps
- The package strips closing quote marks / full stops; quran.com shows them.
