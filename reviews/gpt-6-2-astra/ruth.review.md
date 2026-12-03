# Ruth — verse-by-verse review of the WEB Catholic Edition against the Hebrew

*GPT 6.2 Astra*

> **Status: draft.** This is an AI-assisted first pass intended to be checked by human reviewers. Every flag cites the Hebrew and records whether an independent scholarly source (NET Bible notes) supports it. Nothing here has been applied to the text.

## Method

I evaluated the aligned wording before consulting the other reviewers. The brief named eight previously flagged references, and the required comparison script included examples from Ruth. Literal fields give a close gloss of the clause used for the decision. A defensible main-text reading may still warrant a note.

- **English:** World English Bible, Catholic Edition (`eng-web-c`, public domain).
- **Hebrew:** Open Scriptures Hebrew Bible — Westminster Leningrad Codex with lemmas and morphology (CC BY 4.0). Reading text uses the *qere* where the Masoretes mark one.
- **Cross-check:** NET Bible notes (netbible.org, © Biblical Studies Press). Notes are paraphrased/cited, not reproduced.
- **Machine-readable output:** [`ruth.review.json`](ruth.review.json) (one record per verse). Source of judgments: [`ruth.annotations.json`](ruth.annotations.json).

## Summary

| Verdict | Initial (AI pass) | After cross-check |
|---|---:|---:|
| ok | 73 | 73 |
| minor | 10 | 10 |
| significant | 2 | 2 |
| **total** | **85** | **85** |

| Cross-check result (flagged verses) | Count |
|---|---:|
| supported | 9 |
| partially supported | 3 |
| not supported | 0 |
| not addressed | 0 |

| Issue type (flagged verses; a verse can have several) | Count |
|---|---:|
| accuracy | 6 |
| ambiguity silently resolved | 3 |
| omission | 3 |

## Book-wide issues

These recur across many verses and are better decided once, as a translation-policy question, than verse by verse. Verses affected only by these are marked *ok*.

## Flagged verses

### Ruth 1:13 — MINOR

*Issue:* ambiguity silently resolved · *confidence:* medium

- **WEB:** would you then wait until they were grown? Would you then refrain from having husbands? No, my daughters, for it grieves me seriously for your sakes, for the LORD’s hand has gone out against me.”
- **Hebrew:** <span dir="rtl" lang="he">הֲלָהֵ֣ן ׀ תְּשַׂבֵּ֗רְנָה עַ֚ד אֲשֶׁ֣ר יִגְדָּ֔לוּ הֲלָהֵן֙ תֵּֽעָגֵ֔נָה לְבִלְתִּ֖י הֱי֣וֹת לְאִ֑ישׁ אַ֣ל בְּנֹתַ֗י כִּֽי־מַר־לִ֤י מְאֹד֙ מִכֶּ֔ם כִּֽי־יָצְאָ֥ה בִ֖י יַד־יְהוָֽה׃</span>
- **Hebrew, literally:** It is very bitter to me on your account or more than to you
- **Suggested:** I find this very bitter. Add a note that Naomi may be comparing her plight with theirs.
- **Why:** The causal translation is possible, but loses the bitterness motif and the alternative comparative force of min.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): partially supported.** NET discusses both causal and comparative readings.

### Ruth 1:14 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB:** They lifted up their voices and wept again; then Orpah kissed her mother-in-law, but Ruth stayed with her.
- **Hebrew:** <span dir="rtl" lang="he">וַתִּשֶּׂ֣נָה קוֹלָ֔ן וַתִּבְכֶּ֖ינָה ע֑וֹד וַתִּשַּׁ֤ק עָרְפָּה֙ לַחֲמוֹתָ֔הּ וְר֖וּת דָּ֥בְקָה בָּֽהּ׃</span>
- **Hebrew, literally:** Ruth clung to her
- **Suggested:** But Ruth clung to her.
- **Why:** Staying describes the outcome of dabaq and loses the force of the attachment that contrasts with Orpah's farewell.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+1)): supported.** NET links Ruth's clinging to her determination.

### Ruth 2:9 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB:** Let your eyes be on the field that they reap, and go after them. Haven’t I commanded the young men not to touch you? When you are thirsty, go to the vessels, and drink from that which the young men have drawn.”
- **Hebrew:** <span dir="rtl" lang="he">עֵינַ֜יִךְ בַּשָּׂדֶ֤ה אֲשֶׁר־יִקְצֹרוּן֙ וְהָלַ֣כְתִּ אַחֲרֵיהֶ֔ן הֲל֥וֹא צִוִּ֛יתִי אֶת־הַנְּעָרִ֖ים לְבִלְתִּ֣י נָגְעֵ֑ךְ וְצָמִ֗ת וְהָלַכְתְּ֙ אֶל־הַכֵּלִ֔ים וְשָׁתִ֕ית מֵאֲשֶׁ֥ר יִשְׁאֲב֖וּן הַנְּעָרִֽים׃</span>
- **Hebrew, literally:** Follow after them (the women)
- **Suggested:** Watch the field they reap, and follow the young women.
- **Why:** After the masculine verb for reaping comes a feminine plural suffix. English naturally makes the reapers the antecedent of both.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET identifies the women as the referent of the suffix.

### Ruth 2:14 — MINOR

*Issue:* accuracy · *confidence:* medium

- **WEB:** At meal time Boaz said to her, “Come here, and eat some bread, and dip your morsel in the vinegar.” She sat beside the reapers, and they passed her parched grain. She ate, was satisfied, and left some of it.
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּאמֶר֩ לָ֨ה בֹ֜עַז לְעֵ֣ת הָאֹ֗כֶל גֹּ֤שִֽׁי הֲלֹם֙ וְאָכַ֣לְתְּ מִן־הַלֶּ֔חֶם וְטָבַ֥לְתְּ פִּתֵּ֖ךְ בַּחֹ֑מֶץ וַתֵּ֨שֶׁב֙ מִצַּ֣ד הַקּֽוֹצְרִ֔ים וַיִּצְבָּט־לָ֣הּ קָלִ֔י וַתֹּ֥אכַל וַתִּשְׂבַּ֖ע וַתֹּתַֽר׃</span>
- **Hebrew, literally:** He handed her roasted grain
- **Suggested:** Boaz passed her roasted grain.
- **Why:** The singular wayyiqtol makes this a personal act of hospitality. WEB-C assigns it to the group.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): partially supported.** NET discusses the disputed serving verb with a singular agent.

### Ruth 2:20 — MINOR

*Issue:* omission · *confidence:* high

- **WEB:** Naomi said to her daughter-in-law, “May he be blessed by the LORD, who has not abandoned his kindness to the living and to the dead.” Naomi said to her, “The man is a close relative to us, one of our near kinsmen.”
- **Hebrew:** <span dir="rtl" lang="he">וַתֹּ֨אמֶר נָעֳמִ֜י לְכַלָּתָ֗הּ בָּר֥וּךְ הוּא֙ לַיהוָ֔ה אֲשֶׁר֙ לֹא־עָזַ֣ב חַסְדּ֔וֹ אֶת־הַחַיִּ֖ים וְאֶת־הַמֵּתִ֑ים וַתֹּ֧אמֶר לָ֣הּ נָעֳמִ֗י קָר֥וֹב לָ֨נוּ֙ הָאִ֔ישׁ מִֽגֹּאֲלֵ֖נוּ הֽוּא׃</span>
- **Hebrew, literally:** The man is near to us, one of our redeemers
- **Suggested:** He is one of our family redeemers. Add a note that the kindness may be the Lord's or Boaz's.
- **Why:** The second clause adds a legal role to ordinary kinship. The relative clause also leaves its antecedent open.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+2)): supported.** NET discusses the family office and the competing antecedents.

### Ruth 3:9 — MINOR

*Issue:* omission · *confidence:* high

- **WEB:** He said, “Who are you?” She answered, “I am Ruth your servant. Therefore spread the corner of your garment over your servant; for you are a near kinsman.”
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּ֖אמֶר מִי־אָ֑תּ וַתֹּ֗אמֶר אָנֹכִי֙ ר֣וּת אֲמָתֶ֔ךָ וּפָרַשְׂתָּ֤ כְנָפֶ֨ךָ֙ עַל־אֲמָ֣תְךָ֔ כִּ֥י גֹאֵ֖ל אָֽתָּה׃</span>
- **Hebrew, literally:** Spread your wing over your servant because you are a redeemer
- **Suggested:** Spread the corner of your garment over me, for you are a family redeemer.
- **Why:** Goel gives the reason for the appeal. Mere relatedness does not identify the responsibility invoked.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): supported.** NET explains the office in its marriage and property setting.

### Ruth 3:12 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB:** Now it is true that I am a near kinsman. However, there is a kinsman nearer than I.
- **Hebrew:** <span dir="rtl" lang="he">וְעַתָּה֙ כִּ֣י אָמְנָ֔ם כִּ֥י גֹאֵ֖ל אָנֹ֑כִי וְגַ֛ם יֵ֥שׁ גֹּאֵ֖ל קָר֥וֹב מִמֶּֽנִּי׃</span>
  - ketiv/qere: ketiv-only (written, not read) — ketiv `אם` / qere `—`
- **Hebrew, literally:** I am a redeemer but one is closer
- **Suggested:** I am a family redeemer, but there is another redeemer closer than I.
- **Why:** The same legal title applies to both men. Closeness determines precedence among them.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+3)): supported.** NET applies the same family guardian term to both men.

### Ruth 4:1 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB:** Now Boaz went up to the gate and sat down there. Behold, the near kinsman of whom Boaz spoke came by. Boaz said to him, “Come over here, friend, and sit down!” He came over, and sat down.
- **Hebrew:** <span dir="rtl" lang="he">וּבֹ֨עַז עָלָ֣ה הַשַּׁעַר֮ וַיֵּ֣שֶׁב שָׁם֒ וְהִנֵּ֨ה הַגֹּאֵ֤ל עֹבֵר֙ אֲשֶׁ֣ר דִּבֶּר־בֹּ֔עַז וַיֹּ֛אמֶר ס֥וּרָה שְׁבָה־פֹּ֖ה פְּלֹנִ֣י אַלְמֹנִ֑י וַיָּ֖סַר וַיֵּשֵֽׁב׃</span>
- **Hebrew, literally:** The redeemer passed and Boaz addressed him as so-and-so
- **Suggested:** Come over and sit here, So-and-so.
- **Why:** The narrator substitutes a placeholder for the name. Friend makes the anonymity sound like Boaz's choice of greeting.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET explains the deliberate anonymity and the difficulty of reproducing it in direct speech.

### Ruth 4:4 — MINOR

*Issue:* ambiguity silently resolved · *confidence:* medium

- **WEB:** I thought I should tell you, saying, ‘Buy it before those who sit here, and before the elders of my people.’ If you will redeem it, redeem it; but if you will not redeem it, then tell me, that I may know. For there is no one to redeem it besides you; and I am after you.” He said, “I will redeem it.”
- **Hebrew:** <span dir="rtl" lang="he">וַאֲנִ֨י אָמַ֜רְתִּי אֶגְלֶ֧ה אָזְנְךָ֣ לֵאמֹ֗ר קְ֠נֵה נֶ֥גֶד הַֽיֹּשְׁבִים֮ וְנֶ֣גֶד זִקְנֵ֣י עַמִּי֒ אִם־תִּגְאַל֙ גְּאָ֔ל וְאִם־לֹ֨א יִגְאַ֜ל הַגִּ֣ידָה לִּ֗י וְאֵֽדְעָה֙ כִּ֣י אֵ֤ין זוּלָֽתְךָ֙ לִגְא֔וֹל וְאָנֹכִ֖י אַחֲרֶ֑יךָ וַיֹּ֖אמֶר אָנֹכִ֥י אֶגְאָֽל׃</span>
  - ketiv/qere: ketiv-qere — ketiv `ואדע` / qere `וְאֵֽדְעָה֙`
- **Hebrew, literally:** If he does not redeem, tell me
- **Suggested:** Keep the direct address and note that the Hebrew shifts to “if he will not redeem.”
- **Why:** The person change could mark a turn toward the witnesses. Smoothing it hides a staging possibility.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET discusses the third-person verb and its possible audience.

### Ruth 4:5 — SIGNIFICANT

*Issue:* ambiguity silently resolved · *confidence:* medium

- **WEB:** Then Boaz said, “On the day you buy the field from the hand of Naomi, you must buy it also from Ruth the Moabitess, the wife of the dead, to raise up the name of the dead on his inheritance.”
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּ֣אמֶר בֹּ֔עַז בְּיוֹם־קְנוֹתְךָ֥ הַשָּׂדֶ֖ה מִיַּ֣ד נָעֳמִ֑י וּ֠מֵאֵת ר֣וּת הַמּוֹאֲבִיָּ֤ה אֵֽשֶׁת־הַמֵּת֙ קָנִ֔יתָה לְהָקִ֥ים שֵׁם־הַמֵּ֖ת עַל־נַחֲלָתֽוֹ׃</span>
  - ketiv/qere: ketiv-qere — ketiv `קניתי` / qere `קָנִ֔יתָה`
- **Hebrew, literally:** When you acquire the field from Naomi, Ruth the dead man's wife is involved in the acquisition
- **Suggested:** When you acquire the field from Naomi, you also acquire Ruth as wife. Note the alternative seller reading and written “I acquire.”
- **Why:** WEB-C makes Ruth a second seller and leaves the marriage obligation implicit. Both the construction before her name and the person of the verb are disputed.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): partially supported.** NET considers multiple constructions and favors the marriage reading in light of the public transaction.

### Ruth 4:11 — SIGNIFICANT

*Issue:* accuracy · *confidence:* high

- **WEB:** All the people who were in the gate, and the elders, said, “We are witnesses. May the LORD make the woman who has come into your house like Rachel and like Leah, which both built the house of Israel; and treat you worthily in Ephrathah, and be famous in Bethlehem.
- **Hebrew:** <span dir="rtl" lang="he">וַיֹּ֨אמְר֜וּ כָּל־הָעָ֧ם אֲשֶׁר־בַּשַּׁ֛עַר וְהַזְּקֵנִ֖ים עֵדִ֑ים יִתֵּן֩ יְהוָ֨ה אֶֽת־הָאִשָּׁ֜ה הַבָּאָ֣ה אֶל־בֵּיתֶ֗ךָ כְּרָחֵ֤ל ׀ וּכְלֵאָה֙ אֲשֶׁ֨ר בָּנ֤וּ שְׁתֵּיהֶם֙ אֶת־בֵּ֣ית יִשְׂרָאֵ֔ל וַעֲשֵׂה־חַ֣יִל בְּאֶפְרָ֔תָה וּקְרָא־שֵׁ֖ם בְּבֵ֥ית לָֽחֶם׃</span>
- **Hebrew, literally:** Do valiantly in Ephrathah and call a name in Bethlehem
- **Suggested:** May you prosper in Ephrathah and win renown in Bethlehem.
- **Why:** The masculine singular imperative addresses Boaz. Treat you worthily changes him into the recipient of someone else's action.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET discusses multiple senses of the wish about Boaz's achievement and reputation.

### Ruth 4:14 — MINOR

*Issue:* omission · *confidence:* high

- **WEB:** The women said to Naomi, “Blessed be the LORD, who has not left you today without a near kinsman. Let his name be famous in Israel.
- **Hebrew:** <span dir="rtl" lang="he">וַתֹּאמַ֤רְנָה הַנָּשִׁים֙ אֶֽל־נָעֳמִ֔י בָּר֣וּךְ יְהוָ֔ה אֲ֠שֶׁר לֹ֣א הִשְׁבִּ֥ית לָ֛ךְ גֹּאֵ֖ל הַיּ֑וֹם וְיִקָּרֵ֥א שְׁמ֖וֹ בְּיִשְׂרָאֵֽל׃</span>
- **Hebrew, literally:** The Lord has provided a redeemer today
- **Suggested:** The Lord has given you a family redeemer today.
- **Why:** The women's blessing reuses the book's legal and familial keyword in a new generation. Mere proximity loses the echo.
- **Cross-check ([NET](https://netbible.org/bible/Ruth+4)): supported.** NET identifies the newborn's future role in supporting Naomi.

## All verses

| Ref | Verdict | Final | Issue | Rationale |
|---|---|---|---|---|
| 1:1 | ok | ok |  | The English preserves the clause’s central sense: a man went to sojourn in Moab because of famine. |
| 1:2 | ok | ok |  | The English preserves the clause’s central sense: the two sons were Ephrathites from Bethlehem. |
| 1:3 | ok | ok |  | The English preserves the clause’s central sense: naomi remained with her two sons. |
| 1:4 | ok | ok |  | The English preserves the clause’s central sense: they took Moabite wives and lived there about ten years. |
| 1:5 | ok | ok |  | The English preserves the clause’s central sense: both sons died and she survived husband and children. |
| 1:6 | ok | ok |  | The English preserves the clause’s central sense: the Lord attended to his people by giving bread. |
| 1:7 | ok | ok |  | The English preserves the clause’s central sense: the women set out to return to Judah. |
| 1:8 | ok | ok |  | The English preserves the clause’s central sense: each should return to her mother's house. |
| 1:9 | ok | ok |  | The English preserves the clause’s central sense: may each find rest in a husband's household. |
| 1:10 | ok | ok |  | The English preserves the clause’s central sense: with you we shall return to your people. |
| 1:11 | ok | ok |  | The English preserves the clause’s central sense: do I still have sons within me for husbands?. |
| 1:12 | ok | ok |  | The English preserves the clause’s central sense: even were I with a husband tonight and bore sons. |
| 1:13 | minor | minor | ambiguity silently resolved | The causal translation is possible, but loses the bitterness motif and the alternative comparative force of min. |
| 1:14 | minor | minor | accuracy | Staying describes the outcome of dabaq and loses the force of the attachment that contrasts with Orpah's farewell. |
| 1:15 | ok | ok |  | The English preserves the clause’s central sense: return after your sister-in-law. |
| 1:16 | ok | ok |  | The English preserves the clause’s central sense: where you lodge I will lodge. |
| 1:17 | ok | ok |  | The English preserves the clause’s central sense: death will divide me from you. |
| 1:18 | ok | ok |  | The English preserves the clause’s central sense: she ceased speaking to her once she saw her resolve. |
| 1:19 | ok | ok |  | The English preserves the clause’s central sense: the town stirred and the women asked whether this was Naomi. |
| 1:20 | ok | ok |  | The English preserves the clause’s central sense: shaddai has embittered my life. |
| 1:21 | ok | ok |  | The English preserves the clause’s central sense: i left full and the Lord brought me back empty. |
| 1:22 | ok | ok |  | The English preserves the clause’s central sense: they reached Bethlehem at the start of the barley harvest. |
| 2:1 | ok | ok |  | The English preserves the clause’s central sense: her husband's relative was a man of standing. |
| 2:2 | ok | ok |  | The English preserves the clause’s central sense: let me glean where I find favor. |
| 2:3 | ok | ok |  | The English preserves the clause’s central sense: by chance she came to the plot belonging to Boaz. |
| 2:4 | ok | ok |  | The English preserves the clause’s central sense: the workers return Boaz's blessing. |
| 2:5 | ok | ok |  | The English preserves the clause’s central sense: to whom does this young woman belong?. |
| 2:6 | ok | ok |  | The English preserves the clause’s central sense: she is the Moabite girl who returned with Naomi. |
| 2:7 | ok | ok |  | The English preserves the clause’s central sense: she has stood here since morning with little sitting in the shelter. |
| 2:8 | ok | ok |  | The English preserves the clause’s central sense: keep close to my female workers. |
| 2:9 | minor | minor | accuracy | After the masculine verb for reaping comes a feminine plural suffix. English naturally makes the reapers the antecedent of both. |
| 2:10 | ok | ok |  | The English preserves the clause’s central sense: why notice me when I am a foreigner?. |
| 2:11 | ok | ok |  | The English preserves the clause’s central sense: it was fully reported to me how you left your homeland. |
| 2:12 | ok | ok |  | The English preserves the clause’s central sense: may your recompense be complete under the wings of Israel's God. |
| 2:13 | ok | ok |  | The English preserves the clause’s central sense: you spoke to your servant's heart. |
| 2:14 | minor | minor | accuracy | The singular wayyiqtol makes this a personal act of hospitality. WEB-C assigns it to the group. |
| 2:15 | ok | ok |  | The English preserves the clause’s central sense: let her glean even among the sheaves without humiliation. |
| 2:16 | ok | ok |  | The English preserves the clause’s central sense: deliberately pull some stalks free for her. |
| 2:17 | ok | ok |  | The English preserves the clause’s central sense: she beat out about an ephah of barley. |
| 2:18 | ok | ok |  | The English preserves the clause’s central sense: she also handed over what remained from her meal. |
| 2:19 | ok | ok |  | The English preserves the clause’s central sense: bless the one who took notice of you. |
| 2:20 | minor | minor | omission | The second clause adds a legal role to ordinary kinship. The relative clause also leaves its antecedent open. |
| 2:21 | ok | ok |  | The English preserves the clause’s central sense: stay close to my lads through the whole harvest. |
| 2:22 | ok | ok |  | The English preserves the clause’s central sense: go with his young women so no one accosts you elsewhere. |
| 2:23 | ok | ok |  | The English preserves the clause’s central sense: she gleaned until both barley and wheat were in. |
| 3:1 | ok | ok |  | The English preserves the clause’s central sense: shall I seek a resting place for you?. |
| 3:2 | ok | ok |  | The English preserves the clause’s central sense: boaz is winnowing barley tonight. |
| 3:3 | ok | ok |  | The English preserves the clause’s central sense: wash, anoint yourself, put on your clothes and go down. |
| 3:4 | ok | ok |  | The English preserves the clause’s central sense: mark where he lies, uncover the place of his feet and lie down. |
| 3:5 | ok | ok |  | The English preserves the clause’s central sense: i will do everything you say to me. |
| 3:6 | ok | ok |  | The English preserves the clause’s central sense: she went down and followed her mother-in-law's instructions. |
| 3:7 | ok | ok |  | The English preserves the clause’s central sense: he lay at the end of the heap and she came secretly. |
| 3:8 | ok | ok |  | The English preserves the clause’s central sense: at midnight he shuddered and turned. |
| 3:9 | minor | minor | omission | Goel gives the reason for the appeal. Mere relatedness does not identify the responsibility invoked. |
| 3:10 | ok | ok |  | The English preserves the clause’s central sense: your later loyalty exceeds the first. |
| 3:11 | ok | ok |  | The English preserves the clause’s central sense: the whole gate of my people knows your worth. |
| 3:12 | minor | minor | accuracy | The same legal title applies to both men. Closeness determines precedence among them. |
| 3:13 | ok | ok |  | The English preserves the clause’s central sense: if he declines to redeem you I will do it. |
| 3:14 | ok | ok |  | The English preserves the clause’s central sense: she rose before anyone could recognize another. |
| 3:15 | ok | ok |  | The English preserves the clause’s central sense: he measured six of barley and went into town. |
| 3:16 | ok | ok |  | The English preserves the clause’s central sense: who are you, my daughter? (a question about her circumstances). |
| 3:17 | ok | ok |  | The English preserves the clause’s central sense: do not go empty to your mother-in-law. |
| 3:18 | ok | ok |  | The English preserves the clause’s central sense: sit until you know how the matter falls. |
| 4:1 | minor | minor | accuracy | The narrator substitutes a placeholder for the name. Friend makes the anonymity sound like Boaz's choice of greeting. |
| 4:2 | ok | ok |  | The English preserves the clause’s central sense: ten town elders sat down. |
| 4:3 | ok | ok |  | The English preserves the clause’s central sense: naomi is disposing of Elimelech's portion. |
| 4:4 | minor | minor | ambiguity silently resolved | The person change could mark a turn toward the witnesses. Smoothing it hides a staging possibility. |
| 4:5 | significant | significant | ambiguity silently resolved | WEB-C makes Ruth a second seller and leaves the marriage obligation implicit. Both the construction before her name and the person of the verb are disputed. |
| 4:6 | ok | ok |  | The English preserves the clause’s central sense: take my redemption right lest I impair my inheritance. |
| 4:7 | ok | ok |  | The English preserves the clause’s central sense: the sandal confirmed a transfer in Israel. |
| 4:8 | ok | ok |  | The English preserves the clause’s central sense: buy it for yourself, and he removed his sandal. |
| 4:9 | ok | ok |  | The English preserves the clause’s central sense: you witness my acquisition of the property from Naomi. |
| 4:10 | ok | ok |  | The English preserves the clause’s central sense: i acquire Mahlon's widow to preserve the dead man's name. |
| 4:11 | significant | significant | accuracy | The masculine singular imperative addresses Boaz. Treat you worthily changes him into the recipient of someone else's action. |
| 4:12 | ok | ok |  | The English preserves the clause’s central sense: may your house be like Perez's through this woman's offspring. |
| 4:13 | ok | ok |  | The English preserves the clause’s central sense: the Lord gave her conception and she bore a son. |
| 4:14 | minor | minor | omission | The women's blessing reuses the book's legal and familial keyword in a new generation. Mere proximity loses the echo. |
| 4:15 | ok | ok |  | The English preserves the clause’s central sense: her son will sustain you in old age. |
| 4:16 | ok | ok |  | The English preserves the clause’s central sense: naomi held him and became his caregiver. |
| 4:17 | ok | ok |  | The English preserves the clause’s central sense: the neighbors named him Obed and called him Naomi's son. |
| 4:18 | ok | ok |  | The English preserves the clause’s central sense: perez fathered Hezron. |
| 4:19 | ok | ok |  | The English preserves the clause’s central sense: hezron fathered Ram and Ram fathered Amminadab. |
| 4:20 | ok | ok |  | The English preserves the clause’s central sense: amminadab fathered Nahshon and Nahshon fathered Salmah. |
| 4:21 | ok | ok |  | The English preserves the clause’s central sense: salmon fathered Boaz and Boaz fathered Obed. |
| 4:22 | ok | ok |  | The English preserves the clause’s central sense: obed fathered Jesse and Jesse fathered David. |
