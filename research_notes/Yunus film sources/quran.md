# Prophet Yunus (AS) film: every Quran passage, in story order (Quran only)

Compiled 21 Dec 2026. All Quran quotes (Arabic, English, Urdu) were printed BY SCRIPT from the LOCAL packages in the repo (nothing hand-typed), same method as the Nuh and Isa notes:
- Arabic: `node_modules/quran-json/dist/quran.json` (Uthmani script)
- English: `node_modules/quran-json/dist/quran_en.json` field `translation` = Saheeh International (tanzil en.sahih)
- Urdu: `node_modules/quran-cloud/dist/quran_ur.json` field `translation` = Abul A'la Maududi (tanzil ur.maududi)

Online check links: https://quran.com/<surah>/<ayah>. The package drops the closing quote mark / final full stop (add punctuation on screen if needed; never change words). Square brackets in Sahih are translators' additions. Scope: Quran only; no Bible, no Isra'iliyyat. Tafsir notes (section 4) come from WEB SEARCH SUMMARIES only (quran.com, islamicstudies.info and tohed.com could not be fetched in this session) and are marked as such. Full texts of every verse are in the appendix. Generator script: kept in the session scratchpad (`yunus.py` / `build.py`); re-run the same indexing `data[surah-1]['verses'][ayah-1]` to check any line.

**Unicode warning for TTS/on-screen use:** hand-typed Arabic does NOT match the file. Example: the requested spellings `مُغَاضِبٗا` and `ٱلظَّٰلِمِينَ` are NOT substrings; the file has `مُغَٰضِبٗا` and `ٱلظَّـٰلِمِينَ` (dagger alif / tatweel forms). Always copy from section 3 below.

## 1. Which verses mention Yunus (AS)?

### Takeaway
Yunus AS is named 4 times in Arabic (يُونُس: 4:163, 6:86, 10:98, 37:139), called Dhun-Nun "the man of the fish" once (21:87) and "the companion of the fish" once (68:48). The story itself is told in three passages: 21:87-88, 37:139-148 and 68:48-50; 10:98 adds the unique fate of his people. No other verse is about him.

### Cited Findings
- Script search of the Sahih English for "Jonah|the fish|Dhun|whale|Yunus" hits: 4:163, 6:86, 10:98, 18:63, 21:87, 37:139, 37:142, 68:48. 18:63 is the fish of Musa AS and Khidr (18:61-63), NOT Yunus. Script search of the Arabic finds يُونُس in 4:163, 6:86, 10:98, 37:139 and ٱلۡحُوت in 37:142, 68:48; 21:87 names him وَذَا ٱلنُّونِ (Dhun-Nun). Urdu search for یونس/مچھلی adds 7:163 (the Sabbath fish), 18:61/18:63 (Musa's fish) and 37:144 (Maududi's wording), none a new Yunus passage. — [tanzil en.sahih](https://tanzil.net/trans/en.sahih)
- Surah 10 carries his name ("Yunus"); 10:98 is its only verse about him. — [quran.com/10/98](https://quran.com/10/98)
- The verses:
  - 4:163 named among those who received revelation: “Indeed, We have revealed to you, [O Muhammad], as We revealed to Noah and the prophets after him. And we revealed to Abraham, Ishmael, Isaac, Jacob, the Descendants, Jesus, Job, Jonah, Aaron, and Solomon, and to David We gave the book [of Psalms]” — [quran.com/4/163](https://quran.com/4/163)
  - 6:86 (in the list 6:83-90 of prophets Allah guided): “And Ishmael and Elisha and Jonah and Lot - and all [of them] We preferred over the worlds” — [quran.com/6/86](https://quran.com/6/86); 6:90 “Those are the ones whom Allah has guided, so from their guidance take an example. Say, "I ask of you for this message no payment. It is not but a reminder for the worlds” — [quran.com/6/90](https://quran.com/6/90)
  - 10:98: "Then has there not been a [single] city that believed so its faith benefited it except the people of Jonah? When they believed, We removed from them the punishment of disgrace in worldly life and gave them enjoyment for a time" — [quran.com/10/98](https://quran.com/10/98)
  - 21:87-88 (Dhun-Nun, the dua) — [quran.com/21/87](https://quran.com/21/87)
  - 37:139-148 (the fullest account) — [quran.com/37/139](https://quran.com/37/139)
  - 68:48-50 (the companion of the fish) — [quran.com/68/48](https://quran.com/68/48)

### Inferences
- The film's spine is 37:139-148 (sequence of events), with 21:87-88 inserted for the inner moment (darknesses + dua + rescue) and 68:48-50 for the lesson and the closing honour; 10:98 is the finale about his people.

### Gaps
- None for the list. The Quran never names his town (e.g. Nineveh is from outside sources) nor his father.

## 2. The story in order: event list for the scriptwriter

### Takeaway
The Quran gives the events in one clear sequence in 37:139-148; 21:87-88 and 68:48-50 fill in his inner state and dua. Where two passages are fused, or where order is reconstructed, it is marked **[RECONSTRUCTED]**. The Quran does NOT narrate his preaching to his people before he left.

### Cited Findings

#### 1. He was a messenger.
- 37:139 AR: وَإِنَّ يُونُسَ لَمِنَ ٱلۡمُرۡسَلِينَ — EN (Sahih): "And indeed, Jonah was among the messengers" — UR (Maududi): اور یقیناً یونسؑ بھی رسولوں میں سے تھا — [quran.com/37/139](https://quran.com/37/139)
- 4:163 AR: إِنَّآ أَوۡحَيۡنَآ إِلَيۡكَ كَمَآ أَوۡحَيۡنَآ إِلَىٰ نُوحٖ وَٱلنَّبِيِّـۧنَ مِنۢ بَعۡدِهِۦۚ وَأَوۡحَيۡنَآ إِلَىٰٓ إِبۡرَٰهِيمَ وَإِسۡمَٰعِيلَ وَإِسۡحَٰقَ وَيَعۡقُوبَ وَٱلۡأَسۡبَاطِ وَعِيسَىٰ وَأَيُّوبَ وَيُونُسَ وَهَٰرُونَ وَسُلَيۡمَٰنَۚ وَءَاتَيۡنَا دَاوُۥدَ زَبُورٗا — EN (Sahih): "Indeed, We have revealed to you, [O Muhammad], as We revealed to Noah and the prophets after him. And we revealed to Abraham, Ishmael, Isaac, Jacob, the Descendants, Jesus, Job, Jonah, Aaron, and Solomon, and to David We gave the book [of Psalms]" — UR (Maududi): اے محمدؐ! ہم نے تمہاری طرف اُسی طرح وحی بھیجی ہے جس طرح نوحؑ اور اس کے بعد کے پیغمبروں کی طرف بھیجی تھی ہم نے ابراہیمؑ، اسماعیلؑ، اسحاقؑ، یعقوبؑ اور اولاد یعقوبؑ، عیسیٰؑ، ایوبؑ، یونسؑ، ہارونؑ اور سلیمانؑ کی طرف وحی بھیجی ہم نے داؤدؑ کو زبور دی — [quran.com/4/163](https://quran.com/4/163)
- 6:86 AR: وَإِسۡمَٰعِيلَ وَٱلۡيَسَعَ وَيُونُسَ وَلُوطٗاۚ وَكُلّٗا فَضَّلۡنَا عَلَى ٱلۡعَٰلَمِينَ — EN (Sahih): "And Ishmael and Elisha and Jonah and Lot - and all [of them] We preferred over the worlds" — UR (Maududi): (اسی کے خاندان سے) اسماعیلؑ، الیسعؑ، اور یونسؑ اور لوطؑ کو (راستہ دکھایا) اِن میں سے ہر ایک کو ہم نے تمام دنیا والوں پر فضیلت عطا کی — [quran.com/6/86](https://quran.com/6/86)

#### 2. He went off in anger and thought We would not decree upon him (the Quran does not say with whom he was angry; see section 4).
- 21:87 AR: وَذَا ٱلنُّونِ إِذ ذَّهَبَ مُغَٰضِبٗا فَظَنَّ أَن لَّن نَّقۡدِرَ عَلَيۡهِ فَنَادَىٰ فِي ٱلظُّلُمَٰتِ أَن لَّآ إِلَٰهَ إِلَّآ أَنتَ سُبۡحَٰنَكَ إِنِّي كُنتُ مِنَ ٱلظَّـٰلِمِينَ — EN (Sahih): "And [mention] the man of the fish, when he went off in anger and thought that We would not decree [anything] upon him. And he called out within the darknesses, "There is no deity except You; exalted are You. Indeed, I have been of the wrongdoers" — UR (Maududi): اور مچھلی والے کو بھی ہم نے نوازا یاد کرو جبکہ وہ بگڑ کر چلا گیا تھا اور سمجھا تھا کہ ہم اس پر گرفت نہ کریں گے آخر کو اُس نے تاریکیوں میں پکارا "نہیں ہے کوئی خدا مگر تُو، پاک ہے تیری ذات، بے شک میں نے قصور کیا — [quran.com/21/87](https://quran.com/21/87)
- Note: Use only the opening of 21:87 here (words 1-10).

#### 3. He ran/went to the laden ship.
- 37:140 AR: إِذۡ أَبَقَ إِلَى ٱلۡفُلۡكِ ٱلۡمَشۡحُونِ — EN (Sahih): "[Mention] when he ran away to the laden ship" — UR (Maududi): یاد کرو جب وہ ایک بھری کشتی کی طرف بھاگ نکلا — [quran.com/37/140](https://quran.com/37/140)
- Note: **[RECONSTRUCTED]** that 21:87's 'went off' and 37:140's going to the ship are the same departure: the Quran does not join them explicitly, but both open his story.

#### 4. He drew lots and was among the losers.
- 37:141 AR: فَسَاهَمَ فَكَانَ مِنَ ٱلۡمُدۡحَضِينَ — EN (Sahih): "And he drew lots and was among the losers" — UR (Maududi): پھر قرعہ اندازی میں شریک ہوا اور اس میں مات کھائی — [quran.com/37/141](https://quran.com/37/141)
- Note: The Quran does not say why lots were drawn (storm/overload = tafsir).

#### 5. The fish swallowed him while he was blameworthy.
- 37:142 AR: فَٱلۡتَقَمَهُ ٱلۡحُوتُ وَهُوَ مُلِيمٞ — EN (Sahih): "Then the fish swallowed him, while he was blameworthy" — UR (Maududi): آخرکار مچھلی نے اسے نگل لیا اور وہ ملامت زدہ تھا — [quran.com/37/142](https://quran.com/37/142)

#### 6. In the darknesses he called out the dua; he called out while he was distressed.
- 21:87 AR: وَذَا ٱلنُّونِ إِذ ذَّهَبَ مُغَٰضِبٗا فَظَنَّ أَن لَّن نَّقۡدِرَ عَلَيۡهِ فَنَادَىٰ فِي ٱلظُّلُمَٰتِ أَن لَّآ إِلَٰهَ إِلَّآ أَنتَ سُبۡحَٰنَكَ إِنِّي كُنتُ مِنَ ٱلظَّـٰلِمِينَ — EN (Sahih): "And [mention] the man of the fish, when he went off in anger and thought that We would not decree [anything] upon him. And he called out within the darknesses, "There is no deity except You; exalted are You. Indeed, I have been of the wrongdoers" — UR (Maududi): اور مچھلی والے کو بھی ہم نے نوازا یاد کرو جبکہ وہ بگڑ کر چلا گیا تھا اور سمجھا تھا کہ ہم اس پر گرفت نہ کریں گے آخر کو اُس نے تاریکیوں میں پکارا "نہیں ہے کوئی خدا مگر تُو، پاک ہے تیری ذات، بے شک میں نے قصور کیا — [quran.com/21/87](https://quran.com/21/87)
- 68:48 AR: فَٱصۡبِرۡ لِحُكۡمِ رَبِّكَ وَلَا تَكُن كَصَاحِبِ ٱلۡحُوتِ إِذۡ نَادَىٰ وَهُوَ مَكۡظُومٞ — EN (Sahih): "Then be patient for the decision of your Lord, [O Muhammad], and be not like the companion of the fish when he called out while he was distressed" — UR (Maududi): پس اپنے رب کا فیصلہ صادر ہونے تک صبر کرو اور مچھلی والے (یونس علیہ اسلام) کی طرح نہ ہو جاؤ، جب اُس نے پکارا تھا اور وہ غم سے بھرا ہوا تھا — [quran.com/68/48](https://quran.com/68/48)
- Note: **[RECONSTRUCTED]** that the 'darknesses' are inside the fish: the Quran puts the call after 'went off' and 37:142-144 show he was in its belly; 'three darknesses (night, sea, belly)' is Ibn Mas'ud via tafsir (section 4), not the verse.

#### 7. Had he not been of those who glorify Allah, he would have remained in its belly until the Day they are resurrected.
- 37:143 AR: فَلَوۡلَآ أَنَّهُۥ كَانَ مِنَ ٱلۡمُسَبِّحِينَ — EN (Sahih): "And had he not been of those who exalt Allah" — UR (Maududi): اب اگر وہ تسبیح کرنے والوں میں سے نہ ہوتا تو — [quran.com/37/143](https://quran.com/37/143)
- 37:144 AR: لَلَبِثَ فِي بَطۡنِهِۦٓ إِلَىٰ يَوۡمِ يُبۡعَثُونَ — EN (Sahih): "He would have remained inside its belly until the Day they are resurrected" — UR (Maududi): روز قیامت تک اسی مچھلی کے پیٹ میں رہتا — [quran.com/37/144](https://quran.com/37/144)

#### 8. Allah answered him and saved him from distress; 'and thus do We save the believers'. Had not a favour from his Lord reached him, he would have been thrown onto the bare shore while censured.
- 21:88 AR: فَٱسۡتَجَبۡنَا لَهُۥ وَنَجَّيۡنَٰهُ مِنَ ٱلۡغَمِّۚ وَكَذَٰلِكَ نُـۨجِي ٱلۡمُؤۡمِنِينَ — EN (Sahih): "So We responded to him and saved him from the distress. And thus do We save the believers" — UR (Maududi): تب ہم نے اس کی دُعا قبول کی اور غم سے اس کو نجات بخشی، اور اِسی طرح ہم مومنوں کو بچا لیا کرتے ہیں — [quran.com/21/88](https://quran.com/21/88)
- 68:49 AR: لَّوۡلَآ أَن تَدَٰرَكَهُۥ نِعۡمَةٞ مِّن رَّبِّهِۦ لَنُبِذَ بِٱلۡعَرَآءِ وَهُوَ مَذۡمُومٞ — EN (Sahih): "If not that a favor from his Lord overtook him, he would have been thrown onto the naked shore while he was censured" — UR (Maududi): اگر اس کے رب کی مہربانی اُس کے شامل حال نہ ہو جاتی تو وہ مذموم ہو کر چٹیل میدان میں پھینک دیا جاتا — [quran.com/68/49](https://quran.com/68/49)
- Note: 68:49 is conditional: the favour DID reach him, so he was NOT censured. Do not say he was.

#### 9. Cast onto the open shore while ill.
- 37:145 AR: فَنَبَذۡنَٰهُ بِٱلۡعَرَآءِ وَهُوَ سَقِيمٞ — EN (Sahih): "But We threw him onto the open shore while he was ill" — UR (Maududi): آخرکار ہم نے اسے بڑی سقیم حالت میں ایک چٹیل زمین پر پھینک دیا — [quran.com/37/145](https://quran.com/37/145)

#### 10. A gourd plant grown over him.
- 37:146 AR: وَأَنۢبَتۡنَا عَلَيۡهِ شَجَرَةٗ مِّن يَقۡطِينٖ — EN (Sahih): "And We caused to grow over him a gourd vine" — UR (Maududi): اور اُس پر ایک بیل دار درخت اگا دیا — [quran.com/37/146](https://quran.com/37/146)

#### 11. Sent to 100,000 or more.
- 37:147 AR: وَأَرۡسَلۡنَٰهُ إِلَىٰ مِاْئَةِ أَلۡفٍ أَوۡ يَزِيدُونَ — EN (Sahih): "And We sent him to [his people of] a hundred thousand or more" — UR (Maududi): اس کے بعد ہم نے اُسے ایک لاکھ، یا اس سے زائد لوگوں کی طرف بھیجا — [quran.com/37/147](https://quran.com/37/147)
- Note: The Quran does not say whether this is the same people or a new mission; 'وَأَرۡسَلۡنَٰهُ' = 'We sent him'. Tafsir differs; keep the narration neutral ('Allah sent him to a hundred thousand people or more').

#### 12. They believed, and Allah gave them enjoyment for a time.
- 37:148 AR: فَـَٔامَنُواْ فَمَتَّعۡنَٰهُمۡ إِلَىٰ حِينٖ — EN (Sahih): "And they believed, so We gave them enjoyment [of life] for a time" — UR (Maududi): وہ ایمان لائے اور ہم نے ایک وقت خاص تک انہیں باقی رکھا — [quran.com/37/148](https://quran.com/37/148)

#### 13. His people: the only town whose faith benefited it; the punishment of disgrace removed.
- 10:96 AR: إِنَّ ٱلَّذِينَ حَقَّتۡ عَلَيۡهِمۡ كَلِمَتُ رَبِّكَ لَا يُؤۡمِنُونَ — EN (Sahih): "Indeed, those upon whom the word of your Lord has come into effect will not believe" — UR (Maududi): حقیقت یہ ہے کہ جن لوگوں پر تیرے رب کا قول راست آگیا ہے ان کے سامنے خواہ کوئی نشانی آ جائے — [quran.com/10/96](https://quran.com/10/96)
- 10:97 AR: وَلَوۡ جَآءَتۡهُمۡ كُلُّ ءَايَةٍ حَتَّىٰ يَرَوُاْ ٱلۡعَذَابَ ٱلۡأَلِيمَ — EN (Sahih): "Even if every sign should come to them, until they see the painful punishment" — UR (Maududi): وہ کبھی ایمان لا کر نہیں دیتے جب تک کہ درد ناک عذاب سامنے آتا نہ دیکھ لیں — [quran.com/10/97](https://quran.com/10/97)
- 10:98 AR: فَلَوۡلَا كَانَتۡ قَرۡيَةٌ ءَامَنَتۡ فَنَفَعَهَآ إِيمَٰنُهَآ إِلَّا قَوۡمَ يُونُسَ لَمَّآ ءَامَنُواْ كَشَفۡنَا عَنۡهُمۡ عَذَابَ ٱلۡخِزۡيِ فِي ٱلۡحَيَوٰةِ ٱلدُّنۡيَا وَمَتَّعۡنَٰهُمۡ إِلَىٰ حِينٖ — EN (Sahih): "Then has there not been a [single] city that believed so its faith benefited it except the people of Jonah? When they believed, We removed from them the punishment of disgrace in worldly life and gave them enjoyment for a time" — UR (Maududi): پھر کیا ایسی کوئی مثال ہے کہ ایک بستی عذاب دیکھ کر ایمان لائی ہو اور اس کا ایمان اس کے لیے نفع بخش ثابت ہوا ہو؟ یونسؑ کی قوم کے سوا (اس کی کوئی نظیر نہیں) وہ قوم جب ایمان لے آئی تھی تو البتہ ہم نے اس پر سے دنیا کی زندگی میں رسوائی کا عذاب ٹال دیا تھا اور اس کو ایک مدت تک زندگی سے بہرہ مند ہونے کا موقع دے دیا تھا — [quran.com/10/98](https://quran.com/10/98)
- Note: **[RECONSTRUCTED]** link of 10:98 to 37:148: both end with the same words 'إِلَىٰ حِينٖ' (for a time), so they describe the same outcome. 10:98's Arabic does not literally say 'when they SAW the punishment'; that comes from 10:97 ('until they see the painful punishment') and Maududi's Urdu adds 'عذاب دیکھ کر'. Safe line: 'when they believed, Allah removed the punishment of disgrace from them'.

#### 14. The lesson and the honour: 'be patient… and be not like the companion of the fish'; 'his Lord chose him and made him of the righteous'.
- 68:48 AR: فَٱصۡبِرۡ لِحُكۡمِ رَبِّكَ وَلَا تَكُن كَصَاحِبِ ٱلۡحُوتِ إِذۡ نَادَىٰ وَهُوَ مَكۡظُومٞ — EN (Sahih): "Then be patient for the decision of your Lord, [O Muhammad], and be not like the companion of the fish when he called out while he was distressed" — UR (Maududi): پس اپنے رب کا فیصلہ صادر ہونے تک صبر کرو اور مچھلی والے (یونس علیہ اسلام) کی طرح نہ ہو جاؤ، جب اُس نے پکارا تھا اور وہ غم سے بھرا ہوا تھا — [quran.com/68/48](https://quran.com/68/48)
- 68:50 AR: فَٱجۡتَبَٰهُ رَبُّهُۥ فَجَعَلَهُۥ مِنَ ٱلصَّـٰلِحِينَ — EN (Sahih): "And his Lord chose him and made him of the righteous" — UR (Maududi): آخرکار اُس کے رب نے اسے برگزیدہ فرما لیا اور اِسے صالح بندوں میں شامل کر دیا — [quran.com/68/50](https://quran.com/68/50)
- Note: 68:48 is addressed to the Prophet ﷺ. End the film on 68:50 (honour), never on 68:48/49.

### Inferences
- Natural acts: (1) the messenger and his leaving (37:139-140, 21:87a); (2) the ship and the lots (37:141); (3) the fish and the darknesses: the dua (37:142, 21:87b, 68:48b); (4) the answer (21:88, 37:143-144, 68:49); (5) the shore and the gourd (37:145-146); (6) 100,000 believe, the only town saved (37:147-148, 10:98); (7) chosen and made righteous (68:50).
- Big question for the cold open (film format v3): inside the darknesses, what words saved him? Payoff = the dua + 21:88 "and thus do We save the believers" (a promise to the viewer, the comfort core).
- 37:143-144 is the sharpest stakes line: without his glorifying, he would have stayed in the belly until the Day of Resurrection.

### Gaps
- How long he was in the fish, what kind of fish, the storm, the sailors' words, why he left, how long he preached, the town's name: the Quran is silent on all of these.

## 3. Exact Arabic for key phrases, with word numbering

### Takeaway
Every phrase below was cut BY SCRIPT from the Uthmani verse by word index and asserted to be an exact substring of quran.json. Use these strings for eleven_v3 TTS and on-screen cards, then check with speech-to-text. Word numbers (1-based, split on spaces) let you choose card ranges.

### Cited Findings

- 21:87 words 15-23: لَّآ إِلَٰهَ إِلَّآ أَنتَ سُبۡحَٰنَكَ إِنِّي كُنتُ مِنَ ٱلظَّـٰلِمِينَ — the dua (Saheeh: "There is no deity except You; exalted are You. Indeed, I have been of the wrongdoers") — [quran.com/21/87](https://quran.com/21/87)
- 21:87 words 11-23: فَنَادَىٰ فِي ٱلظُّلُمَٰتِ أَن لَّآ إِلَٰهَ إِلَّآ أَنتَ سُبۡحَٰنَكَ إِنِّي كُنتُ مِنَ ٱلظَّـٰلِمِينَ — he called out within the darknesses + the dua — [quran.com/21/87](https://quran.com/21/87)
- 21:87 words 12-13: فِي ٱلظُّلُمَٰتِ — "within the darknesses" — [quran.com/21/87](https://quran.com/21/87)
- 21:87 words 1-2: وَذَا ٱلنُّونِ — Dhun-Nun, "the man of the fish" — [quran.com/21/87](https://quran.com/21/87)
- 21:87 words 4-5: ذَّهَبَ مُغَٰضِبٗا — "went off in anger" — [quran.com/21/87](https://quran.com/21/87)
- 21:87 words 6-10: فَظَنَّ أَن لَّن نَّقۡدِرَ عَلَيۡهِ — "thought that We would not decree [anything] upon him" — [quran.com/21/87](https://quran.com/21/87)
- 21:88 words 1-5: فَٱسۡتَجَبۡنَا لَهُۥ وَنَجَّيۡنَٰهُ مِنَ ٱلۡغَمِّۚ — "So We responded to him and saved him from the distress" — [quran.com/21/88](https://quran.com/21/88)
- 21:88 words 6-8: وَكَذَٰلِكَ نُـۨجِي ٱلۡمُؤۡمِنِينَ — "And thus do We save the believers" — [quran.com/21/88](https://quran.com/21/88)
- 37:139 words 1-4: وَإِنَّ يُونُسَ لَمِنَ ٱلۡمُرۡسَلِينَ — "And indeed, Jonah was among the messengers" — [quran.com/37/139](https://quran.com/37/139)
- 37:140 words 1-5: إِذۡ أَبَقَ إِلَى ٱلۡفُلۡكِ ٱلۡمَشۡحُونِ — "when he ran away to the laden ship" — [quran.com/37/140](https://quran.com/37/140)
- 37:140 words 2-2: أَبَقَ — abaqa (see section 4) — [quran.com/37/140](https://quran.com/37/140)
- 37:140 words 4-5: ٱلۡفُلۡكِ ٱلۡمَشۡحُونِ — "the laden ship" — [quran.com/37/140](https://quran.com/37/140)
- 37:141 words 1-4: فَسَاهَمَ فَكَانَ مِنَ ٱلۡمُدۡحَضِينَ — "he drew lots and was among the losers" — [quran.com/37/141](https://quran.com/37/141)
- 37:142 words 1-2: فَٱلۡتَقَمَهُ ٱلۡحُوتُ — "Then the fish swallowed him" — [quran.com/37/142](https://quran.com/37/142)
- 37:142 words 3-4: وَهُوَ مُلِيمٞ — "while he was blameworthy" — [quran.com/37/142](https://quran.com/37/142)
- 37:143 words 1-5: فَلَوۡلَآ أَنَّهُۥ كَانَ مِنَ ٱلۡمُسَبِّحِينَ — "had he not been of those who exalt [Allah]" — [quran.com/37/143](https://quran.com/37/143)
- 37:144 words 1-6: لَلَبِثَ فِي بَطۡنِهِۦٓ إِلَىٰ يَوۡمِ يُبۡعَثُونَ — "He would have remained inside its belly until the Day they are resurrected" — [quran.com/37/144](https://quran.com/37/144)
- 37:145 words 1-4: فَنَبَذۡنَٰهُ بِٱلۡعَرَآءِ وَهُوَ سَقِيمٞ — "We threw him onto the open shore while he was ill" — [quran.com/37/145](https://quran.com/37/145)
- 37:146 words 3-5: شَجَرَةٗ مِّن يَقۡطِينٖ — "a gourd vine" — [quran.com/37/146](https://quran.com/37/146)
- 37:146 words 1-5: وَأَنۢبَتۡنَا عَلَيۡهِ شَجَرَةٗ مِّن يَقۡطِينٖ — whole verse: "And We caused to grow over him a gourd vine" — [quran.com/37/146](https://quran.com/37/146)
- 37:147 words 3-6: مِاْئَةِ أَلۡفٍ أَوۡ يَزِيدُونَ — "a hundred thousand or more" — [quran.com/37/147](https://quran.com/37/147)
- 37:148 words 1-4: فَـَٔامَنُواْ فَمَتَّعۡنَٰهُمۡ إِلَىٰ حِينٖ — "they believed, so We gave them enjoyment for a time" — [quran.com/37/148](https://quran.com/37/148)
- 10:98 words 7-9: إِلَّا قَوۡمَ يُونُسَ — "except the people of Jonah" — [quran.com/10/98](https://quran.com/10/98)
- 10:98 words 10-18: لَمَّآ ءَامَنُواْ كَشَفۡنَا عَنۡهُمۡ عَذَابَ ٱلۡخِزۡيِ فِي ٱلۡحَيَوٰةِ ٱلدُّنۡيَا — "When they believed, We removed from them the punishment of disgrace in worldly life" — [quran.com/10/98](https://quran.com/10/98)
- 68:48 words 4-7: وَلَا تَكُن كَصَاحِبِ ٱلۡحُوتِ — "and be not like the companion of the fish" — [quran.com/68/48](https://quran.com/68/48)
- 68:48 words 8-11: إِذۡ نَادَىٰ وَهُوَ مَكۡظُومٞ — "when he called out while he was distressed" — [quran.com/68/48](https://quran.com/68/48)
- 68:49 words 1-6: لَّوۡلَآ أَن تَدَٰرَكَهُۥ نِعۡمَةٞ مِّن رَّبِّهِۦ — "If not that a favor from his Lord overtook him" — [quran.com/68/49](https://quran.com/68/49)
- 68:50 words 1-5: فَٱجۡتَبَٰهُ رَبُّهُۥ فَجَعَلَهُۥ مِنَ ٱلصَّـٰلِحِينَ — "And his Lord chose him and made him of the righteous" — [quran.com/68/50](https://quran.com/68/50)

Requested spellings vs the file (script check): `فَٱلۡتَقَمَهُ ٱلۡحُوتُ`, `مِاْئَةِ أَلۡفٍ أَوۡ يَزِيدُونَ`, `وَكَذَٰلِكَ نُـۨجِي ٱلۡمُؤۡمِنِينَ` matched as typed; the dua, `فِي ٱلظُّلُمَٰتِ`, `شَجَرَةٗ مِّن يَقۡطِينٖ` and `مُغَاضِبٗا` did NOT match as typed (different Unicode forms); use the script-cut strings above.

#### Word numbering of every verse (1-based)

- 4:163 (25 words): 1=۞إِنَّآ 2=أَوۡحَيۡنَآ 3=إِلَيۡكَ 4=كَمَآ 5=أَوۡحَيۡنَآ 6=إِلَىٰ 7=نُوحٖ 8=وَٱلنَّبِيِّـۧنَ 9=مِنۢ 10=بَعۡدِهِۦۚ 11=وَأَوۡحَيۡنَآ 12=إِلَىٰٓ 13=إِبۡرَٰهِيمَ 14=وَإِسۡمَٰعِيلَ 15=وَإِسۡحَٰقَ 16=وَيَعۡقُوبَ 17=وَٱلۡأَسۡبَاطِ 18=وَعِيسَىٰ 19=وَأَيُّوبَ 20=وَيُونُسَ 21=وَهَٰرُونَ 22=وَسُلَيۡمَٰنَۚ 23=وَءَاتَيۡنَا 24=دَاوُۥدَ 25=زَبُورٗا
- 6:83 (14 words): 1=وَتِلۡكَ 2=حُجَّتُنَآ 3=ءَاتَيۡنَٰهَآ 4=إِبۡرَٰهِيمَ 5=عَلَىٰ 6=قَوۡمِهِۦۚ 7=نَرۡفَعُ 8=دَرَجَٰتٖ 9=مَّن 10=نَّشَآءُۗ 11=إِنَّ 12=رَبَّكَ 13=حَكِيمٌ 14=عَلِيمٞ
- 6:84 (21 words): 1=وَوَهَبۡنَا 2=لَهُۥٓ 3=إِسۡحَٰقَ 4=وَيَعۡقُوبَۚ 5=كُلًّا 6=هَدَيۡنَاۚ 7=وَنُوحًا 8=هَدَيۡنَا 9=مِن 10=قَبۡلُۖ 11=وَمِن 12=ذُرِّيَّتِهِۦ 13=دَاوُۥدَ 14=وَسُلَيۡمَٰنَ 15=وَأَيُّوبَ 16=وَيُوسُفَ 17=وَمُوسَىٰ 18=وَهَٰرُونَۚ 19=وَكَذَٰلِكَ 20=نَجۡزِي 21=ٱلۡمُحۡسِنِينَ
- 6:85 (7 words): 1=وَزَكَرِيَّا 2=وَيَحۡيَىٰ 3=وَعِيسَىٰ 4=وَإِلۡيَاسَۖ 5=كُلّٞ 6=مِّنَ 7=ٱلصَّـٰلِحِينَ
- 6:86 (8 words): 1=وَإِسۡمَٰعِيلَ 2=وَٱلۡيَسَعَ 3=وَيُونُسَ 4=وَلُوطٗاۚ 5=وَكُلّٗا 6=فَضَّلۡنَا 7=عَلَى 8=ٱلۡعَٰلَمِينَ
- 6:87 (9 words): 1=وَمِنۡ 2=ءَابَآئِهِمۡ 3=وَذُرِّيَّـٰتِهِمۡ 4=وَإِخۡوَٰنِهِمۡۖ 5=وَٱجۡتَبَيۡنَٰهُمۡ 6=وَهَدَيۡنَٰهُمۡ 7=إِلَىٰ 8=صِرَٰطٖ 9=مُّسۡتَقِيمٖ
- 6:88 (16 words): 1=ذَٰلِكَ 2=هُدَى 3=ٱللَّهِ 4=يَهۡدِي 5=بِهِۦ 6=مَن 7=يَشَآءُ 8=مِنۡ 9=عِبَادِهِۦۚ 10=وَلَوۡ 11=أَشۡرَكُواْ 12=لَحَبِطَ 13=عَنۡهُم 14=مَّا 15=كَانُواْ 16=يَعۡمَلُونَ
- 6:89 (17 words): 1=أُوْلَـٰٓئِكَ 2=ٱلَّذِينَ 3=ءَاتَيۡنَٰهُمُ 4=ٱلۡكِتَٰبَ 5=وَٱلۡحُكۡمَ 6=وَٱلنُّبُوَّةَۚ 7=فَإِن 8=يَكۡفُرۡ 9=بِهَا 10=هَـٰٓؤُلَآءِ 11=فَقَدۡ 12=وَكَّلۡنَا 13=بِهَا 14=قَوۡمٗا 15=لَّيۡسُواْ 16=بِهَا 17=بِكَٰفِرِينَ
- 6:90 (16 words): 1=أُوْلَـٰٓئِكَ 2=ٱلَّذِينَ 3=هَدَى 4=ٱللَّهُۖ 5=فَبِهُدَىٰهُمُ 6=ٱقۡتَدِهۡۗ 7=قُل 8=لَّآ 9=أَسۡـَٔلُكُمۡ 10=عَلَيۡهِ 11=أَجۡرًاۖ 12=إِنۡ 13=هُوَ 14=إِلَّا 15=ذِكۡرَىٰ 16=لِلۡعَٰلَمِينَ
- 10:96 (8 words): 1=إِنَّ 2=ٱلَّذِينَ 3=حَقَّتۡ 4=عَلَيۡهِمۡ 5=كَلِمَتُ 6=رَبِّكَ 7=لَا 8=يُؤۡمِنُونَ
- 10:97 (8 words): 1=وَلَوۡ 2=جَآءَتۡهُمۡ 3=كُلُّ 4=ءَايَةٍ 5=حَتَّىٰ 6=يَرَوُاْ 7=ٱلۡعَذَابَ 8=ٱلۡأَلِيمَ
- 10:98 (21 words): 1=فَلَوۡلَا 2=كَانَتۡ 3=قَرۡيَةٌ 4=ءَامَنَتۡ 5=فَنَفَعَهَآ 6=إِيمَٰنُهَآ 7=إِلَّا 8=قَوۡمَ 9=يُونُسَ 10=لَمَّآ 11=ءَامَنُواْ 12=كَشَفۡنَا 13=عَنۡهُمۡ 14=عَذَابَ 15=ٱلۡخِزۡيِ 16=فِي 17=ٱلۡحَيَوٰةِ 18=ٱلدُّنۡيَا 19=وَمَتَّعۡنَٰهُمۡ 20=إِلَىٰ 21=حِينٖ
- 21:87 (23 words): 1=وَذَا 2=ٱلنُّونِ 3=إِذ 4=ذَّهَبَ 5=مُغَٰضِبٗا 6=فَظَنَّ 7=أَن 8=لَّن 9=نَّقۡدِرَ 10=عَلَيۡهِ 11=فَنَادَىٰ 12=فِي 13=ٱلظُّلُمَٰتِ 14=أَن 15=لَّآ 16=إِلَٰهَ 17=إِلَّآ 18=أَنتَ 19=سُبۡحَٰنَكَ 20=إِنِّي 21=كُنتُ 22=مِنَ 23=ٱلظَّـٰلِمِينَ
- 21:88 (8 words): 1=فَٱسۡتَجَبۡنَا 2=لَهُۥ 3=وَنَجَّيۡنَٰهُ 4=مِنَ 5=ٱلۡغَمِّۚ 6=وَكَذَٰلِكَ 7=نُـۨجِي 8=ٱلۡمُؤۡمِنِينَ
- 37:139 (4 words): 1=وَإِنَّ 2=يُونُسَ 3=لَمِنَ 4=ٱلۡمُرۡسَلِينَ
- 37:140 (5 words): 1=إِذۡ 2=أَبَقَ 3=إِلَى 4=ٱلۡفُلۡكِ 5=ٱلۡمَشۡحُونِ
- 37:141 (4 words): 1=فَسَاهَمَ 2=فَكَانَ 3=مِنَ 4=ٱلۡمُدۡحَضِينَ
- 37:142 (4 words): 1=فَٱلۡتَقَمَهُ 2=ٱلۡحُوتُ 3=وَهُوَ 4=مُلِيمٞ
- 37:143 (5 words): 1=فَلَوۡلَآ 2=أَنَّهُۥ 3=كَانَ 4=مِنَ 5=ٱلۡمُسَبِّحِينَ
- 37:144 (6 words): 1=لَلَبِثَ 2=فِي 3=بَطۡنِهِۦٓ 4=إِلَىٰ 5=يَوۡمِ 6=يُبۡعَثُونَ
- 37:145 (4 words): 1=۞فَنَبَذۡنَٰهُ 2=بِٱلۡعَرَآءِ 3=وَهُوَ 4=سَقِيمٞ
- 37:146 (5 words): 1=وَأَنۢبَتۡنَا 2=عَلَيۡهِ 3=شَجَرَةٗ 4=مِّن 5=يَقۡطِينٖ
- 37:147 (6 words): 1=وَأَرۡسَلۡنَٰهُ 2=إِلَىٰ 3=مِاْئَةِ 4=أَلۡفٍ 5=أَوۡ 6=يَزِيدُونَ
- 37:148 (4 words): 1=فَـَٔامَنُواْ 2=فَمَتَّعۡنَٰهُمۡ 3=إِلَىٰ 4=حِينٖ
- 68:48 (11 words): 1=فَٱصۡبِرۡ 2=لِحُكۡمِ 3=رَبِّكَ 4=وَلَا 5=تَكُن 6=كَصَاحِبِ 7=ٱلۡحُوتِ 8=إِذۡ 9=نَادَىٰ 10=وَهُوَ 11=مَكۡظُومٞ
- 68:49 (10 words): 1=لَّوۡلَآ 2=أَن 3=تَدَٰرَكَهُۥ 4=نِعۡمَةٞ 5=مِّن 6=رَّبِّهِۦ 7=لَنُبِذَ 8=بِٱلۡعَرَآءِ 9=وَهُوَ 10=مَذۡمُومٞ
- 68:50 (5 words): 1=فَٱجۡتَبَٰهُ 2=رَبُّهُۥ 3=فَجَعَلَهُۥ 4=مِنَ 5=ٱلصَّـٰلِحِينَ

### Inferences
- 21:87 words 15-23 is the standard dua card. Starting at word 14 (`أَن`) is grammatical but not needed. For TTS, the tatweel in the last word (`ٱلظَّـٰلِمِينَ`) may need a voice-only simplified spelling (keep Uthmani on screen) and a speech-to-text check.
- 37:145 word 1 starts with the hizb mark ۞ in the file; it is stripped above. 21:88 word 5 carries a waqf mark (ۚ) — fine on screen, harmless for TTS.

### Gaps
- None.

## 4. Respectful wording: how the translations render the sensitive words, and neutral Urdu narration

### Takeaway
Saheeh and Maududi both use strong words ("ran away", "بھاگ نکلا", "بگڑ کر", "ملامت زدہ"). Channel rule 15 (no demeaning words about a prophet) means the NARRATION should use neutral Urdu with plural-respect verbs, while any on-screen TRANSLATION of a verse stays exact (or that verse is not put on a card). Classical tafsir (via search summaries) says the anger was with his PEOPLE, not with Allah.

### Cited Findings
Exact renderings (script-printed):

- 37:140 أَبَقَ — Saheeh: "[Mention] when he ran away to the laden ship" — Maududi: یاد کرو جب وہ ایک بھری کشتی کی طرف بھاگ نکلا — [quran.com/37/140](https://quran.com/37/140)
- 21:87 ذَّهَبَ مُغَٰضِبٗا — Saheeh: "And [mention] the man of the fish, when he went off in anger and thought that We would not decree [anything] upon him. And he called out within the darknesses, "There is no deity except You; exalted are You. Indeed, I have been of the wrongdoers" — Maududi: اور مچھلی والے کو بھی ہم نے نوازا یاد کرو جبکہ وہ بگڑ کر چلا گیا تھا اور سمجھا تھا کہ ہم اس پر گرفت نہ کریں گے آخر کو اُس نے تاریکیوں میں پکارا "نہیں ہے کوئی خدا مگر تُو، پاک ہے تیری ذات، بے شک میں نے قصور کیا — [quran.com/21/87](https://quran.com/21/87)
- 37:142 وَهُوَ مُلِيمٞ — Saheeh: "Then the fish swallowed him, while he was blameworthy" — Maududi: آخرکار مچھلی نے اسے نگل لیا اور وہ ملامت زدہ تھا — [quran.com/37/142](https://quran.com/37/142)
- 21:87 فَظَنَّ أَن لَّن نَّقۡدِرَ عَلَيۡهِ — Saheeh: "And [mention] the man of the fish, when he went off in anger and thought that We would not decree [anything] upon him. And he called out within the darknesses, "There is no deity except You; exalted are You. Indeed, I have been of the wrongdoers" — Maududi: اور مچھلی والے کو بھی ہم نے نوازا یاد کرو جبکہ وہ بگڑ کر چلا گیا تھا اور سمجھا تھا کہ ہم اس پر گرفت نہ کریں گے آخر کو اُس نے تاریکیوں میں پکارا "نہیں ہے کوئی خدا مگر تُو، پاک ہے تیری ذات، بے شک میں نے قصور کیا — [quran.com/21/87](https://quran.com/21/87)
- 68:48 إِذۡ نَادَىٰ وَهُوَ مَكۡظُومٞ — Saheeh: "Then be patient for the decision of your Lord, [O Muhammad], and be not like the companion of the fish when he called out while he was distressed" — Maududi: پس اپنے رب کا فیصلہ صادر ہونے تک صبر کرو اور مچھلی والے (یونس علیہ اسلام) کی طرح نہ ہو جاؤ، جب اُس نے پکارا تھا اور وہ غم سے بھرا ہوا تھا — [quran.com/68/48](https://quran.com/68/48)
- 68:49 لَنُبِذَ بِٱلۡعَرَآءِ وَهُوَ مَذۡمُومٞ — Saheeh: "If not that a favor from his Lord overtook him, he would have been thrown onto the naked shore while he was censured" — Maududi: اگر اس کے رب کی مہربانی اُس کے شامل حال نہ ہو جاتی تو وہ مذموم ہو کر چٹیل میدان میں پھینک دیا جاتا — [quran.com/68/49](https://quran.com/68/49)
- 37:145 فَنَبَذۡنَٰهُ بِٱلۡعَرَآءِ وَهُوَ سَقِيمٞ — Saheeh: "But We threw him onto the open shore while he was ill" — Maududi: آخرکار ہم نے اسے بڑی سقیم حالت میں ایک چٹیل زمین پر پھینک دیا — [quran.com/37/145](https://quran.com/37/145)

Tafsir notes (WEB SEARCH SUMMARIES ONLY; the tafsir pages themselves could not be fetched, so treat as leads to verify):
- abaqa: Maududi's commentary says the word is used for a slave's flight from his master; al-Alusi, al-Qurtubi and al-Shawkani say it is applied to Yunus AS because he left his people without his Lord's leave; al-Sa'di reads it as a departure without permission. Ibn Abbas: the ship was filled with cargo. Tafsir sources differ on details. — [quran.com tafsirs 37:140](https://quran.com/as-saffat/140/tafsirs), [quranx 37:140](https://quranx.com/tafsirs/37.140), [Tafheem 37:139-148](https://www.islamicstudies.info/tafheem.php?sura=37&verse=139&to=148) (search summary)
- The 'runaway slave on board' line about the sailors is a narrative embellishment, not Quran wording. — [search summary, quranx 37:140](https://quranx.com/tafsirs/37.140)
- mughadiban: Ibn Kathir cites ad-Dahhak: "Anger towards his people"; Ibn Kathir on 68:48 also says he went off angry with his people. The "three days" warning and people going out to the desert are tafsir reports, NOT Quran. — [quran.com tafsirs 21:87](https://quran.com/al-anbiya/87/tafsirs), [surahquran Ibn Kathir 21:87](https://surahquran.com/tafsir-english-aya-87-sora-21.html) (search summary)
- lan naqdira 'alayhi: Ibn Kathir reports Ibn 'Abbas, Mujahid, ad-Dahhak and others took it as "We would not constrict/straiten him" (from qadara = to restrict, as in 'yaqdir' provision), and 'Atiyyah al-'Awfi as "We would not decree against him". It does NOT mean he thought Allah was unable. — [en.tohed.com Ibn Kathir 21:87](https://en.tohed.com/tafsir/ibn-kathir/21/87/) (search summary; page blocked here)
- mulim: Maududi (citing Tabari) explains it as one who has done something deserving reproach; he says the plight came because he left his station without Allah's leave; he reconstructs the lots as casting someone overboard to lighten an overloaded ship (his inference). — [Tafheem 37:142-146](https://www.islamicstudies.info/tafheem.php?sura=37&verse=142&to=146), [quranx 37:142](https://quranx.com/tafsirs/37.142) (search summary)
- "the darknesses": Ibn Mas'ud (via Ibn Kathir) = darkness of the fish's belly, of the sea and of the night; Salim ibn Abi al-Ja'd gave another view. — [myislam 21:87](https://myislam.org/surah-al-anbiya/ayat-87/), [Ma'arif al-Qur'an 21:87](https://quran.com/en/al-anbya/87/tafsirs/en-tafsir-maarif-ul-quran) (search summary; chain not checked)

### Inferences
Suggested neutral Urdu NARRATION (my wording, not translation; plural-respect verbs, حضرت یونس علیہ السلام on first mention, then "آپ"):
- 21:87 مُغَٰضِبٗا → "وہ اپنی قوم سے ناراض ہو کر بستی سے چلے گئے" (anger with his people = tafsir; if strictly Quran-only, say "وہ ناراض ہو کر چلے گئے"). Avoid Maududi's "بگڑ کر چلا گیا".
- 37:140 أَبَقَ → "وہ ایک بھری ہوئی کشتی کی طرف چلے گئے" / "اللہ کے حکم کا انتظار کیے بغیر کشتی کی طرف چل پڑے" (the second is tafsir, mark it so in the script notes). Avoid "بھاگ گئے / بھاگ نکلا / نافرمانی".
- 37:141 → "قرعہ ڈالا گیا، اور نام انہی کا نکلا".
- 37:142 مُلِيمٞ → "اور وہ اپنے آپ کو قصوروار سمجھ رہے تھے" or "ایسی حالت میں جس پر وہ خود پشیمان تھے"; his own dua says "إِنِّي كُنتُ مِنَ ٱلظَّـٰلِمِينَ", so let HIS words carry the admission. Avoid "ملامت زدہ / مجرم".
- 21:87 ظَنَّ أَن لَّن نَّقۡدِرَ عَلَيۡهِ → best left out of the narration, or "انہوں نے سمجھا کہ اس پر کوئی تنگی نہیں آئے گی" (follows the Ibn Abbas reading via tafsir). Never "سمجھا اللہ اسے پکڑ نہیں سکتا".
- 68:48 مَكۡظُومٌ → "غم سے بھرے دل کے ساتھ پکارا".
- 68:49 مَذۡمُوم → never narrate as fact about him; it is what would have happened without Allah's favour. 68:50 "اللہ نے انہیں چن لیا اور نیک بندوں میں شامل کر دیا" closes the film.
- Maududi uses the singular "وہ… چلا گیا / بھاگ نکلا" throughout; if a Maududi line goes on screen as a verse translation, it must be quoted exactly (or choose a different verse for the card); the narration around it uses respect forms.

### Gaps
- Full Arabic texts of Ibn Kathir / Qurtubi / Tabari were not fetched (hosts blocked); all tafsir points above rest on search-engine summaries. Verify before any line goes on screen as "scholars say".
- Whether the 100,000 (37:147) are the same people as 10:98: not settled in the Quran; not checked in tafsir.

## Appendix: full texts of every verse (Arabic, Sahih International, Maududi Urdu)

### Takeaway
Printed by script from the local packages; copy from here for on-screen text and TTS. 6:83-90 and 10:96-97 are included as context around 6:86 and 10:98.

### Cited Findings

#### 4:163 (An-Nisa)

**4:163**
- AR: ۞إِنَّآ أَوۡحَيۡنَآ إِلَيۡكَ كَمَآ أَوۡحَيۡنَآ إِلَىٰ نُوحٖ وَٱلنَّبِيِّـۧنَ مِنۢ بَعۡدِهِۦۚ وَأَوۡحَيۡنَآ إِلَىٰٓ إِبۡرَٰهِيمَ وَإِسۡمَٰعِيلَ وَإِسۡحَٰقَ وَيَعۡقُوبَ وَٱلۡأَسۡبَاطِ وَعِيسَىٰ وَأَيُّوبَ وَيُونُسَ وَهَٰرُونَ وَسُلَيۡمَٰنَۚ وَءَاتَيۡنَا دَاوُۥدَ زَبُورٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Indeed, We have revealed to you, [O Muhammad], as We revealed to Noah and the prophets after him. And we revealed to Abraham, Ishmael, Isaac, Jacob, the Descendants, Jesus, Job, Jonah, Aaron, and Solomon, and to David We gave the book [of Psalms] — [Sahih Intl](https://quran.com/4/163)
- UR: اے محمدؐ! ہم نے تمہاری طرف اُسی طرح وحی بھیجی ہے جس طرح نوحؑ اور اس کے بعد کے پیغمبروں کی طرف بھیجی تھی ہم نے ابراہیمؑ، اسماعیلؑ، اسحاقؑ، یعقوبؑ اور اولاد یعقوبؑ، عیسیٰؑ، ایوبؑ، یونسؑ، ہارونؑ اور سلیمانؑ کی طرف وحی بھیجی ہم نے داؤدؑ کو زبور دی — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 6:83-90 (Al-An'am)

**6:83**
- AR: وَتِلۡكَ حُجَّتُنَآ ءَاتَيۡنَٰهَآ إِبۡرَٰهِيمَ عَلَىٰ قَوۡمِهِۦۚ نَرۡفَعُ دَرَجَٰتٖ مَّن نَّشَآءُۗ إِنَّ رَبَّكَ حَكِيمٌ عَلِيمٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And that was Our [conclusive] argument which We gave Abraham against his people. We raise by degrees whom We will. Indeed, your Lord is Wise and Knowing — [Sahih Intl](https://quran.com/6/83)
- UR: یہ تھی ہماری وہ حجت جو ہم نے ابراہیمؑ کو اس کی قوم کے مقابلہ میں عطا کی ہم جسے چاہتے ہیں بلند مرتبے عطا کرتے ہیں حق یہ ہے کہ تمہارا رب نہایت دانا اور علیم ہے — [Maududi](https://tanzil.net/trans/ur.maududi)

**6:84**
- AR: وَوَهَبۡنَا لَهُۥٓ إِسۡحَٰقَ وَيَعۡقُوبَۚ كُلًّا هَدَيۡنَاۚ وَنُوحًا هَدَيۡنَا مِن قَبۡلُۖ وَمِن ذُرِّيَّتِهِۦ دَاوُۥدَ وَسُلَيۡمَٰنَ وَأَيُّوبَ وَيُوسُفَ وَمُوسَىٰ وَهَٰرُونَۚ وَكَذَٰلِكَ نَجۡزِي ٱلۡمُحۡسِنِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We gave to Abraham, Isaac and Jacob - all [of them] We guided. And Noah, We guided before; and among his descendants, David and Solomon and Job and Joseph and Moses and Aaron. Thus do We reward the doers of good — [Sahih Intl](https://quran.com/6/84)
- UR: پھر ہم نے ابراہیمؑ کو اسحاقؑ اور یعقوبؑ جیسی اولاد دی اور ہر ایک کو راہ راست دکھائی (وہی راہ راست جو) اس سے پہلے نوحؑ کو دکھائی تھی اور اُسی کی نسل سے ہم نے داؤدؑ، سلیمانؑ، ایوبؑ، یوسفؑ، موسیٰؑ اور ہارونؑ کو (ہدایت بخشی) اِس طرح ہم نیکو کاروں کو ان کی نیکی کا بدلہ دیتے ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

**6:85**
- AR: وَزَكَرِيَّا وَيَحۡيَىٰ وَعِيسَىٰ وَإِلۡيَاسَۖ كُلّٞ مِّنَ ٱلصَّـٰلِحِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And Zechariah and John and Jesus and Elias - and all were of the righteous — [Sahih Intl](https://quran.com/6/85)
- UR: (اُسی کی اولاد سے) زکریاؑ، یحییٰؑ، عیسیٰؑ اور الیاسؑ کو (راہ یاب کیا) ہر ایک ان میں سے صالح تھا — [Maududi](https://tanzil.net/trans/ur.maududi)

**6:86**
- AR: وَإِسۡمَٰعِيلَ وَٱلۡيَسَعَ وَيُونُسَ وَلُوطٗاۚ وَكُلّٗا فَضَّلۡنَا عَلَى ٱلۡعَٰلَمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And Ishmael and Elisha and Jonah and Lot - and all [of them] We preferred over the worlds — [Sahih Intl](https://quran.com/6/86)
- UR: (اسی کے خاندان سے) اسماعیلؑ، الیسعؑ، اور یونسؑ اور لوطؑ کو (راستہ دکھایا) اِن میں سے ہر ایک کو ہم نے تمام دنیا والوں پر فضیلت عطا کی — [Maududi](https://tanzil.net/trans/ur.maududi)

**6:87**
- AR: وَمِنۡ ءَابَآئِهِمۡ وَذُرِّيَّـٰتِهِمۡ وَإِخۡوَٰنِهِمۡۖ وَٱجۡتَبَيۡنَٰهُمۡ وَهَدَيۡنَٰهُمۡ إِلَىٰ صِرَٰطٖ مُّسۡتَقِيمٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And [some] among their fathers and their descendants and their brothers - and We chose them and We guided them to a straight path — [Sahih Intl](https://quran.com/6/87)
- UR: نیز ان کے آبا و اجداد اور ان کی اولاد اور ان کے بھائی بندوں میں سے بہتوں کو ہم نے نوازا، انہیں اپنی خدمت کے لیے چن لیا اور سیدھے راستے کی طرف اُن کی رہنمائی کی — [Maududi](https://tanzil.net/trans/ur.maududi)

**6:88**
- AR: ذَٰلِكَ هُدَى ٱللَّهِ يَهۡدِي بِهِۦ مَن يَشَآءُ مِنۡ عِبَادِهِۦۚ وَلَوۡ أَشۡرَكُواْ لَحَبِطَ عَنۡهُم مَّا كَانُواْ يَعۡمَلُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: That is the guidance of Allah by which He guides whomever He wills of His servants. But if they had associated others with Allah, then worthless for them would be whatever they were doing — [Sahih Intl](https://quran.com/6/88)
- UR: یہ اللہ کی ہدایت ہے جس کے ساتھ وہ اپنے بندوں میں سے جس کی چاہتا ہے رہنمائی کرتا ہے لیکن اگر کہیں ان لوگوں نے شرک کیا ہوتا تو ان کا سب کیا کرایا غارت ہو جاتا — [Maududi](https://tanzil.net/trans/ur.maududi)

**6:89**
- AR: أُوْلَـٰٓئِكَ ٱلَّذِينَ ءَاتَيۡنَٰهُمُ ٱلۡكِتَٰبَ وَٱلۡحُكۡمَ وَٱلنُّبُوَّةَۚ فَإِن يَكۡفُرۡ بِهَا هَـٰٓؤُلَآءِ فَقَدۡ وَكَّلۡنَا بِهَا قَوۡمٗا لَّيۡسُواْ بِهَا بِكَٰفِرِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Those are the ones to whom We gave the Scripture and authority and prophethood. But if the disbelievers deny it, then We have entrusted it to a people who are not therein disbelievers — [Sahih Intl](https://quran.com/6/89)
- UR: وہ لوگ تھے جن کو ہم نے کتاب اور حکم اور نبوت عطا کی تھی اب اگر یہ لوگ اس کو ماننے سے انکار کرتے ہیں تو (پروا نہیں) ہم نے کچھ اور لوگوں کو یہ نعمت سونپ دی ہے جو اس سے منکر نہیں ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

**6:90**
- AR: أُوْلَـٰٓئِكَ ٱلَّذِينَ هَدَى ٱللَّهُۖ فَبِهُدَىٰهُمُ ٱقۡتَدِهۡۗ قُل لَّآ أَسۡـَٔلُكُمۡ عَلَيۡهِ أَجۡرًاۖ إِنۡ هُوَ إِلَّا ذِكۡرَىٰ لِلۡعَٰلَمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Those are the ones whom Allah has guided, so from their guidance take an example. Say, "I ask of you for this message no payment. It is not but a reminder for the worlds — [Sahih Intl](https://quran.com/6/90)
- UR: اے محمدؐ! وہی لوگ اللہ کی طرف سے ہدایت یافتہ تھے، انہی کے راستہ پر تم چلو، اور کہہ دو کہ میں (اس تبلیغ و ہدایت کے) کام پر تم سے کسی اجر کا طالب نہیں ہوں، یہ تو ایک عام نصیحت ہے تمام دنیا والوں کے لیے — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 10:96-98 (Yunus)

**10:96**
- AR: إِنَّ ٱلَّذِينَ حَقَّتۡ عَلَيۡهِمۡ كَلِمَتُ رَبِّكَ لَا يُؤۡمِنُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Indeed, those upon whom the word of your Lord has come into effect will not believe — [Sahih Intl](https://quran.com/10/96)
- UR: حقیقت یہ ہے کہ جن لوگوں پر تیرے رب کا قول راست آگیا ہے ان کے سامنے خواہ کوئی نشانی آ جائے — [Maududi](https://tanzil.net/trans/ur.maududi)

**10:97**
- AR: وَلَوۡ جَآءَتۡهُمۡ كُلُّ ءَايَةٍ حَتَّىٰ يَرَوُاْ ٱلۡعَذَابَ ٱلۡأَلِيمَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Even if every sign should come to them, until they see the painful punishment — [Sahih Intl](https://quran.com/10/97)
- UR: وہ کبھی ایمان لا کر نہیں دیتے جب تک کہ درد ناک عذاب سامنے آتا نہ دیکھ لیں — [Maududi](https://tanzil.net/trans/ur.maududi)

**10:98**
- AR: فَلَوۡلَا كَانَتۡ قَرۡيَةٌ ءَامَنَتۡ فَنَفَعَهَآ إِيمَٰنُهَآ إِلَّا قَوۡمَ يُونُسَ لَمَّآ ءَامَنُواْ كَشَفۡنَا عَنۡهُمۡ عَذَابَ ٱلۡخِزۡيِ فِي ٱلۡحَيَوٰةِ ٱلدُّنۡيَا وَمَتَّعۡنَٰهُمۡ إِلَىٰ حِينٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Then has there not been a [single] city that believed so its faith benefited it except the people of Jonah? When they believed, We removed from them the punishment of disgrace in worldly life and gave them enjoyment for a time — [Sahih Intl](https://quran.com/10/98)
- UR: پھر کیا ایسی کوئی مثال ہے کہ ایک بستی عذاب دیکھ کر ایمان لائی ہو اور اس کا ایمان اس کے لیے نفع بخش ثابت ہوا ہو؟ یونسؑ کی قوم کے سوا (اس کی کوئی نظیر نہیں) وہ قوم جب ایمان لے آئی تھی تو البتہ ہم نے اس پر سے دنیا کی زندگی میں رسوائی کا عذاب ٹال دیا تھا اور اس کو ایک مدت تک زندگی سے بہرہ مند ہونے کا موقع دے دیا تھا — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 21:87-88 (Al-Anbya)

**21:87**
- AR: وَذَا ٱلنُّونِ إِذ ذَّهَبَ مُغَٰضِبٗا فَظَنَّ أَن لَّن نَّقۡدِرَ عَلَيۡهِ فَنَادَىٰ فِي ٱلظُّلُمَٰتِ أَن لَّآ إِلَٰهَ إِلَّآ أَنتَ سُبۡحَٰنَكَ إِنِّي كُنتُ مِنَ ٱلظَّـٰلِمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And [mention] the man of the fish, when he went off in anger and thought that We would not decree [anything] upon him. And he called out within the darknesses, "There is no deity except You; exalted are You. Indeed, I have been of the wrongdoers — [Sahih Intl](https://quran.com/21/87)
- UR: اور مچھلی والے کو بھی ہم نے نوازا یاد کرو جبکہ وہ بگڑ کر چلا گیا تھا اور سمجھا تھا کہ ہم اس پر گرفت نہ کریں گے آخر کو اُس نے تاریکیوں میں پکارا "نہیں ہے کوئی خدا مگر تُو، پاک ہے تیری ذات، بے شک میں نے قصور کیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**21:88**
- AR: فَٱسۡتَجَبۡنَا لَهُۥ وَنَجَّيۡنَٰهُ مِنَ ٱلۡغَمِّۚ وَكَذَٰلِكَ نُـۨجِي ٱلۡمُؤۡمِنِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: So We responded to him and saved him from the distress. And thus do We save the believers — [Sahih Intl](https://quran.com/21/88)
- UR: تب ہم نے اس کی دُعا قبول کی اور غم سے اس کو نجات بخشی، اور اِسی طرح ہم مومنوں کو بچا لیا کرتے ہیں — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 37:139-148 (As-Saffat)

**37:139**
- AR: وَإِنَّ يُونُسَ لَمِنَ ٱلۡمُرۡسَلِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And indeed, Jonah was among the messengers — [Sahih Intl](https://quran.com/37/139)
- UR: اور یقیناً یونسؑ بھی رسولوں میں سے تھا — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:140**
- AR: إِذۡ أَبَقَ إِلَى ٱلۡفُلۡكِ ٱلۡمَشۡحُونِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [Mention] when he ran away to the laden ship — [Sahih Intl](https://quran.com/37/140)
- UR: یاد کرو جب وہ ایک بھری کشتی کی طرف بھاگ نکلا — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:141**
- AR: فَسَاهَمَ فَكَانَ مِنَ ٱلۡمُدۡحَضِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And he drew lots and was among the losers — [Sahih Intl](https://quran.com/37/141)
- UR: پھر قرعہ اندازی میں شریک ہوا اور اس میں مات کھائی — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:142**
- AR: فَٱلۡتَقَمَهُ ٱلۡحُوتُ وَهُوَ مُلِيمٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Then the fish swallowed him, while he was blameworthy — [Sahih Intl](https://quran.com/37/142)
- UR: آخرکار مچھلی نے اسے نگل لیا اور وہ ملامت زدہ تھا — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:143**
- AR: فَلَوۡلَآ أَنَّهُۥ كَانَ مِنَ ٱلۡمُسَبِّحِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And had he not been of those who exalt Allah — [Sahih Intl](https://quran.com/37/143)
- UR: اب اگر وہ تسبیح کرنے والوں میں سے نہ ہوتا تو — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:144**
- AR: لَلَبِثَ فِي بَطۡنِهِۦٓ إِلَىٰ يَوۡمِ يُبۡعَثُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He would have remained inside its belly until the Day they are resurrected — [Sahih Intl](https://quran.com/37/144)
- UR: روز قیامت تک اسی مچھلی کے پیٹ میں رہتا — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:145**
- AR: ۞فَنَبَذۡنَٰهُ بِٱلۡعَرَآءِ وَهُوَ سَقِيمٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: But We threw him onto the open shore while he was ill — [Sahih Intl](https://quran.com/37/145)
- UR: آخرکار ہم نے اسے بڑی سقیم حالت میں ایک چٹیل زمین پر پھینک دیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:146**
- AR: وَأَنۢبَتۡنَا عَلَيۡهِ شَجَرَةٗ مِّن يَقۡطِينٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We caused to grow over him a gourd vine — [Sahih Intl](https://quran.com/37/146)
- UR: اور اُس پر ایک بیل دار درخت اگا دیا — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:147**
- AR: وَأَرۡسَلۡنَٰهُ إِلَىٰ مِاْئَةِ أَلۡفٍ أَوۡ يَزِيدُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And We sent him to [his people of] a hundred thousand or more — [Sahih Intl](https://quran.com/37/147)
- UR: اس کے بعد ہم نے اُسے ایک لاکھ، یا اس سے زائد لوگوں کی طرف بھیجا — [Maududi](https://tanzil.net/trans/ur.maududi)

**37:148**
- AR: فَـَٔامَنُواْ فَمَتَّعۡنَٰهُمۡ إِلَىٰ حِينٖ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And they believed, so We gave them enjoyment [of life] for a time — [Sahih Intl](https://quran.com/37/148)
- UR: وہ ایمان لائے اور ہم نے ایک وقت خاص تک انہیں باقی رکھا — [Maududi](https://tanzil.net/trans/ur.maududi)

#### 68:48-50 (Al-Qalam)

**68:48**
- AR: فَٱصۡبِرۡ لِحُكۡمِ رَبِّكَ وَلَا تَكُن كَصَاحِبِ ٱلۡحُوتِ إِذۡ نَادَىٰ وَهُوَ مَكۡظُومٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Then be patient for the decision of your Lord, [O Muhammad], and be not like the companion of the fish when he called out while he was distressed — [Sahih Intl](https://quran.com/68/48)
- UR: پس اپنے رب کا فیصلہ صادر ہونے تک صبر کرو اور مچھلی والے (یونس علیہ اسلام) کی طرح نہ ہو جاؤ، جب اُس نے پکارا تھا اور وہ غم سے بھرا ہوا تھا — [Maududi](https://tanzil.net/trans/ur.maududi)

**68:49**
- AR: لَّوۡلَآ أَن تَدَٰرَكَهُۥ نِعۡمَةٞ مِّن رَّبِّهِۦ لَنُبِذَ بِٱلۡعَرَآءِ وَهُوَ مَذۡمُومٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: If not that a favor from his Lord overtook him, he would have been thrown onto the naked shore while he was censured — [Sahih Intl](https://quran.com/68/49)
- UR: اگر اس کے رب کی مہربانی اُس کے شامل حال نہ ہو جاتی تو وہ مذموم ہو کر چٹیل میدان میں پھینک دیا جاتا — [Maududi](https://tanzil.net/trans/ur.maududi)

**68:50**
- AR: فَٱجۡتَبَٰهُ رَبُّهُۥ فَجَعَلَهُۥ مِنَ ٱلصَّـٰلِحِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And his Lord chose him and made him of the righteous — [Sahih Intl](https://quran.com/68/50)
- UR: آخرکار اُس کے رب نے اسے برگزیدہ فرما لیا اور اِسے صالح بندوں میں شامل کر دیا — [Maududi](https://tanzil.net/trans/ur.maududi)


### Inferences
- None beyond the sections above.

### Gaps
- None.
