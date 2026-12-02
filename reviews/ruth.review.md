# Ruth — verse-by-verse review of the WEB Catholic Edition against the Hebrew

*AI-assisted pass (Claude Opus 5.5), 2026-12-02 — requires human review*

> **Status: draft.** This is an AI-assisted first pass intended to be checked by human reviewers. Every flag cites the Hebrew and records whether an independent scholarly source (NET Bible notes) supports it. Nothing here has been applied to the text.

## Method

Each verse of WEB-C compared against OSHB/WLC (reading text = qere). Verdicts: ok = faithful, no change needed; minor = defensible but improvable (nuance, archaism, consistency, unannotated choice); significant = English conveys a different meaning from the Hebrew. Flags were then cross-checked against NET Bible translator/text-critical notes (netbible.org) and, where relevant, the ASV 1901 that WEB revises.

- **English:** World English Bible, Catholic Edition (`eng-web-c`, public domain).
- **Hebrew:** Open Scriptures Hebrew Bible — Westminster Leningrad Codex with lemmas and morphology (CC BY 4.0). Reading text uses the *qere* where the Masoretes mark one.
- **Cross-check:** NET Bible notes (netbible.org, © Biblical Studies Press). Notes are paraphrased/cited, not reproduced.
- **Machine-readable output:** [`ruth.review.json`](ruth.review.json) (one record per verse). Source of judgments: [`ruth.annotations.json`](ruth.annotations.json).

## Summary

| Verdict | Initial (AI pass) | After cross-check |
|---|---:|---:|
| ok | 60 | 62 |
| minor | 23 | 21 |
| significant | 2 | 2 |
| **total** | **85** | **85** |

| Cross-check result (flagged verses) | Count |
|---|---:|
| supported | 17 |
| partially supported | 7 |
| not supported | 1 |
| not addressed | 0 |

| Issue type (flagged verses; a verse can have several) | Count |
|---|---:|
| accuracy | 10 |
| ambiguity silently resolved | 9 |
| consistency | 8 |
| archaism | 5 |

## Book-wide issues

These recur across many verses and are better decided once, as a translation-policy question, than verse by verse. Verses affected only by these are marked *ok*.

### G1. hinneh rendered "Behold"  
*archaism* · verses: 1:15, 2:4, 3:2, 3:8, 4:1

WEB keeps "Behold" (and footnotes it at 1:15). In narrative it marks a shift of viewpoint/surprise: "just then", "look", "there was". Decide once, book-wide.

### G2. go'el / ga'al (redeemer / redeem) split across several English words  
*consistency* · verses: 2:20, 3:9, 3:12, 3:13, 4:1, 4:3, 4:4, 4:6, 4:7, 4:8, 4:14

One Hebrew root (g-'-l) is rendered "near kinsman", "kinsman", "perform the part of a kinsman", "do the kinsman's duty", "redeem", "right of redemption". The book's argument turns on this root (land redemption + levirate-style marriage + the child as Naomi's go'el in 4:14). Recommend "redeemer"/"redeem" throughout with a one-time footnote ("a relative with the right and duty to buy back family land and protect the family line").

### G3. hesed rendered "kindly/kindness"  
*accuracy (nuance)* · verses: 1:8, 2:20, 3:10

WEB is consistent, which is good. "Kindness" undersells covenant loyalty; consider "faithful kindness" or "loyalty" with a glossary entry. Low priority.

### G4. "Bethlehem Judah"  
*archaism* · verses: 1:1, 1:2

Reads like a double-barrelled place name; Hebrew bet lehem yehudah = Bethlehem in Judah (distinguishing it from Bethlehem in Zebulun).

### G5. na'ar / na'arah family (young man / young woman / workers)  
*consistency* · verses: 2:5, 2:6, 2:8, 2:9, 2:15, 2:21, 2:22, 2:23, 3:2, 4:12

WEB uses "young lady", "lady", "maidens", "young woman", "servant", "young men". Hebrew uses one family of words; the narrator's play between Boaz's young men and young women (2:21-22) matters. Suggest "young woman" (2:5-6, 4:12), "young women" for the female workers, "young men" for the male workers, "foreman" for the na'ar in charge (2:5-6).

### G6. davaq (cling / keep close)  
*consistency* · verses: 1:14, 2:8, 2:21, 2:23

Same verb: "stayed with" (1:14) vs "stay close" (2:8, 2:21, 2:23). The 1:14 rendering is the weak link; see 1:14.

### G7. qanah rendered "buy" / "purchased"  
*consistency* · verses: 4:4, 4:5, 4:8, 4:9, 4:10

"Acquire" covers both the field and the marriage without implying Ruth is bought; see 4:10.

### G8. hayil (worth / strength / substance)  
*consistency* · verses: 2:1, 3:11, 4:11

Boaz is an ish gibbor hayil (2:1), Ruth an eshet hayil (3:11), and the elders bless Boaz to 'do hayil' (4:11). WEB: "mighty man of wealth" / "worthy woman" / "treat you worthily" — the pairing of Boaz and Ruth is lost.

## Flagged verses

### Ruth 1:1 — MINOR

*Issue:* accuracy, archaism · *confidence:* medium · *see also:* G4

- **WEB:** In the days when the judges judged, there was a famine in the land. A certain man of Bethlehem Judah went to live in the country of Moab with his wife and his two sons.
- **Hebrew:** <span dir="rtl" lang="he">וַיְהִ֗י בִּימֵי֙ שְׁפֹ֣ט הַשֹּׁפְטִ֔ים וַיְהִ֥י רָעָ֖ב בָּאָ֑רֶץ וַיֵּ֨לֶךְ אִ֜ישׁ מִבֵּ֧ית לֶ֣חֶם יְהוּדָ֗ה לָגוּר֙ בִּשְׂדֵ֣י מוֹאָ֔ב ה֥וּא וְאִשְׁתּ֖וֹ וּשְׁנֵ֥י בָנָֽיו׃</span>
- **Hebrew, literally:** And it was in the days of the judging of the judges, and there was a famine in the land; and a man went from Bethlehem of Judah to sojourn (lagur) in the fields of Moab — he, his wife and his two sons.
- **Suggested:** In the days when the judges ruled, there was a famine in the land, and a man from Bethlehem in Judah went to live as a resident alien in the country of Moab, he and his wife and his two sons.
- **Why:** "Went to live" drops the legal sense of gur (to reside as a foreigner), which frames the whole book's foreigner theme; "Bethlehem Judah" is an archaism (G4).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): supported.** NET renders "to live as a resident foreigner" and its note discusses gur as (temporary or permanent) residence as a foreigner; also notes LXX omits "two".

### Ruth 1:6 — MINOR

*Issue:* archaism · *confidence:* medium

- **WEB:** Then she arose with her daughters-in-law, that she might return from the country of Moab; for she had heard in the country of Moab how the LORD had visited his people in giving them bread.
- **Hebrew:** <span dir="rtl" lang="he">וַתָּ֤קָם הִיא֙ וְכַלֹּתֶ֔יהָ וַתָּ֖שָׁב מִשְּׂדֵ֣י מוֹאָ֑ב כִּ֤י שָֽׁמְעָה֙ בִּשְׂדֵ֣ה מוֹאָ֔ב כִּֽי־פָקַ֤ד יְהוָה֙ אֶת־עַמּ֔וֹ לָתֵ֥ת לָהֶ֖ם לָֽחֶם׃</span>
- **Hebrew, literally:** ...for she had heard in the fields of Moab that YHWH had attended to (paqad) his people, to give them bread/food.
- **Suggested:** ...for she had heard in the country of Moab that the LORD had come to the aid of his people by giving them food.
- **Why:** "Visited" (paqad) now reads as a social call; the sense is 'took note of and acted for'. "Bread" is defensible (Bethlehem = 'house of bread' wordplay) and could be kept.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): partially supported.** NET lists "visited" as the KJV/ASV/NASB/RSV option among several and itself chooses "shown concern"; it does not call "visited" wrong.

### Ruth 1:13 — MINOR

*Issue:* ambiguity silently resolved · *confidence:* medium

- **WEB:** would you then wait until they were grown? Would you then refrain from having husbands? No, my daughters, for it grieves me seriously for your sakes, for the LORD’s hand has gone out against me.”
- **Hebrew:** <span dir="rtl" lang="he">הֲלָהֵ֣ן ׀ תְּשַׂבֵּ֗רְנָה עַ֚ד אֲשֶׁ֣ר יִגְדָּ֔לוּ הֲלָהֵן֙ תֵּֽעָגֵ֔נָה לְבִלְתִּ֖י הֱי֣וֹת לְאִ֑ישׁ אַ֣ל בְּנֹתַ֗י כִּֽי־מַר־לִ֤י מְאֹד֙ מִכֶּ֔ם כִּֽי־יָצְאָ֥ה בִ֖י יַד־יְהוָֽה׃</span>
- **Hebrew, literally:** ...No, my daughters, for it is very bitter to me from you (ki mar li me'od mikkem), for the hand of YHWH has gone out against me.
- **Suggested:** ...No, my daughters; my bitterness is too much for you to share, for the LORD's hand has gone out against me. [fn: Or "it is far more bitter for me than for you" or "I am very grieved for your sake"]
- **Why:** mikkem is famously ambiguous (comparative 'more than you', causal 'because of you', or 'too much for you'); WEB silently takes the KJV/ASV causal reading.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): supported.** NET's note lists three readings and argues the KJV/ASV-type reading WEB follows fits the context worst; prefers "my bitterness is too much for you" (cf. NAB, NRSV).

### Ruth 1:14 — MINOR

*Issue:* accuracy, consistency · *confidence:* high · *see also:* G6

- **WEB:** They lifted up their voices and wept again; then Orpah kissed her mother-in-law, but Ruth stayed with her.
- **Hebrew:** <span dir="rtl" lang="he">וַתִּשֶּׂ֣נָה קוֹלָ֔ן וַתִּבְכֶּ֖ינָה ע֑וֹד וַתִּשַּׁ֤ק עָרְפָּה֙ לַחֲמוֹתָ֔הּ וְר֖וּת דָּ֥בְקָה בָּֽהּ׃</span>
- **Hebrew, literally:** ...but Ruth clung (davqah) to her.
- **Suggested:** ...but Ruth clung to her.
- **Why:** davaq is a strong commitment verb (cf. Gen 2:24); "stayed with" flattens Ruth's defining act and breaks the davaq chain with 2:8, 2:21, 2:23 (G6). ASV had "clave unto her".
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): supported.** NET: "clung tightly"; study note says the expression suggests strong commitment (citing Hubbard).

### Ruth 1:18 — MINOR → OK after cross-check

*Issue:* ambiguity silently resolved · *confidence:* low

- **WEB:** When Naomi saw that she was determined to go with her, she stopped urging her.
- **Hebrew:** <span dir="rtl" lang="he">וַתֵּ֕רֶא כִּֽי־מִתְאַמֶּ֥צֶת הִ֖יא לָלֶ֣כֶת אִתָּ֑הּ וַתֶּחְדַּ֖ל לְדַבֵּ֥ר אֵלֶֽיהָ׃</span>
- **Hebrew, literally:** ...and she ceased to speak to her (vatehdal ledabber eleha).
- **Suggested:** ...she said no more to her.
- **Why:** Hebrew says only that Naomi 'stopped speaking to her'; "urging" supplies an interpretation and closes off a reading of Naomi's silence.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): not supported.** NET (following Bush, WBC) says the phrase does not imply silence and simply means Naomi stopped trying to convince her — i.e. WEB's interpretation is the mainstream one. Flag withdrawn; literal rendering remains an option.

### Ruth 1:19 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB:** So they both went until they came to Bethlehem. When they had come to Bethlehem, all the city was excited about them, and they asked, “Is this Naomi?”
- **Hebrew:** <span dir="rtl" lang="he">וַתֵּלַ֣כְנָה שְׁתֵּיהֶ֔ם עַד־בֹּאָ֖נָה בֵּ֣ית לָ֑חֶם וַיְהִ֗י כְּבֹאָ֨נָה֙ בֵּ֣ית לֶ֔חֶם וַתֵּהֹ֤ם כָּל־הָעִיר֙ עֲלֵיהֶ֔ן וַתֹּאמַ֖רְנָה הֲזֹ֥את נָעֳמִֽי׃</span>
- **Hebrew, literally:** ...and all the town was stirred over them, and they [fem. pl., vatomarnah] said, 'Is this Naomi?'
- **Suggested:** ...the whole town was stirred because of them, and the women said, "Can this be Naomi?"
- **Why:** The verb is 3rd feminine plural — the women speak, as the women frame the book again in 4:14-17; WEB's "they asked" hides this.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): supported.** NET note: verb is 3fp, indicating the women of the village are the subject; NET supplies "The women of the village".

### Ruth 1:21 — MINOR → OK after cross-check

*Issue:* ambiguity silently resolved · *confidence:* medium

- **WEB:** I went out full, and the LORD has brought me home again empty. Why do you call me Naomi, since the LORD has testified against me, and the Almighty has afflicted me?”
- **Hebrew:** <span dir="rtl" lang="he">אֲנִי֙ מְלֵאָ֣ה הָלַ֔כְתִּי וְרֵיקָ֖ם הֱשִׁיבַ֣נִי יְהוָ֑ה לָ֣מָּה תִקְרֶ֤אנָה לִי֙ נָעֳמִ֔י וַֽיהוָה֙ עָ֣נָה בִ֔י וְשַׁדַּ֖י הֵ֥רַֽע לִֽי׃</span>
- **Hebrew, literally:** ...YHWH has answered/testified against me ('anah vi), and Shaddai has done evil to me.
- **Suggested:** Keep the text; add footnote: "LXX, Syriac and Vulgate read 'has humbled/afflicted me' (vocalizing 'innah)."
- **Why:** WEB follows the Masoretic vocalization without noting that the ancient versions (incl. the Vulgate, relevant for a Catholic edition) read 'afflicted me'.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): partially supported.** NET confirms the LXX reading but defends the MT "testified against me" (legal idiom with bet; 'afflict' never takes its object with bet). So WEB's text choice holds; only the footnote suggestion survives.

### Ruth 2:1 — MINOR

*Issue:* archaism, consistency · *confidence:* medium · *see also:* G8

- **WEB:** Naomi had a relative of her husband’s, a mighty man of wealth, of the family of Elimelech, and his name was Boaz.
- **Hebrew:** <span dir="rtl" lang="he">וּֽלְנָעֳמִ֞י מוֹדַ֣ע לְאִישָׁ֗הּ אִ֚ישׁ גִּבּ֣וֹר חַ֔יִל מִמִּשְׁפַּ֖חַת אֱלִימֶ֑לֶךְ וּשְׁמ֖וֹ בֹּֽעַז׃</span>
  - ketiv/qere: ketiv-qere — ketiv `מידע` / qere `מוֹדַ֣ע`
- **Hebrew, literally:** Naomi had a relative (qere moda'; ketiv meyudda' 'acquaintance') of her husband's, a man mighty in worth (gibbor hayil), of the clan of Elimelech, and his name was Boaz.
- **Suggested:** Naomi had a relative on her husband's side, a man of standing and worth from the clan of Elimelech, whose name was Boaz.
- **Why:** "Mighty man of wealth" is KJV-era phrasing and narrows hayil to money, losing the deliberate match with Ruth as an eshet hayil in 3:11 (G8).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): partially supported.** NET gives the literal "a man mighty in substance" and renders "wealthy, prominent man"; it does not discuss the 2:1/3:11 link, so that part of the flag is the reviewer's own.

### Ruth 2:7 — MINOR

*Issue:* ambiguity silently resolved · *confidence:* medium

- **WEB:** She said, ‘Please let me glean and gather after the reapers among the sheaves.’ So she came, and has continued even from the morning until now, except that she rested a little in the house.”
- **Hebrew:** <span dir="rtl" lang="he">וַתֹּ֗אמֶר אֲלַקֳטָה־נָּא֙ וְאָסַפְתִּ֣י בָֽעֳמָרִ֔ים אַחֲרֵ֖י הַקּוֹצְרִ֑ים וַתָּב֣וֹא וַֽתַּעֲמ֗וֹד מֵאָ֤ז הַבֹּ֨קֶר֙ וְעַד־עַ֔תָּה זֶ֛ה שִׁבְתָּ֥הּ הַבַּ֖יִת מְעָֽט׃</span>
- **Hebrew, literally:** She said, 'Let me glean and gather among the sheaves after the reapers.' And she came and has stood from the morning until now; this her sitting [in] the house [is] little.
- **Suggested:** Keep WEB's sense; add footnote: "The end of this verse is obscure in Hebrew (lit. 'this her sitting the house a little'); the Greek reads 'she has not rested in the field even a little.'"
- **Why:** One of the most obscure lines in Ruth; WEB's smooth "except that she rested a little in the house" presents a conjectural reading as plain text.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET calls the syntax awkward and the meaning uncertain, lists several reconstructions (Bush's emendation, deletion of 'the house' as dittography, LXX 'in the field'), and reads 'house' as a field shelter.

### Ruth 2:10 — MINOR

*Issue:* archaism · *confidence:* high

- **WEB:** Then she fell on her face and bowed herself to the ground, and said to him, “Why have I found favor in your sight, that you should take knowledge of me, since I am a foreigner?”
- **Hebrew:** <span dir="rtl" lang="he">וַתִּפֹּל֙ עַל־פָּנֶ֔יהָ וַתִּשְׁתַּ֖חוּ אָ֑רְצָה וַתֹּ֣אמֶר אֵלָ֗יו מַדּוּעַ֩ מָצָ֨אתִי חֵ֤ן בְּעֵינֶ֨יךָ֙ לְהַכִּירֵ֔נִי וְאָּנֹכִ֖י נָכְרִיָּֽה׃</span>
- **Hebrew, literally:** Why have I found favor in your eyes, that you take notice of me (lehakkireni), when I am a foreigner (nokhriyyah)?
- **Suggested:** "Why have I found such favor in your eyes that you should notice me, when I am a foreigner?"
- **Why:** "Take knowledge of me" is KJV English; Hebrew puns hikkir (notice) / nokhri (foreigner), and 2:19 uses the same verb (WEB there: "noticed").
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET study note identifies the nakar/nokhri wordplay; NET renders the verb as attentiveness.

### Ruth 2:14 — MINOR

*Issue:* accuracy · *confidence:* medium

- **WEB:** At meal time Boaz said to her, “Come here, and eat some bread, and dip your morsel in the vinegar.” She sat beside the reapers, and they passed her parched grain. She ate, was satisfied, and left some of it.
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּאמֶר֩ לָ֨ה בֹ֜עַז לְעֵ֣ת הָאֹ֗כֶל גֹּ֤שִֽׁי הֲלֹם֙ וְאָכַ֣לְתְּ מִן־הַלֶּ֔חֶם וְטָבַ֥לְתְּ פִּתֵּ֖ךְ בַּחֹ֑מֶץ וַתֵּ֨שֶׁב֙ מִצַּ֣ד הַקּֽוֹצְרִ֔ים וַיִּצְבָּט־לָ֣הּ קָלִ֔י וַתֹּ֥אכַל וַתִּשְׂבַּ֖ע וַתֹּתַֽר׃</span>
- **Hebrew, literally:** ...and she sat beside the reapers, and he held out (vayyitsbat, 3ms) to her roasted grain...
- **Suggested:** ...So she sat beside the reapers, and he handed her roasted grain. She ate until she was satisfied, and had some left over.
- **Why:** The verb is masculine singular — most naturally Boaz serving her personally; WEB's "they passed her" (inherited from ASV "they reached her") changes the actor. An impersonal 'one passed' is possible, hence medium confidence. "Parched grain" is dated.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET translates "he handed her" and cites KJV/ASV-type renderings; the verb tsavat occurs only here. Morphology confirmed in OSHB (HC/Vqw3ms).

### Ruth 2:20 — MINOR

*Issue:* consistency · *confidence:* medium · *see also:* G2, G3

- **WEB:** Naomi said to her daughter-in-law, “May he be blessed by the LORD, who has not abandoned his kindness to the living and to the dead.” Naomi said to her, “The man is a close relative to us, one of our near kinsmen.”
- **Hebrew:** <span dir="rtl" lang="he">וַתֹּ֨אמֶר נָעֳמִ֜י לְכַלָּתָ֗הּ בָּר֥וּךְ הוּא֙ לַיהוָ֔ה אֲשֶׁר֙ לֹא־עָזַ֣ב חַסְדּ֔וֹ אֶת־הַחַיִּ֖ים וְאֶת־הַמֵּתִ֑ים וַתֹּ֧אמֶר לָ֣הּ נָעֳמִ֗י קָר֥וֹב לָ֨נוּ֙ הָאִ֔ישׁ מִֽגֹּאֲלֵ֖נוּ הֽוּא׃</span>
- **Hebrew, literally:** ...Blessed be he to YHWH, who has not abandoned his loyalty (hasdo) to the living and the dead... The man is near to us; he is one of our redeemers (mi-go'alenu).
- **Suggested:** ..."The man is a close relative of ours; he is one of our redeemers." [fn on go'el]
- **Why:** First occurrence of go'el; rendering it "near kinsmen" hides the legal role (and its link to "redeem" in ch. 4) at the point the reader first needs it (G2).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): partially supported.** NET notes go'el is sometimes rendered "redeemer" and explains the legal role, but itself uses "guardian". NET additionally argues the relative "who" refers to Boaz, not the LORD (cf. 2 Sam 2:5) — an ambiguity this review did NOT flag (missed issue; WEB's word order mirrors the Hebrew, but English readers will default to 'the LORD').

### Ruth 2:22 — MINOR

*Issue:* accuracy · *confidence:* medium · *see also:* G5

- **WEB:** Naomi said to Ruth her daughter-in-law, “It is good, my daughter, that you go out with his maidens, and that they not harm you in any other field.”
- **Hebrew:** <span dir="rtl" lang="he">וַתֹּ֥אמֶר נָעֳמִ֖י אֶל־ר֣וּת כַּלָּתָ֑הּ ט֣וֹב בִּתִּ֗י כִּ֤י תֵֽצְאִי֙ עִם־נַ֣עֲרוֹתָ֔יו וְלֹ֥א יִפְגְּעוּ־בָ֖ךְ בְּשָׂדֶ֥ה אַחֵֽר׃</span>
- **Hebrew, literally:** It is good, my daughter, that you go out with his young women, so that they [indefinite] do not assault/bother you (yifge'u bakh) in another field.
- **Suggested:** "It is good, my daughter, that you go out with his young women, so that no one bothers you in another field."
- **Why:** In WEB's English "they" grammatically points back to the maidens ("that they not harm you"), which the Hebrew does not mean; the subject is indefinite people.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET: "That way you will not be harmed" (cf. NRSV "otherwise you might be bothered"); NET also notes Naomi's switch to the feminine "servants".

### Ruth 3:9 — MINOR

*Issue:* accuracy, consistency · *confidence:* high · *see also:* G2

- **WEB:** He said, “Who are you?” She answered, “I am Ruth your servant. Therefore spread the corner of your garment over your servant; for you are a near kinsman.”
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּ֖אמֶר מִי־אָ֑תּ וַתֹּ֗אמֶר אָנֹכִי֙ ר֣וּת אֲמָתֶ֔ךָ וּפָרַשְׂתָּ֤ כְנָפֶ֨ךָ֙ עַל־אֲמָ֣תְךָ֔ כִּ֥י גֹאֵ֖ל אָֽתָּה׃</span>
- **Hebrew, literally:** ...I am Ruth your handmaid (amah). Spread your wing (kenafekha) over your handmaid, for you are a redeemer (go'el).
- **Suggested:** "I am Ruth, your handmaid. Spread your wing over your handmaid, for you are a redeemer." [fn: 'wing' = the corner of a garment; a gesture of marriage (cf. Ezek 16:8) echoing 2:12]
- **Why:** "Corner of your garment" is correct in sense but severs Ruth's deliberate echo of Boaz's own blessing "under whose wings" (2:12); "servant" also collapses amah here vs shifhah in 2:13, and go'el is hidden (G2).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): supported.** NET notes: Heb 'spread your wing [or skirt]'; Ezek 16:8 marriage gesture; amah is a more elevated term than shifhah in 2:13; go'el 'sometimes translated redeemer'.

### Ruth 3:13 — MINOR

*Issue:* consistency · *confidence:* medium · *see also:* G2

- **WEB:** Stay this night, and in the morning, if he will perform for you the part of a kinsman, good. Let him do the kinsman’s duty. But if he will not do the duty of a kinsman for you, then I will do the duty of a kinsman for you, as the LORD lives. Lie down until the morning.”
- **Hebrew:** <span dir="rtl" lang="he">לִ֣ינִי ׀ הַלַּ֗יְלָה וְהָיָ֤ה בַבֹּ֨קֶר֙ אִם־יִגְאָלֵ֥ךְ טוֹב֙ יִגְאָ֔ל וְאִם־לֹ֨א יַחְפֹּ֧ץ לְגָֽאֳלֵ֛ךְ וּגְאַלְתִּ֥יךְ אָנֹ֖כִי חַי־יְהוָ֑ה שִׁכְבִ֖י עַד־הַבֹּֽקֶר׃</span>
- **Hebrew, literally:** ...if he will redeem you (yig'alekh), good, let him redeem; but if he does not want to redeem you, I will redeem you, I — as YHWH lives.
- **Suggested:** "...in the morning, if he will redeem you, good — let him redeem. But if he is not willing to redeem you, then, as the LORD lives, I will redeem you. Lie down until morning."
- **Why:** Four occurrences of one verb become three different paraphrases ("perform the part of a kinsman", "do the kinsman's duty", "do the duty of a kinsman"), obscuring that this is the same act of 'redeeming' negotiated in 4:4-6 (G2).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): partially supported.** NET gives the literal 'if he redeems you… let him redeem… I will redeem you' in its notes, though its own text paraphrases as 'marry'. The consistency argument is the reviewer's.

### Ruth 3:15 — MINOR

*Issue:* ambiguity silently resolved · *confidence:* medium

- **WEB:** He said, “Bring the mantle that is on you, and hold it.” She held it; and he measured six measures of barley, and laid it on her; then he went into the city.
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּ֗אמֶר הָ֠בִי הַמִּטְפַּ֧חַת אֲשֶׁר־עָלַ֛יִךְ וְאֶֽחֳזִי־בָ֖הּ וַתֹּ֣אחֶז בָּ֑הּ וַיָּ֤מָד שֵׁשׁ־שְׂעֹרִים֙ וַיָּ֣שֶׁת עָלֶ֔יהָ וַיָּבֹ֖א הָעִֽיר׃</span>
- **Hebrew, literally:** ...and he measured six [unit unstated] of barley and put it on her, and he went (vayyavo) into the town.
- **Suggested:** Keep "he went into the city" (MT); add footnotes: "Many Hebrew manuscripts, Syriac and Vulgate: 'she went'" and "'measures' is supplied; the unit is unstated (probably a seah)."
- **Why:** WEB silently chooses the MT 'he' where the Vulgate (and KJV) read 'she', and supplies "measures" without marking it.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): supported.** NET tc note lists MT 'he went' vs many medieval mss + Syriac + Vulgate 'she went', and discusses the unstated unit (probably seahs, ~60 lb).

### Ruth 3:16 — MINOR

*Issue:* ambiguity silently resolved · *confidence:* low

- **WEB:** When she came to her mother-in-law, she said, “How did it go, my daughter?” She told her all that the man had done for her.
- **Hebrew:** <span dir="rtl" lang="he">וַתָּבוֹא֙ אֶל־חֲמוֹתָ֔הּ וַתֹּ֖אמֶר מִי־אַ֣תְּ בִּתִּ֑י וַתַּ֨גֶּד־לָ֔הּ אֵ֛ת כָּל־אֲשֶׁ֥ר עָֽשָׂה־לָ֖הּ הָאִֽישׁ׃</span>
- **Hebrew, literally:** ...and she said, 'Who are you, my daughter?' (mi-'at bitti)
- **Suggested:** "Who are you now, my daughter?" [fn: i.e. 'How did it go? — are you to be his wife?']  — or keep WEB with a footnote giving the literal.
- **Why:** Naomi literally asks 'Who are you?', probably meaning 'what is your status now?'; WEB's "How did it go?" is idiomatic but erases the question of Ruth's new identity.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): partially supported.** NET confirms the Hebrew is 'Who are you?' with the force 'Are you his wife?' (Hubbard, Bush) — but NET itself translates idiomatically ('How did things turn out for you'), so a footnote rather than a text change is the better-supported fix.

### Ruth 4:1 — MINOR

*Issue:* accuracy · *confidence:* high · *see also:* G1, G2

- **WEB:** Now Boaz went up to the gate and sat down there. Behold, the near kinsman of whom Boaz spoke came by. Boaz said to him, “Come over here, friend, and sit down!” He came over, and sat down.
- **Hebrew:** <span dir="rtl" lang="he">וּבֹ֨עַז עָלָ֣ה הַשַּׁעַר֮ וַיֵּ֣שֶׁב שָׁם֒ וְהִנֵּ֨ה הַגֹּאֵ֤ל עֹבֵר֙ אֲשֶׁ֣ר דִּבֶּר־בֹּ֔עַז וַיֹּ֛אמֶר ס֥וּרָה שְׁבָה־פֹּ֖ה פְּלֹנִ֣י אַלְמֹנִ֑י וַיָּ֖סַר וַיֵּשֵֽׁב׃</span>
- **Hebrew, literally:** ...'Turn aside, sit here, so-and-so (peloni almoni).'
- **Suggested:** "Come over here, my friend — So-and-so — and sit down!" or "Come over here and sit down, So-and-so!" [fn: the narrator withholds his name]
- **Why:** peloni almoni is a deliberate non-name — the man who will not preserve the dead man's name goes unnamed himself; WEB's "friend" (a change from ASV "such a one") erases the device.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET note explains peloni almoni as 'such and such', the narrator's refusal to name him, and lists renderings ('friend' in NASB/NIV/RSV vs 'so-and-so' in NJPS); NET uses "what's-your-name".

### Ruth 4:4 — MINOR

*Issue:* ambiguity silently resolved · *confidence:* medium · *see also:* G2, G7

- **WEB:** I thought I should tell you, saying, ‘Buy it before those who sit here, and before the elders of my people.’ If you will redeem it, redeem it; but if you will not redeem it, then tell me, that I may know. For there is no one to redeem it besides you; and I am after you.” He said, “I will redeem it.”
- **Hebrew:** <span dir="rtl" lang="he">וַאֲנִ֨י אָמַ֜רְתִּי אֶגְלֶ֧ה אָזְנְךָ֣ לֵאמֹ֗ר קְ֠נֵה נֶ֥גֶד הַֽיֹּשְׁבִים֮ וְנֶ֣גֶד זִקְנֵ֣י עַמִּי֒ אִם־תִּגְאַל֙ גְּאָ֔ל וְאִם־לֹ֨א יִגְאַ֜ל הַגִּ֣ידָה לִּ֗י וְאֵֽדְעָה֙ כִּ֣י אֵ֤ין זוּלָֽתְךָ֙ לִגְא֔וֹל וְאָנֹכִ֖י אַחֲרֶ֑יךָ וַיֹּ֖אמֶר אָנֹכִ֥י אֶגְאָֽל׃</span>
  - ketiv/qere: ketiv-qere — ketiv `ואדע` / qere `וְאֵֽדְעָה֙`
- **Hebrew, literally:** ...If you will redeem, redeem; but if he will not redeem (yig'al, 3ms), tell me, that I may know...
- **Suggested:** Keep "if you will not redeem it"; add footnote: "Hebrew 'if he will not redeem'; many manuscripts and ancient versions read 'you'."
- **Why:** WEB silently adopts the 2nd-person reading over the Masoretic 3rd person; the choice is reasonable but should be visible.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET: 'Heb but if he will not redeem'; most versions emend to 2nd person; notes Sasson's view that Boaz briefly addresses the witnesses.

### Ruth 4:5 — SIGNIFICANT

*Issue:* accuracy, ambiguity silently resolved · *confidence:* high · *see also:* G7

- **WEB:** Then Boaz said, “On the day you buy the field from the hand of Naomi, you must buy it also from Ruth the Moabitess, the wife of the dead, to raise up the name of the dead on his inheritance.”
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּ֣אמֶר בֹּ֔עַז בְּיוֹם־קְנוֹתְךָ֥ הַשָּׂדֶ֖ה מִיַּ֣ד נָעֳמִ֑י וּ֠מֵאֵת ר֣וּת הַמּוֹאֲבִיָּ֤ה אֵֽשֶׁת־הַמֵּת֙ קָנִ֔יתָה לְהָקִ֥ים שֵׁם־הַמֵּ֖ת עַל־נַחֲלָתֽוֹ׃</span>
  - ketiv/qere: ketiv-qere — ketiv `קניתי` / qere `קָנִ֔יתָה`
- **Hebrew, literally:** Boaz said: 'On the day you acquire the field from the hand of Naomi, and from (?) Ruth the Moabite, the wife of the dead, you acquire [qere qanitah; ketiv qaniti 'I acquire'] — to raise up the name of the dead on his inheritance.'
- **Suggested:** Then Boaz said, "On the day you acquire the field from Naomi, you also acquire Ruth the Moabite, the widow of the dead man, in order to raise up the dead man's name on his inheritance." [fn: Hebrew 'and from Ruth'; Vulgate and many interpreters read 'and also Ruth'. The written text (ketiv) reads 'I acquire', the read text (qere) 'you acquire'.]
- **Why:** WEB (following ASV "thou must buy it also of Ruth") makes Ruth a co-seller of the field, hiding the point of the verse — whoever takes the land takes on Ruth and the duty to raise an heir — which is what makes the nearer redeemer withdraw in 4:6 and what Boaz performs in 4:10.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET tc notes discuss both cruxes: MT u-me'et ('and from') vs BHS-suggested gam 'et ('also'), supported by Vulgate quoque and v. 9-10; and ketiv qaniti vs qere qanitah, arguing the qere is original. NET translates "you must also acquire Ruth".

### Ruth 4:10 — MINOR

*Issue:* accuracy, consistency · *confidence:* medium · *see also:* G7

- **WEB:** Moreover, Ruth the Moabitess, the wife of Mahlon, I have purchased to be my wife, to raise up the name of the dead on his inheritance, that the name of the dead may not be cut off from among his brothers and from the gate of his place. You are witnesses today.”
- **Hebrew:** <span dir="rtl" lang="he">וְגַ֣ם אֶת־ר֣וּת הַמֹּאֲבִיָּה֩ אֵ֨שֶׁת מַחְל֜וֹן קָנִ֧יתִי לִ֣י לְאִשָּׁ֗ה לְהָקִ֤ים שֵׁם־הַמֵּת֙ עַל־נַ֣חֲלָת֔וֹ וְלֹא־יִכָּרֵ֧ת שֵׁם־הַמֵּ֛ת מֵעִ֥ם אֶחָ֖יו וּמִשַּׁ֣עַר מְקוֹמ֑וֹ עֵדִ֥ים אַתֶּ֖ם הַיּֽוֹם׃</span>
- **Hebrew, literally:** And also Ruth the Moabite, the wife of Mahlon, I have acquired (qaniti) for myself as a wife...
- **Suggested:** "I have also acquired Ruth the Moabite, the widow of Mahlon, to be my wife, to raise up the dead man's name on his inheritance..."
- **Why:** qanah is the same verb used for the field; "purchased" (ASV) implies Ruth is bought as property, a connotation the legal 'acquire' avoids while keeping the parallel with v. 9 (G7).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): partially supported.** NET translates "I have also acquired Ruth" but has no note on the connotation; the argument is the reviewer's.

### Ruth 4:11 — SIGNIFICANT

*Issue:* accuracy · *confidence:* high · *see also:* G8

- **WEB:** All the people who were in the gate, and the elders, said, “We are witnesses. May the LORD make the woman who has come into your house like Rachel and like Leah, which both built the house of Israel; and treat you worthily in Ephrathah, and be famous in Bethlehem.
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּ֨אמְר֜וּ כָּל־הָעָ֧ם אֲשֶׁר־בַּשַּׁ֛עַר וְהַזְּקֵנִ֖ים עֵדִ֑ים יִתֵּן֩ יְהוָ֨ה אֶֽת־הָאִשָּׁ֜ה הַבָּאָ֣ה אֶל־בֵּיתֶ֗ךָ כְּרָחֵ֤ל ׀ וּכְלֵאָה֙ אֲשֶׁ֨ר בָּנ֤וּ שְׁתֵּיהֶם֙ אֶת־בֵּ֣ית יִשְׂרָאֵ֔ל וַעֲשֵׂה־חַ֣יִל בְּאֶפְרָ֔תָה וּקְרָא־שֵׁ֖ם בְּבֵ֥ית לָֽחֶם׃</span>
- **Hebrew, literally:** ...May YHWH make the woman coming into your house like Rachel and like Leah, who both built the house of Israel; and do worth (va'aseh hayil, imperative 2ms — addressed to Boaz) in Ephrathah, and proclaim a name in Bethlehem.
- **Suggested:** ...who together built up the house of Israel. May you prosper in Ephrathah and be renowned in Bethlehem.
- **Why:** WEB's "and treat you worthily in Ephrathah" makes the LORD the subject acting on Boaz, but va'aseh is an imperative addressed to Boaz himself; ASV had it right ("do thou worthily"), so this is a WEB modernization error. "Which both" for persons is also dated.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET: imperative following the jussive indicates purpose/result; lists renderings of 'aseh hayil (prosper / have standing / produce children / do a worthy deed) — all with Boaz as subject. Morphology confirmed in OSHB (HC/Vqv2ms).

### Ruth 4:14 — MINOR

*Issue:* consistency · *confidence:* medium · *see also:* G2

- **WEB:** The women said to Naomi, “Blessed be the LORD, who has not left you today without a near kinsman. Let his name be famous in Israel.
- **Hebrew:** <span dir="rtl" lang="he">וַתֹּאמַ֤רְנָה הַנָּשִׁים֙ אֶֽל־נָעֳמִ֔י בָּר֣וּךְ יְהוָ֔ה אֲ֠שֶׁר לֹ֣א הִשְׁבִּ֥ית לָ֛ךְ גֹּאֵ֖ל הַיּ֑וֹם וְיִקָּרֵ֥א שְׁמ֖וֹ בְּיִשְׂרָאֵֽל׃</span>
- **Hebrew, literally:** ...Blessed be YHWH who has not left you without a redeemer (go'el) today; may his name be proclaimed in Israel.
- **Suggested:** "Blessed be the LORD, who has not left you without a redeemer today! May his name be renowned in Israel."
- **Why:** The climax of the go'el theme: the newborn is Naomi's redeemer. "Near kinsman" reads as a mere genealogical fact and loses the theological payoff (G2).
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET: 'Or redeemer'; the following context shows the child is meant.

### Ruth 4:16 — MINOR

*Issue:* archaism, ambiguity silently resolved · *confidence:* medium

- **WEB:** Naomi took the child, laid him in her bosom, and became nurse to him.
- **Hebrew:** <span dir="rtl" lang="he">וַתִּקַּ֨ח נָעֳמִ֤י אֶת־הַיֶּ֨לֶד֙ וַתְּשִׁתֵ֣הוּ בְחֵיקָ֔הּ וַתְּהִי־ל֖וֹ לְאֹמֶֽנֶת׃</span>
- **Hebrew, literally:** Naomi took the child and set him in her lap/bosom, and became his caretaker ('omenet).
- **Suggested:** Naomi took the child, held him in her lap, and became his caregiver.
- **Why:** 'omenet is a guardian/foster-carer (cf. Num 11:12; 2 Sam 4:4), not a wet-nurse; modern "nurse" invites the wrong picture.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET: 'Heb his nurse, but this refers to a dry nurse'; renders "caregiver".

### Ruth 4:20 — MINOR

*Issue:* consistency · *confidence:* medium

- **WEB:** and Amminadab became the father of Nahshon, and Nahshon became the father of Salmon,
- **Hebrew:** <span dir="rtl" lang="he">וְעַמִּֽינָדָב֙ הוֹלִ֣יד אֶת־נַחְשׁ֔וֹן וְנַחְשׁ֖וֹן הוֹלִ֥יד אֶת־שַׂלְמָֽה׃</span>
- **Hebrew, literally:** ...and Nahshon fathered Salmah (salmah).
- **Suggested:** ...and Nahshon became the father of Salmah. [fn: spelled Salmon in v. 21]
- **Why:** Hebrew spells the name Salmah here and Salmon in 4:21; WEB (with ASV) harmonizes silently. Low stakes, but a project that documents every decision should not erase source variation unannounced.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** No NET note, but NET's text reads "Salmah" in 4:20 and "Salmon" in 4:21. OSHB lemmas differ (H8009 vs H8012).

## All verses

| Ref | Verdict | Final | Issue | Rationale |
|---|---|---|---|---|
| 1:1 | minor | minor | accuracy, archaism | "Went to live" drops the legal sense of gur (to reside as a foreigner), which frames the whole book's foreigner theme; "Bethlehem Judah" is an archaism (G4). |
| 1:2 | ok | ok | (G4) | Faithful; only the book-wide "Bethlehem Judah" archaism (G4). |
| 1:3 | ok | ok |  | Faithful; Hebrew "she was left, she and her two sons" is adequately rendered. |
| 1:4 | ok | ok |  | "Took for themselves wives of the women of Moab" is wordy but accurate (lit. "lifted for themselves Moabite wives"). |
| 1:5 | ok | ok |  | Faithful. Hebrew gam ("also") is only implicit; "children" (yeladeha) correctly preserves the word later echoed in 4:16 ("the child"). |
| 1:6 | minor | minor | archaism | "Visited" (paqad) now reads as a social call; the sense is 'took note of and acted for'. "Bread" is defensible (Bethlehem = 'house of bread' wordplay) and could be kept. |
| 1:7 | ok | ok |  | Faithful. |
| 1:8 | ok | ok | (G3) | Faithful; ketiv ya'aseh / qere ya'as (jussive) makes no translational difference. "Deal kindly" = 'asah hesed (G3). |
| 1:9 | ok | ok |  | Faithful; "rest" (menuhah) is worth keeping because it links to manoah in 3:1. |
| 1:10 | ok | ok |  | Faithful (ki = 'no, rather'). |
| 1:11 | ok | ok |  | Faithful. |
| 1:12 | ok | ok |  | Faithful rendering of the stacked hypotheticals. |
| 1:13 | minor | minor | ambiguity silently resolved | mikkem is famously ambiguous (comparative 'more than you', causal 'because of you', or 'too much for you'); WEB silently takes the KJV/ASV causal reading. |
| 1:14 | minor | minor | accuracy, consistency | davaq is a strong commitment verb (cf. Gen 2:24); "stayed with" flattens Ruth's defining act and breaks the davaq chain with 2:8, 2:21, 2:23 (G6). ASV had "clave unto her". |
| 1:15 | ok | ok | (G1) | Accurate: shavah is accented as a perfect ("has gone back"); "her god" (Chemosh) is a reasonable reading of elohehah. "Behold" is book-wide (G1). |
| 1:16 | ok | ok |  | Faithful; "stay" for lun (lodge for the night) is acceptable. |
| 1:17 | ok | ok |  | Standard rendering of the oath formula; "if anything but death" interprets ki ha-mavet yafrid (lit. 'for/if death separates') in the conventional way. "And more also" is slightly dated. |
| 1:18 | minor | ok | ambiguity silently resolved | Hebrew says only that Naomi 'stopped speaking to her'; "urging" supplies an interpretation and closes off a reading of Naomi's silence. |
| 1:19 | minor | minor | accuracy | The verb is 3rd feminine plural — the women speak, as the women frame the book again in 4:14-17; WEB's "they asked" hides this. |
| 1:20 | ok | ok |  | Faithful; "the Almighty" for Shaddai is conventional and WEB footnotes the name meanings. |
| 1:21 | minor | ok | ambiguity silently resolved | WEB follows the Masoretic vocalization without noting that the ancient versions (incl. the Vulgate, relevant for a Catholic edition) read 'afflicted me'. |
| 1:22 | ok | ok |  | Faithful; the masculine pronoun hemmah for the two women needs no English reflex. |
| 2:1 | minor | minor | archaism, consistency | "Mighty man of wealth" is KJV-era phrasing and narrows hayil to money, losing the deliberate match with Ruth as an eshet hayil in 3:11 (G8). |
| 2:2 | ok | ok |  | Faithful (cohortatives + na rendered as "let me now"). |
| 2:3 | ok | ok |  | Faithful; "happened to come" captures vayyiqer miqreha ('her chance chanced'). |
| 2:4 | ok | ok | (G1) | Faithful; "Behold" is book-wide (G1). |
| 2:5 | ok | ok | (G5) | Accurate ("To whom does this young woman belong?"); "young lady" is a register choice handled under G5. |
| 2:6 | ok | ok | (G5) | Accurate; "Moabite lady" drops 'young' (na'arah) — handled under G5. |
| 2:7 | minor | minor | ambiguity silently resolved | One of the most obscure lines in Ruth; WEB's smooth "except that she rested a little in the house" presents a conjectural reading as plain text. |
| 2:8 | ok | ok | (G5, G6) | Faithful; "Listen" well renders the rhetorical "Have you not heard?". |
| 2:9 | ok | ok | (G5) | Faithful; "after them" is feminine in Hebrew (the young women), which context makes clear. "Vessels" could be "water jars". |
| 2:10 | minor | minor | archaism | "Take knowledge of me" is KJV English; Hebrew puns hikkir (notice) / nokhri (foreigner), and 2:19 uses the same verb (WEB there: "noticed"). |
| 2:11 | ok | ok |  | Faithful; "didn't know before" renders temol shilshom idiomatically. |
| 2:12 | ok | ok |  | Faithful; "under whose wings" (kenafav) must be kept so that 3:9 can echo it. |
| 2:13 | ok | ok |  | Acceptable; note for reviewers: "servant" here is shifhah (lowest-rank maid) vs amah in 3:9 — WEB collapses the two (see 3:9). |
| 2:14 | minor | minor | accuracy | The verb is masculine singular — most naturally Boaz serving her personally; WEB's "they passed her" (inherited from ASV "they reached her") changes the actor. An impersonal 'one passed' is possible, hence medium confidence. "Parched grain" is dated. |
| 2:15 | ok | ok | (G5) | Faithful; "reproach" for hikhlim (shame, humiliate) is acceptable. |
| 2:16 | ok | ok |  | Faithful; the emphatic infinitive (shol tashollu) could be strengthened ("be sure to pull out") but nothing is lost. |
| 2:17 | ok | ok |  | Faithful; an ephah footnote (~22 litres / ~30 lb of barley) would help readers. |
| 2:18 | ok | ok |  | Accurate; the shifting "she" subjects are as ambiguous as the Hebrew (Ruth brings out the leftover roasted grain). Naming Ruth would aid clarity. |
| 2:19 | ok | ok |  | Faithful; "noticed" (makkirekh) is the right word — use it in 2:10 too. |
| 2:20 | minor | minor | consistency | First occurrence of go'el; rendering it "near kinsmen" hides the legal role (and its link to "redeem" in ch. 4) at the point the reader first needs it (G2). |
| 2:21 | ok | ok | (G5, G6) | Faithful; WEB correctly keeps Ruth's "young men" (masculine) against Naomi's "maidens" in 2:22. "Yes" for gam ki ('he even said') is weak but acceptable. |
| 2:22 | minor | minor | accuracy | In WEB's English "they" grammatically points back to the maidens ("that they not harm you"), which the Hebrew does not mean; the subject is indefinite people. |
| 2:23 | ok | ok | (G5, G6) | Faithful. |
| 3:1 | ok | ok |  | Faithful; "rest" (manoah = settled security, i.e. a home/marriage) is opaque but keeps the link to 1:9 — a footnote would serve better than paraphrase. |
| 3:2 | ok | ok | (G1, G5) | Faithful; "Behold" (G1). |
| 3:3 | ok | ok |  | Follows the qere ("your garments"; "you go down"); the ketiv weyaradti is probably an archaic 2fs spelling, not 'I will go down'. No change needed. |
| 3:4 | ok | ok |  | "Uncover his feet" is the traditional rendering of margelotav ('place of the feet' or 'legs'); the term is deliberately suggestive and a footnote ('or legs') is advisable, but the rendering is defensible. Ketiv/qere handled correctly. |
| 3:5 | ok | ok |  | Faithful; the qere-only "to me" (read but not written) adds nothing in English. |
| 3:6 | ok | ok |  | Faithful. |
| 3:7 | ok | ok |  | Accurate; "his heart was merry" (lit. 'his heart was good') may suggest tipsiness to modern readers — "he was in good spirits" is safer. Not flagged. |
| 3:8 | ok | ok | (G1) | Faithful; "turned himself" is slightly dated. "Behold" (G1). |
| 3:9 | minor | minor | accuracy, consistency | "Corner of your garment" is correct in sense but severs Ruth's deliberate echo of Boaz's own blessing "under whose wings" (2:12); "servant" also collapses amah here vs shifhah in 2:13, and go'el is hidden (G2). |
| 3:10 | ok | ok | (G3) | Faithful ("your latter hesed is better than the first"). |
| 3:11 | ok | ok | (G8) | Faithful; "worthy woman" (eshet hayil) is good — the problem is in 2:1 and 4:11 (G8). "All the city" for 'all the gate of my people' is a fair idiom. |
| 3:12 | ok | ok | (G2) | Faithful; the ketiv-only 'im (written, not read) is correctly ignored. go'el rendering per G2. |
| 3:13 | minor | minor | consistency | Four occurrences of one verb become three different paraphrases ("perform the part of a kinsman", "do the kinsman's duty", "do the duty of a kinsman"), obscuring that this is the same act of 'redeeming' negotiated in 4:4-6 (G2). |
| 3:14 | ok | ok |  | Faithful; qere "his feet" (plural) and "before" (beterem) followed. |
| 3:15 | minor | minor | ambiguity silently resolved | WEB silently chooses the MT 'he' where the Vulgate (and KJV) read 'she', and supplies "measures" without marking it. |
| 3:16 | minor | minor | ambiguity silently resolved | Naomi literally asks 'Who are you?', probably meaning 'what is your status now?'; WEB's "How did it go?" is idiomatic but erases the question of Ruth's new identity. |
| 3:17 | ok | ok |  | Faithful; "empty" (reqam) correctly echoes 1:21. The qere-only "to me" is immaterial. |
| 3:18 | ok | ok |  | Faithful ("sit" = wait; "how the matter will fall"). |
| 4:1 | minor | minor | accuracy | peloni almoni is a deliberate non-name — the man who will not preserve the dead man's name goes unnamed himself; WEB's "friend" (a change from ASV "such a one") erases the device. |
| 4:2 | ok | ok |  | Faithful. |
| 4:3 | ok | ok | (G2) | "Is selling" for the perfect makhrah is an accepted reading (performative/imminent); "our brother" for 'ahinu (relative) is literal but understandable. |
| 4:4 | minor | minor | ambiguity silently resolved | WEB silently adopts the 2nd-person reading over the Masoretic 3rd person; the choice is reasonable but should be visible. |
| 4:5 | significant | significant | accuracy, ambiguity silently resolved | WEB (following ASV "thou must buy it also of Ruth") makes Ruth a co-seller of the field, hiding the point of the verse — whoever takes the land takes on Ruth and the duty to raise an heir — which is what makes the nearer redeemer withdraw in 4:6 and what Boaz performs in 4:10. |
| 4:6 | ok | ok | (G2) | Accurate in substance; "endanger" is softer than 'ruin/impair' ('ashhit). Terminology per G2. |
| 4:7 | ok | ok | (G2) | Faithful; "formalizing transactions" is a fair rendering of te'udah ('attestation'). |
| 4:8 | ok | ok | (G2, G7) | Faithful to MT (LXX adds 'and gave it to him'). |
| 4:9 | ok | ok | (G7) | Faithful, including the Hebrew order 'Chilion and Mahlon'. |
| 4:10 | minor | minor | accuracy, consistency | qanah is the same verb used for the field; "purchased" (ASV) implies Ruth is bought as property, a connotation the legal 'acquire' avoids while keeping the parallel with v. 9 (G7). |
| 4:11 | significant | significant | accuracy | WEB's "and treat you worthily in Ephrathah" makes the LORD the subject acting on Boaz, but va'aseh is an imperative addressed to Boaz himself; ASV had it right ("do thou worthily"), so this is a WEB modernization error. "Which both" for persons is also dated. |
| 4:12 | ok | ok | (G5) | Faithful. |
| 4:13 | ok | ok |  | Faithful; "went in to her" is the standard euphemism and is clear enough. |
| 4:14 | minor | minor | consistency | The climax of the go'el theme: the newborn is Naomi's redeemer. "Near kinsman" reads as a mere genealogical fact and loses the theological payoff (G2). |
| 4:15 | ok | ok |  | Faithful; "restorer of life" (meshiv nefesh) keeps the shuv/return motif. |
| 4:16 | minor | minor | archaism, ambiguity silently resolved | 'omenet is a guardian/foster-carer (cf. Num 11:12; 2 Sam 4:4), not a wet-nurse; modern "nurse" invites the wrong picture. |
| 4:17 | ok | ok |  | Faithful to the awkward double naming; only the closing quote/period order ("Naomi”.") is a typographic nit. |
| 4:18 | ok | ok |  | Faithful; "history of the generations" is WEB's stock rendering of toledot. |
| 4:19 | ok | ok |  | Faithful. |
| 4:20 | minor | minor | consistency | Hebrew spells the name Salmah here and Salmon in 4:21; WEB (with ASV) harmonizes silently. Low stakes, but a project that documents every decision should not erase source variation unannounced. |
| 4:21 | ok | ok |  | Faithful. |
| 4:22 | ok | ok |  | Faithful. |
