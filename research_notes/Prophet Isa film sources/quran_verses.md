# Prophet Isa (AS) film: exact Quran texts (Arabic, Sahih International, Maududi Urdu)

Compiled 29 Nov 2026 from the LOCAL packages in the repo, printed with python3 and written by script (no hand-typing):
- Arabic: `node_modules/quran-json/dist/quran.json` (quran-json 3.1.2, Uthmani script)
- English: `node_modules/quran-json/dist/quran_en.json` field `translation` (Saheeh International, via tanzil.net per package README)
- Urdu: `node_modules/quran-cloud/dist/quran_ur.json` field `translation` (Abul A'la Maududi, via tanzil.net per package README)

Copy notes for the script writer: the packages strip the closing quotation mark and final full stop from many verses, so some EN/UR lines open a quote that never closes. That is how the package stores them; add closing punctuation on screen if needed, but do not change words. Square brackets in Sahih and round brackets in Maududi are the translators' additions, not Quran words.

## Exact texts for every requested verse

### Takeaway
All 51 requested verses were extracted exactly; each block gives Arabic, Sahih International and Maududi Urdu word for word, plus a one-line plain summary (bold line) of what the verse itself states. Summary lines are paraphrase for orientation only; never quote them as Quran.

### Cited Findings

#### Ali 'Imran 3:35–37: Maryam's birth and childhood

**3:35: The wife of 'Imran pledged what was in her womb to Allah's service and asked Him to accept it.**

- AR: إِذۡ قَالَتِ ٱمۡرَأَتُ عِمۡرَٰنَ رَبِّ إِنِّي نَذَرۡتُ لَكَ مَا فِي بَطۡنِي مُحَرَّرٗا فَتَقَبَّلۡ مِنِّيٓۖ إِنَّكَ أَنتَ ٱلسَّمِيعُ ٱلۡعَلِيمُ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [Mention, O Muhammad], when the wife of 'Imran said, "My Lord, indeed I have pledged to You what is in my womb, consecrated [for Your service], so accept this from me. Indeed, You are the Hearing, the Knowing — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: (وہ اُس وقت سن رہا تھا) جب عمران کی عورت کہہ رہی تھی کہ، "میرے پروردگار! میں اس بچے کو جو میرے پیٹ میں ہے تیری نذر کرتی ہوں، وہ تیرے ہی کام کے لیے وقف ہوگا میری اس پیشکش کو قبول فرما تو سننے اور جاننے والا ہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**3:36: She gave birth to a girl, named her Maryam, and sought Allah's refuge for her and her descendants from Satan.**

- AR: فَلَمَّا وَضَعَتۡهَا قَالَتۡ رَبِّ إِنِّي وَضَعۡتُهَآ أُنثَىٰ وَٱللَّهُ أَعۡلَمُ بِمَا وَضَعَتۡ وَلَيۡسَ ٱلذَّكَرُ كَٱلۡأُنثَىٰۖ وَإِنِّي سَمَّيۡتُهَا مَرۡيَمَ وَإِنِّيٓ أُعِيذُهَا بِكَ وَذُرِّيَّتَهَا مِنَ ٱلشَّيۡطَٰنِ ٱلرَّجِيمِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: But when she delivered her, she said, "My Lord, I have delivered a female." And Allah was most knowing of what she delivered, "And the male is not like the female. And I have named her Mary, and I seek refuge for her in You and [for] her descendants from Satan, the expelled [from the mercy of Allah] — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: پھر جب وہ بچی اس کے ہاں پیدا ہوئی تو اس نے کہا "مالک! میرے ہاں تو لڑکی پیدا ہو گئی ہے حالانکہ جو کچھ اس نے جنا تھا، اللہ کو اس کی خبر تھی اور لڑکا لڑ کی کی طرح نہیں ہوتا خیر، میں نے اس کا نام مریمؑ رکھ دیا ہے اور میں اسے اور اس کی آئندہ نسل کو شیطان مردود کے فتنے سے تیری پناہ میں دیتی ہوں — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**3:37: Allah accepted Maryam, raised her well and placed her in Zakariyya's care; he found provision with her in the prayer chamber (mihrab) and she said it was from Allah.**

- AR: فَتَقَبَّلَهَا رَبُّهَا بِقَبُولٍ حَسَنٖ وَأَنۢبَتَهَا نَبَاتًا حَسَنٗا وَكَفَّلَهَا زَكَرِيَّاۖ كُلَّمَا دَخَلَ عَلَيۡهَا زَكَرِيَّا ٱلۡمِحۡرَابَ وَجَدَ عِندَهَا رِزۡقٗاۖ قَالَ يَٰمَرۡيَمُ أَنَّىٰ لَكِ هَٰذَاۖ قَالَتۡ هُوَ مِنۡ عِندِ ٱللَّهِۖ إِنَّ ٱللَّهَ يَرۡزُقُ مَن يَشَآءُ بِغَيۡرِ حِسَابٍ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: So her Lord accepted her with good acceptance and caused her to grow in a good manner and put her in the care of Zechariah. Every time Zechariah entered upon her in the prayer chamber, he found with her provision. He said, "O Mary, from where is this [coming] to you?" She said, "It is from Allah. Indeed, Allah provides for whom He wills without account — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: آخرکار اس کے رب نے اس لڑکی کو بخوشی قبول فرما لیا، اُسے بڑی اچھی لڑکی بنا کر اٹھایا اور زکریاؑ کوا س کا سرپرست بنا دیا زکریاؑ جب کبھی اس کے پاس محراب میں جاتا تو اس کے پاس کچھ نہ کچھ کھانے پینے کا سامان پاتا پوچھتا مریمؑ! یہ تیرے پا س کہاں سے آیا؟ وہ جواب دیتی اللہ کے پاس سے آیا ہے، اللہ جسے چاہتا ہے بے حساب دیتا ہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

#### Ali 'Imran 3:42–47: Maryam chosen; glad tidings of Isa

**3:42: The angels (plural) told Maryam that Allah chose her, purified her and chose her above the women of the worlds.**

- AR: وَإِذۡ قَالَتِ ٱلۡمَلَـٰٓئِكَةُ يَٰمَرۡيَمُ إِنَّ ٱللَّهَ ٱصۡطَفَىٰكِ وَطَهَّرَكِ وَٱصۡطَفَىٰكِ عَلَىٰ نِسَآءِ ٱلۡعَٰلَمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And [mention] when the angels said, "O Mary, indeed Allah has chosen you and purified you and chosen you above the women of the worlds — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: پھر وہ وقت آیا جب مریمؑ سے فرشتوں نے آکر کہا، "اے مریمؑ! اللہ نے تجھے برگزیدہ کیا اور پاکیزگی عطا کی اور تمام دنیا کی عورتوں پر تجھ کو ترجیح دے کر اپنی خدمت کے لیے چن لیا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**3:43: The angels told Maryam to be devoutly obedient, prostrate and bow with those who bow.**

- AR: يَٰمَرۡيَمُ ٱقۡنُتِي لِرَبِّكِ وَٱسۡجُدِي وَٱرۡكَعِي مَعَ ٱلرَّـٰكِعِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: O Mary, be devoutly obedient to your Lord and prostrate and bow with those who bow [in prayer] — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اے مریمؑ! اپنے رب کی تابع فرمان بن کر رہ، اس کے آگے سر بسجود ہو، اور جو بندے اس کے حضور جھکنے والے ہیں ان کے ساتھ تو بھی جھک جا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**3:44: This is news of the unseen revealed to the Prophet Muhammad ﷺ; they cast their pens to decide who would take charge of Maryam, and they disputed.**

- AR: ذَٰلِكَ مِنۡ أَنۢبَآءِ ٱلۡغَيۡبِ نُوحِيهِ إِلَيۡكَۚ وَمَا كُنتَ لَدَيۡهِمۡ إِذۡ يُلۡقُونَ أَقۡلَٰمَهُمۡ أَيُّهُمۡ يَكۡفُلُ مَرۡيَمَ وَمَا كُنتَ لَدَيۡهِمۡ إِذۡ يَخۡتَصِمُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: That is from the news of the unseen which We reveal to you, [O Muhammad]. And you were not with them when they cast their pens as to which of them should be responsible for Mary. Nor were you with them when they disputed — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اے محمدؐ! یہ غیب کی خبریں ہیں جو ہم تم کو وحی کے ذریعہ سے بتا رہے ہیں، ورنہ تم اُس وقت وہاں موجود نہ تھے جب ہیکل کے خادم یہ فیصلہ کرنے کے لیے کہ مریمؑ کا سر پرست کون ہو اپنے اپنے قلم پھینک رہے تھے، اور نہ تم اُس وقت حاضر تھے، جب اُن کے درمیان جھگڑا برپا تھا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**3:45: The angels gave Maryam good tidings of 'a word from Him' named the Messiah, Isa son of Maryam, honoured in this world and the next, among those brought near.**

- AR: إِذۡ قَالَتِ ٱلۡمَلَـٰٓئِكَةُ يَٰمَرۡيَمُ إِنَّ ٱللَّهَ يُبَشِّرُكِ بِكَلِمَةٖ مِّنۡهُ ٱسۡمُهُ ٱلۡمَسِيحُ عِيسَى ٱبۡنُ مَرۡيَمَ وَجِيهٗا فِي ٱلدُّنۡيَا وَٱلۡأٓخِرَةِ وَمِنَ ٱلۡمُقَرَّبِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [And mention] when the angels said, "O Mary, indeed Allah gives you good tidings of a word from Him, whose name will be the Messiah, Jesus, the son of Mary - distinguished in this world and the Hereafter and among those brought near [to Allah] — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اور جب فرشتوں نے کہا، "اے مریمؑ! اللہ تجھے اپنے ایک فرمان کی خوش خبری دیتا ہے اُس کا نام مسیح عیسیٰ ابن مریم ہوگا، دنیا اور آخرت میں معزز ہوگا، اللہ کے مقرب بندوں میں شمار کیا جائے گا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**3:46: He will speak to people in the cradle and in maturity and be among the righteous.**

- AR: وَيُكَلِّمُ ٱلنَّاسَ فِي ٱلۡمَهۡدِ وَكَهۡلٗا وَمِنَ ٱلصَّـٰلِحِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He will speak to the people in the cradle and in maturity and will be of the righteous — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: لوگوں سے گہوارے میں بھی کلام کرے گا اور بڑی عمر کو پہنچ کر بھی، اور وہ ایک مرد صالح ہوگا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**3:47: Maryam asked how she could have a child when no man had touched her; the reply: Allah creates what He wills by saying 'Be'.**

- AR: قَالَتۡ رَبِّ أَنَّىٰ يَكُونُ لِي وَلَدٞ وَلَمۡ يَمۡسَسۡنِي بَشَرٞۖ قَالَ كَذَٰلِكِ ٱللَّهُ يَخۡلُقُ مَا يَشَآءُۚ إِذَا قَضَىٰٓ أَمۡرٗا فَإِنَّمَا يَقُولُ لَهُۥ كُن فَيَكُونُ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: She said, "My Lord, how will I have a child when no man has touched me?" [The angel] said, "Such is Allah; He creates what He wills. When He decrees a matter, He only says to it, 'Be,' and it is — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: یہ سن کر مریمؑ بولی، "پروردگار! میرے ہاں بچہ کہاں سے ہوگا، مجھے تو کسی شخص نے ہاتھ تک نہیں لگایا" جواب ملا، "ایسا ہی ہوگا، اللہ جو چاہتا ہے پیدا کرتا ہے وہ جب کسی کام کے کرنے کا فیصلہ فرماتا ہے تو بس کہتا ہے کہ ہو جا اور وہ ہو جاتا ہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

#### Ali 'Imran 3:49: Isa's miracles

**3:49: Isa is a messenger to the Children of Israel: clay bird given life, healing the blind and leper, giving life to the dead, telling what they eat and store, all by Allah's permission.**

- AR: وَرَسُولًا إِلَىٰ بَنِيٓ إِسۡرَـٰٓءِيلَ أَنِّي قَدۡ جِئۡتُكُم بِـَٔايَةٖ مِّن رَّبِّكُمۡ أَنِّيٓ أَخۡلُقُ لَكُم مِّنَ ٱلطِّينِ كَهَيۡـَٔةِ ٱلطَّيۡرِ فَأَنفُخُ فِيهِ فَيَكُونُ طَيۡرَۢا بِإِذۡنِ ٱللَّهِۖ وَأُبۡرِئُ ٱلۡأَكۡمَهَ وَٱلۡأَبۡرَصَ وَأُحۡيِ ٱلۡمَوۡتَىٰ بِإِذۡنِ ٱللَّهِۖ وَأُنَبِّئُكُم بِمَا تَأۡكُلُونَ وَمَا تَدَّخِرُونَ فِي بُيُوتِكُمۡۚ إِنَّ فِي ذَٰلِكَ لَأٓيَةٗ لَّكُمۡ إِن كُنتُم مُّؤۡمِنِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And [make him] a messenger to the Children of Israel, [who will say], 'Indeed I have come to you with a sign from your Lord in that I design for you from clay [that which is] like the form of a bird, then I breathe into it and it becomes a bird by permission of Allah. And I cure the blind and the leper, and I give life to the dead - by permission of Allah. And I inform you of what you eat and what you store in your houses. Indeed in that is a sign for you, if you are believers — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اور بنی اسرائیل کی طرف اپنا رسول مقرر کرے گا" (اور جب وہ بحیثیت رسول بنی اسرائیل کے پاس آیا تو اس نے کہا) "میں تمہارے رب کی طرف سے تمہارے پاس نشانی لے کر آیا ہوں میں تمہارے سامنے مٹی سے پرندے کی صورت میں ایک مجسمہ بناتا ہوں اور اس میں پھونک مارتا ہوں، وہ اللہ کے حکم سے پرندہ بن جاتا ہے میں اللہ کے حکم سے مادر زاد اندھے اور کوڑھی کو اچھا کرتا ہوں اور مُردے کو زندہ کرتا ہوں میں تمہیں بتاتا ہوں کہ تم کیا کھاتے ہو اور کیا اپنے گھروں میں ذخیرہ کر کے رکھتے ہو اس میں تمہارے لیے کافی نشانی ہے اگر تم ایمان لانے والے ہو — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

#### Ali 'Imran 3:52–55: the disciples; Allah's plan; Isa raised

**3:52: When Isa sensed disbelief he asked who would be his helpers for Allah; the disciples (al-hawariyyun) said they believe and are Muslims.**

- AR: ۞فَلَمَّآ أَحَسَّ عِيسَىٰ مِنۡهُمُ ٱلۡكُفۡرَ قَالَ مَنۡ أَنصَارِيٓ إِلَى ٱللَّهِۖ قَالَ ٱلۡحَوَارِيُّونَ نَحۡنُ أَنصَارُ ٱللَّهِ ءَامَنَّا بِٱللَّهِ وَٱشۡهَدۡ بِأَنَّا مُسۡلِمُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: But when Jesus felt [persistence in] disbelief from them, he said, "Who are my supporters for [the cause of] Allah?" The disciples said, "We are supporters for Allah. We have believed in Allah and testify that we are Muslims [submitting to Him] — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: جب عیسیٰؑ نے محسوس کیا کہ بنی اسرائیل کفر و انکار پر آمادہ ہیں تو اس نے کہا "کون اللہ کی راہ میں میرا مدد گار ہوتا ہے؟" حواریوں نے جواب دیا، "ہم اللہ کے مددگار ہیں، ہم اللہ پر ایمان لائے، گواہ رہو کہ ہم مسلم (اللہ کے آگے سر اطاعت جھکا دینے والے) ہیں — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**3:53: The disciples' dua: they believed in the revelation, followed the messenger, and asked to be written among the witnesses.**

- AR: رَبَّنَآ ءَامَنَّا بِمَآ أَنزَلۡتَ وَٱتَّبَعۡنَا ٱلرَّسُولَ فَٱكۡتُبۡنَا مَعَ ٱلشَّـٰهِدِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Our Lord, we have believed in what You revealed and have followed the messenger Jesus, so register us among the witnesses [to truth] — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: مالک! جو فرمان تو نے نازل کیا ہے ہم نے اسے مان لیا اور رسول کی پیروی قبول کی، ہمارا نام گواہی دینے والوں میں لکھ لے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**3:54: The disbelievers planned, Allah planned, and Allah is the best of planners.**

- AR: وَمَكَرُواْ وَمَكَرَ ٱللَّهُۖ وَٱللَّهُ خَيۡرُ ٱلۡمَٰكِرِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And the disbelievers planned, but Allah planned. And Allah is the best of planners — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: پھر بنی اسرائیل (مسیح کے خلاف) خفیہ تدبیریں کرنے لگے جواب میں اللہ نے بھی اپنی خفیہ تدبیر کی اور ایسی تدبیروں میں اللہ سب سے بڑھ کر ہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**3:55: Allah told Isa He would take him (mutawaffika), raise him to Himself, purify him from the disbelievers, and make his followers above the disbelievers until the Day of Resurrection.**

- AR: إِذۡ قَالَ ٱللَّهُ يَٰعِيسَىٰٓ إِنِّي مُتَوَفِّيكَ وَرَافِعُكَ إِلَيَّ وَمُطَهِّرُكَ مِنَ ٱلَّذِينَ كَفَرُواْ وَجَاعِلُ ٱلَّذِينَ ٱتَّبَعُوكَ فَوۡقَ ٱلَّذِينَ كَفَرُوٓاْ إِلَىٰ يَوۡمِ ٱلۡقِيَٰمَةِۖ ثُمَّ إِلَيَّ مَرۡجِعُكُمۡ فَأَحۡكُمُ بَيۡنَكُمۡ فِيمَا كُنتُمۡ فِيهِ تَخۡتَلِفُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [Mention] when Allah said, "O Jesus, indeed I will take you and raise you to Myself and purify you from those who disbelieve and make those who follow you [in submission to Allah alone] superior to those who disbelieve until the Day of Resurrection. Then to Me is your return, and I will judge between you concerning that in which you used to differ — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: (وہ اللہ کی خفیہ تدبیر ہی تھی) جب اُس نے کہا کہ، "اے عیسیٰؑ! اب میں تجھے واپس لے لوں گا اور تجھ کو اپنی طرف اٹھا لوں گا اور جنہوں نے تیرا انکار کیا ہے اُن سے (یعنی ان کی معیت سے اور ان کے گندے ماحول میں ان کے ساتھ رہنے سے) تجھے پاک کر دوں گا اور تیری پیروی کرنے والوں کو قیامت تک ان لوگوں پر بالادست رکھوں گا جنہوں نے تیرا انکار کیا ہے پھر تم سب کو آخر میرے پاس آنا ہے، اُس وقت میں اُن باتوں کا فیصلہ کر دوں گا جن میں تمہارے درمیان اختلاف ہوا ہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

#### Ali 'Imran 3:59: like Adam

**3:59: Isa's example with Allah is like Adam's: created from dust, then told 'Be' and he was.**

- AR: إِنَّ مَثَلَ عِيسَىٰ عِندَ ٱللَّهِ كَمَثَلِ ءَادَمَۖ خَلَقَهُۥ مِن تُرَابٖ ثُمَّ قَالَ لَهُۥ كُن فَيَكُونُ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Indeed, the example of Jesus to Allah is like that of Adam. He created Him from dust; then He said to him, "Be," and he was — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اللہ کے نزدیک عیسیٰؑ کی مثال آدمؑ کی سی ہے کہ اللہ نے اسے مٹی سے پیدا کیا اور حکم دیا کہ ہو جا اور وہ ہو گیا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

#### An-Nisa 4:157–159: not killed, not crucified

**4:157: Those who claimed they killed the Messiah did not kill him or crucify him; it was made to appear so to them; those who differ are in doubt and follow assumption.**

- AR: وَقَوۡلِهِمۡ إِنَّا قَتَلۡنَا ٱلۡمَسِيحَ عِيسَى ٱبۡنَ مَرۡيَمَ رَسُولَ ٱللَّهِ وَمَا قَتَلُوهُ وَمَا صَلَبُوهُ وَلَٰكِن شُبِّهَ لَهُمۡۚ وَإِنَّ ٱلَّذِينَ ٱخۡتَلَفُواْ فِيهِ لَفِي شَكّٖ مِّنۡهُۚ مَا لَهُم بِهِۦ مِنۡ عِلۡمٍ إِلَّا ٱتِّبَاعَ ٱلظَّنِّۚ وَمَا قَتَلُوهُ يَقِينَۢا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And [for] their saying, "Indeed, we have killed the Messiah, Jesus, the son of Mary, the messenger of Allah." And they did not kill him, nor did they crucify him; but [another] was made to resemble him to them. And indeed, those who differ over it are in doubt about it. They have no knowledge of it except the following of assumption. And they did not kill him, for certain — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اور خود کہا کہ ہم نے مسیح، عیسیٰ ابن مریم، رسول اللہ کو قتل کر دیا ہے حالانکہ فی الواقع انہوں نے نہ اس کو قتل کیا نہ صلیب پر چڑھایا بلکہ معاملہ ان کے لیے مشتبہ کر دیا گیا اور جن لوگوں نے اس کے بارے میں اختلاف کیا ہے وہ بھی دراصل شک میں مبتلا ہیں، ان کے پاس اس معاملہ میں کوئی علم نہیں ہے، محض گمان ہی کی پیروی ہے انہوں نے مسیح کو یقین کے ساتھ قتل نہیں کیا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**4:158: Rather, Allah raised him to Himself; Allah is Mighty, Wise.**

- AR: بَل رَّفَعَهُ ٱللَّهُ إِلَيۡهِۚ وَكَانَ ٱللَّهُ عَزِيزًا حَكِيمٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Rather, Allah raised him to Himself. And ever is Allah Exalted in Might and Wise — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: بلکہ اللہ نے اس کو اپنی طرف اٹھا لیا، اللہ زبردست طاقت رکھنے والا اور حکیم ہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**4:159: Every one of the People of the Scripture will believe in him before his/its death (pronoun is ambiguous), and he will be a witness against them on the Day of Resurrection.**

- AR: وَإِن مِّنۡ أَهۡلِ ٱلۡكِتَٰبِ إِلَّا لَيُؤۡمِنَنَّ بِهِۦ قَبۡلَ مَوۡتِهِۦۖ وَيَوۡمَ ٱلۡقِيَٰمَةِ يَكُونُ عَلَيۡهِمۡ شَهِيدٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And there is none from the People of the Scripture but that he will surely believe in Jesus before his death. And on the Day of Resurrection he will be against them a witness — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اور اہل کتاب میں سے کوئی ایسا نہ ہوگا جو اُس کی موت سے پہلے اس پر ایمان نہ لے آئے گا اور قیامت کے روز وہ ان پر گواہی دے گا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

#### Al-Ma'idah 5:110–118: favours, the table, the Day of Judgement

**5:110: On the Day, Allah will remind Isa of His favours: support with the Pure Spirit (Ruh al-Qudus), speaking in the cradle and maturity, teaching Book/wisdom/Torah/Injil, clay bird, healing, bringing forth the dead (all 'by My permission'), and restraining the Children of Israel from him when the disbelievers called it 'clear magic'.**

- AR: إِذۡ قَالَ ٱللَّهُ يَٰعِيسَى ٱبۡنَ مَرۡيَمَ ٱذۡكُرۡ نِعۡمَتِي عَلَيۡكَ وَعَلَىٰ وَٰلِدَتِكَ إِذۡ أَيَّدتُّكَ بِرُوحِ ٱلۡقُدُسِ تُكَلِّمُ ٱلنَّاسَ فِي ٱلۡمَهۡدِ وَكَهۡلٗاۖ وَإِذۡ عَلَّمۡتُكَ ٱلۡكِتَٰبَ وَٱلۡحِكۡمَةَ وَٱلتَّوۡرَىٰةَ وَٱلۡإِنجِيلَۖ وَإِذۡ تَخۡلُقُ مِنَ ٱلطِّينِ كَهَيۡـَٔةِ ٱلطَّيۡرِ بِإِذۡنِي فَتَنفُخُ فِيهَا فَتَكُونُ طَيۡرَۢا بِإِذۡنِيۖ وَتُبۡرِئُ ٱلۡأَكۡمَهَ وَٱلۡأَبۡرَصَ بِإِذۡنِيۖ وَإِذۡ تُخۡرِجُ ٱلۡمَوۡتَىٰ بِإِذۡنِيۖ وَإِذۡ كَفَفۡتُ بَنِيٓ إِسۡرَـٰٓءِيلَ عَنكَ إِذۡ جِئۡتَهُم بِٱلۡبَيِّنَٰتِ فَقَالَ ٱلَّذِينَ كَفَرُواْ مِنۡهُمۡ إِنۡ هَٰذَآ إِلَّا سِحۡرٞ مُّبِينٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [The Day] when Allah will say, "O Jesus, Son of Mary, remember My favor upon you and upon your mother when I supported you with the Pure Spirit and you spoke to the people in the cradle and in maturity; and [remember] when I taught you writing and wisdom and the Torah and the Gospel; and when you designed from clay [what was] like the form of a bird with My permission, then you breathed into it, and it became a bird with My permission; and you healed the blind and the leper with My permission; and when you brought forth the dead with My permission; and when I restrained the Children of Israel from [killing] you when you came to them with clear proofs and those who disbelieved among them said, "This is not but obvious magic — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: پھر تصور کرو اس موقع کا جب اللہ فرمائے گا کہ "اے مریم کے بیٹے عیسیٰؑ! یاد کر میری اس نعمت کو جو میں نے تجھے اور تیری ماں کو عطا کی تھی، میں نے روح پاک سے تیری مدد کی، تو گہوارے میں بھی لوگوں سے بات کرتا تھا اور بڑی عمر کو پہنچ کر بھی، میں نے تجھ کو کتاب اور حکمت اور تورات اور انجیل کی تعلیم دی، تو میرے حکم سے مٹی کا پتلا پرندے کی شکل کا بناتا اور اس میں پھونکتا تھا اور وہ میرے حکم سے پرندہ بن جاتا تھا، تو مادر زاد اندھے اور کوڑھی کو میرے حکم سے اچھا کرتا تھا، تو مُردوں کو میرے حکم سے نکالتا تھا، پھر جب تو بنی اسرائیل کے پاس صریح نشانیاں لے کر پہنچا اور جو لوگ ان میں سے منکر حق تھے انہوں نے کہا کہ یہ نشانیاں جادو گری کے سوا اور کچھ نہیں ہیں تو میں نے ہی تجھے اُن سے بچایا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**5:111: Allah inspired the disciples to believe in Him and His messenger; they said they believed and asked Him to witness they are Muslims.**

- AR: وَإِذۡ أَوۡحَيۡتُ إِلَى ٱلۡحَوَارِيِّـۧنَ أَنۡ ءَامِنُواْ بِي وَبِرَسُولِي قَالُوٓاْ ءَامَنَّا وَٱشۡهَدۡ بِأَنَّنَا مُسۡلِمُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And [remember] when I inspired to the disciples, "Believe in Me and in My messenger Jesus." They said, "We have believed, so bear witness that indeed we are Muslims [in submission to Allah] — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اور جب میں نے حواریوں کو اشارہ کیا کہ مجھ پر اور میرے رسول پر ایمان لاؤ تب اُنہوں نے کہا کہ "ہم ایمان لائے اور گواہ رہو کہ ہم مسلم ہیں — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**5:112: The disciples asked if Isa's Lord could send down a table (ma'idah) from heaven; Isa told them to fear Allah if they are believers.**

- AR: إِذۡ قَالَ ٱلۡحَوَارِيُّونَ يَٰعِيسَى ٱبۡنَ مَرۡيَمَ هَلۡ يَسۡتَطِيعُ رَبُّكَ أَن يُنَزِّلَ عَلَيۡنَا مَآئِدَةٗ مِّنَ ٱلسَّمَآءِۖ قَالَ ٱتَّقُواْ ٱللَّهَ إِن كُنتُم مُّؤۡمِنِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [And remember] when the disciples said, "O Jesus, Son of Mary, can your Lord send down to us a table [spread with food] from the heaven? [Jesus] said," Fear Allah, if you should be believers — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: (حواریوں کے سلسلہ میں) یہ واقعہ بھی یاد رہے کہ جب حواریوں نے کہا اے عیسیٰ ابن مریم! کیا آپ کا رب ہم پر آسمان سے کھانے کا ایک خوان اتار سکتا ہے؟ تو عیسیٰؑ نے کہا اللہ سے ڈرو اگر تم مومن ہو — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**5:113: The disciples said they wanted to eat from it, reassure their hearts, know he was truthful, and be its witnesses.**

- AR: قَالُواْ نُرِيدُ أَن نَّأۡكُلَ مِنۡهَا وَتَطۡمَئِنَّ قُلُوبُنَا وَنَعۡلَمَ أَن قَدۡ صَدَقۡتَنَا وَنَكُونَ عَلَيۡهَا مِنَ ٱلشَّـٰهِدِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: They said, "We wish to eat from it and let our hearts be reassured and know that you have been truthful to us and be among its witnesses — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اُنہوں نے کہا ہم بس یہ چاہتے ہیں کہ اس خوان سے کھانا کھائیں اور ہمارے دل مطمئن ہوں اور ہمیں معلوم ہو جائے کہ آپ نے جو کچھ ہم سے کہا ہے وہ سچ ہے اور ہم اس پر گواہ ہوں — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**5:114: Isa's dua: send down a table from heaven, a festival for the first and last of us and a sign; provide for us, You are the best of providers.**

- AR: قَالَ عِيسَى ٱبۡنُ مَرۡيَمَ ٱللَّهُمَّ رَبَّنَآ أَنزِلۡ عَلَيۡنَا مَآئِدَةٗ مِّنَ ٱلسَّمَآءِ تَكُونُ لَنَا عِيدٗا لِّأَوَّلِنَا وَءَاخِرِنَا وَءَايَةٗ مِّنكَۖ وَٱرۡزُقۡنَا وَأَنتَ خَيۡرُ ٱلرَّـٰزِقِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Said Jesus, the son of Mary, "O Allah, our Lord, send down to us a table [spread with food] from the heaven to be for us a festival for the first of us and the last of us and a sign from You. And provide for us, and You are the best of providers — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اس پر عیسیٰ ابن مریم نے دعا کی "خدایا! ہمارے رب! ہم پر آسمان سے ایک خوان نازل کر جو ہمارے لیے اور ہمارے اگلوں پچھلوں کے لیے خوشی کا موقع قرار پائے اور تیری طرف سے ایک نشانی ہو، ہم کو رزق دے اور تو بہترین رازق ہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**5:115: Allah said He would send it down, but whoever disbelieves afterwards will receive an unparalleled punishment.**

- AR: قَالَ ٱللَّهُ إِنِّي مُنَزِّلُهَا عَلَيۡكُمۡۖ فَمَن يَكۡفُرۡ بَعۡدُ مِنكُمۡ فَإِنِّيٓ أُعَذِّبُهُۥ عَذَابٗا لَّآ أُعَذِّبُهُۥٓ أَحَدٗا مِّنَ ٱلۡعَٰلَمِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Allah said, "Indeed, I will sent it down to you, but whoever disbelieves afterwards from among you - then indeed will I punish him with a punishment by which I have not punished anyone among the worlds — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اللہ نے جواب دیا "میں اُس کو تم پر نازل کرنے والا ہو ں، مگر اس کے بعد جو تم میں سے کفر کرے گا اسے میں ایسی سزا دوں گا جو دنیا میں کسی کو نہ دی ہوگی — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**5:116: On the Day, Allah will ask Isa if he told people to take him and his mother as gods; Isa says 'Exalted are You', he had no right to say it, and Allah knows what is in him.**

- AR: وَإِذۡ قَالَ ٱللَّهُ يَٰعِيسَى ٱبۡنَ مَرۡيَمَ ءَأَنتَ قُلۡتَ لِلنَّاسِ ٱتَّخِذُونِي وَأُمِّيَ إِلَٰهَيۡنِ مِن دُونِ ٱللَّهِۖ قَالَ سُبۡحَٰنَكَ مَا يَكُونُ لِيٓ أَنۡ أَقُولَ مَا لَيۡسَ لِي بِحَقٍّۚ إِن كُنتُ قُلۡتُهُۥ فَقَدۡ عَلِمۡتَهُۥۚ تَعۡلَمُ مَا فِي نَفۡسِي وَلَآ أَعۡلَمُ مَا فِي نَفۡسِكَۚ إِنَّكَ أَنتَ عَلَّـٰمُ ٱلۡغُيُوبِ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And [beware the Day] when Allah will say, "O Jesus, Son of Mary, did you say to the people, 'Take me and my mother as deities besides Allah?'" He will say, "Exalted are You! It was not for me to say that to which I have no right. If I had said it, You would have known it. You know what is within myself, and I do not know what is within Yourself. Indeed, it is You who is Knower of the unseen — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: غرض جب (یہ احسانات یاد دلا کر) اللہ فرمائے گا کہ "اے عیسیٰ ابن مریم! کیا تو نے لوگوں سے کہا تھا کہ خدا کے سوا مجھے اور میری ماں کو بھی خدا بنا لو؟" تو وہ جواب میں عرض کرے گا کہ "سبحان اللہ! میرا یہ کام نہ تھا کہ وہ بات کہتا جس کے کہنے کا مجھے حق نہ تھا، اگر میں نے ایسی بات کہی ہوتی، تو آپ کو ضرور علم ہوتا، آپ جانتے ہیں جو کچھ میرے دل میں ہے اور میں نہیں جانتا جو کچھ آپ کے دل میں ہے، آپ تو ساری پوشیدہ حقیقتوں کے عالم ہیں — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**5:117: Isa says he only told them to worship Allah, his Lord and theirs; he was witness while among them, and after Allah took him (tawaffaytani), Allah was the Watcher.**

- AR: مَا قُلۡتُ لَهُمۡ إِلَّا مَآ أَمَرۡتَنِي بِهِۦٓ أَنِ ٱعۡبُدُواْ ٱللَّهَ رَبِّي وَرَبَّكُمۡۚ وَكُنتُ عَلَيۡهِمۡ شَهِيدٗا مَّا دُمۡتُ فِيهِمۡۖ فَلَمَّا تَوَفَّيۡتَنِي كُنتَ أَنتَ ٱلرَّقِيبَ عَلَيۡهِمۡۚ وَأَنتَ عَلَىٰ كُلِّ شَيۡءٖ شَهِيدٌ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: I said not to them except what You commanded me - to worship Allah, my Lord and your Lord. And I was a witness over them as long as I was among them; but when You took me up, You were the Observer over them, and You are, over all things, Witness — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: میں نے اُن سے اُس کے سوا کچھ نہیں کہا جس کا آپ نے حکم دیا تھا، یہ کہ اللہ کی بندگی کرو جو میرا رب بھی ہے اور تمہارا رب بھی میں اُسی وقت تک ان کا نگراں تھا جب تک کہ میں ان کے درمیان تھا جب آپ نے مجھے واپس بلا لیا تو آپ ان پر نگراں تھے اور آپ تو ساری ہی چیزوں پر نگراں ہیں — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**5:118: Isa: if You punish them they are Your servants; if You forgive them, You are the Mighty, the Wise.**

- AR: إِن تُعَذِّبۡهُمۡ فَإِنَّهُمۡ عِبَادُكَۖ وَإِن تَغۡفِرۡ لَهُمۡ فَإِنَّكَ أَنتَ ٱلۡعَزِيزُ ٱلۡحَكِيمُ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: If You should punish them - indeed they are Your servants; but if You forgive them - indeed it is You who is the Exalted in Might, the Wise — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اب اگر آپ انہیں سزا دیں تو وہ آپ کے بندے ہیں اور اگر معاف کر دیں تو آپ غالب اور دانا ہیں — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

#### Maryam 19:16–36: the birth

**19:16: Maryam withdrew from her family to a place toward the east.**

- AR: وَٱذۡكُرۡ فِي ٱلۡكِتَٰبِ مَرۡيَمَ إِذِ ٱنتَبَذَتۡ مِنۡ أَهۡلِهَا مَكَانٗا شَرۡقِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And mention, [O Muhammad], in the Book [the story of] Mary, when she withdrew from her family to a place toward the east — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اور اے محمدؐ، اس کتاب میں مریم کا حال بیان کرو، جبکہ وہ اپنے لوگوں سے الگ ہو کر شرقی جانب گوشہ نشین ہو گئی تھی — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:17: She took a screen; Allah sent 'Our Spirit' (ruhana; Sahih renders 'Our Angel') who appeared to her as a well-proportioned man.**

- AR: فَٱتَّخَذَتۡ مِن دُونِهِمۡ حِجَابٗا فَأَرۡسَلۡنَآ إِلَيۡهَا رُوحَنَا فَتَمَثَّلَ لَهَا بَشَرٗا سَوِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And she took, in seclusion from them, a screen. Then We sent to her Our Angel, and he represented himself to her as a well-proportioned man — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اور پردہ ڈال کر اُن سے چھپ بیٹھی تھی اس حالت میں ہم نے اس کے پاس اپنی روح کو (یعنی فرشتے کو) بھیجا اور وہ اس کے سامنے ایک پورے انسان کی شکل میں نمودار ہو گیا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:18: Maryam sought refuge in the Most Merciful from him, if he feared Allah.**

- AR: قَالَتۡ إِنِّيٓ أَعُوذُ بِٱلرَّحۡمَٰنِ مِنكَ إِن كُنتَ تَقِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: She said, "Indeed, I seek refuge in the Most Merciful from you, [so leave me], if you should be fearing of Allah — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: مریم یکایک بول اٹھی کہ"اگر تو کوئی خدا ترس آدمی ہے تو میں تجھ سے رحمٰن کی پناہ مانگتی ہوں — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:19: He said he is only the messenger of her Lord, to give her a pure boy.**

- AR: قَالَ إِنَّمَآ أَنَا۠ رَسُولُ رَبِّكِ لِأَهَبَ لَكِ غُلَٰمٗا زَكِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He said, "I am only the messenger of your Lord to give you [news of] a pure boy — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اُس نے کہا "میں تو تیرے رب کا فرستادہ ہوں اور اس لیے بھیجا گیا ہوں کہ تجھے ایک پاکیزہ لڑکا دوں — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:20: Maryam asked how, when no man had touched her and she had not been unchaste.**

- AR: قَالَتۡ أَنَّىٰ يَكُونُ لِي غُلَٰمٞ وَلَمۡ يَمۡسَسۡنِي بَشَرٞ وَلَمۡ أَكُ بَغِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: She said, "How can I have a boy while no man has touched me and I have not been unchaste — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: مریم نے کہا "میرے ہاں کیسے لڑکا ہوگا جبکہ مجھے کسی بشر نے چھوا تک نہیں ہے اور میں کوئی بدکار عورت نہیں ہوں — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:21: Reply: your Lord says it is easy for Him; the boy will be a sign to people and a mercy, a matter decreed.**

- AR: قَالَ كَذَٰلِكِ قَالَ رَبُّكِ هُوَ عَلَيَّ هَيِّنٞۖ وَلِنَجۡعَلَهُۥٓ ءَايَةٗ لِّلنَّاسِ وَرَحۡمَةٗ مِّنَّاۚ وَكَانَ أَمۡرٗا مَّقۡضِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: He said, "Thus [it will be]; your Lord says, 'It is easy for Me, and We will make him a sign to the people and a mercy from Us. And it is a matter [already] decreed — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: فرشتے نے کہا "ایسا ہی ہوگا، تیرا رب فرماتا ہے کہ ایسا کرنا میرے لیے بہت آسان ہے اور ہم یہ اس لیے کریں گے کہ اُس لڑکے کو لوگوں کے لیے ایک نشانی بنائیں اور اپنی طرف سے ایک رحمت اور یہ کام ہو کر رہنا ہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:22: She conceived him and withdrew with him to a remote place.**

- AR: ۞فَحَمَلَتۡهُ فَٱنتَبَذَتۡ بِهِۦ مَكَانٗا قَصِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: So she conceived him, and she withdrew with him to a remote place — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: مریم کو اس بچے کا حمل رہ گیا اور وہ اس حمل کو لیے ہوئے ایک دُور کے مقام پر چلی گئی — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:23: Labour pains drove her to the trunk of a palm tree; she wished she had died before this and been forgotten.**

- AR: فَأَجَآءَهَا ٱلۡمَخَاضُ إِلَىٰ جِذۡعِ ٱلنَّخۡلَةِ قَالَتۡ يَٰلَيۡتَنِي مِتُّ قَبۡلَ هَٰذَا وَكُنتُ نَسۡيٗا مَّنسِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And the pains of childbirth drove her to the trunk of a palm tree. She said, "Oh, I wish I had died before this and was in oblivion, forgotten — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: پھر زچگی کی تکلیف نے اُسے ایک کھُجور کے درخت کے نیچے پہنچا دیا وہ کہنے لگی " کاش میں اس سے پہلے ہی مر جاتی اور میرا نام و نشان نہ رہتا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:24: 'He' called her from below her: do not grieve, your Lord has placed a stream (sariyy) beneath you. (Caller not named in the Arabic.)**

- AR: فَنَادَىٰهَا مِن تَحۡتِهَآ أَلَّا تَحۡزَنِي قَدۡ جَعَلَ رَبُّكِ تَحۡتَكِ سَرِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: But he called her from below her, "Do not grieve; your Lord has provided beneath you a stream — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: فرشتے نے پائنتی سے اس کو پکار کر کہا "غم نے کر تیرے رب نے تیرے نیچے ایک چشمہ رواں کر دیا ہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:25: Shake the palm trunk toward you; it will drop ripe fresh dates.**

- AR: وَهُزِّيٓ إِلَيۡكِ بِجِذۡعِ ٱلنَّخۡلَةِ تُسَٰقِطۡ عَلَيۡكِ رُطَبٗا جَنِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And shake toward you the trunk of the palm tree; it will drop upon you ripe, fresh dates — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اور تو ذرا اِس درخت کے تنے کو ہلا، تیرے اوپر تر و تازہ کھجوریں ٹپک پڑیں گی — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:26: Eat, drink, be comforted; if you see anyone, say you have vowed abstention (fasting from speech) to the Most Merciful and will not speak to anyone today.**

- AR: فَكُلِي وَٱشۡرَبِي وَقَرِّي عَيۡنٗاۖ فَإِمَّا تَرَيِنَّ مِنَ ٱلۡبَشَرِ أَحَدٗا فَقُولِيٓ إِنِّي نَذَرۡتُ لِلرَّحۡمَٰنِ صَوۡمٗا فَلَنۡ أُكَلِّمَ ٱلۡيَوۡمَ إِنسِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: So eat and drink and be contented. And if you see from among humanity anyone, say, 'Indeed, I have vowed to the Most Merciful abstention, so I will not speak today to [any] man — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: پس تو کھا اور پی اور اپنی آنکھیں ٹھنڈی کر پھر اگر کوئی آدمی تجھے نظر آئے تو اس سے کہہ دے کہ میں نے رحمان کے لیے روزے کی نذر مانی ہے، اس لیے آج میں کسی سے نہ بولوں گی — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:27: She brought him to her people carrying him; they said she had done something unprecedented.**

- AR: فَأَتَتۡ بِهِۦ قَوۡمَهَا تَحۡمِلُهُۥۖ قَالُواْ يَٰمَرۡيَمُ لَقَدۡ جِئۡتِ شَيۡـٔٗا فَرِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: Then she brought him to her people, carrying him. They said, "O Mary, you have certainly done a thing unprecedented — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: پھر وہ اس بچے کو لیے ہوئے اپنی قوم میں آئی لوگ کہنے لگے " اے مریم، یہ تو تُو نے بڑا پاپ کر ڈالا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:28: They called her 'sister of Harun' and said her father was not evil nor her mother unchaste.**

- AR: يَـٰٓأُخۡتَ هَٰرُونَ مَا كَانَ أَبُوكِ ٱمۡرَأَ سَوۡءٖ وَمَا كَانَتۡ أُمُّكِ بَغِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: O sister of Aaron, your father was not a man of evil, nor was your mother unchaste — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اے ہارون کی بہن، نہ تیرا باپ کوئی برا آدمی تھا اور نہ تیری ماں ہی کوئی بدکار عورت تھی — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:29: She pointed to him; they asked how they could speak to a child in the cradle.**

- AR: فَأَشَارَتۡ إِلَيۡهِۖ قَالُواْ كَيۡفَ نُكَلِّمُ مَن كَانَ فِي ٱلۡمَهۡدِ صَبِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: So she pointed to him. They said, "How can we speak to one who is in the cradle a child — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: مریم نے بچے کی طرف اشارہ کر دیا لوگوں نے کہا " ہم اِس سے کیا بات کریں جو گہوارے میں پڑا ہوا ایک بچہ ہے؟ — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:30: Isa said: I am the servant of Allah; He gave me the Scripture and made me a prophet.**

- AR: قَالَ إِنِّي عَبۡدُ ٱللَّهِ ءَاتَىٰنِيَ ٱلۡكِتَٰبَ وَجَعَلَنِي نَبِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [Jesus] said, "Indeed, I am the servant of Allah. He has given me the Scripture and made me a prophet — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: بچہ بول اٹھا "میں اللہ کا بندہ ہوں اُس نے مجھے کتاب دی، اور نبی بنایا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:31: He made me blessed wherever I am and enjoined prayer and zakah as long as I live.**

- AR: وَجَعَلَنِي مُبَارَكًا أَيۡنَ مَا كُنتُ وَأَوۡصَٰنِي بِٱلصَّلَوٰةِ وَٱلزَّكَوٰةِ مَا دُمۡتُ حَيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And He has made me blessed wherever I am and has enjoined upon me prayer and zakah as long as I remain alive — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اور بابرکت کیا جہاں بھی میں رہوں، اور نماز اور زکوٰۃ کی پابندی کا حکم دیا جب تک میں زندہ رہوں — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:32: And dutiful to my mother, not a wretched tyrant.**

- AR: وَبَرَّۢا بِوَٰلِدَتِي وَلَمۡ يَجۡعَلۡنِي جَبَّارٗا شَقِيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And [made me] dutiful to my mother, and He has not made me a wretched tyrant — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اور اپنی والدہ کا حق ادا کرنے والا بنایا، اور مجھ کو جبّار اور شقی نہیں بنایا — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:33: Peace on me the day I was born, the day I die and the day I am raised alive.**

- AR: وَٱلسَّلَٰمُ عَلَيَّ يَوۡمَ وُلِدتُّ وَيَوۡمَ أَمُوتُ وَيَوۡمَ أُبۡعَثُ حَيّٗا — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And peace is on me the day I was born and the day I will die and the day I am raised alive — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: سلام ہے مجھ پر جبکہ میں پیدا ہوا اور جبکہ میں مروں اور جبکہ زندہ کر کے اٹھایا جاؤں — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:34: That is Isa son of Maryam, the word of truth about which they dispute.**

- AR: ذَٰلِكَ عِيسَى ٱبۡنُ مَرۡيَمَۖ قَوۡلَ ٱلۡحَقِّ ٱلَّذِي فِيهِ يَمۡتَرُونَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: That is Jesus, the son of Mary - the word of truth about which they are in dispute — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: یہ ہے عیسٰی ابن مریم اور یہ ہے اُس کے بارے میں وہ سچی بات جس میں لوگ شک کر رہے ہیں — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:35: It is not befitting for Allah to take a son; when He decrees a matter He says 'Be' and it is.**

- AR: مَا كَانَ لِلَّهِ أَن يَتَّخِذَ مِن وَلَدٖۖ سُبۡحَٰنَهُۥٓۚ إِذَا قَضَىٰٓ أَمۡرٗا فَإِنَّمَا يَقُولُ لَهُۥ كُن فَيَكُونُ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: It is not [befitting] for Allah to take a son; exalted is He! When He decrees an affair, He only says to it, "Be," and it is — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اللہ کا یہ کام نہیں ہے کہ وہ کسی کو بیٹا بنائے وہ پاک ذات ہے وہ جب کسی بات کا فیصلہ کرتا ہے تو کہتا ہے کہ ہو جا، اور بس وہ ہو جاتی ہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

**19:36: Allah is my Lord and your Lord, so worship Him; that is a straight path.**

- AR: وَإِنَّ ٱللَّهَ رَبِّي وَرَبُّكُمۡ فَٱعۡبُدُوهُۚ هَٰذَا صِرَٰطٞ مُّسۡتَقِيمٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: [Jesus said], "And indeed, Allah is my Lord and your Lord, so worship Him. That is a straight path — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: (اور عیسٰیؑ نے کہا تھا کہ) "اللہ میرا رب بھی ہے اور تمہارا رب بھی، پس تم اُسی کی بندگی کرو، یہی سیدھی راہ ہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

#### Az-Zukhruf 43:61: sign of the Hour (disputed reference)

**43:61: 'Indeed he/it is knowledge (a sign) of the Hour', so do not doubt it, and follow Me. NOTE: the Arabic says only 'innahu' (he/it); Sahih inserts 'Jesus' without brackets; Maududi has 'وہ'. Scholars differ on whether it refers to Isa (his return) or to the Quran. Quote only with this caveat.**

- AR: وَإِنَّهُۥ لَعِلۡمٞ لِّلسَّاعَةِ فَلَا تَمۡتَرُنَّ بِهَا وَٱتَّبِعُونِۚ هَٰذَا صِرَٰطٞ مُّسۡتَقِيمٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And indeed, Jesus will be [a sign for] knowledge of the Hour, so be not in doubt of it, and follow Me. This is a straight path — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اور وہ دراصل قیامت کی ایک نشانی ہے، پس تم اُس میں شک نہ کرو اور میری بات مان لو، یہی سیدھا راستہ ہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

#### As-Saff 61:6: glad tidings of Ahmad

**61:6: Isa told the Children of Israel he is Allah's messenger confirming the Torah before him and giving glad tidings of a messenger after him named Ahmad; when he came with clear proofs they called it clear magic.**

- AR: وَإِذۡ قَالَ عِيسَى ٱبۡنُ مَرۡيَمَ يَٰبَنِيٓ إِسۡرَـٰٓءِيلَ إِنِّي رَسُولُ ٱللَّهِ إِلَيۡكُم مُّصَدِّقٗا لِّمَا بَيۡنَ يَدَيَّ مِنَ ٱلتَّوۡرَىٰةِ وَمُبَشِّرَۢا بِرَسُولٖ يَأۡتِي مِنۢ بَعۡدِي ٱسۡمُهُۥٓ أَحۡمَدُۖ فَلَمَّا جَآءَهُم بِٱلۡبَيِّنَٰتِ قَالُواْ هَٰذَا سِحۡرٞ مُّبِينٞ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: And [mention] when Jesus, the son of Mary, said, "O children of Israel, indeed I am the messenger of Allah to you confirming what came before me of the Torah and bringing good tidings of a messenger to come after me, whose name is Ahmad." But when he came to them with clear evidences, they said, "This is obvious magic — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اور یاد کرو عیسیٰؑ ابن مریمؑ کی وہ بات جو اس نے کہی تھی کہ "اے بنی اسرائیل، میں تمہاری طرف اللہ کا بھیجا ہوا رسول ہوں، تصدیق کرنے والا ہوں اُس توراۃ کی جو مجھ سے پہلے آئی ہوئی موجود ہے، اور بشارت دینے والا ہوں ایک رسول کی جو میرے بعد آئے گا جس کا نام احمد ہوگا مگر جب وہ ان کے پاس کھلی کھلی نشانیاں لے کر آیا تو انہوں نے کہا یہ تو صریح دھوکا ہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

#### As-Saff 61:14: helpers of Allah

**61:14: Believers are told to be helpers of Allah as the disciples answered Isa; a faction of the Children of Israel believed and a faction disbelieved; Allah supported the believers and they prevailed.**

- AR: يَـٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُواْ كُونُوٓاْ أَنصَارَ ٱللَّهِ كَمَا قَالَ عِيسَى ٱبۡنُ مَرۡيَمَ لِلۡحَوَارِيِّـۧنَ مَنۡ أَنصَارِيٓ إِلَى ٱللَّهِۖ قَالَ ٱلۡحَوَارِيُّونَ نَحۡنُ أَنصَارُ ٱللَّهِۖ فَـَٔامَنَت طَّآئِفَةٞ مِّنۢ بَنِيٓ إِسۡرَـٰٓءِيلَ وَكَفَرَت طَّآئِفَةٞۖ فَأَيَّدۡنَا ٱلَّذِينَ ءَامَنُواْ عَلَىٰ عَدُوِّهِمۡ فَأَصۡبَحُواْ ظَٰهِرِينَ — [quran.json](node_modules/quran-json/dist/quran.json)
- EN: O you who have believed, be supporters of Allah, as when Jesus, the son of Mary, said to the disciples, "Who are my supporters for Allah?" The disciples said, "We are supporters of Allah." And a faction of the Children of Israel believed and a faction disbelieved. So We supported those who believed against their enemy, and they became dominant — [Sahih Intl, quran_en.json](https://tanzil.net/trans/en.sahih)
- UR: اے لوگو جو ایمان لائے ہو، اللہ کے مددگار بنو، جس طرح عیسیٰ ابن مریمؑ نے حواریوں کو خطاب کر کے کہا تھا: "کون ہے اللہ کی طرف (بلانے) میں میرا مددگار؟" اور حواریوں نے جواب دیا تھا: "ہم ہیں اللہ کے مددگار" اُس وقت بنی اسرائیل کا ایک گروہ ایمان لایا اور دوسرے گروہ نے انکار کیا پھر ہم نے ایمان لانے والوں کی اُن کے دشمنوں کے مقابلے میں تائید کی اور وہی غالب ہو کر رہے — [Maududi, quran_ur.json](https://tanzil.net/trans/ur.maududi)

### Inferences
- Safe to quote: every AR/EN/UR line above is a byte-for-byte copy of the package field (printed by the same python script that wrote this file, with an id check on every verse).
- For voice (eleven_v3), Arabic quotes should be taken from the AR line; the Uthmani signs (small high letters, ۚ ۖ pause marks) may need stripping for TTS and the speech-to-text check, but the words must not change.

### Gaps
- Package typos, kept exactly as stored (fix only after checking a printed mushaf/tanzil): 5:115 EN "I will sent it down" (should read "send"); 19:24 UR "غم نے کر" (should read "غم نہ کر").
- Package strips closing quotes/final full stops on many verses (e.g. 3:36, 3:45, 5:116, 61:6), so quotes look unbalanced.

## What each passage states as plain fact (one-line summaries)

### Takeaway
The bold line under each verse in the section above is the one-line "what it actually says" summary. The film can state these as Quranic fact; anything beyond them needs a hadith/tafsir source or must be left out.

### Cited Findings
- Isa (AS) is described by these verses as: "a word from Him" named al-Masih Isa ibn Maryam (3:45); speaking in the cradle (3:46, 5:110, 19:29–33); created like Adam by "Be" (3:59, 3:47, 19:35); messenger to the Children of Israel (3:49, 61:6); every miracle is "by permission of Allah / with My permission" (3:49 بِإِذۡنِ ٱللَّهِ, 5:110 بِإِذۡنِي ×4) — [quran.json](node_modules/quran-json/dist/quran.json)
- Isa's own words in these verses always point to Allah: "I am the servant of Allah" (19:30), "Allah is my Lord and your Lord, so worship Him" (19:36, 5:117), "Exalted are You!" (5:116) — [Sahih Intl](https://tanzil.net/trans/en.sahih)
- Duas usable as on-screen dua cards (with an answer in the text): 3:35 (wife of 'Imran → 3:37 "her Lord accepted her with good acceptance"); 3:53 (disciples); 5:114 (Isa: the table → 5:115 "I will send it down"); 5:118 (Isa on the Day) — [Sahih Intl](https://tanzil.net/trans/en.sahih)

### Inferences
- The strongest Quran-only "core messages" for the film: Allah's provision "without account" (3:37), "It is easy for Me" (19:21), "Do not grieve" (19:24), and "Allah raised him to Himself" (4:158).

### Gaps
- None for the text itself; meanings beyond the summaries need tafsir (out of scope here).

## Details NOT in these verses (so the script never adds them)

### Takeaway
The verses never name Jibril, Maryam's mother, any place, the disciples' number or names, who was made to resemble Isa, or what was on the table; several key words (mutawaffika, tawaffaytani, "before his death", "innahu" in 43:61, the caller in 19:24) are ambiguous and translators fill them in differently.

### Cited Findings
How the angel is named in each passage (Arabic word → Sahih → Maududi):
- 3:42 and 3:45: ٱلۡمَلَـٰٓئِكَةُ "the angels" (PLURAL) → "the angels" → "فرشتوں نے". No name. — [quran.json](node_modules/quran-json/dist/quran.json)
- 3:47: only قَالَ "he said" → Sahih adds "[The angel] said" (bracket = translator) → Maududi "جواب ملا" ("the answer came"). — [Sahih](https://tanzil.net/trans/en.sahih), [Maududi](https://tanzil.net/trans/ur.maududi)
- 19:17: رُوحَنَا "Our Spirit" → Sahih "Our Angel" → Maududi "اپنی روح کو (یعنی فرشتے کو)"; he "represented himself to her as a well-proportioned man" (بَشَرٗا سَوِيّٗا) — nothing more about his appearance.
- 19:19: he calls himself رَسُولُ رَبِّكِ "the messenger of your Lord". 19:21: Arabic "قَالَ" ("he said"); Maududi adds "فرشتے نے کہا".
- 5:110: رُوحِ ٱلۡقُدُسِ "the Pure Spirit" (Sahih) / "روح پاک" (Maududi) — Allah supported Isa with it; not named Jibril in the verse.
- The name Jibril (جبريل) appears in none of these passages; a scan of the local Arabic text finds it only at 2:97, 2:98 and 66:4. Identifying "Our Spirit"/"Pure Spirit" as Jibril comes from tafsir, so the script should say "the angel / Our Spirit" or cite tafsir if it says "Jibril (AS)". — [quran.json](node_modules/quran-json/dist/quran.json)

The palm, the stream, the dates (19:23–26):
- 19:23 جِذۡعِ ٱلنَّخۡلَةِ "the trunk of a palm tree" (labour pains drove her to it); 19:24 سَرِيّٗا "a stream" beneath her; 19:25 shake the trunk → رُطَبٗا جَنِيّٗا "ripe, fresh dates"; 19:26 eat, drink, vow of not speaking "today". — [Sahih](https://tanzil.net/trans/en.sahih)
- NOT stated: that the palm was dry/dead, the season, a place name (Bethlehem, Nazareth, Jerusalem are never named; only "a place toward the east" 19:16 and "a remote place" 19:22), how long she was away, or Yusuf the carpenter.
- 19:24 caller is unnamed: Arabic فَنَادَىٰهَا "he called her", Sahih "he called her", Maududi "فرشتے نے" (adds "the angel"). Scholars differ (the angel or the baby Isa). The script should say "a voice called her from below" or "he called her".

Maryam's family and childhood (3:35–37, 3:44, 19:28):
- Her mother is only "the wife of 'Imran" (ٱمۡرَأَتُ عِمۡرَٰنَ); no name (Hannah/Hanna is not in the Quran).
- 3:37: placed in Zakariyya's care; the provision is not described (no "summer fruit in winter" — that is tafsir).
- 3:44: "they cast their pens" — who "they" were and how many are not stated.
- 19:28: "O sister of Harun" — the verse does not explain the phrase.

The disciples (3:52–53, 5:111–115, 61:14):
- Called ٱلۡحَوَارِيُّونَ (the disciples). No number (no "twelve"), no names. 61:14 only: "a faction of the Children of Israel believed and a faction disbelieved".
- The table (مَآئِدَةٗ): contents not described (no fish/bread); these verses do not narrate the descent itself — only Allah's promise "I will send it down" (5:115) with a warning.

The end of Isa's mission (3:54–55, 4:157–159, 5:117):
- 4:157: "they did not kill him, nor did they crucify him" (وَمَا قَتَلُوهُ وَمَا صَلَبُوهُ). Arabic شُبِّهَ لَهُمۡ = "it was made to appear so to them". Sahih adds "[another] was made to resemble him"; Maududi "معاملہ ان کے لیے مشتبہ کر دیا گیا" (the matter was made doubtful to them). WHO was made to resemble him (Judas, a volunteer, etc.) is NOT stated.
- 4:158: "Allah raised him to Himself" (بَل رَّفَعَهُ ٱللَّهُ إِلَيۡهِ). Arrest, the house, the night etc. are not described.
- 3:55 مُتَوَفِّيكَ: Sahih "I will take you", Maududi "اب میں تجھے واپس لے لوں گا". 5:117 تَوَفَّيۡتَنِي: Sahih "You took me up", Maududi "آپ نے مجھے واپس بلا لیا". Neither translation says "die"; the script must not say Allah caused him to die.
- 4:159 قَبۡلَ مَوۡتِهِۦ "before his death": the pronoun can mean Isa's death or each person's death; scholars differ. Do not present one reading as the verse's plain words.

Return of Isa and Ahmad (43:61, 61:6):
- 43:61 Arabic only وَإِنَّهُۥ لَعِلۡمٞ لِّلسَّاعَةِ "and indeed he/it is knowledge of the Hour". Sahih writes "Jesus" with no brackets; Maududi has "وہ" (he/it). Scholars differ whether it refers to Isa (his descent) or the Quran. Return, Dajjal, Damascus, the white minaret: none of it is in these verses (hadith only).
- 61:6 names "Ahmad" (أَحۡمَدُ). "But when he came to them with clear evidences" — the "he" is not specified (Isa or Ahmad ﷺ). Sahih "This is obvious magic"; Maududi renders سِحۡرٞ مُّبِينٞ as "صریح دھوکا" (obvious deception), while in 5:110 he renders the same word "جادو گری".

Translator additions to watch when quoting (not Quran words):
- Maududi 3:49 adds "(اور جب وہ بحیثیت رسول بنی اسرائیل کے پاس آیا تو اس نے کہا)"; Maududi 3:52 says "بنی اسرائیل" where the Arabic only has مِنۡهُمُ ("from them"); Maududi 3:55 opens "(وہ اللہ کی خفیہ تدبیر ہی تھی)"; Maududi 5:112 opens "(حواریوں کے سلسلہ میں)". Sahih adds "[Mention, O Muhammad]" etc. in brackets. — [Maududi](https://tanzil.net/trans/ur.maududi)

### Inferences
- For Urdu voice-over, read Maududi without his bracketed additions; for 19:24 and 19:21 consider dropping "فرشتے نے" or keep it but know it is the translator's reading.
- Image rule: the angel (19:17), Maryam (AS), Isa (AS) and the disciples cannot be shown; Quran-safe visuals from the text itself are the palm trunk, the stream, ripe dates, a screen/curtain, a prayer chamber (mihrab), a cradle, clay birds, and a table sent from the sky.

### Gaps
- Which tafsir view to follow for 19:24 (caller), 4:159 (whose death), 43:61 (he/it) and the identity of the look-alike in 4:157 was not researched here (tafsir/hadith are outside this Quran-text task).
- The Jibril scan was a simple text search of the local Arabic for the root spelling "جبر…"; it returned 2:97, 2:98, 66:4 only.
