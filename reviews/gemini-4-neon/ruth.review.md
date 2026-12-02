# Ruth — verse-by-verse review of the WEB Catholic Edition against the Hebrew

*Independent blind AI review by Gemini 4 Neon (Phase 1, without viewing prior reviews)*

> **Status: draft.** This is an AI-assisted first pass intended to be checked by human reviewers. Every flag cites the Hebrew and records whether an independent scholarly source (NET Bible notes) supports it. Nothing here has been applied to the text.

## Method

Blind verse-by-verse comparison of WEB Catholic Edition (`eng-web-c`) against the WLC Hebrew text and morphhb lemmas/morphology in `data/ruth.aligned.json`, using conservative criteria (stylistic preference alone is not flagged; recurring lexical policy choices are grouped as global issues G1–G5). Every verse-level flag was independently cross-checked against NET Bible translators' and text-critical notes (cited and paraphrased only).

- **English:** World English Bible, Catholic Edition (`eng-web-c`, public domain).
- **Hebrew:** Open Scriptures Hebrew Bible — Westminster Leningrad Codex with lemmas and morphology (CC BY 4.0). Reading text uses the *qere* where the Masoretes mark one.
- **Cross-check:** NET Bible notes (netbible.org, © Biblical Studies Press). Notes are paraphrased/cited, not reproduced.
- **Machine-readable output:** [`ruth.review.json`](ruth.review.json) (one record per verse). Source of judgments: [`ruth.annotations.json`](ruth.annotations.json).

## Summary

| Verdict | Initial (AI pass) | After cross-check |
|---|---:|---:|
| ok | 57 | 57 |
| minor | 25 | 25 |
| significant | 3 | 3 |
| **total** | **85** | **85** |

| Cross-check result (flagged verses) | Count |
|---|---:|
| supported | 25 |
| partially supported | 2 |
| not supported | 0 |
| not addressed | 1 |

| Issue type (flagged verses; a verse can have several) | Count |
|---|---:|
| accuracy | 17 |
| archaism | 13 |
| ambiguity silently resolved | 7 |
| consistency | 6 |
| omission | 3 |

## Book-wide issues

These recur across many verses and are better decided once, as a translation-policy question, than verse by verse. Verses affected only by these are marked *ok*.

### G1. גֹּאֵל / גָּאַל / גְּאֻלָּה (go'el / ga'al / ge'ullah) — "near kinsman" / "kinsman's duty" vs. "redeem"  
*consistency* · verses: 2:20, 3:9, 3:12, 3:13, 4:1, 4:3, 4:4, 4:6, 4:7, 4:8, 4:14

WEB renders the noun *go'el* as "near kinsman" or "kinsman" throughout, splits the cognate verb *ga'al* between "perform the part of a kinsman / do the kinsman's duty" (3:13) and "redeem" (4:4, 4:6), and renders *ge'ullah* as "right of redemption" / "redeeming" (4:6–7). This breaks the Hebrew root unity, collides with "kinsman" for *moda'tanu* in 3:2, and sounds especially awkward in 4:14 where the *go'el* is the newborn infant Obed. Policy recommendation: adopt "kinsman-redeemer" or "guardian-redeemer" (with a footnote on first occurrence) and "redeem" consistently.

### G2. הִנֵּה (hinneh) — "Behold"  
*archaism* · verses: 1:15, 2:4, 3:2, 3:8, 4:1

WEB retains ASV's archaic "Behold" for the presentative particle *hinneh*. In dialogue (1:15, 3:2) it corresponds to "Look" or "See"; in narrative transitions (2:4, 3:8, 4:1) it marks immediacy ("Just then", "suddenly", or "there was").

### G3. מוֹאֲבִיָּה (mo'aviyyah) — "Moabitess"  
*archaism* · verses: 1:22, 2:2, 2:21, 4:5, 4:10

WEB retains the archaic gendered gentilic suffix "Moabitess" in five verses (while rendering "Moabite lady" in 2:6). Modern English standardly uses "Moabite" (or "Moabite woman").

### G4. נַעֲרָה / נְעָרוֹת (na'arah / ne'arot) — "young lady", "lady", "maidens"  
*archaism* · verses: 2:5, 2:6, 2:8, 2:22, 2:23, 3:2

WEB renders *na'arah* / *ne'arot* inconsistently and archaically as "young lady" (2:5), "lady" (2:6), "maidens" (2:8, 2:22, 2:23, 3:2), and "young woman" (4:12). In harvest scenes the plural refers to Boaz's female field workers/servants; "young woman" (sg.) and "female workers" or "young women" (pl.) are more accurate and natural.

### G5. חֶסֶד (chesed) — "kindly" / "kindness"  
*accuracy* · verses: 1:8, 2:20, 3:10

WEB translates the central theological and relational term *chesed* modestly as "kindly" / "kindness". While defensible, "loyal love", "devotion", or "faithful kindness" better captures the covenantal/familial fidelity binding Ruth, Boaz, Naomi, and the LORD across the book.

## Flagged verses

### Ruth 1:1 — MINOR

*Issue:* accuracy · *confidence:* medium

- **WEB:** In the days when the judges judged, there was a famine in the land. A certain man of Bethlehem Judah went to live in the country of Moab with his wife and his two sons.
- **Hebrew:** <span dir="rtl" lang="he">וַיְהִ֗י בִּימֵי֙ שְׁפֹ֣ט הַשֹּׁפְטִ֔ים וַיְהִ֥י רָעָ֖ב בָּאָ֑רֶץ וַיֵּ֨לֶךְ אִ֜ישׁ מִבֵּ֧ית לֶ֣חֶם יְהוּדָ֗ה לָגוּר֙ בִּשְׂדֵ֣י מוֹאָ֔ב ה֥וּא וְאִשְׁתּ֖וֹ וּשְׁנֵ֥י בָנָֽיו׃</span>
- **Hebrew, literally:** And it was in the days of the judging of the judges, and there was a famine in the land; and a man went from Bethlehem of Judah to sojourn (לָגוּר) in the fields of Moab, he and his wife and his two sons.
- **Suggested:** In the days when the judges ruled, there was a famine in the land. A certain man of Bethlehem in Judah went to live for a time [or: to sojourn] in the country of Moab with his wife and his two sons.
- **Why:** Hebrew לָגוּר specifically denotes temporary residence as a resident foreigner (contrasting with יָשַׁב 'settled/lived' in 1:4); 'went to live' flattens that legal and narrative nuance.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): supported.** NET renders 'went to live as a resident foreigner' and notes that *gur* highlights temporary or foreign-resident status outside one's homeland.

### Ruth 1:6 — MINOR

*Issue:* archaism, accuracy · *confidence:* high

- **WEB:** Then she arose with her daughters-in-law, that she might return from the country of Moab; for she had heard in the country of Moab how the LORD had visited his people in giving them bread.
- **Hebrew:** <span dir="rtl" lang="he">וַתָּ֤קָם הִיא֙ וְכַלֹּתֶ֔יהָ וַתָּ֖שָׁב מִשְּׂדֵ֣י מוֹאָ֑ב כִּ֤י שָֽׁמְעָה֙ בִּשְׂדֵ֣ה מוֹאָ֔ב כִּֽי־פָקַ֤ד יְהוָה֙ אֶת־עַמּ֔וֹ לָתֵ֥ת לָהֶ֖ם לָֽחֶם׃</span>
- **Hebrew, literally:** And she arose, she and her daughters-in-law, and turned back from the fields of Moab, for she had heard in the field of Moab that the LORD had attended to / intervened for (פָקַד) his people to give them food/bread.
- **Suggested:** Then she set out with her daughters-in-law to return from the country of Moab, for she had heard in the country of Moab that the LORD had come to the aid of his people by giving them food [or: bread].
- **Why:** Rendering פָקַד as 'visited' is an archaic Hebraism that sounds like a social visit in modern English rather than gracious divine intervention.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): supported.** NET translates 'had shown concern for' and explains that *paqad* with God as subject is an idiom for intervening to help or deliver his people.

### Ruth 1:13 — MINOR

*Issue:* ambiguity silently resolved, accuracy, consistency · *confidence:* high

- **WEB:** would you then wait until they were grown? Would you then refrain from having husbands? No, my daughters, for it grieves me seriously for your sakes, for the LORD’s hand has gone out against me.”
- **Hebrew:** <span dir="rtl" lang="he">הֲלָהֵ֣ן ׀ תְּשַׂבֵּ֗רְנָה עַ֚ד אֲשֶׁ֣ר יִגְדָּ֔לוּ הֲלָהֵן֙ תֵּֽעָגֵ֔נָה לְבִלְתִּ֖י הֱי֣וֹת לְאִ֑ישׁ אַ֣ל בְּנֹתַ֗י כִּֽי־מַר־לִ֤י מְאֹד֙ מִכֶּ֔ם כִּֽי־יָצְאָ֥ה בִ֖י יַד־יְהוָֽה׃</span>
- **Hebrew, literally:** Would you therefore [or: for them] wait until they grew up? Would you therefore [or: for them] restrain yourselves from belonging to a husband? No, my daughters, for it is very bitter to me more than [for] you [or: too bitter for you / because of you], for the hand of the LORD has gone out against me.
- **Suggested:** would you wait for them until they were grown? Would you refrain from marrying? No, my daughters, for it is far more bitter for me than for you [or: my lot is much too bitter for you to share], because the LORD's hand has turned against me.
- **Why:** Translating כִּי־מַר־לִי מְאֹד מִכֶּם as 'it grieves me seriously for your sakes' silently picks the least-favored causal sense of מִכֶּם, drops the key 'bitter' (מַר) motif anticipating Mara (1:20), and uses stiff English.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): supported.** NET notes three competing analyses of *ki mar li me'od mikkem*, observing that 'because of you' fits poorly with the following clause, and translates 'my intense suffering is too much for you to bear' (while also noting the grammatical crux in הֲלָהֵן).

### Ruth 1:14 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB:** They lifted up their voices and wept again; then Orpah kissed her mother-in-law, but Ruth stayed with her.
- **Hebrew:** <span dir="rtl" lang="he">וַתִּשֶּׂ֣נָה קוֹלָ֔ן וַתִּבְכֶּ֖ינָה ע֑וֹד וַתִּשַּׁ֤ק עָרְפָּה֙ לַחֲמוֹתָ֔הּ וְר֖וּת דָּ֥בְקָה בָּֽהּ׃</span>
- **Hebrew, literally:** And they lifted up their voices and wept again; and Orpah kissed her mother-in-law, but Ruth clung (דָּבְקָה) to her.
- **Suggested:** They lifted up their voices and wept again; then Orpah kissed her mother-in-law goodbye, but Ruth clung to her.
- **Why:** 'Stayed with her' understates דָּבְקָה בָּהּ ('clung to her'), a strong verb of loyal/covenantal attachment (cf. Gen 2:24) that sharply contrasts Ruth with Orpah.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): supported.** NET renders 'clung tightly to her' and notes that *dabaq* conveys fierce loyalty and marital-level devotion, sharpening the contrast with Orpah.

### Ruth 1:15 — MINOR

*Issue:* ambiguity silently resolved · *confidence:* medium · *see also:* G2

- **WEB:** She said, “Behold, your sister-in-law has gone back to her people and to her god. Follow your sister-in-law.”
- **Hebrew:** <span dir="rtl" lang="he">וַתֹּ֗אמֶר הִנֵּה֙ שָׁ֣בָה יְבִמְתֵּ֔ךְ אֶל־עַמָּ֖הּ וְאֶל־אֱלֹהֶ֑יהָ שׁ֖וּבִי אַחֲרֵ֥י יְבִמְתֵּֽךְ׃</span>
- **Hebrew, literally:** And she said, 'Look (הִנֵּה), your sister-in-law has returned to her people and to her gods/god (אֱלֹהֶיהָ); return after your sister-in-law.'
- **Suggested:** She said, “Look, your sister-in-law has gone back to her people and to her gods [footnote: or, her god]. Go back after your sister-in-law.”
- **Why:** אֱלֹהֶיהָ is morphologically plural ('her gods') though it can denote Chemosh as a singular of majesty; WEB renders singular 'her god' without noting the ambiguity (see also G2 on 'Behold').
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): partially supported.** NET translates plural 'her gods' while its translator note argues that singular Chemosh (plural of majesty) is linguistically probable, confirming genuine ambiguity.

### Ruth 1:19 — MINOR

*Issue:* omission · *confidence:* high

- **WEB:** So they both went until they came to Bethlehem. When they had come to Bethlehem, all the city was excited about them, and they asked, “Is this Naomi?”
- **Hebrew:** <span dir="rtl" lang="he">וַתֵּלַ֣כְנָה שְׁתֵּיהֶ֔ם עַד־בֹּאָ֖נָה בֵּ֣ית לָ֑חֶם וַיְהִ֗י כְּבֹאָ֨נָה֙ בֵּ֣ית לֶ֔חֶם וַתֵּהֹ֤ם כָּל־הָעִיר֙ עֲלֵיהֶ֔ן וַתֹּאמַ֖רְנָה הֲזֹ֥את נָעֳמִֽי׃</span>
- **Hebrew, literally:** And the two of them walked until their coming to Bethlehem. And it happened as they came to Bethlehem that the whole city was stirred/in uproar over them, and they [the women, 3fp] said, 'Is this Naomi?'
- **Suggested:** So the two of them went on until they came to Bethlehem. When they entered Bethlehem, the whole town was stirred because of them, and the women asked, “Is this Naomi?”
- **Why:** וַתֹּאמַרְנָה is explicitly 3rd-person feminine plural ('the women said/asked'), matching Naomi's feminine-plural addressees in vv. 20–21; WEB's gender-neutral 'they asked' omits this detail.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): supported.** NET explicitly notes that the 3fp verb identifies the women of Bethlehem as the speakers.

### Ruth 2:1 — MINOR

*Issue:* archaism, consistency · *confidence:* high

- **WEB:** Naomi had a relative of her husband’s, a mighty man of wealth, of the family of Elimelech, and his name was Boaz.
- **Hebrew:** <span dir="rtl" lang="he">וּֽלְנָעֳמִ֞י מוֹדַ֣ע לְאִישָׁ֗הּ אִ֚ישׁ גִּבּ֣וֹר חַ֔יִל מִמִּשְׁפַּ֖חַת אֱלִימֶ֑לֶךְ וּשְׁמ֖וֹ בֹּֽעַז׃</span>
  - ketiv/qere: ketiv-qere — ketiv `מידע` / qere `מוֹדַ֣ע`
- **Hebrew, literally:** And Naomi had a relative (qere מוֹדַע; ketiv מידע 'acquaintance') of her husband, a man of standing/worth/means (אִישׁ גִּבּוֹר חַיִל), from the clan of Elimelech, and his name was Boaz.
- **Suggested:** Now Naomi had a relative on her husband’s side, a prominent man of standing [or: a worthy man of means], from the clan of Elimelech, whose name was Boaz.
- **Why:** 'A mighty man of wealth' is an ASV archaism that narrows חַיִל purely to money and severs the verbal parallel with Ruth as אֵשֶׁת חַיִל ('worthy woman', 3:11) and עֲשֵׂה־חַיִל (4:11).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET notes the qere *moda'* ('relative') and renders 'a prominent rich man' (literally 'a man mighty in substance'), recognizing social standing alongside wealth.

### Ruth 2:7 — MINOR

*Issue:* ambiguity silently resolved, accuracy · *confidence:* high

- **WEB:** She said, ‘Please let me glean and gather after the reapers among the sheaves.’ So she came, and has continued even from the morning until now, except that she rested a little in the house.”
- **Hebrew:** <span dir="rtl" lang="he">וַתֹּ֗אמֶר אֲלַקֳטָה־נָּא֙ וְאָסַפְתִּ֣י בָֽעֳמָרִ֔ים אַחֲרֵ֖י הַקּוֹצְרִ֑ים וַתָּב֣וֹא וַֽתַּעֲמ֗וֹד מֵאָ֤ז הַבֹּ֨קֶר֙ וְעַד־עַ֔תָּה זֶ֛ה שִׁבְתָּ֥הּ הַבַּ֖יִת מְעָֽט׃</span>
- **Hebrew, literally:** And she said, 'Please let me glean and gather among the sheaves behind the reapers.' So she came and has stayed/stood from morning until now; this [is] her sitting [in] the shelter/house a little (זֶה שִׁבְתָּהּ הַבַּיִת מְעָט).
- **Suggested:** She asked, ‘Please let me glean and gather among the sheaves behind the reapers.’ So she came and has been on her feet from morning until now, with only a brief rest in the field shelter [footnote: Hebrew text of the last clause is difficult].
- **Why:** WEB supplies 'except that' (absent in Hebrew), translates field shelter הַבַּיִת misleadingly as 'the house', and gives no hint of one of Ruth's most famous textual/syntactic cruxes.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET's textual and translation notes discuss the difficult MT clause *zeh shivtah habbayit me'at* (and LXX variants) and explain *habbayit* here as a field shelter/hut.

### Ruth 2:9 — MINOR

*Issue:* omission, archaism · *confidence:* high

- **WEB:** Let your eyes be on the field that they reap, and go after them. Haven’t I commanded the young men not to touch you? When you are thirsty, go to the vessels, and drink from that which the young men have drawn.”
- **Hebrew:** <span dir="rtl" lang="he">עֵינַ֜יִךְ בַּשָּׂדֶ֤ה אֲשֶׁר־יִקְצֹרוּן֙ וְהָלַ֣כְתִּ אַחֲרֵיהֶ֔ן הֲל֥וֹא צִוִּ֛יתִי אֶת־הַנְּעָרִ֖ים לְבִלְתִּ֣י נָגְעֵ֑ךְ וְצָמִ֗ת וְהָלַכְתְּ֙ אֶל־הַכֵּלִ֔ים וְשָׁתִ֕ית מֵאֲשֶׁ֥ר יִשְׁאֲב֖וּן הַנְּעָרִֽים׃</span>
- **Hebrew, literally:** Let your eyes be on the field that they [masc. pl., the men] are reaping, and go behind them [fem. pl., the women, אַחֲרֵיהֶן]. Have I not commanded the young men not to touch/bother you? When you are thirsty, go to the water jars (הַכֵּלִים) and drink from what the young men have drawn.
- **Suggested:** Keep your eyes on the field they are reaping, and follow behind the young women. Haven’t I ordered the young men not to bother you? When you are thirsty, go to the water jars and drink what the young men have drawn.
- **Why:** Hebrew shifts from 3mp יִקְצֹרוּן (male reapers) to 3fp אַחֲרֵיהֶן (female workers); WEB's 'after them' obscures this distinction, and 'vessels' is archaic for drinking-water jars (הַכֵּלִים).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET's translator notes explicitly point out the 3mp vs. 3fp gender shift ('they' = male harvesters; 'them' = female workers) and render *kelim* as 'water jars'.

### Ruth 2:10 — MINOR

*Issue:* archaism, consistency · *confidence:* high

- **WEB:** Then she fell on her face and bowed herself to the ground, and said to him, “Why have I found favor in your sight, that you should take knowledge of me, since I am a foreigner?”
- **Hebrew:** <span dir="rtl" lang="he">וַתִּפֹּל֙ עַל־פָּנֶ֔יהָ וַתִּשְׁתַּ֖חוּ אָ֑רְצָה וַתֹּ֣אמֶר אֵלָ֗יו מַדּוּעַ֩ מָצָ֨אתִי חֵ֤ן בְּעֵינֶ֨יךָ֙ לְהַכִּירֵ֔נִי וְאָּנֹכִ֖י נָכְרִיָּֽה׃</span>
- **Hebrew, literally:** And she fell on her face and bowed to the ground and said to him, 'Why have I found favor in your eyes that you should take notice of me (לְהַכִּירֵנִי), when I am a foreigner (נָכְרִיָּה)?'
- **Suggested:** Then she fell on her face, bowed to the ground, and said to him, “Why have I found favor in your eyes, that you should take notice of me, though I am a foreigner?”
- **Why:** 'Take knowledge of me' is an ASV archaism, inconsistent with WEB's own 'noticed you' for the same verb (נכר Hiphil) in 2:19, and dulls the wordplay with נָכְרִיָּה ('foreigner').
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET translates 'recognizing/taking notice of me' and highlights the paronomasia between *nakhar* (notice/recognize) and *nokhriyyah* (foreigner).

### Ruth 2:14 — SIGNIFICANT

*Issue:* accuracy, archaism · *confidence:* high

- **WEB:** At meal time Boaz said to her, “Come here, and eat some bread, and dip your morsel in the vinegar.” She sat beside the reapers, and they passed her parched grain. She ate, was satisfied, and left some of it.
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּאמֶר֩ לָ֨ה בֹ֜עַז לְעֵ֣ת הָאֹ֗כֶל גֹּ֤שִֽׁי הֲלֹם֙ וְאָכַ֣לְתְּ מִן־הַלֶּ֔חֶם וְטָבַ֥לְתְּ פִּתֵּ֖ךְ בַּחֹ֑מֶץ וַתֵּ֨שֶׁב֙ מִצַּ֣ד הַקּֽוֹצְרִ֔ים וַיִּצְבָּט־לָ֣הּ קָלִ֔י וַתֹּ֥אכַל וַתִּשְׂבַּ֖ע וַתֹּתַֽר׃</span>
- **Hebrew, literally:** And Boaz said to her at mealtime, 'Come here and eat of the bread and dip your morsel in the vinegar/sour wine.' And she sat beside the reapers, and he [3ms, וַיִּצְבָּט] handed/offered her roasted grain (קָלִי); and she ate, was satisfied, and had some left over.
- **Suggested:** At mealtime Boaz said to her, “Come here, eat some bread, and dip your morsel in the wine vinegar.” So she sat beside the reapers, and he handed her roasted grain. She ate until she was satisfied and had some left over.
- **Why:** וַיִּצְבָּט is 3rd-person masculine singular ('he [Boaz] handed/served her'), not plural; WEB's 'they passed her' erases Boaz personally serving Ruth, and 'parched grain' is archaic for roasted grain.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET renders 'He handed her some roasted grain', identifying Boaz as the singular subject of the rare verb *tsavat*.

### Ruth 2:20 — MINOR

*Issue:* ambiguity silently resolved · *confidence:* high · *see also:* G1, G5

- **WEB:** Naomi said to her daughter-in-law, “May he be blessed by the LORD, who has not abandoned his kindness to the living and to the dead.” Naomi said to her, “The man is a close relative to us, one of our near kinsmen.”
- **Hebrew:** <span dir="rtl" lang="he">וַתֹּ֨אמֶר נָעֳמִ֜י לְכַלָּתָ֗הּ בָּר֥וּךְ הוּא֙ לַיהוָ֔ה אֲשֶׁר֙ לֹא־עָזַ֣ב חַסְדּ֔וֹ אֶת־הַחַיִּ֖ים וְאֶת־הַמֵּתִ֑ים וַתֹּ֧אמֶר לָ֣הּ נָעֳמִ֗י קָר֥וֹב לָ֨נוּ֙ הָאִ֔ישׁ מִֽגֹּאֲלֵ֖נוּ הֽוּא׃</span>
- **Hebrew, literally:** And Naomi said to her daughter-in-law, 'Blessed is he by the LORD, who [the LORD or Boaz?] has not forsaken his loyal kindness (חַסְדּוֹ) with the living and with the dead.' And Naomi said to her, 'The man is close to us; he is one of our redeemers (מִגֹּאֲלֵנוּ).'
- **Suggested:** Naomi said to her daughter-in-law, “May he be blessed by the LORD, who has not abandoned his loyal kindness to the living and to the dead [footnote: Or, 'because he (Boaz) has not abandoned his kindness...'].” Naomi added, “The man is a close relative of ours, one of our kinsman-redeemers.”
- **Why:** The relative clause אֲשֶׁר לֹא־עָזַב חַסְדּוֹ is famously ambiguous between the LORD (cf. Gen 24:27) and Boaz (cf. 2 Sam 2:5); WEB's punctuation locks 'who' onto the LORD without noting the alternative (see also G1, G5).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET's translator note explicitly discusses the antecedent ambiguity of *'asher* between the LORD and Boaz, preferring Boaz on syntactic parallels with 2 Sam 2:5.

### Ruth 2:21 — MINOR

*Issue:* accuracy, ambiguity silently resolved · *confidence:* medium · *see also:* G3

- **WEB:** Ruth the Moabitess said, “Yes, he said to me, ‘You shall stay close to my young men until they have finished all my harvest.’”
- **Hebrew:** <span dir="rtl" lang="he">וַתֹּ֖אמֶר ר֣וּת הַמּוֹאֲבִיָּ֑ה גַּ֣ם ׀ כִּי־אָמַ֣ר אֵלַ֗י עִם־הַנְּעָרִ֤ים אֲשֶׁר־לִי֙ תִּדְבָּקִ֔ין עַ֣ד אִם־כִּלּ֔וּ אֵ֥ת כָּל־הַקָּצִ֖יר אֲשֶׁר־לִֽי׃</span>
- **Hebrew, literally:** And Ruth the Moabite said, 'What is more (גַּם כִּי), he said to me, "With the workers/young men (הַנְּעָרִים) who are mine you shall stay close until they have finished all the harvest that is mine."'
- **Suggested:** Ruth the Moabite said, “What is more, he even said to me, ‘Stay close to my workers [or: young men] until they have finished all my harvest.’”
- **Why:** גַּם כִּי is an additive exclamation ('What is more / He even said'), not 'Yes' (no yes/no question was asked); also masc. pl. הַנְּעָרִים may mean gender-inclusive 'workers' rather than specifically 'young men' (contrast 2:8, 2:22; see G3).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET renders *gam ki* as 'He even told me' and notes the masculine plural *na'arim* ('servants/workers') in contrast with Naomi's feminine *na'arot* in v. 22.

### Ruth 2:22 — MINOR

*Issue:* accuracy · *confidence:* high · *see also:* G4

- **WEB:** Naomi said to Ruth her daughter-in-law, “It is good, my daughter, that you go out with his maidens, and that they not harm you in any other field.”
- **Hebrew:** <span dir="rtl" lang="he">וַתֹּ֥אמֶר נָעֳמִ֖י אֶל־ר֣וּת כַּלָּתָ֑הּ ט֣וֹב בִּתִּ֗י כִּ֤י תֵֽצְאִי֙ עִם־נַ֣עֲרוֹתָ֔יו וְלֹ֥א יִפְגְּעוּ־בָ֖ךְ בְּשָׂדֶ֥ה אַחֵֽר׃</span>
- **Hebrew, literally:** And Naomi said to Ruth her daughter-in-law, 'It is good, my daughter, that you go out with his female workers (נַעֲרוֹתָיו), so that they [3mp indefinite: men/someone] do not fall upon / molest you in another field.'
- **Suggested:** Naomi said to her daughter-in-law Ruth, “It is good, my daughter, that you go out with his young women, so that you will not be harassed [or: harmed] in another field.”
- **Why:** In WEB's 'go out with his maidens, and that they not harm you', English 'they' misreads as referring back to 'his maidens', whereas Hebrew 3mp יִפְגְּעוּ is an indefinite masculine subject ('men/someone'; see G4).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET uses an impersonal passive ('so you won't be harassed/molested') and explains that Naomi shifts back to feminine *na'arot* out of concern for Ruth's physical safety among men.

### Ruth 3:1 — MINOR

*Issue:* accuracy, archaism · *confidence:* medium

- **WEB:** Naomi her mother-in-law said to her, “My daughter, shall I not seek rest for you, that it may be well with you?
- **Hebrew:** <span dir="rtl" lang="he">וַתֹּ֥אמֶר לָ֖הּ נָעֳמִ֣י חֲמוֹתָ֑הּ בִּתִּ֞י הֲלֹ֧א אֲבַקֶּשׁ־לָ֛ךְ מָנ֖וֹחַ אֲשֶׁ֥ר יִֽיטַב־לָֽךְ׃</span>
- **Hebrew, literally:** And Naomi her mother-in-law said to her, 'My daughter, should I not seek for you a resting place / secure home (מָנוֹחַ) where it will be well with you?'
- **Suggested:** Naomi her mother-in-law said to her, “My daughter, shouldn’t I seek a home [or: security] for you, where you will be well provided for?”
- **Why:** Without 'house of a husband' (cf. 1:9), 'seek rest for you' sounds like leisure or sleep in modern English rather than marriage and household security (מָנוֹחַ).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): supported.** NET renders 'find a home for you so you will be secure', explaining *manoach* as marital security and noting the rhetorical question's strong affirmative sense.

### Ruth 3:2 — MINOR

*Issue:* consistency · *confidence:* high · *see also:* G2, G4

- **WEB:** Now isn’t Boaz our kinsman, with whose maidens you were? Behold, he will be winnowing barley tonight on the threshing floor.
- **Hebrew:** <span dir="rtl" lang="he">וְעַתָּ֗ה הֲלֹ֥א בֹ֨עַז֙ מֹֽדַעְתָּ֔נוּ אֲשֶׁ֥ר הָיִ֖ית אֶת־נַעֲרוֹתָ֑יו הִנֵּה־ה֗וּא זֹרֶ֛ה אֶת־גֹּ֥רֶן הַשְּׂעֹרִ֖ים הַלָּֽיְלָה׃</span>
- **Hebrew, literally:** And now, is not Boaz our relative (מֹדַעְתָּנוּ), with whose female workers you were? Look (הִנֵּה), he is winnowing the threshing floor of barley tonight.
- **Suggested:** Now isn’t Boaz our close relative, whose young women you were with? Look, he will be winnowing barley tonight on the threshing floor.
- **Why:** מֹדַעְתָּנוּ is from ידע (same root as מוֹדַע 'relative' in 2:1), not גֹּאֵל; rendering it 'kinsman' conflates it with WEB's term for גֹּאֵל (see also G2, G4).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): supported.** NET translates 'our close relative', keeping it distinct from *go'el* ('guardian/redeemer').

### Ruth 3:3 — MINOR

*Issue:* archaism, accuracy · *confidence:* high

- **WEB:** Therefore wash yourself, anoint yourself, get dressed, and go down to the threshing floor; but don’t make yourself known to the man until he has finished eating and drinking.
- **Hebrew:** <span dir="rtl" lang="he">וְרָחַ֣צְתְּ ׀ וָסַ֗כְתְּ וְשַׂ֧מְתְּ שִׂמְלֹתַ֛יִךְ עָלַ֖יִךְ וְיָרַ֣דְתְּ הַגֹּ֑רֶן אַל־תִּוָּדְעִ֣י לָאִ֔ישׁ עַ֥ד כַּלֹּת֖וֹ לֶאֱכֹ֥ל וְלִשְׁתּֽוֹת׃</span>
  - ketiv/qere: ketiv-qere — ketiv `שמלתך` / qere `שִׂמְלֹתַ֛יִךְ`
  - ketiv/qere: ketiv-qere — ketiv `וירדתי` / qere `וְיָרַ֣דְתְּ`
- **Hebrew, literally:** So wash yourself and oil/perfume yourself (וָסַכְתְּ) and put your garments/cloak (qere שִׂמְלֹתַיִךְ; ketiv sg. שמלתך) upon yourself, and go down to the threshing floor; do not make yourself known to the man until he finishes eating and drinking.
- **Suggested:** So wash yourself, put on perfume, put on your best clothes, and go down to the threshing floor; but don’t let the man know you are there until he has finished eating and drinking.
- **Why:** 'Anoint yourself' sounds liturgical in modern English for everyday cosmetic oil/perfume (סוך), and 'get dressed' obscures the sense of changing out of work/widow's attire into her best cloak/garments.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): supported.** NET renders 'put on some perfume, and get dressed in your best clothes', explaining these preparations mark a transition out of mourning/working-class attire.

### Ruth 3:9 — MINOR

*Issue:* consistency, omission · *confidence:* medium · *see also:* G1

- **WEB:** He said, “Who are you?” She answered, “I am Ruth your servant. Therefore spread the corner of your garment over your servant; for you are a near kinsman.”
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּ֖אמֶר מִי־אָ֑תּ וַתֹּ֗אמֶר אָנֹכִי֙ ר֣וּת אֲמָתֶ֔ךָ וּפָרַשְׂתָּ֤ כְנָפֶ֨ךָ֙ עַל־אֲמָ֣תְךָ֔ כִּ֥י גֹאֵ֖ל אָֽתָּה׃</span>
- **Hebrew, literally:** And he said, 'Who are you?' And she said, 'I am Ruth your maidservant (אֲמָתֶךָ); spread your wing / edge of your garment (כְנָפֶךָ) over your maidservant, for you are a redeemer (גֹאֵל).'
- **Suggested:** He said, “Who are you?” She answered, “I am Ruth, your servant. Spread the edge [or: wing] of your garment over your servant [footnote: Hebrew 'wing', echoing 2:12], for you are a kinsman-redeemer.”
- **Why:** While 'corner of your garment' is accurate for the marriage-protection idiom, it obscures the deliberate echo of 'under whose wings' (כְּנָפָיו, 2:12) without a note, and 'servant' flattens Ruth's shift from lower-status שִׁפְחָה (2:13) to marriageable אָמָה (see G1).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): supported.** NET notes both the *kanaf* ('wing/garment') marriage idiom and the deliberate lexical shift from *shifkhah* (2:13) to the higher-status term *'amah* here.

### Ruth 3:10 — MINOR

*Issue:* archaism · *confidence:* high · *see also:* G5

- **WEB:** He said, “You are blessed by the LORD, my daughter. You have shown more kindness in the latter end than at the beginning, because you didn’t follow young men, whether poor or rich.
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּ֗אמֶר בְּרוּכָ֨ה אַ֤תְּ לַֽיהוָה֙ בִּתִּ֔י הֵיטַ֛בְתְּ חַסְדֵּ֥ךְ הָאַחֲר֖וֹן מִן־הָרִאשׁ֑וֹן לְבִלְתִּי־לֶ֗כֶת אַחֲרֵי֙ הַבַּ֣חוּרִ֔ים אִם־דַּ֖ל וְאִם־עָשִֽׁיר׃</span>
- **Hebrew, literally:** And he said, 'Blessed are you by the LORD, my daughter; you have made your latter loyal kindness (חַסְדֵּךְ הָאַחֲרוֹן) better than the first, by not going after the young men, whether poor or rich.'
- **Suggested:** He said, “May you be blessed by the LORD, my daughter. This latest act of loyal kindness is even greater than the first, because you did not go after young men, whether poor or rich.”
- **Why:** 'In the latter end than at the beginning' is an awkward ASV archaism for a simple comparison between Ruth's first and latest acts of חֶסֶד (see G5).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): supported.** NET renders cleanly as 'this latest act of loyalty is even greater than the first'.

### Ruth 3:11 — MINOR

*Issue:* archaism, accuracy · *confidence:* high

- **WEB:** Now, my daughter, don’t be afraid. I will do to you all that you say; for all the city of my people knows that you are a worthy woman.
- **Hebrew:** <span dir="rtl" lang="he">וְעַתָּ֗ה בִּתִּי֙ אַל־תִּ֣ירְאִ֔י כֹּ֥ל אֲשֶׁר־תֹּאמְרִ֖י אֶֽעֱשֶׂה־לָּ֑ךְ כִּ֤י יוֹדֵ֨עַ֙ כָּל־שַׁ֣עַר עַמִּ֔י כִּ֛י אֵ֥שֶׁת חַ֖יִל אָֽתְּ׃</span>
- **Hebrew, literally:** And now, my daughter, do not fear; all that you say I will do for you (אֶעֱשֶׂה־לָּךְ), for the whole gate of my people knows that you are a woman of worth/noble character (אֵשֶׁת חַיִל).
- **Suggested:** Now, my daughter, don’t be afraid. I will do for you all that you ask, for all my fellow townspeople know that you are a worthy woman.
- **Why:** Rendering אֶעֱשֶׂה־לָּךְ as 'do to you' instead of 'do for you' is archaic and sounds unintendedly ominous in modern English.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): partially supported.** NET translates 'do for you everything you are asking' (its translator note focuses on the imperfect's volitional nuance 'intend to do' rather than the preposition).

### Ruth 3:13 — MINOR

*Issue:* accuracy, consistency · *confidence:* high · *see also:* G1

- **WEB:** Stay this night, and in the morning, if he will perform for you the part of a kinsman, good. Let him do the kinsman’s duty. But if he will not do the duty of a kinsman for you, then I will do the duty of a kinsman for you, as the LORD lives. Lie down until the morning.”
- **Hebrew:** <span dir="rtl" lang="he">לִ֣ינִי ׀ הַלַּ֗יְלָה וְהָיָ֤ה בַבֹּ֨קֶר֙ אִם־יִגְאָלֵ֥ךְ טוֹב֙ יִגְאָ֔ל וְאִם־לֹ֨א יַחְפֹּ֧ץ לְגָֽאֳלֵ֛ךְ וּגְאַלְתִּ֥יךְ אָנֹ֖כִי חַי־יְהוָ֑ה שִׁכְבִ֖י עַד־הַבֹּֽקֶר׃</span>
- **Hebrew, literally:** Stay tonight, and in the morning, if he will redeem you (יִגְאָלֵךְ), good—let him redeem; but if he does not desire / is not willing (לֹא יַחְפֹּץ) to redeem you, then I will redeem you, as the LORD lives. Lie down until morning.
- **Suggested:** Stay tonight, and in the morning, if he will redeem you, good—let him redeem you. But if he is not willing to redeem you, then as the LORD lives, I will redeem you. Lie down until morning.
- **Why:** In modern English 'if he will not' reads as simple future and loses the volitional verb יַחְפֹּץ ('is willing / wants to'); the fourfold 'do the kinsman's duty' also clashes with 'redeem' in ch. 4 (G1).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): supported.** NET renders 'if he is not willing to do so', explicitly preserving *chafets* alongside the *go'el* duty.

### Ruth 3:15 — MINOR

*Issue:* archaism · *confidence:* medium

- **WEB:** He said, “Bring the mantle that is on you, and hold it.” She held it; and he measured six measures of barley, and laid it on her; then he went into the city.
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּ֗אמֶר הָ֠בִי הַמִּטְפַּ֧חַת אֲשֶׁר־עָלַ֛יִךְ וְאֶֽחֳזִי־בָ֖הּ וַתֹּ֣אחֶז בָּ֑הּ וַיָּ֤מָד שֵׁשׁ־שְׂעֹרִים֙ וַיָּ֣שֶׁת עָלֶ֔יהָ וַיָּבֹ֖א הָעִֽיר׃</span>
- **Hebrew, literally:** And he said, 'Bring the shawl/cloak (הַמִּטְפַּחַת) that is on you and hold it.' And she held it, and he measured six [measures] of barley and laid it on her; and he went (וַיָּבֹא) into the city.
- **Suggested:** He said, “Hold out the shawl [or: cloak] you are wearing and grip it.” She held it, and he measured out six measures of barley and placed it on her. Then he went into the city [footnote: Some Hebrew MSS, Syriac, and Vulgate read 'she went'].
- **Why:** 'Mantle' is an archaism for מִטְפַּחַת ('shawl/cloak'); WEB rightly follows MT masculine וַיָּבֹא ('he went'), though the Vulgate/Syriac reading 'she went' merits a note in a Catholic edition.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): supported.** NET translates 'shawl' (citing 'cloak/cape') and likewise retains the harder MT masculine reading 'he went into town' while noting the textual variant.

### Ruth 3:16 — MINOR

*Issue:* ambiguity silently resolved · *confidence:* high

- **WEB:** When she came to her mother-in-law, she said, “How did it go, my daughter?” She told her all that the man had done for her.
- **Hebrew:** <span dir="rtl" lang="he">וַתָּבוֹא֙ אֶל־חֲמוֹתָ֔הּ וַתֹּ֖אמֶר מִי־אַ֣תְּ בִּתִּ֑י וַתַּ֨גֶּד־לָ֔הּ אֵ֛ת כָּל־אֲשֶׁ֥ר עָֽשָׂה־לָ֖הּ הָאִֽישׁ׃</span>
- **Hebrew, literally:** And she came to her mother-in-law, and she said, 'Who are you, my daughter?' (מִי־אַתְּ בִּתִּי). And she told her all that the man had done for her.
- **Suggested:** When she came to her mother-in-law, Naomi asked, “How did it go, my daughter?” [footnote: Literally, 'Who are you, my daughter?', echoing 3:9—i.e., 'What is your status now?'] Then Ruth told her all that the man had done for her.
- **Why:** Hebrew literally asks 'Who are you, my daughter?' (echoing Boaz's identical מִי־אָתְּ in 3:9); WEB renders the idiomatic sense 'How did it go?' without noting the literal question/status ambiguity.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): supported.** NET translates 'How did things turn out for you' while explicitly noting that Hebrew asks literally 'Who are you?', carrying the sense 'Are you his wife?'

### Ruth 4:1 — MINOR

*Issue:* accuracy · *confidence:* high · *see also:* G1, G2

- **WEB:** Now Boaz went up to the gate and sat down there. Behold, the near kinsman of whom Boaz spoke came by. Boaz said to him, “Come over here, friend, and sit down!” He came over, and sat down.
- **Hebrew:** <span dir="rtl" lang="he">וּבֹ֨עַז עָלָ֣ה הַשַּׁעַר֮ וַיֵּ֣שֶׁב שָׁם֒ וְהִנֵּ֨ה הַגֹּאֵ֤ל עֹבֵר֙ אֲשֶׁ֣ר דִּבֶּר־בֹּ֔עַז וַיֹּ֛אמֶר ס֥וּרָה שְׁבָה־פֹּ֖ה פְּלֹנִ֣י אַלְמֹנִ֑י וַיָּ֖סַר וַיֵּשֵֽׁב׃</span>
- **Hebrew, literally:** And Boaz went up to the gate and sat down there; and look (וְהִנֵּה), the redeemer of whom Boaz had spoken was passing by, and he said, 'Turn aside, sit down here, So-and-so (פְּלֹנִי אַלְמֹנִי).' And he turned aside and sat down.
- **Suggested:** Meanwhile Boaz went up to the gate and sat down there. Just then the kinsman-redeemer of whom Boaz had spoken came by. Boaz said, “Come over here and sit down, So-and-so [footnote: Hebrew 'peloni almoni', a placeholder deliberately leaving the man unnamed].” So he came over and sat down.
- **Why:** פְּלֹנִי אַלְמֹנִי means 'So-and-so / Such-and-such', not 'friend'; rendering it 'friend' invents warmth and erases the narrator's ironic anonymity for the man who refuses to preserve a dead kinsman's name (see G1, G2).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET's translator note explains that *peloni 'almoni* literally means 'such-and-such' (equivalent to 'John Doe'), intentionally keeping the closer relative anonymous.

### Ruth 4:5 — SIGNIFICANT

*Issue:* accuracy, ambiguity silently resolved · *confidence:* high · *see also:* G3

- **WEB:** Then Boaz said, “On the day you buy the field from the hand of Naomi, you must buy it also from Ruth the Moabitess, the wife of the dead, to raise up the name of the dead on his inheritance.”
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּ֣אמֶר בֹּ֔עַז בְּיוֹם־קְנוֹתְךָ֥ הַשָּׂדֶ֖ה מִיַּ֣ד נָעֳמִ֑י וּ֠מֵאֵת ר֣וּת הַמּוֹאֲבִיָּ֤ה אֵֽשֶׁת־הַמֵּת֙ קָנִ֔יתָה לְהָקִ֥ים שֵׁם־הַמֵּ֖ת עַל־נַחֲלָתֽוֹ׃</span>
  - ketiv/qere: ketiv-qere — ketiv `קניתי` / qere `קָנִ֔יתָה`
- **Hebrew, literally:** And Boaz said, 'On the day you acquire the field from the hand of Naomi, you also acquire [qere 2ms קָנִיתָה; ketiv 1cs קניתי 'I acquire'] Ruth the Moabite, the wife of the dead, to raise up the name of the dead upon his inheritance.'
- **Suggested:** Then Boaz said, “On the day you acquire the field from Naomi, you must also acquire Ruth the Moabite, the widow of the dead man, to perpetuate the name of the dead on his inheritance.”
- **Why:** WEB's 'you must buy it also from Ruth' supplies an object ('it') and turns Ruth into a co-seller of real estate rather than the widow who must be married with the land (cf. 4:10), making the purpose clause and v. 6 refusal unintelligible; also hides the ketiv/qere crux (see G3).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET's text-critical and translator notes detail the ketiv/qere crux, adopt the qere ('you must also acquire Ruth the Moabite'), and explain that marrying Ruth is the 'package deal' causing the relative to withdraw.

### Ruth 4:10 — MINOR

*Issue:* accuracy, archaism · *confidence:* medium · *see also:* G3

- **WEB:** Moreover, Ruth the Moabitess, the wife of Mahlon, I have purchased to be my wife, to raise up the name of the dead on his inheritance, that the name of the dead may not be cut off from among his brothers and from the gate of his place. You are witnesses today.”
- **Hebrew:** <span dir="rtl" lang="he">וְגַ֣ם אֶת־ר֣וּת הַמֹּאֲבִיָּה֩ אֵ֨שֶׁת מַחְל֜וֹן קָנִ֧יתִי לִ֣י לְאִשָּׁ֗ה לְהָקִ֤ים שֵׁם־הַמֵּת֙ עַל־נַ֣חֲלָת֔וֹ וְלֹא־יִכָּרֵ֧ת שֵׁם־הַמֵּ֛ת מֵעִ֥ם אֶחָ֖יו וּמִשַּׁ֣עַר מְקוֹמ֑וֹ עֵדִ֥ים אַתֶּ֖ם הַיּֽוֹם׃</span>
- **Hebrew, literally:** And also Ruth the Moabite, the wife of Mahlon, I have acquired (קָנִיתִי) for myself as a wife, to raise up the name of the dead upon his inheritance, so that the name of the dead will not be cut off from among his brothers and from the gate of his place. You are witnesses today.
- **Suggested:** Moreover, I have also acquired Ruth the Moabite, the widow of Mahlon, as my wife, to raise up the name of the dead on his inheritance, so that the name of the dead may not be cut off from among his relatives and from the gate of his hometown. You are witnesses today.
- **Why:** Rendering קָנִיתִי as 'purchased' gives the broad legal verb קנה ('acquire/obtain') an anachronistically commercial ring when applied to Ruth (see G3).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): not addressed.** NET translates 'I have also acquired Ruth the Moabite' consistently with vv. 4–5, 9, though its translator notes do not specifically comment on 'purchased' vs. 'acquired'.

### Ruth 4:11 — SIGNIFICANT

*Issue:* accuracy, archaism · *confidence:* high

- **WEB:** All the people who were in the gate, and the elders, said, “We are witnesses. May the LORD make the woman who has come into your house like Rachel and like Leah, which both built the house of Israel; and treat you worthily in Ephrathah, and be famous in Bethlehem.
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּ֨אמְר֜וּ כָּל־הָעָ֧ם אֲשֶׁר־בַּשַּׁ֛עַר וְהַזְּקֵנִ֖ים עֵדִ֑ים יִתֵּן֩ יְהוָ֨ה אֶֽת־הָאִשָּׁ֜ה הַבָּאָ֣ה אֶל־בֵּיתֶ֗ךָ כְּרָחֵ֤ל ׀ וּכְלֵאָה֙ אֲשֶׁ֨ר בָּנ֤וּ שְׁתֵּיהֶם֙ אֶת־בֵּ֣ית יִשְׂרָאֵ֔ל וַעֲשֵׂה־חַ֣יִל בְּאֶפְרָ֔תָה וּקְרָא־שֵׁ֖ם בְּבֵ֥ית לָֽחֶם׃</span>
- **Hebrew, literally:** And all the people who were in the gate and the elders said, 'Witnesses! May the LORD make the woman coming into your house like Rachel and like Leah, who both built the house of Israel; and do worth/prosper (וַעֲשֵׂה־חַיִל, 2ms impv.) in Ephrathah, and proclaim/make a name (וּקְרָא־שֵׁם, 2ms impv.) in Bethlehem.'
- **Suggested:** All the people who were at the gate and the elders said, “We are witnesses. May the LORD make the woman who is coming into your house like Rachel and Leah, who together built up the house of Israel. May you prosper [or: act worthily] in Ephrathah and be renowned in Bethlehem.
- **Why:** Both וַעֲשֵׂה and וּקְרָא are 2ms imperatives addressed to Boaz; WEB's 'and treat you worthily' (garbling ASV's 'do thou worthily') wrongly makes the LORD the subject, and 'which both built' is archaic/ungrammatical for people.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET translates both 2ms imperatives as blessings addressed to Boaz ('May you prosper in Ephrathah and become famous in Bethlehem') and notes *'aseh-chayil* invokes prosperity or standing for Boaz.

### Ruth 4:16 — MINOR

*Issue:* archaism, accuracy · *confidence:* high

- **WEB:** Naomi took the child, laid him in her bosom, and became nurse to him.
- **Hebrew:** <span dir="rtl" lang="he">וַתִּקַּ֨ח נָעֳמִ֤י אֶת־הַיֶּ֨לֶד֙ וַתְּשִׁתֵ֣הוּ בְחֵיקָ֔הּ וַתְּהִי־ל֖וֹ לְאֹמֶֽנֶת׃</span>
- **Hebrew, literally:** And Naomi took the child and placed him in her lap/bosom (בְחֵיקָהּ), and she became a caregiver/foster-mother (לְאֹמֶנֶת) to him.
- **Suggested:** Naomi took the child, placed him on her lap, and cared for him [or: became his caregiver].
- **Why:** 'Bosom' is archaic for חֵיק ('lap/arms'), and 'became nurse to him' misleads modern readers into thinking of wet-nursing or medical nursing, whereas אֹמֶנֶת means caregiver/foster-mother.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET renders 'placed him on her lap and took care of him', noting that *'omen* denotes a dry-nurse or permanent caregiver rather than a wet-nurse.

## All verses

| Ref | Verdict | Final | Issue | Rationale |
|---|---|---|---|---|
| 1:1 | minor | minor | accuracy | Hebrew לָגוּר specifically denotes temporary residence as a resident foreigner (contrasting with יָשַׁב 'settled/lived' in 1:4); 'went to live' flattens that legal and narrative nuance. |
| 1:2 | ok | ok |  | Faithful and clear rendering of the Hebrew. |
| 1:3 | ok | ok |  | Accurate and idiomatic rendering. |
| 1:4 | ok | ok |  | Faithful; 'wives of the women of Moab' is slightly wordy for נָשִׁים מֹאֲבִיּוֹת but accurate. |
| 1:5 | ok | ok |  | Accurately captures וַתִּשָּׁאֵר ... מִן ('was left without / bereaved of'). |
| 1:6 | minor | minor | archaism, accuracy | Rendering פָקַד as 'visited' is an archaic Hebraism that sounds like a social visit in modern English rather than gracious divine intervention. |
| 1:7 | ok | ok |  | Literal and accurate. |
| 1:8 | ok | ok | (G5) | Faithful; follows the qere jussive יַעַשׂ ('May the LORD deal'). See G5 on חֶסֶד. |
| 1:9 | ok | ok |  | Faithful; 'find rest' is the basic literal sense of מְנוּחָה (contextually clarified here by 'in the house of her husband', unlike 3:1). |
| 1:10 | ok | ok |  | Accurately renders adversative/emphatic כִּי after Naomi's dismissal. |
| 1:11 | ok | ok |  | Accurate and clear. |
| 1:12 | ok | ok |  | Faithfully renders the hypothetical/conditional sequence. |
| 1:13 | minor | minor | ambiguity silently resolved, accuracy, consistency | Translating כִּי־מַר־לִי מְאֹד מִכֶּם as 'it grieves me seriously for your sakes' silently picks the least-favored causal sense of מִכֶּם, drops the key 'bitter' (מַר) motif anticipating Mara (1:20), and uses stiff English. |
| 1:14 | minor | minor | accuracy | 'Stayed with her' understates דָּבְקָה בָּהּ ('clung to her'), a strong verb of loyal/covenantal attachment (cf. Gen 2:24) that sharply contrasts Ruth with Orpah. |
| 1:15 | minor | minor | ambiguity silently resolved | אֱלֹהֶיהָ is morphologically plural ('her gods') though it can denote Chemosh as a singular of majesty; WEB renders singular 'her god' without noting the ambiguity (see also G2 on 'Behold'). |
| 1:16 | ok | ok |  | Faithful and well-rendered ('return from following' is slightly stiff for 'turn back from following', not an error). |
| 1:17 | ok | ok |  | Accurately renders the standard Hebrew self-imprecation oath formula (the elliptical כִּי clause is traditionally understood as 'if anything but death'). |
| 1:18 | ok | ok |  | Faithful; Hebrew literally says 'ceased to speak to her' (לְדַבֵּר אֵלֶיהָ), which idiomatically means 'stopped urging her' in the context of vv. 8–15. |
| 1:19 | minor | minor | omission | וַתֹּאמַרְנָה is explicitly 3rd-person feminine plural ('the women said/asked'), matching Naomi's feminine-plural addressees in vv. 20–21; WEB's gender-neutral 'they asked' omits this detail. |
| 1:20 | ok | ok |  | Faithful; WEB also provides helpful footnotes explaining the meanings of Naomi and Mara. |
| 1:21 | ok | ok |  | Faithful to MT; Qal עָנָה בְּ is the standard legal idiom 'testify against' (LXX 'humbled me' reads ענה II, which does not normally take בְּ). |
| 1:22 | ok | ok | (G3) | Faithful to the Hebrew. See G3 on 'Moabitess'. |
| 2:1 | minor | minor | archaism, consistency | 'A mighty man of wealth' is an ASV archaism that narrows חַיִל purely to money and severs the verbal parallel with Ruth as אֵשֶׁת חַיִל ('worthy woman', 3:11) and עֲשֵׂה־חַיִל (4:11). |
| 2:2 | ok | ok | (G3) | Faithful. See G3 on 'Moabitess'. |
| 2:3 | ok | ok |  | Accurate; 'she happened to come to' idiomatically renders the cognate accusative וַיִּקֶר מִקְרֶהָ. |
| 2:4 | ok | ok | (G2) | Faithful. See G2 on 'Behold'. |
| 2:5 | ok | ok | (G4) | Faithful. See G4 on 'young lady' for נַעֲרָה. |
| 2:6 | ok | ok | (G4) | Faithful. See G4 on 'lady' for נַעֲרָה. |
| 2:7 | minor | minor | ambiguity silently resolved, accuracy | WEB supplies 'except that' (absent in Hebrew), translates field shelter הַבַּיִת misleadingly as 'the house', and gives no hint of one of Ruth's most famous textual/syntactic cruxes. |
| 2:8 | ok | ok | (G4) | Faithful; 'Listen' idiomatically renders rhetorical הֲלוֹא שָׁמַעַתְּ. See G4 on 'maidens'. |
| 2:9 | minor | minor | omission, archaism | Hebrew shifts from 3mp יִקְצֹרוּן (male reapers) to 3fp אַחֲרֵיהֶן (female workers); WEB's 'after them' obscures this distinction, and 'vessels' is archaic for drinking-water jars (הַכֵּלִים). |
| 2:10 | minor | minor | archaism, consistency | 'Take knowledge of me' is an ASV archaism, inconsistent with WEB's own 'noticed you' for the same verb (נכר Hiphil) in 2:19, and dulls the wordplay with נָכְרִיָּה ('foreigner'). |
| 2:11 | ok | ok |  | Accurate and natural rendering of the Hebrew idioms. |
| 2:12 | ok | ok |  | Faithful and accurate. |
| 2:13 | ok | ok |  | Faithful; 'spoken kindly' idiomatically captures דִבַּרְתָּ עַל־לֵב (note שִׁפְחָה is specifically a female servant of lower rank than אָמָה in 3:9). |
| 2:14 | significant | significant | accuracy, archaism | וַיִּצְבָּט is 3rd-person masculine singular ('he [Boaz] handed/served her'), not plural; WEB's 'they passed her' erases Boaz personally serving Ruth, and 'parched grain' is archaic for roasted grain. |
| 2:15 | ok | ok |  | Faithful ('humiliate/embarrass' is slightly more modern than 'reproach' for תַכְלִימוּהָ, but WEB is clear). |
| 2:16 | ok | ok |  | Accurate and idiomatic. |
| 2:17 | ok | ok |  | Faithful; WEB includes an accurate metric/volume footnote for 'ephah'. |
| 2:18 | ok | ok |  | Faithful; the unmarked subject switch back to Ruth mirrors the Hebrew. |
| 2:19 | ok | ok |  | Faithful and well-rendered. |
| 2:20 | minor | minor | ambiguity silently resolved | The relative clause אֲשֶׁר לֹא־עָזַב חַסְדּוֹ is famously ambiguous between the LORD (cf. Gen 24:27) and Boaz (cf. 2 Sam 2:5); WEB's punctuation locks 'who' onto the LORD without noting the alternative (see also G1, G5). |
| 2:21 | minor | minor | accuracy, ambiguity silently resolved | גַּם כִּי is an additive exclamation ('What is more / He even said'), not 'Yes' (no yes/no question was asked); also masc. pl. הַנְּעָרִים may mean gender-inclusive 'workers' rather than specifically 'young men' (contrast 2:8, 2:22; see G3). |
| 2:22 | minor | minor | accuracy | In WEB's 'go out with his maidens, and that they not harm you', English 'they' misreads as referring back to 'his maidens', whereas Hebrew 3mp יִפְגְּעוּ is an indefinite masculine subject ('men/someone'; see G4). |
| 2:23 | ok | ok | (G4) | Faithful. See G4 on 'maidens'. |
| 3:1 | minor | minor | accuracy, archaism | Without 'house of a husband' (cf. 1:9), 'seek rest for you' sounds like leisure or sleep in modern English rather than marriage and household security (מָנוֹחַ). |
| 3:2 | minor | minor | consistency | מֹדַעְתָּנוּ is from ידע (same root as מוֹדַע 'relative' in 2:1), not גֹּאֵל; rendering it 'kinsman' conflates it with WEB's term for גֹּאֵל (see also G2, G4). |
| 3:3 | minor | minor | archaism, accuracy | 'Anoint yourself' sounds liturgical in modern English for everyday cosmetic oil/perfume (סוך), and 'get dressed' obscures the sense of changing out of work/widow's attire into her best cloak/garments. |
| 3:4 | ok | ok |  | Faithful; 'uncover his feet' rightly preserves the literal Hebrew wording (and deliberate ambiguity) of מַרְגְּלֹתָיו; follows qere 2fs וְשָׁכָבְתְּ. |
| 3:5 | ok | ok |  | Faithful (omitting qere-only 'to me' changes no meaning in English). |
| 3:6 | ok | ok |  | Accurate and natural. |
| 3:7 | ok | ok |  | Faithful and accurate. |
| 3:8 | ok | ok | (G2) | Faithful ('turned over' is smoother than 'turned himself', not an error). See G2 on 'behold'. |
| 3:9 | minor | minor | consistency, omission | While 'corner of your garment' is accurate for the marriage-protection idiom, it obscures the deliberate echo of 'under whose wings' (כְּנָפָיו, 2:12) without a note, and 'servant' flattens Ruth's shift from lower-status שִׁפְחָה (2:13) to marriageable אָמָה (see G1). |
| 3:10 | minor | minor | archaism | 'In the latter end than at the beginning' is an awkward ASV archaism for a simple comparison between Ruth's first and latest acts of חֶסֶד (see G5). |
| 3:11 | minor | minor | archaism, accuracy | Rendering אֶעֱשֶׂה־לָּךְ as 'do to you' instead of 'do for you' is archaic and sounds unintendedly ominous in modern English. |
| 3:12 | ok | ok | (G1) | Faithful (ketiv-only אִם does not alter the sense). See G1 on 'near kinsman / kinsman'. |
| 3:13 | minor | minor | accuracy, consistency | In modern English 'if he will not' reads as simple future and loses the volitional verb יַחְפֹּץ ('is willing / wants to'); the fourfold 'do the kinsman's duty' also clashes with 'redeem' in ch. 4 (G1). |
| 3:14 | ok | ok |  | Faithful (follows qere מַרְגְּלוֹתָיו and בְּטֶרֶם; 'For he said' reasonably interprets וַיֹּאמֶר as explanatory). |
| 3:15 | minor | minor | archaism | 'Mantle' is an archaism for מִטְפַּחַת ('shawl/cloak'); WEB rightly follows MT masculine וַיָּבֹא ('he went'), though the Vulgate/Syriac reading 'she went' merits a note in a Catholic edition. |
| 3:16 | minor | minor | ambiguity silently resolved | Hebrew literally asks 'Who are you, my daughter?' (echoing Boaz's identical מִי־אָתְּ in 3:9); WEB renders the idiomatic sense 'How did it go?' without noting the literal question/status ambiguity. |
| 3:17 | ok | ok |  | Faithful (omitting qere-only 'to me' changes no meaning in English). |
| 3:18 | ok | ok |  | Accurate and idiomatic rendering of אֵיךְ יִפֹּל דָּבָר. |
| 4:1 | minor | minor | accuracy | פְּלֹנִי אַלְמֹנִי means 'So-and-so / Such-and-such', not 'friend'; rendering it 'friend' invents warmth and erases the narrator's ironic anonymity for the man who refuses to preserve a dead kinsman's name (see G1, G2). |
| 4:2 | ok | ok |  | Accurate and clear. |
| 4:3 | ok | ok | (G1) | Faithful; inceptive/instantaneous perfect מָכְרָה properly describes a sale currently underway (confirmed by vv. 5, 9). See G1 on 'near kinsman'. |
| 4:4 | ok | ok | (G1) | Faithful; follows the standard 2ms reading ('if you will not redeem', supported by versions and many MSS, vs. MT 3ms יִגְאַל). See G1 on 'redeem'. |
| 4:5 | significant | significant | accuracy, ambiguity silently resolved | WEB's 'you must buy it also from Ruth' supplies an object ('it') and turns Ruth into a co-seller of real estate rather than the widow who must be married with the land (cf. 4:10), making the purpose clause and v. 6 refusal unintelligible; also hides the ketiv/qere crux (see G3). |
| 4:6 | ok | ok | (G1) | Faithful (ketiv/qere on לִגְאָל is purely orthographic). See G1 on 'near kinsman' / 'redeem'. |
| 4:7 | ok | ok | (G1) | Faithful and well modernized ('way of formalizing transactions' for הַתְּעוּדָה). See G1 on 'redeeming'. |
| 4:8 | ok | ok | (G1) | Faithful to MT (LXX adds 'and gave it to him'). See G1 on 'near kinsman'. |
| 4:9 | ok | ok |  | Accurate and clear. |
| 4:10 | minor | minor | accuracy, archaism | Rendering קָנִיתִי as 'purchased' gives the broad legal verb קנה ('acquire/obtain') an anachronistically commercial ring when applied to Ruth (see G3). |
| 4:11 | significant | significant | accuracy, archaism | Both וַעֲשֵׂה and וּקְרָא are 2ms imperatives addressed to Boaz; WEB's 'and treat you worthily' (garbling ASV's 'do thou worthily') wrongly makes the LORD the subject, and 'which both built' is archaic/ungrammatical for people. |
| 4:12 | ok | ok |  | Faithful; WEB also notes literal 'seed' in a footnote. |
| 4:13 | ok | ok |  | Faithful and clear. |
| 4:14 | ok | ok | (G1) | Faithful; note that גֹּאֵל here refers to the newborn child Obed, highlighting the awkwardness of 'near kinsman' (see G1). |
| 4:15 | ok | ok |  | Accurate and expressive rendering. |
| 4:16 | minor | minor | archaism, accuracy | 'Bosom' is archaic for חֵיק ('lap/arms'), and 'became nurse to him' misleads modern readers into thinking of wet-nursing or medical nursing, whereas אֹמֶנֶת means caregiver/foster-mother. |
| 4:17 | ok | ok |  | Accurate and faithful. |
| 4:18 | ok | ok |  | Faithful ('history of the generations' is slightly wordy for תּוֹלְדוֹת, accurate). |
| 4:19 | ok | ok |  | Accurate. |
| 4:20 | ok | ok |  | Faithful; harmonizing MT spelling שַׂלְמָה to 'Salmon' matches v. 21, 1 Chr 2:11, LXX, Vulgate, and some Hebrew MSS. |
| 4:21 | ok | ok |  | Accurate. |
| 4:22 | ok | ok |  | Accurate. |
