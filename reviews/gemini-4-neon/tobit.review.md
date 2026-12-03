# Tobit — verse-by-verse review of the WEB Catholic Edition against the Greek

*Independent blind AI review by Gemini 4 Neon, 2026-12-02 — requires human review*

> **Status: draft.** This is an AI-assisted first pass intended to be checked by human reviewers. Every flag cites the Greek and records whether an independent scholarly source (NETS) supports it. Nothing here has been applied to the text.

## Method

Every one of the 244 WEB-C verses of Tobit was reviewed blindly against its aligned GI Greek text (Swete's Codex Vaticanus with Swete's critical apparatus, especially Codex Alexandrinus) and compared against both WEB-C's English base (Revised Version 1895 Apocrypha) and the long Greek recension (GII, Codex Sinaiticus, where extant). Accuracy was judged conservatively against GI (including valid GI-A readings in the apparatus), while documenting where GII differs and flagging silent recension mixing or RV-to-WEB-C modernization drifts. All flagged and borderline verses were then cross-checked against A. A. Di Lella's parallel GI/GII translation in NETS (paraphrased and cited only, never copied).

- **English:** World English Bible, Catholic Edition (`eng-web-c`, public domain), a modernization of the Revised Version 1895 Apocrypha (also shown per verse).
- **Greek judged against:** GI (short text) — Swete's Codex Vaticanus text, with Swete's apparatus (Alexandrinus etc.). The long text (GII, Codex Sinaiticus) is shown for comparison.
- **Cross-check:** NETS — A New English Translation of the Septuagint, Tobit (tr. A. A. Di Lella), © 2007 IOSCS/Oxford University Press (https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf). Cited/paraphrased, not reproduced.
- **Machine-readable output:** [`tobit.review.json`](tobit.review.json) (one record per verse). Source of judgments: [`tobit.annotations.json`](tobit.annotations.json).

## Summary

| Verdict | Initial (AI pass) | After cross-check |
|---|---:|---:|
| ok | 201 | 202 |
| minor | 32 | 31 |
| significant | 11 | 11 |
| **total** | **244** | **244** |

| Cross-check result (flagged verses) | Count |
|---|---:|
| supported | 38 |
| partially supported | 4 |
| not supported | 1 |
| not addressed | 0 |

| Issue type (flagged verses; a verse can have several) | Count |
|---|---:|
| accuracy | 27 |
| archaism | 18 |
| silent recension mixing | 9 |
| omission | 7 |
| consistency | 3 |
| ambiguity silently resolved | 2 |

| Recension: WEB-C wording follows | Verses |   | GII (Sinaiticus) differs | Verses |
|---|---:|---|---|---:|
| GI | 180 |   | same | 27 |
| GI-A | 53 |   | minor | 118 |
| GII | 0 |   | substantial | 82 |
| mixed | 10 |   | absent | 17 |
| other | 1 |   |  |  |

### Where WEB-C does not simply follow Vaticanus (GI)

- **1:3** (GI-A): Follows A's '+ μου' ('my nation') and συμπορευομένοις ('who went with me') against B's προπορευθεῖσιν without μου; GII adds 'in captivity'.
- **1:4** (mixed): Follows GI ('house of Jerusalem', 'Most High'), but 'therein' reflects GII's ἐν αὐτῇ; GII also mentions 'the house of David my father' and calls Jerusalem 'the city'.
- **1:7** (GI-A): Follows B^ab/A πάντων τῶν γενημάτων ('of all my increase') against B*; GII enumerates wine, grain, olives, pomegranates, figs, and fruits, and mentions tithing in silver for six years.
- **1:10** (GI-A): Follows A's singular ᾐχμαλωτίσθην ('When I was carried away captive') and '+ μου' ('my relatives') against B's plural ᾐχμαλωτίσθημεν without μου.
- **1:15** (GI-A): Follows A's Σενναχηρείμ ('Sennacherib') against B's corrupt Ἀχηρείλ; GII has 'the roads of Media revolted/became impassable'.
- **1:17** (GI-A): Follows A's τὰ ἱμάτιά μου ('my garments') and ἐπί ('on') against B's ἱμάτια and ὀπίσω ('behind', noted in WEB-C's footnote).
- **1:18** (GI-A): Follows A's Σενναχηρείμ against B's corrupt Ἀχηρείλ; GII adds a theological comment on God's judgment against Sennacherib's blasphemies.
- **1:19** (GI-A): Follows A's Νινευιτῶν ('Ninevites') and past tense ἔθαπτον ('buried') against B's ἐν Νινευή and present θάπτω.
- **1:20** (GI-A): Follows A's Τωβίου ('Tobias'), correcting B's scribal slip Τωβείτ; GII adds 'that was not confiscated into the royal treasury'.
- **1:21** (other): Reads 'fifty five days' (late minuscule/Complutensian tradition via KJV/RV) against GI's 50 days (πεντήκοντα) and GII's 40 days (τεσσεράκοντα, corrected to 50 in ℵc.a mg).
- **3:3** (GI-A): Follows A's '+ με' ('on me') and relative οἵ ('who sinned') against B's ἅ.
- **3:6** (GI-A): Follows A's ἐνώπιον ('in your sight'), μᾶλλον ('more/rather'), and καί ('and there is much sorrow'); GII adds 'from the face of the earth', two vocatives 'Lord', and an entire closing sentence.
- **3:8** (mixed): Follows GI throughout except silently adopting GII/B^ab ὠνομάσθης ('borne the name of') in place of GI B*/A ὠνάσθης ('had profit/advantage of').
- **3:14** (GI-A): Follows B^ab/A ἀπὸ πάσης ἁμαρτίας ἀνδρός (omitting B*'s καί); GII reads 'Master' and 'impurity' (ἀκαθαρσίας).
- **3:16** (mixed): Combines GI's 'great' (τοῦ μεγάλου) with GII's 'God' (τοῦ θεοῦ), emending the obvious scribal transposition 'the great Raphael' in GI codices B and A without a footnote.
- **3:17** (mixed): Follows GI throughout but restores 'Raphael' from GII/versions (paired with 3:16); GII adds 'from his eyes so that he might see the light of God', 'loose Asmodaeus from her', 'more than all who wished to take her', and 'from the courtyard'.
- **4:2** (mixed): Follows GI's ἐν ἑαυτῷ (vs. GII 'in his heart' + 'Behold'), but imports 'about the money' from GII's περὶ τοῦ ἀργυρίου τούτου.
- **4:5** (GI-A): Follows B^ab/A ἁμαρτάνειν καί ('to sin and') against B*; GII omits 'our God'.
- **4:11** (GI-A): Follows A in omitting γάρ ('for') at the start of the verse.
- **4:19** (GI-A): Follows A's masculine ὅν ('whom') and singular βούλεται ('he wills') against B's neuter ὅ and plural βούλονται; GII resumes mid-verse with 'the Lord will give them good counsel' and 'humbles to the lowest Hades'.
- **5:7** (GI-A): Follows A's '+ μου' ('my father'); GII adds 'young man' and Tobias's promise to pay his wages.
- **5:10** (GI-A): Follows A's πατριᾶς ('family', matching 5:11/GI 5:12 and GII) against B's πατρίδος ('homeland').
- **5:13** (GI-A): Follows A's μεγάλης ('of a great stock') against B's καλῆς ('good/noble'); GII changes the names to Nathan and Semelius, drops the mention of firstborn and tithes, and adds 'your relatives are good people'.
- **5:16** (GI-A): Follows A's initial καί ('And so they agreed'); GII adds Tobit's blessing on Raphael, Tobias kissing his parents, and moves the dog's departure to 6:2.
- **6:4** (mixed): Follows GI 6:5, but replaces θὲς ἀσφαλῶς ('put away safely') with 'keep them with you' (echoing GII μετὰ σαυτοῦ); GII also adds throwing away the entrails and explains their medicinal value immediately.
- **6:7** (mixed): Follows GI-A (ἔδει 'must') in the first part, then shifts toward GII's 'affliction will flee' (φεύξεται ... ἀπάντημα) instead of GI's οὐ μηκέτι ὀχληθῇ.
- **6:10** (GI-A): Follows A's μονογενής ('an only daughter'); GII adds an exchange ('Tobias, brother.' 'Here I am.') and elaborates on Raguel having no other child and Tobias's legal right.
- **7:1** (GI-A): Follows A's plural verbs and pronouns (ἦλθον, παρεγένοντο, αὐτοῖς, αὐτούς, αὐτοὶ αὐτήν), correcting B's garbled singulars; in GII Raguel (not Sarah) meets them sitting by the courtyard gate.
- **7:3** (GI-A): Follows A's τῶν ἐν Νινευή ('in Nineveh') against B's ἐκ Νινευή; in GII Edna asks the question.
- **7:4** (GI-A): Follows A in supplying the exchange ('They said, We know him. And he said to them, Is he in good health?') omitted in B by homoioteleuton; in GII they answer Edna.
- **7:10** (GI-A): Follows A's '+ σοι' ('tell you the truth'); GII 7:10 expands the legal right clause substantially.
- **7:11** (mixed): Follows GI 7:11a (with A's future γεύσομαι), but WEB-C silently imports 'of our relatives' (τῶν ἀδελφῶν ἡμῶν) from GII 7:11, absent from GI and RV 1895.
- **7:14** (GI-A): Follows A's singular ἐσφραγίσατο ('sealed it') against B's plural ἐσφραγίσαντο ('they sealed it'); GII specifies 'a contract of marriage according to the decree of the law of Moses' and omits sealing.
- **8:15** (GI-A): Follows B^ab/A καθαρᾷ καὶ ἁγίᾳ ('pure and holy'); GII greatly shortens the doxology, omitting saints, creatures, angels, and elect.
- **10:1** (GI-A): Follows A's plural ἤρχοντο ('they didn't come') against B's singular ἤρχετο.
- **10:2** (mixed): Follows GI structure (without GII's ἐκεῖ 'there'), but adopts GII's κατεσχέθη ('detained') in the text while footnoting GI's κατῄσχυνται ('put to shame').
- **10:4** (GI-A): Follows A's '+ αὐτοῦ' ('his wife'); GII names Anna and adds 'and is no longer among the living'.
- **10:7** (GI-A): Follows A's plural ἀπῆλθαν ('by which they went') and '+ ὅλας' ('whole nights'); GII adds Anna refusing to listen to anyone and getting no sleep, plus Tobias pleading further with Raguel.
- **10:8** (GI-A): Follows A's '+ αὐτοῦ' ('his father-in-law'); GII specifies sending 'messengers' (ἀγγέλους).
- **10:9** (GI-A): Follows B^ab/A in prefixing Οὐχί [ἀλλά] ('No.'); GII reads Μηδαμῶς ('By no means') and 'I beg you'.
- **10:10** (GI-A): Follows A's καί before ἀργύριον ('and money'); GII itemizes male and female slaves, oxen, sheep, donkeys, camels, clothing, silver, and utensils.
- **10:12** (GI-A): Follows A's optative ἀποκαταστήσαι ('May the Lord of heaven restore you') against B's future indicative ἀποκαταστήσει; GII 10:12 is much longer, with Edna calling herself his mother and Sarah his sister.
- **11:1** (GI-A): Follows B^b/c plural αὐτούς ('until they drew near') against B* singular αὐτόν; GII splits across 10:13 and 11:1, adding 'Lord of heaven and earth, King of all', a blessing to honor his parents, and approaching 'Kaserin, opposite Nineveh'.
- **11:6** (GI-A): Follows A's '+ καί' and σου ('your son'), correcting B's slip μου ('my son').
- **11:7** (GI-A): Follows A's vocative '+ Τωβία' ('Tobias'); GII adds 'before he drew near to his father' and uses passive 'his eyes will be opened'.
- **11:8** (GI-A): Follows A's '+ οὖν' ('Therefore'); GII says 'plaster the fish's gall', 'the medicine will contract and scale off the white films', and 'he will see the light'.
- **11:16** (GI-A): Follows B^ab/A Τωβείτ ('Tobit'), correcting B*'s slip Τωβείας; GII adds 'striding in all his strength, led by no one'.
- **11:17** (GI-A): Follows A's αὐτῶν ('before them') and αὐτόν ('on him'), correcting B's αὐτοῦ and αὐτούς; GII adds 'opened his eyes', expands Tobit's blessing on Sarah and Tobias, and reads 'all the Jews in Nineveh'.
- **12:2** (GI-A): Follows A's '+ αὐτῷ' ('said to him'); GII adds 'how much wage shall I give him?' and says 'which he brought with me'.
- **12:18** (GI-A): Follows A's '+ ἦλθον' ('I came'); GII adds 'when I was with you' and 'bless him every day, sing hymns to him'.
- **12:21** (GI-A): Follows A's οὐκέτι ('no more') against B's simple οὐκ; GII says 'they could no longer see him'.
- **12:22** (GI-A): Follows A's τοῦ θεοῦ καί ('of God, and') and ὁ ἄγγελος ('the angel') against B's αὐτοῦ without καί/ὁ; GII adds 'blessing and singing hymns to God'.
- **13:6** (GI-A): Follows A's στόματι ('mouth') against B's σώματι ('body') and A's εἰ ('if') against B*'s ἤ; GII breaks off halfway through the verse (entering the Sinaiticus 13:6b–9 lacuna).
- **13:7** (GI-A): Follows A's accusative τὸν βασιλέα ('exalts the King') against B's dative τῷ βασιλεῖ.
- **13:9** (GI-A): Follows A's πόλις ἁγία ('holy city') against B's πόλις ἁγίου ('city of the Holy One').
- **13:10** (GI-A): Follows A's ἐν σοί ('built in you'); GII resumes mid-verse with 'your tent' (instead of 'his tent'), omitting the opening two imperatives.
- **13:11** (GI-A): Follows A's αἰνέσουσίν σοι καί ('will praise you, and') against B; GII prefixes 'A bright light will shine to all the ends of the earth' and appends 'and the name of the chosen one to the generations of the age'.
- **13:14** (GI-A): Follows B^ab/A πάσαις ('all your scourges') and A's plural εὐφρανθήσονται ('They will be made glad') ending the verse before ἡ ψυχή μου (unlike B, which reads singular εὐφρανθήσεται ... ἡ ψυχή μου).
- **13:15** (GI-A): Follows A's clause division (ἡ ψυχή μου) and 3rd sg. imperative εὐλογείτω ('Let my soul bless') against B's 2nd sg. εὐλόγει; GII has indicative 'My soul blesses the Lord'.
- **13:18** (mixed): Follows GI-A (αἰνέσουσιν, εἰς πάντας τοὺς αἰῶνας) and silently supplies 'you' (from Vulgate/minuscules, absent in B and A); GII has gates singing songs of joy and houses saying 'Hallelujah, blessed be the God of Israel'.
- **14:3** (GI-A): Follows A's ἓξ υἱούς ('six sons') against B's simple τοὺς υἱούς; GII omits calling his grandsons and omits 'Behold, I have grown old'.
- **14:5** (GI-A): Follows B^ab/A '+ εἰς πάσας τὰς γενεὰς τοῦ αἰῶνος οἰκοδομῇ ἐνδόξῳ' ('forever with a glorious building'); GII adds 'of Israel' twice and omits 'with a glorious building forever'.
- **14:10** (GI-A): Follows A's Ἀμάν twice (vs. B's corrupt Ἀδάμ) and passive Ἀχιάχαρος ... ἐσώθη ('was saved', vs. B active ἔσωσεν); GII forbids staying even one night after the mother's burial due to Nineveh's deceit, names the villain Nadab, and omits Manasses.
- **14:14** (GI-A): Follows A's age 127 (ἑκατὸν εἴκοσι ἑπτά) against B's 107; GII gives 117 years and omits 'in Ecbatana of Media'.

## Book-wide issues

These recur across many verses and are better decided once, as a translation-policy question, than verse by verse. Verses affected only by these are marked *ok*.

### G1. Archaic 'Behold' for ἰδού  
*archaism* · verses: 2:2, 2:8, 2:14, 5:8, 7:13, 10:12, 11:6, 11:15, 14:3

WEB-C retains archaic 'Behold' for Greek ἰδού (even replacing RV's 'lo' at 2:2 and 2:8 with 'Behold'). As a policy question, decide whether to keep 'Behold' for solemnity or modernize to 'Look', 'See', or omit where ἰδού serves purely as a narrative discourse marker.

### G2. Rendering of ἐλεημοσύνη ('alms' / 'alms deeds' / 'alms-giving' / 'mercy')  
*consistency* · verses: 1:3, 1:16, 2:14, 3:2, 4:7, 4:8, 4:10, 4:11, 4:16, 12:8, 12:9, 13:6, 14:2, 14:10, 14:11

Greek ἐλεημοσύνη is a central theological term in Tobit. WEB-C renders it in four ways: 'alms deeds' (1:3, 1:16), 'alms' (2:14, 4:7–8, 4:11, 4:16, 12:8–9, 14:2, 14:10–11), 'alms-giving' (4:10), and 'mercy' when applied to God (3:2, 13:6). In modern English 'alms' is archaic/narrow compared to 'almsgiving' or 'acts of charity', though Catholic tradition often retains 'almsgiving' (especially in 12:8–9).

### G3. Inconsistent rendering of δαιμόνιον ('evil spirit' vs. 'demon')  
*consistency* · verses: 3:8, 3:17, 6:7, 6:14, 6:15, 6:17, 8:3

In 6:7, 6:14, 6:15, 6:17, and 8:3 WEB-C modernizes RV's 'devil' (with margin 'Gr. demon') to 'demon', but in 3:8 and 3:17 it retains RV's 'evil spirit' (with footnote 'Gr. demon.') for τὸ πονηρὸν δαιμόνιον—even though 6:7 (δαιμόνιον ἢ πνεῦμα πονηρόν) explicitly distinguishes 'demon' from 'evil spirit'. Policy: render δαιμόνιον consistently as 'demon' ('wicked/evil demon' in 3:8, 3:17).

### G4. Kinship terms ἀδελφός / ἀδελφή for relatives, fellow Israelites, and spouses  
*consistency* · verses: 1:3, 1:10, 1:16, 2:2, 3:15, 4:12, 4:13, 5:6, 5:10, 5:11, 5:12, 5:13, 5:20, 6:6, 6:10, 6:13, 6:15, 7:3, 7:4, 7:8, 7:12, 7:16, 8:4, 8:7, 9:2, 10:12, 11:2, 11:17, 14:4, 14:7

Tobit uses ἀδελφός/ἀδελφή broadly for fellow Israelites, kinsfolk, and as an affectionate term of address between spouses (5:20, 7:16, 8:4, 8:7) and in-laws (10:12). WEB-C replaces RV's plural 'brethren' with 'kindred' (even awkwardly in direct address at 7:3, 'Where are you two from, kindred?') and singular 'brother' with 'relative' at 7:12, yet retains 'brother'/'sister' in direct address elsewhere. Policy: establish consistent modern conventions for ethnic kin, relatives, and spousal endearments.

### G5. Literal 'seed' for σπέρμα  
*archaism* · verses: 1:1, 1:9, 4:12, 8:6

WEB-C retains RV's literal 'seed' for Greek σπέρμα ('descendants / lineage / offspring', and 'human race' in 8:6). Policy: modernize to 'descendants' or 'offspring' ('human race' in 8:6).

### G6. Rendering of ἐξομολογέομαι ('give thanks' vs. 'confess')  
*consistency* · verses: 11:17, 12:6, 12:20, 12:22, 13:3, 13:6, 13:8, 13:10, 14:1, 14:2, 14:7

In Tobit 11–14, Septuagintal ἐξομολογέομαι carries the sense of public praise, acknowledgment, and thanksgiving (NETS consistently uses 'acknowledge'). WEB-C translates it 'give thanks' in 10 verses (11:17, 12:6, 12:20, 13:3, 13:6, 13:8, 13:10, 14:1, 14:2, 14:7) but keeps RV's 'confessed' at 12:22 (flagged individually for its misleading modern connotation of admitting guilt).

### G7. Greek/Latinized RV proper-name spellings vs. standard Catholic forms  
*consistency* · verses: 1:2, 1:13, 1:14, 1:15, 1:16, 1:21, 1:22, 2:10, 3:7, 3:8, 3:17, 4:1, 4:20, 5:5, 5:12, 5:13, 6:6, 6:9, 6:12, 6:13, 7:8, 9:2, 11:18, 13:17, 14:10

WEB-C inherits RV's Latinized Greek forms of personal and place names (e.g. Enemessar, Sarchedonus, Achiacharus, Azarias, Ananias, Asmodaeus, Rages, Aman, Manasses, Jathan, Nasbas), only occasionally footnoting standard Hebrew/Assyrian equivalents (1:2 Shalmaneser, 1:21 Esar-haddon). Policy: decide whether to keep GI Greek forms or standardize to modern Catholic spellings (Ahikar, Azariah, Hananiah, Asmodeus, Haman, etc.).

## Flagged verses

### Tobit 1:4 — MINOR

*Issue:* silent recension mixing, omission · *confidence:* high

- **WEB-C:** When I was in my own country, in the land of Israel, while I was yet young, all the tribe of Naphtali my father fell away from the house of Jerusalem, which was chosen out of all the tribes of Israel, that all the tribes should sacrifice there, and the temple of the habitation of the Most High was hallowed and built therein for all ages.
- **Greek (GI 1:4):** καὶ ὅτε ἤμην ἐν τῇ χώρᾳ μου ἐν τῇ γῇ Ἰσραήλ, νεωτέρου μου ὄντος, πᾶσα φυλὴ τοῦ Νεφθαλεὶμ τοῦ πατρός μου ἀπέστη ἀπὸ τοῦ οἴκου Ἰεροσολύμων, τῆς ἐκλεγείσης ἀπὸ πασῶν τῶν φυλῶν Ἰσραὴλ εἰς τὸ θυσιάζειν πάσας τὰς φυλάς· καὶ ἡγιάσθη ὁ ναὸς τῆς κατασκηνώσεως τοῦ ὑψίστου καὶ ᾠκοδομήθη εἰς πάσας τὰς γενεὰς τοῦ αἰῶνος·
  - Swete apparatus 1:4: `οικοδομηθη A`
- **GII (Sinaiticus 1:4):** καὶ ὅτε ἤμην ἐν τῇ χώρᾳ μου ἐν γῇ Ἰσραήλ, καὶ ὅτε ἤμην νέος, πᾶσα ἡ φυλὴ Νεφθαλεὶμ τοῦ πατρός μου ἀπέστησαν ἀπὸ τοῦ οἴκου Δαυεὶδ τοῦ πατρός μου καὶ ἀπὸ Ἰερουσαλήμ, πόλεως τῆς ἐκ πασῶν φυλῶν Ἰσραὴλ εἰς τὸ θυσιάζειν πάσαις φυλαῖς Ἰσραήλ· καὶ ἡγιάσθη ὁ ναὸς τῆς κατασκηνώσεως τοῦ θεοῦ, καὶ ᾠκοδομήθη ἐν αὐτῇ εἰς πάσας τὰς γενεὰς τοῦ αἰῶνος.
- **Greek, literally:** And when I was in my country in the land of Israel, while I was young, all the tribe of Naphtali my father fell away from the house of Jerusalem, which was chosen out of all the tribes of Israel for all the tribes to sacrifice; and the temple of the dwelling of the Most High was consecrated and built for all the generations of the age.
- **Suggested:** When I was in my own country, in the land of Israel, while I was still young, all the tribe of Naphtali my father fell away from the house of Jerusalem, which was chosen out of all the tribes of Israel for all the tribes to sacrifice there, where the temple of the dwelling of the Most High was consecrated and built for all generations forever.
- **Why:** WEB-C inherits RV's 'built therein' (importing ἐν αὐτῇ from GII, absent in GI) and compresses εἰς πάσας τὰς γενεὰς τοῦ αἰῶνος ('for all the generations of the age') to 'for all ages'.
- **Recension:** WEB-C follows mixed; GII differs: substantial. Follows GI ('house of Jerusalem', 'Most High'), but 'therein' reflects GII's ἐν αὐτῇ; GII also mentions 'the house of David my father' and calls Jerusalem 'the city'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 1:4 omits 'in it' (printing it only in GII 1:4) and preserves 'all the generations of the age'.

### Tobit 1:6 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB-C:** I alone went often to Jerusalem at the feasts, as it has been ordained to all Israel by an everlasting decree, having the first fruits and the tenths of my increase, and that which was first shorn; and I gave them at the altar to the priests the sons of Aaron.
  - *Versification:* WEB-C 1:6 = GI 1:6 + GI 1:7 (first part) (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 1:6, 1:7):** κἀγὼ μόνος ἐπορευόμην πλεονάκις ἐν Ἰεροσολύμοις ταῖς ἑορταῖς, καθὼς γέγραπται παντὶ τῷ Ἰσραὴλ ἐν προστάγματι αἰωνίῳ, τὰς ἀπαρχὰς καὶ τὰς δεκάτας τῶν γενημάτων καὶ τὰς προκουρίας ἔχων· καὶ ἐδίδουν αὐτὰς τοῖς ἱερεῦσιν τοῖς υἱοῖς Ἀαρὼν πρὸς τὸ θυσιαστήριον τῶν γενημάτων·
  - Swete apparatus 1:6: `καγω] και εγω A | εν Ιεροσολυμοις B* ᵛⁱᵈ] εις Ιεροσολυμα BᵃᵇA | ταις εορτ.] pr εν BᵃᵇA (om B*ᵛⁱᵈ) | τας προκουριας] post τας seq ras in B ; π B?ᵐᵍ sin sinistr τ. πρωτοκυριας A`
  - Swete apparatus 1:7: `αυτας] αυτα A | Αρων A | θυσιαστηριον] + παντων των γενηματων ℵc.a ᵐᵍ | των γεν.] των των γεν, B* παντων των γεν. BᵃᵇA | του σοτου και του οινου ℵc.a | ελαιων ℵ* ελαιου ℵc.a | και 6⁰] + των κυκων κ ℵc.a ᵐᵍᵍ | κροδρυων ℵ* (ακρ. ℵc.a) | om εις A`
- **GII (Sinaiticus 1:6, 1:7):** κἀγὼ μονώτατος ἐπορευόμην πολλάκις εἰς Ἰεροσόλυμα ἐν ταῖς ἑορταῖς, καθὼς γέγραπται ἐν παντὶ Ἰσραὴλ ἐν προστάγματι αἰωνίῳ. τὰς ἀπαρχὰς καὶ τὰ πρωτογενήματα καὶ τὰς δεκάτας τῶν κτηνῶν καὶ τὰς πρωτοκουρὰς τῶν προβάτων ἔχων ἀπέτρεχον εἰς Ἰεροσόλυμα· καὶ ἐδίδουν αὐτὰ τοῖς ἱερεῦσιν τοῖς υἱοῖς Ἀαρὼν πρὸς τὸ θυσιαστήριον, καὶ τὴν δεκάτην τοῦ οἴνου καὶ τοῦ σίτου καὶ ἐλαιῶν καὶ ῥοῶν καὶ τῶν λοιπῶν ἀκροδρύων τοῖς υἱοῖς Λευεὶ τοῖς θεράπουσιν ἐν Ἰερουσαλήμ. καὶ τὴν δεκάτην τὴν δευτέραν ἀπεδεκάτιζον ἀργυρίῳ τῶν ἓξ ἐτῶν, καὶ ἐπορευόμην καὶ ἐδαπάνων αὐτὰ ἐν Ἰερουσαλὴμ καθ᾽ ἕκαστον ἐνιαυτόν·
- **Greek, literally:** And I alone would go frequently to Jerusalem at the feasts, as it is written for all Israel in an everlasting ordinance, having the first fruits and the tenths of the produce and the first shearings; and I gave them to the priests, the sons of Aaron, at the altar.
- **Suggested:** I alone went often to Jerusalem at the feasts, as it is written for all Israel by an everlasting decree, bringing the first fruits and the tenths of my produce, and the first shearings; and I gave them at the altar to the priests, the sons of Aaron.
- **Why:** GI 1:6 has καθὼς γέγραπται ('as it is written'), explicitly referencing written Scripture, which RV/WEB-C weaken to 'as it has been ordained'; also 'increase' is archaic for γενημάτων ('produce'). (GI's trailing τῶν γενημάτων in Swete 1:7 belongs grammatically to WEB-C 1:7.)
- **Recension:** WEB-C follows GI; GII differs: substantial. GII adds firstborn products, specifies tenths of livestock and first shearings of sheep, and says Tobit hurried off to Jerusalem.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 1:6 translates γέγραπται literally as 'it is written' and renders γενημάτων as 'produce'.

### Tobit 1:18 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB-C:** If Sennacherib the king killed any, when he came fleeing from Judea, I buried them privately; for in his wrath he killed many; and the bodies were sought for by the king, and were not found.
- **Greek (GI 1:18):** καὶ εἴ τινα ἀπέκτεινεν Ἀχηρεὶλ ὁ βασιλεύς, ὅτε ἦλθεν φεύγων ἐκ τῆς Ἰουδαίας, ἔθαψα αὐτοὺς κλέπτων· πολλοὺς γὰρ ἀπέκτεινεν ἐν τῷ θυμῷ αὐτοῦ· καὶ ἐζητήθη ὑπὸ τοῦ βασιλέως τὰ σώματα, καὶ οὐχ εὑρέθη.
  - Swete apparatus 1:18: `Αχηρειλ] Σενναχηρειμ A | Σενναχηρειμ 1⁰ ℵ*] + ο βασιλευς ℵc.a(vid)`
- **GII (Sinaiticus 1:18):** καὶ εἴ τινα ἀπέκτεινεν Σενναχηρείμ, ὅτε ἀπῆλθεν φεύγων ἐκ τῆς Ἰουδαίας ἐν ἡμέραις τῆς κρίσεως ἧς ἐποίησεν ἐξ αὐτοῦ ὁ βασιλεὺς τοῦ οὐρανοῦ περὶ τῶν βλασφημιῶν ὧν ἐβλασφήμησεν, ἔθαψα· πολλοὺς γὰρ ἀπέκτεινεν ἐν τῷ θυμῷ αὐτοῦ ἐκ τῶν υἱῶν Ἰσραήλ, καὶ ἔκλεπτον τὰ σώματα αὐτῶν καὶ ἔθαπτον. καὶ ἐζήτησεν αὐτὰ Σενναχηρεὶμ καὶ οὐχ εὗρεν αὐτά.
- **Greek, literally:** And if King Sennacherib killed anyone when he came fleeing from Judea, I buried them by stealth; for he killed many in his anger, and the bodies were sought by the king and were not found.
- **Suggested:** If Sennacherib the king killed any when he came fleeing from Judea, I buried them secretly; for in his wrath he killed many, and the bodies were sought by the king and were not found.
- **Why:** WEB-C changed RV's 'privily' to 'privately' for κλέπτων ('stealing away / by stealth'), which in modern English suggests a private family funeral rather than clandestine defiance of the king.
- **Recension:** WEB-C follows GI-A; GII differs: substantial. Follows A's Σενναχηρείμ against B's corrupt Ἀχηρείλ; GII adds a theological comment on God's judgment against Sennacherib's blasphemies.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 1:18 renders κλέπτων as 'by stealth'.

### Tobit 1:21 — SIGNIFICANT

*Issue:* accuracy, silent recension mixing · *confidence:* high · *see also:* G7

- **WEB-C:** No more than fifty five days passed before two of his sons killed him, and they fled into the mountains of Ararat. And Sarchedonus his son reigned in his place; and he appointed Achiacharus my brother Anael’s son over all the accounts of his kingdom, and over all his affairs.
- **Greek (GI 1:21):** καὶ οὐ διῆλθον ἡμέραι πεντήκοντα ἕως οὗ ἀπέκτειναν αὐτὸν οἱ δύο υἱοὶ αὐτοῦ, καὶ ἔφυγον εἰς τὰ ὄρη Ἀραράθ· καὶ ἐβασίλευσεν Σαχερδονὸς ὁ υἱὸς αὐτοῦ ἀντ᾽ αὐτοῦ, καὶ ἔταξεν Ἀχιάχαρον τὸν Ἁναὴλ υἱὸν τοῦ ἀδελφοῦ μου ἐπὶ πᾶσαν τὴν ἐκλογιστείαν τῆς βασιλείας αὐτοῦ καὶ ἐπὶ πᾶσαν τὴν διοίκησιν.
  - Swete apparatus 1:21: `τεσσερακοντα] ν΄ ℵc.a mg | εφυγεν ℵ* (-γον ℵc.a) Αραρατ A | Σαχερδαν A | Αχειαχαρον ℵc.a | υιον] pr τον A | εκλογιστιαν A`
- **GII (Sinaiticus 1:21):** καὶ οὐ διῆλθον ἡμέραι τεσσεράκοντα ἕως οὗ ἀπέκτειναν αὐτὸν οἱ δύο υἱοὶ αὐτοῦ, καὶ ἔφυγον εἰς τὰ ὄρη Ἀραράτ· καὶ ἐβασίλευσεν Σαχερδονὸς υἱὸς αὐτοῦ μετ᾽ αὐτόν, καὶ ἔταξεν Ἀχείχαρον τὸν Ἁναὴλ τὸν τοῦ ἀδελφοῦ μου υἱὸν ἐπὶ πᾶσαν τὴν ἐκλογιστίαν τῆς βασιλείας αὐτοῦ, καὶ αὐτὸς εἶχεν τὴν ἐξουσίαν ἐπὶ πᾶσαν τὴν διοίκησιν.
- **Greek, literally:** And fifty days had not passed before his two sons killed him, and they fled into the mountains of Ararat; and Sacherdonos his son reigned in his place, and he appointed Achiacharos son of Hanael my brother over all the accounts of his kingdom and over all the administration.
- **Suggested:** No more than fifty days passed before two of his sons killed him, and they fled into the mountains of Ararat. And Sarchedonus his son reigned in his place; and he appointed Achiacharus, my brother Anael's son, over all the accounts of his kingdom, and over all his affairs.
- **Why:** WEB-C (from RV/KJV) prints 'fifty five days', which has no support in GI (B/A: πεντήκοντα, 50 days) or GII (ℵ*: τεσσεράκοντα, 40 days), deriving instead from late minuscules/Textus Receptus.
- **Recension:** WEB-C follows other; GII differs: minor. Reads 'fifty five days' (late minuscule/Complutensian tradition via KJV/RV) against GI's 50 days (πεντήκοντα) and GII's 40 days (τεσσεράκοντα, corrected to 50 in ℵc.a mg).
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 1:21 translates 'fifty days' (and NETS GII 1:21 has 'forty days'), with no witness to fifty-five.

### Tobit 1:22 — SIGNIFICANT

*Issue:* accuracy · *confidence:* high · *see also:* G7

- **WEB-C:** Achiacharus requested me, and I came to Nineveh. Now Achiacharus was cupbearer, keeper of the signet, steward, and overseer of the accounts. Sarchedonus appointed him next to himself, but he was my brother’s son.
- **Greek (GI 1:22):** καὶ ἠξίωσεν Ἀχιάχαρος περὶ ἐμοῦ, καὶ ἦλθον εἰς Νινευή. Ἀχιάχαρος δὲ ἦν ὁ οἰνοχόος καὶ ἐπὶ τοῦ δακτυλίου καὶ διοικητὴς καὶ ἐκλογιστής, καὶ κατέστησεν αὐτὸν ὁ Σαχερδονός, υἱὸς ἐκ δευτέρας· ἦν δὲ ἐξάδελφός μου.
  - Swete apparatus 1:22: `οινοχοος] οινοδοχος A | βασιλεως] βασιλεα ℵc.a | Σαχερδονοσος A ο Σαχ. ℵc.a (om ο ℵ*) | ην] η ℵ*`
- **GII (Sinaiticus 1:22):** τότε ἠξίωσεν Ἀχείχαρος περὶ ἐμοῦ, καὶ κατῆλθον εἰς τὴν Νινευή. Ἀχείχαρος γὰρ ἦν ὁ ἀρχιοινοχόος καὶ ἐπὶ τοῦ δακτυλίου καὶ διοικητὴς καὶ ἐκλογιστὴς ἐπὶ Σενναχηρεὶμ βασιλέως Ἀσσυρίων, καὶ κατέστησεν αὐτὸν Σαχερδονὸς ἐκ δευτέρας. ἦν δὲ ἐξάδελφός μου καὶ ἐκ τῆς συγγενίας μου.
- **Greek, literally:** And Achiacharos interceded on my behalf, and I came to Nineveh. Now Achiacharos was cupbearer and keeper of the signet and administrator and accountant, and Sacherdonos appointed him a second time (or: second to himself). Now he was my nephew.
- **Suggested:** Achiacharus interceded for me, and I came to Nineveh. Now Achiacharus was cupbearer, keeper of the signet, steward, and overseer of the accounts, and Sarchedonus appointed him a second time (or: second to himself). Now he was my brother's son.
- **Why:** WEB-C shortened RV's 'made request for me' (ἠξίωσεν ... περὶ ἐμοῦ, 'interceded on my behalf') to 'requested me', reversing the meaning as if Achiacharus summoned Tobit; also δέ in ἦν δὲ ἐξάδελφός μου is explanatory ('Now'), not adversative ('but'), and ἐκ δευτέρας can mean 'a second time' (reappointed, cf. GII) rather than 'next to himself'.
- **Recension:** WEB-C follows GI; GII differs: minor. GII specifies 'chief cupbearer', clarifies that he held these offices 'under Sennacherib king of the Assyrians', and adds 'and from my kinsfolk'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): partially supported.** NETS GI 1:22 supports 'interceded for me' (against WEB-C's 'requested me') and renders δέ as 'Now' rather than 'but', though NETS itself also renders ἐκ δευτέρας as 'second to himself'.

### Tobit 2:2 — MINOR

*Issue:* archaism, accuracy · *confidence:* high · *see also:* G1, G4

- **WEB-C:** I saw abundance of meat, and I said to my son, “Go and bring whatever poor man you find of our kindred, who is mindful of the Lord. Behold, I wait for you.”
- **Greek (GI 2:2):** καὶ ἐθεασάμην ὄψα πολλά, καὶ εἶπα τῷ υἱῷ μου Βάδισον καὶ ἄγαγε ὃν ἐὰν εὕρῃς τῶν ἀδελφῶν ἡμῶν ἐνδεῆ ὃς μέμνηται τοῦ κυρίου, καὶ ἰδοὺ μένω σε.
  - Swete apparatus 2:2: `om ενδεη ος μεμνηται A | ιδε ℵ*] ιδου ℵc.a`
- **GII (Sinaiticus 2:2):** καὶ παρετέθη μοι ἡ τράπεζα καὶ παρετέθη μοι ὀψάρια πλείονα, καὶ εἶπα τῷ Τωβείᾳ τῷ υἱῷ μου Παιδίον, βάδιζε καὶ ὃν ἂν εὕρῃς πτωχὸν τῶν ἀδελφῶν ἡμῶν ἐκ Νινευητῶν αἰχμαλώτων ὃς μέμνηται ἐν ὅλῃ καρδίᾳ αὐτοῦ, καὶ ἄγαγε αὐτὸν καὶ φάγεται κοινῶς μετ᾽ ἐμοῦ· καὶ ἴδε προσμενῶ σε, παιδίον, μέχρι τοῦ σε ἐλθεῖν.
- **Greek, literally:** And I saw many foods/dishes, and I said to my son, 'Go and bring whomever of our brothers you find in need who is mindful of the Lord; and behold, I am waiting for you.'
- **Suggested:** I saw an abundance of food, and I said to my son, 'Go and bring whatever poor man you find of our kindred who is mindful of the Lord. Behold, I am waiting for you.'
- **Why:** WEB-C retains RV's archaic 'meat' for ὄψα πολλά ('many dishes / cooked foods'), which in modern English narrows the meaning to animal flesh; 'Behold' and 'kindred' are tracked under G1 and G4.
- **Recension:** WEB-C follows GI; GII differs: substantial. GII expands with 'the table was set', 'many fine foods', 'from the Ninevite captives who is mindful with all his heart', and 'he will eat together with me'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 2:2 translates ὄψα πολλά as 'many foods'.

### Tobit 2:5 — MINOR

*Issue:* archaism · *confidence:* high

- **WEB-C:** Then I returned, washed myself, ate my bread in heaviness,
- **Greek (GI 2:5):** καὶ ἐπιστρέψας ἐλουσάμην, καὶ ἤσθιον τὸν ἄρτον μου ἐν λύπῃ·
- **GII (Sinaiticus 2:5):** ἐπιστρέψας οὖν ἐλουσάμην καὶ ἤσθιον τὸν ἄρτον μετὰ πένθους·
- **Greek, literally:** And returning I washed myself, and I ate my bread in sorrow;
- **Suggested:** Then I returned, washed myself, and ate my bread in sorrow,
- **Why:** WEB-C retains RV's archaic 'in heaviness' for ἐν λύπῃ ('in sorrow / grief'), which in modern English suggests physical weight rather than grief.
- **Recension:** WEB-C follows GI; GII differs: same.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 2:5 translates ἐν λύπῃ as 'in sorrow'.

### Tobit 2:11 — SIGNIFICANT

*Issue:* accuracy · *confidence:* high

- **WEB-C:** My wife Anna wove cloth in the women’s chambers,
- **Greek (GI 2:11):** Καὶ ἡ γυνή μου Ἅννα ἠριθεύετο ἐν τοῖς γυναικείοις·
  - Swete apparatus 2:11: `γυναικιοις A`
- **GII (Sinaiticus 2:11):** Καὶ ἐν τῷ χρόνῳ ἐκείνῳ Ἅννα ἡ γυνή μου ἠριθεύετο ἐν τοῖς ἔργοις τοῖς γυναικίοις·
- **Greek, literally:** And my wife Anna worked for hire at women's tasks;
- **Suggested:** My wife Anna worked for wages at women's work,
- **Why:** WEB-C retains RV's mistranslation 'in the women's chambers' for ἐν τοῖς γυναικείοις ('at women's work/tasks', cf. GII ἐν τοῖς ἔργοις τοῖς γυναικείοις), and changes RV's 'did spin' to 'wove cloth', over-specifying GI's ἠριθεύετο ('worked for hire / earned wages') by importing weaving from GII 2:12.
- **Recension:** WEB-C follows GI; GII differs: minor. GII adds 'at that time' and explicitly supplies ἔργοις ('in women's works').
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 2:11 translates 'earned money in women's things' (and GII 'in women's works'), confirming neither 'wove cloth' nor 'women's chambers' is in GI.

### Tobit 2:13 — MINOR

*Issue:* archaism, accuracy · *confidence:* high

- **WEB-C:** But when it came to my house, it began to cry, and I said to her, “Where did this kid come from? Is it stolen? Give it back to the owners; for it is not lawful to eat anything that is stolen.”
- **Greek (GI 2:13):** ὅτε δὲ ἦλθεν πρὸς μέ, ἤρξατο κράζειν· καὶ εἶπα αὐτῇ Πόθεν τὸ ἐρίφιον; μὴ κλεψιμαῖόν ἐστιν; ἀπόδος αὐτὸ τοῖς κυρίοις· οὐ γὰρ θεμιτόν ἐστιν φαγεῖν κλεψιμαῖον.
  - Swete apparatus 2:13: `κραζειν] κραυαζειν A | ειπα] ειπον A`
- **GII (Sinaiticus 2:13):** καὶ ὅτε εἰσῆλθεν πρὸς μέ, ὁ ἔριφος ἤρξατο κράζειν, καὶ ἐκάλεσα αὐτὴν καὶ εἶπα Πόθεν τὸ ἐρίφιον τοῦτο; μήποτε κλεψιμαῖόν ἐστιν; ἀπόδος αὐτὸ τοῖς κυρίοις αὐτοῦ· οὐ γὰρ ἐξουσίαν ἔχομεν ἡμεῖς φαγεῖν οὐδὲν κλεψιμαῖον.
- **Greek, literally:** But when it came toward me, it began to bleat; and I said to her, 'Where is this young goat from? Is it not stolen? Return it to its owners, for it is not lawful to eat anything stolen.'
- **Suggested:** But when it came to my house, it began to bleat, and I said to her, 'Where did this young goat come from? Is it stolen? Give it back to the owners; for it is not lawful to eat anything that is stolen.'
- **Why:** Combining RV's archaic 'kid' (ἐρίφιον, young goat) with 'began to cry' for κράζειν (here 'bleat') creates jarring confusion with a human child right before Tobit speaks of eating it.
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): partially supported.** NETS GI 2:13 translates κράζειν as 'bleat' (removing the human-child ambiguity), though it retains 'kid'.

### Tobit 2:14 — SIGNIFICANT

*Issue:* accuracy · *confidence:* high · *see also:* G1, G2

- **WEB-C:** But she said, “It has been given to me for a gift more than the wages.” I didn’t believe her, and I asked her to return it to the owners; and I was ashamed of her. But she answered and said to me, “Where are your alms and your righteous deeds? Behold, you and all your works are known.”
- **Greek (GI 2:14):** ἡ δὲ εἶπεν Δῶρον δέδοταί μοι ἐπὶ τῷ μισθῷ. καὶ οὐκ ἐπίστευον αὐτῇ, καὶ ἔλεγον ἀποδιδόναι αὐτὸ τοῖς κυρίοις, καὶ ἠρυθρίων πρὸς αὐτήν· ἡ δὲ ἀποκριθεῖσα εἶπέν μοι Ποῦ εἰσιν αἱ ἐλεημοσύναι σου καὶ αἱ δικαιοσύναι σου; ἰδοὺ γνωστὰ πάντα μετὰ σοῦ.
  - Swete apparatus 2:14: `ιδε ℵ*] ιδου ℵc.a`
- **GII (Sinaiticus 2:14):** καὶ λέγει μοι αὐτή Δόσει δέδοταί μοι ἐπὶ τῷ μισθῷ. καὶ οὐκ ἐπίστευον αὐτῇ, καὶ ἔλεγον ἀποδοῦναι τοῖς κυρίοις, καὶ προσηρυθρίων χάριν τούτου πρὸς αὐτήν. εἶτα ἀποκριθεῖσα λέγει μοι Καὶ ποῦ εἰσιν αἱ ἐλεημοσύναι σου; ποῦ εἰσιν αἱ δικαιοσύναι σου; ἴδε ταῦτα μετὰ σοῦ γνωστά ἐστιν.
- **Greek, literally:** She said, 'It was given to me as a gift in addition to the wages.' And I did not believe her, and I kept telling her to return it to the owners, and I flushed with anger at her. But she answered and said to me, 'Where are your acts of charity and your righteous deeds? Behold, all things are known about you.'
- **Suggested:** But she said, 'It was given to me as a gift in addition to the wages.' I didn't believe her, and I told her to return it to the owners; and I flushed with anger at her. But she answered and said to me, 'Where are your alms and your righteous deeds? Behold, everything is known about you.'
- **Why:** WEB-C altered RV's 'was abashed at her' into 'was ashamed of her' for ἠρυθρίων πρὸς αὐτήν ('I grew red/flushed with anger at her'), changing Tobit's angry confrontation into feeling ashamed of his wife; also 'you and all your works are known' paraphrases γνωστὰ πάντα μετὰ σοῦ (though WEB-C footnotes the literal Greek). 'Behold' and 'alms' are tracked under G1/G2.
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 2:14 translates ἠρυθρίων πρὸς αὐτήν as 'blushed in anger against her' and the final clause as 'all things are known about you'.

### Tobit 3:8 — SIGNIFICANT

*Issue:* silent recension mixing, omission · *confidence:* high · *see also:* G3, G7

- **WEB-C:** because that she had been given to seven husbands, and Asmodaeus the evil spirit killed them, before they had lain with her. And they said to her, “Do you not know that you strangle your husbands? You have had already seven husbands, and you haven’t borne the name of any one of them.
- **Greek (GI 3:8):** ὅτι ἦν δεδομένη ἀνδράσιν ἑπτά, καὶ Ἀσμόδαυς τὸ πονηρὸν δαιμόνιον ἀπέκτεινεν αὐτοὺς πρὶν ἢ γενέσθαι αὐτοὺς μετ᾽ αὐτῆς ὡς ἐν γυναιξίν· καὶ εἶπαν αὐτῇ Οὐ συνίεις ἀποπνίγουσά σου τοὺς ἄνδρας; ἤδη ἑπτὰ ἔσχες, καὶ ἑνὸς αὐτῶν οὐκ ὠνάσθης.
  - Swete apparatus 3:8: `Ασμοδεος | Ασμοδαιος A | ειπαν] ειπεν A | ωνασθης] ωνομασθης Bᵃ? b)`
- **GII (Sinaiticus 3:8):** διότι ἦν ἐκδεδομένη ἀνδράσιν ἑπτά, καὶ Ἀσμοδαῖος τὸ δαιμόνιον τὸ πονηρὸν ἀπέκτεννεν αὐτοὺς πρὶν ἢ γενέσθαι αὐτοὺς μετ᾽ αὐτῆς, καθάπερ ἀποδεδιγμένον ἐστὶν ταῖς γυναιξίν. καὶ εἶπεν αὐτῇ ἡ παιδίσκη Σὺ εἶ ἡ ἀποκτέννουσα τοὺς ἄνδρας σου· ἰδοὺ ἤδη ἀπεκδέδοσαι ἑπτὰ ἀνδράσιν, καὶ ἑνὸς αὐτῶν οὐκ ὠνομάσθης.
- **Greek, literally:** because she had been given to seven husbands, and Asmodaus the evil demon killed them before they had been with her as is the custom with wives. And they said to her, 'Do you not realize that you strangle your husbands? Already you have had seven, and you have had no profit/joy from a single one of them.'
- **Suggested:** because she had been given to seven husbands, and Asmodaeus the evil demon killed them before they had been with her as is customary with wives. And they said to her, 'Don't you know that you strangle your husbands? You have already had seven husbands, and you have had no joy from any one of them.' [Note: B^ab and GII read 'you have not borne the name of any one of them.']
- **Why:** WEB-C silently replaced RV's GI B*/A reading 'had no profit of any one of them' (ὠνάσθης) with the GII/B^ab reading 'haven't borne the name of any one of them' (ὠνομάσθης) without a footnote; it also omits GI's ὡς ἐν γυναιξίν ('as is customary with wives'). 'Evil spirit' (fn. 'Gr. demon.') is tracked under G3.
- **Recension:** WEB-C follows mixed; GII differs: minor. Follows GI throughout except silently adopting GII/B^ab ὠνομάσθης ('borne the name of') in place of GI B*/A ὠνάσθης ('had profit/advantage of').
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 3:8 translates ὠνάσθης as 'had no advantage from' and preserves 'as is the case with wives', assigning 'borne the name of' to GII 3:8.

### Tobit 3:16 — MINOR

*Issue:* silent recension mixing · *confidence:* high

- **WEB-C:** The prayer of both was heard before the glory of the great God.
- **Greek (GI 3:16):** Καὶ εἰσηκούσθη προσευχὴ ἀμφοτέρων ἐνώπιον τῆς δόξης τοῦ μεγάλου Ῥαφαήλ,
  - Swete apparatus 3:16: `εισηκουσθη] εισηκουσεν κς A | προσευχη Ba] προσευχης B* της προσευχης A`
- **GII (Sinaiticus 3:16):** Ἐν αὐτῷ τῷ καιρῷ εἰσηκούσθη ἡ προσευχὴ ἀμφοτέρων ἐνώπιον τῆς δόξης τοῦ θεοῦ,
- **Greek, literally:** And the prayer of both was heard before the glory of the great Raphael [corrupt in B/A for 'of God'; GII: 'before the glory of God'].
- **Suggested:** The prayer of both was heard before the glory of the great God. [Footnote: GI codices B and A read 'the great Raphael' by scribal transposition; GII reads 'of God'.]
- **Why:** WEB-C rightly corrects the famous scribal transposition in GI codices B and A (τοῦ μεγάλου Ῥαφαήλ) to 'the great God' (from GII/versions), but does so silently without a textual footnote explaining the departure from GI.
- **Recension:** WEB-C follows mixed; GII differs: minor. Combines GI's 'great' (τοῦ μεγάλου) with GII's 'God' (τοῦ θεοῦ), emending the obvious scribal transposition 'the great Raphael' in GI codices B and A without a footnote.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 3:16 prints the unemended GI text 'the great Raphael', while GII 3:16 reads 'of God', confirming the departure from GI needs disclosure.

### Tobit 4:2 — MINOR

*Issue:* silent recension mixing · *confidence:* high

- **WEB-C:** and he said to himself, I have asked for death; why do I not call my son Tobias, that I may explain to him about the money before I die?
- **Greek (GI 4:2):** καὶ εἶπεν ἐν ἑαυτῷ Ἐγὼ ᾐτησάμην θάνατον, τί οὐ καλῶ Τωβίαν τὸν υἱόν μου ἵνα αὐτῷ ὑποδείξω πρὶν ἀποθανεῖν με;
  - Swete apparatus 4:2: `εν εαυτω] αυτω A | om Τωβειαν A`
- **GII (Sinaiticus 4:2):** καὶ εἶπεν ἐν τῇ καρδίᾳ αὐτοῦ Ἰδοὺ ἐγὼ ᾐτησάμην θάνατον· τί οὐχὶ καλῶ Τωβίαν τὸν υἱόν μου καὶ ὑποδείξω αὐτῷ περὶ τοῦ ἀργυρίου τούτου πρὶν ἀποθανεῖν με;
- **Greek, literally:** And he said in himself, 'I have asked for death; why do I not call my son Tobias so that I may inform him before I die?'
- **Suggested:** And he said to himself, 'I have asked for death; why don't I call my son Tobias, so that I may tell him before I die?'
- **Why:** GI has only ἵνα αὐτῷ ὑποδείξω ('that I may tell/inform him'), without 'about the money'; WEB-C (via RV) silently imports 'about the money' from GII (περὶ τοῦ ἀργυρίου τούτου).
- **Recension:** WEB-C follows mixed; GII differs: minor. Follows GI's ἐν ἑαυτῷ (vs. GII 'in his heart' + 'Behold'), but imports 'about the money' from GII's περὶ τοῦ ἀργυρίου τούτου.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 4:2 translates 'so that I may inform him before I die' without 'about the silver', which appears only in NETS GII 4:2.

### Tobit 4:3 — MINOR

*Issue:* accuracy, consistency · *confidence:* high

- **WEB-C:** And he called him, and said, “My child, if I die, bury me. Don’t despise your mother. Honor her all the days of your life, and do that which is pleasing to her, and don’t grieve her.
- **Greek (GI 4:3):** καὶ καλέσας αὐτὸν εἶπεν Παιδίον, ἐὰν ἀποθάνω θάψον με, καὶ μὴ ὑπερίδῃς τὴν μητέρα σου· τίμα αὐτὴν πάσας τὰς ἡμέρας τῆς ζωῆς σου, καὶ ποίει τὸ ἀρεστὸν αὐτῇ καὶ μὴ λυπήσῃς αὐτήν.
- **GII (Sinaiticus 4:3):** καὶ ἐκάλεσεν Τωβείαν τὸν υἱὸν αὐτοῦ, καὶ ἦλθεν πρὸς αὐτόν· καὶ εἶπεν αὐτῷ Θάψον με καλῶς, καὶ τίμα τὴν μητέρα σου καὶ μὴ ἐγκαταλίπῃς αὐτὴν πάσας τὰς ἡμέρας τῆς ζωῆς αὐτῆς, καὶ ποίει τὸ ἀρεστὸν ἐνώπιον αὐτῆς καὶ μὴ λυπήσῃς τὸ πνεῦμα αὐτῆς ἐν παντὶ πράγματι.
- **Greek, literally:** And calling him he said, 'Child, if/when I die, bury me, and do not neglect your mother; honor her all the days of your life, and do what is pleasing to her, and do not grieve her.'
- **Suggested:** And he called him and said, 'My child, when I die, bury me. Don't neglect your mother. Honor her all the days of your life, do what is pleasing to her, and don't grieve her.'
- **Why:** WEB-C retains RV's 'despise' for ὑπερίδῃς ('overlook / neglect / disregard'), which is too strong; and WEB-C changed RV's 'when I die' (with fn. 'Gr. if.') to 'if I die' for temporal ἐὰν ἀποθάνω, making Tobit sound doubtful of his mortality and contradicting WEB-C's own choice at 6:16 ('when' with fn. 'Gr. if.').
- **Recension:** WEB-C follows GI; GII differs: minor. GII adds 'and he came to him', 'bury me well', 'do not abandon her all the days of her life', and 'her spirit in any matter'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): partially supported.** NETS GI 4:3 supports 'neglect' for ὑπερίδῃς (against 'despise'), though NETS itself renders ἐὰν ἀποθάνω literally as 'if I die'.

### Tobit 4:12 — MINOR

*Issue:* archaism, accuracy · *confidence:* high · *see also:* G4, G5

- **WEB-C:** Beware, my child, of all fornication, and take first a wife of the seed of your fathers. Don’t take a strange wife, who is not of your father’s tribe; for we are the descendants of the prophets. Remember, my child, that Noah, Abraham, Isaac, and Jacob, our fathers of old time, all took wives of their kindred, and were blessed in their children, and their seed will inherit the land.
- **Greek (GI 4:12):** πρόσεχε σεαυτῷ, παιδίον, ἀπὸ πάσης πορνείας, καὶ γυναῖκα πρῶτον λάβε ἀπὸ τοῦ σπέρματος τῶν πατέρων σου· μὴ λάβῃς γυναῖκα ἀλλοτρίαν ἣ οὐκ ἔστιν ἐκ τῆς φυλῆς τοῦ πατρός σου, διότι υἱοὶ προφητῶν ἐσμεν. Νῶε, Ἀβραάμ, Ἰσαάκ, Ἰακώβ, οἱ πατέρες ἡμῶν ἀπὸ τοῦ αἰῶνος, μνήσθητι, παιδίον, ὅτι αὐτοὶ πάντες ἔλαβον γυναῖκας ἐκ τῶν ἀδελφῶν αὐτῶν, καὶ εὐλογήθησαν ἐν τοῖς τέκνοις αὐτῶν, καὶ τὸ σπέρμα αὐτῶν κληρονομήσει γῆν.
  - Swete apparatus 4:12: `μη] pr και A | Ισαακ] pr | και A | Ιακωβ] pr και A | αυτοι] ουτοι A | ηυλογισθησαν A`
- **GII (Sinaiticus):** not extant
- **Greek, literally:** Guard yourself, child, from all sexual immorality, and first take a wife from the descendants of your fathers; do not take a foreign woman who is not from your father's tribe, because we are sons of prophets...
- **Suggested:** Beware, my child, of all sexual immorality, and first take a wife from the descendants of your fathers. Don't take a foreign woman who is not of your father's tribe; for we are descendants of the prophets. Remember, my child, that Noah, Abraham, Isaac, and Jacob, our fathers of old, all took wives from their kindred, and were blessed in their children, and their descendants will inherit the land.
- **Why:** WEB-C retains RV's archaic 'a strange wife' for γυναῖκα ἀλλοτρίαν ('a foreign woman / outsider'), which in modern English means an odd or eccentric wife; 'kindred' and 'seed' are tracked under G4/G5.
- **Recension:** WEB-C follows GI; GII differs: absent.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 4:12 translates γυναῖκα ἀλλοτρίαν as 'a foreign woman'.

### Tobit 4:13 — MINOR

*Issue:* accuracy, archaism · *confidence:* high · *see also:* G4

- **WEB-C:** And now, my child, love your kindred, and don’t scorn your kindred and the sons and the daughters of your people in your heart, to take a wife of them; for in scornfulness is destruction and much trouble, and in idleness is decay and great lack; for idleness is the mother of famine.
- **Greek (GI 4:13):** καὶ νῦν, παιδίον, ἀγάπα τοὺς ἀδελφούς σου, καὶ μὴ ὑπερηφανεύου τῇ καρδίᾳ σου ἀπὸ τῶν ἀδελφῶν σου καὶ τῶν υἱῶν καὶ θυγατέρων τοῦ λαοῦ σου, λαβεῖν σεαυτῷ ἐξ αὐτῶν γυναῖκα. διότι ἐν τῇ ὑπερηφανίᾳ ἀπωλία καὶ ἀκαταστασία πολλή, καὶ ἐν τῇ ἀχρεότητι ἐλάττωσις καὶ ἔνδεια μεγάλη· ἡ γὰρ ἀχρεότης μήτηρ ἐστὶν τοῦ λιμοῦ.
  - Swete apparatus 4:13: `απωλεια BᵃᵇA`
- **GII (Sinaiticus):** not extant
- **Greek, literally:** And now, child, love your brothers, and do not be arrogant in your heart toward your brothers and the sons and daughters of your people so as not to take a wife from them; for in arrogance there is ruin and great disorder, and in worthlessness there is diminution and great want, for worthlessness is the mother of famine.
- **Suggested:** And now, my child, love your kindred, and don't be too proud in your heart toward your kindred and the sons and daughters of your people to take a wife from among them; for in arrogance there is ruin and much disorder, and in worthlessness there is decay and great want; for worthlessness is the mother of famine.
- **Why:** Keeping RV's 'don't scorn your kindred ... to take a wife of them' for μὴ ὑπερηφανεύου ... λαβεῖν is obscure in modern English (almost sounding like a prohibition against marrying them); also WEB-C narrows ἀχρεότης ('worthlessness / shiftlessness', RV 'naughtiness') to 'idleness'. 'Kindred' is tracked under G4.
- **Recension:** WEB-C follows GI; GII differs: absent.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 4:13 renders ὑπερηφανεύου ... λαβεῖν as 'act arrogantly ... in taking' and translates ἀχρεότης as 'worthlessness'.

### Tobit 4:14 — SIGNIFICANT

*Issue:* accuracy, archaism · *confidence:* high

- **WEB-C:** Don’t let the wages of any man who works for you wait with you, but give it to him out of hand. If you serve God, you will be rewarded. Take heed to yourself, my child, in all your works, and be discreet in all your behavior.
- **Greek (GI 4:14):** μισθὸς παντὸς ἀνθρώπου ὃς ἐὰν ἐργάσηται παρὰ σοὶ μὴ αὐλισθήτω, ἀλλὰ ἀπόδος αὐτῷ παραυτίκα· ἐὰν δουλεύσῃς τῷ θεῷ, ἀποδοθήσεταί σοι. πρόσεχε σεαυτῷ, παιδίον, ἐν πᾶσι τοῖς ἔργοις σου, καὶ ἴσθι πεπαιδευμένος ἐν πάσῃ ἀναστροφῇ σου.
  - Swete apparatus 4:14: `εαν 2⁰] pr και A`
- **GII (Sinaiticus):** not extant
- **Greek, literally:** Let not the wages of any person who works for you stay overnight with you, but pay him at once; and if you serve God, you will be repaid. Watch yourself, child, in all your works, and be well-disciplined in all your conduct.
- **Suggested:** Don't let the wages of anyone who works for you stay overnight with you, but pay him at once. If you serve God, you will be rewarded. Watch yourself, my child, in all your works, and be disciplined in all your conduct.
- **Why:** 'Give it to him out of hand' retains an obsolete RV idiom for παραυτίκα ('at once / immediately') that in modern English means the opposite ('uncontrollably' or 'dismissively'); WEB-C's 'wait with you' also loses μὴ αὐλισθήτω ('stay overnight', echoing Lev 19:13), and 'discreet' narrows πεπαιδευμένος ('disciplined / educated').
- **Recension:** WEB-C follows GI; GII differs: absent.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 4:14 renders μὴ αὐλισθήτω as 'stay with you overnight', παραυτίκα as 'at once', and πεπαιδευμένος as 'disciplined'.

### Tobit 4:19 — MINOR

*Issue:* accuracy, consistency · *confidence:* high

- **WEB-C:** Bless the Lord your God at all times, and ask of him that your ways may be made straight, and that all your paths and counsels may prosper; for every nation has no counsel; but the Lord himself gives all good things, and he humbles whom he will, as he will. And now, my child, remember my commandments, and let them not be blotted out of your mind.
- **Greek (GI 4:19):** καὶ ἐν παντὶ καιρῷ εὐλόγει Κύριον τὸν θεόν, καὶ παρ᾽ αὐτοῦ αἴτησον ὅπως αἱ ὁδοί σου εὐθεῖαι γένωνται καὶ πᾶσαι αἱ τρίβοι καὶ βουλαὶ εὐοδωθῶσιν. διότι πᾶν ἔθνος οὐκ ἔχει βουλήν, ἀλλὰ αὐτὸς ὁ κύριος δίδωσιν πάντα τὰ ἀγαθὰ καὶ ὃ ἐὰν θέλῃ ταπεινοῖ, καθὼς βούλονται. καὶ νῦν, παιδίον, μνημόνευε τῶν ἐντολῶν μου, καὶ μὴ ἐξαλειφθήτωσαν ἐκ τῆς καρδίας σου.
  - Swete apparatus 4:19: `ο 2⁰] ον A | βουλονται] βουλεται A`
- **GII (Sinaiticus 4:19):** δώσει Κύριος αὐτοῖς βουλὴν ἀγαθήν· καὶ ὃν ἂν θέλῃ Κύριος ταπεινοῖ ἕως ᾅδου κατωτάτω. καὶ νῦν, παιδίον, μνημόνευε τὰς ἐντολὰς ταύτας, καὶ μὴ ἐξαλειφθήτωσαν ἐκ τῆς καρδίας σου.
- **Greek, literally:** And at every time bless the Lord God, and ask from him that your ways may be straight and all your paths and counsels may prosper; for no nation has counsel, but the Lord himself gives all good things, and whomever he wishes he humbles, as he wills. And now, child, remember my commandments, and let them not be blotted out from your heart.
- **Suggested:** Bless the Lord your God at all times, and ask him that your ways may be made straight, and that all your paths and counsels may prosper; for no nation has counsel of its own, but the Lord himself gives all good things, and he humbles whomever he wills, as he wills. And now, my child, remember my commandments, and don't let them be blotted out of your heart.
- **Why:** 'For every nation has no counsel' is a wooden Hebraism (πᾶν ἔθνος οὐκ ἔχει = 'no nation has') that reads ambiguously in modern English; also ἐκ τῆς καρδίας σου is rendered 'out of your mind' rather than 'heart' (inconsistent with 4:13).
- **Recension:** WEB-C follows GI-A; GII differs: substantial. Follows A's masculine ὅν ('whom') and singular βούλεται ('he wills') against B's neuter ὅ and plural βούλονται; GII resumes mid-verse with 'the Lord will give them good counsel' and 'humbles to the lowest Hades'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 4:19 translates 'no nation has understanding' and 'erased from your heart'.

### Tobit 5:3 — SIGNIFICANT

*Issue:* accuracy, archaism · *confidence:* high

- **WEB-C:** He gave him the handwriting, and said to him, “Seek a man who will go with you, and I will give him wages, while I still live; and go and receive the money.”
- **Greek (GI 5:3):** καὶ ἔδωκεν αὐτῷ τὸ χειρόγραφον, καὶ εἶπεν αὐτῷ Ζήτησον σεαυτῷ ἄνθρωπον ὃς συμπορεύσεταί σοι, καὶ δώσω αὐτῷ μισθὸν ἕως ζῶ, καὶ λάβε πορευθεὶς τὸ ἀργύριον.
- **GII (Sinaiticus 5:3):** τότε ἀποκριθεὶς Τωβεὶθ εἶπεν Τωβίᾳ τῷ υἱῷ αὐτοῦ Χειρόγραφον αὐτοῦ ἔδωκέν μοι καὶ χειρόγραφον ἔδωκα αὐτῷ, καὶ διεῖλον εἰς δύο καὶ ἐλάβομεν ἑκάτερος ἓν καὶ ἔθηκα μετὰ τοῦ ἀργυρίου· καὶ νῦν ἰδοὺ ἔτη εἴκοσι ἀφ᾽ οὗ παρεθέμην τὸ ἀργύριον τοῦτο ἐγώ. καὶ νῦν, παιδίον, ζήτησον σεαυτῷ ἄνθρωπον πιστὸν ὃς πορεύσεται μετὰ σοῦ, καὶ δώσομεν αὐτῷ μισθὸν ἕως ὅτου ἔλθῃς, καὶ λάβε παρ᾽ αὐτοῦ τὸ ἀργύριον τοῦτο.
- **Greek, literally:** And he gave him the signed receipt/bond, and said to him, 'Seek for yourself a man who will travel with you, and I will give him wages while I live; and go and get the silver.'
- **Suggested:** He gave him the signed receipt, and said to him, 'Seek a man who will go with you, and I will give him wages while I still live; and go and collect the money.'
- **Why:** WEB-C retains RV's archaic literalism 'the handwriting' for τὸ χειρόγραφον (a technical commercial term for a signed receipt, bond, or promissory note); in modern English 'handwriting' means penmanship and obscures the physical legal document Tobit hands Tobias.
- **Recension:** WEB-C follows GI; GII differs: substantial. GII expands with the story of splitting the bond in two, notes twenty years have passed, asks for a 'trustworthy man', and promises wages 'until you return' rather than 'while I live'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 5:3 translates τὸ χειρόγραφον as 'the bond'.

### Tobit 5:18 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB-C:** Don’t be greedy to add money to money; but let it be as refuse compared to our child.
  - *Versification:* WEB-C 5:18 = GI 5:19 (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 5:19):** ἀργύριον τῷ ἀργυρίῳ μὴ φθάσαι, ἀλλὰ περίψημα τοῦ παιδίου ἡμῶν γένοιτο.
- **GII (Sinaiticus 5:19):** ἀργύριον τῷ ἀργυρίῳ μὴ φθάσαι, ἀλλὰ περίψημα τοῦ παιδίου ἡμῶν γένοιτο.
- **Greek, literally:** May silver not be added to silver, but let it become a ransom/offscouring for our child.
- **Suggested:** Don't add money to money; let it be a ransom for our child.
- **Why:** GI 5:19 (ἀργύριον τῷ ἀργυρίῳ μὴ φθάσαι) contains no word for greed; RV/WEB-C insert 'Don't be greedy to'. Also περίψημα (literally 'refuse/offscouring') here functions idiomatically as 'ransom / expendable substitute' for the child.
- **Recension:** WEB-C follows GI; GII differs: same.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 5:19 translates without 'greedy' ('Do not add silver to silver') and renders περίψημα as 'a ransom'.

### Tobit 6:4 — MINOR

*Issue:* omission, silent recension mixing · *confidence:* high

- **WEB-C:** And the angel said to him, “Cut the fish open, and take the heart, the liver, and the bile, and keep them with you.”
  - *Versification:* WEB-C 6:4 = GI 6:5 (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 6:5):** καὶ εἶπεν αὐτῷ ὁ ἄγγελος Ἀνάτεμε τὸν ἰχθύν, καὶ λαβὼν τὴν καρδίαν καὶ τὸ ἧπαρ καὶ τὴν χολὴν θὲς ἀσφαλῶς.
- **GII (Sinaiticus 6:5):** καὶ εἶπεν αὐτῷ ὁ ἄγγελος Ἀνάσχισον τὸν ἰχθύν, καὶ ἔξελε τὴν χολὴν καὶ τὴν καρδίαν καὶ τὸ ἧπαρ αὐτοῦ καὶ ἀπόθες αὐτὰ μετὰ σαυτοῦ, καὶ τὰ ἔγκατα ἔκβαλε· ἔστιν γὰρ εἰς φάρμακον χρήσιμον ἡ χολὴ καὶ ἡ καρδία καὶ τὸ ἧπαρ αὐτοῦ.
- **Greek, literally:** And the angel said to him, 'Cut open the fish, and taking the heart and the liver and the gall, put them away safely.'
- **Suggested:** And the angel said to him, 'Cut the fish open, take the heart, the liver, and the bile, and put them away safely.'
- **Why:** WEB-C changed RV's 'put them up safely' (GI 6:5 θὲς ἀσφαλῶς) to 'keep them with you', dropping ἀσφαλῶς ('safely') and echoing GII's μετὰ σαυτοῦ ('with you').
- **Recension:** WEB-C follows mixed; GII differs: substantial. Follows GI 6:5, but replaces θὲς ἀσφαλῶς ('put away safely') with 'keep them with you' (echoing GII μετὰ σαυτοῦ); GII also adds throwing away the entrails and explains their medicinal value immediately.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 6:5 translates 'put them away safely', whereas NETS GII 6:5 has 'put them aside with you'.

### Tobit 6:7 — MINOR

*Issue:* omission, silent recension mixing · *confidence:* high · *see also:* G3

- **WEB-C:** He said to him, “About the heart and the liver: If a demon or an evil spirit troubles anyone, we must burn those and make smoke of them before the man or the woman, and the affliction will flee.
  - *Versification:* WEB-C 6:7 = GI 6:8 (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 6:8):** καὶ εἶπεν αὐτῷ Ἡ καρδία καὶ τὸ ἧπαρ, ἐάν τινα ὀχλῇ δαιμόνιον ἢ πνεῦμα πονηρόν· ταῦτα δὲ καπνίσαι ἐνώπιον ἀνθρώπου ἢ γυναικός, καὶ οὐ μηκέτι ὀχληθῇ.
  - Swete apparatus 6:8: `η καρδια ℵ*c.b] την καρδιαν ℵc.a | αυτου ιχθ. ℵ* (του ιχθ. ℵc.a⁽ᵛⁱᵈ) | δε] εδει A | καπνισον ℵ* (καπνισαι ℵc.a) | ου μηκετι] ουκετι ου μη A`
- **GII (Sinaiticus 6:8):** καὶ εἶπεν αὐτῷ Ἡ καρδία καὶ τὸ ἧπαρ τοῦ ἰχθύος κάπνισον ἐνώπιον ἀνθρώπου ἢ γυναικός, ᾧ ἀπάντημα δαιμονίου ἢ πνεύματος πονηροῦ· καὶ φεύξεται ἀπ᾽ αὐτοῦ πᾶν ἀπάντημα καὶ οὐ μὴ μείνωσιν μετ᾽ αὐτοῦ εἰς τὸν αἰῶνα.
- **Greek, literally:** And he said to him, 'As for the heart and the liver, if a demon or an evil spirit troubles someone, one must burn these to smoke before a man or a woman, and he/she will never again be troubled.'
- **Suggested:** He said to him, 'As for the heart and the liver: if a demon or an evil spirit troubles anyone, we must burn these to make smoke before the man or the woman, and that person will never be troubled again.'
- **Why:** WEB-C replaced RV's 'the party shall be no more vexed' (GI 6:8 καὶ οὐ μηκέτι ὀχληθῇ, 'will never again be troubled') with 'the affliction will flee', echoing GII's φεύξεται ἀπ᾽ αὐτοῦ πᾶν ἀπάντημα ('every affliction will flee') while dropping GI's emphatic οὐ μηκέτι ('never again'). 'Demon' is tracked under G3.
- **Recension:** WEB-C follows mixed; GII differs: substantial. Follows GI-A (ἔδει 'must') in the first part, then shifts toward GII's 'affliction will flee' (φεύξεται ... ἀπάντημα) instead of GI's οὐ μηκέτι ὀχληθῇ.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 6:8 translates 'he will never be troubled again', while NETS GII 6:8 has 'every affliction will flee away from him'.

### Tobit 7:8 — MINOR

*Issue:* omission, archaism · *confidence:* high · *see also:* G4, G7

- **WEB-C:** and Edna his wife and Sarah his daughter wept. They received them gladly; and they killed a ram of the flock, and served them meat. But Tobias said to Raphael, “Brother Azarias, speak of those things of which you talked about in the way, and let the matter be finished.”
  - *Versification:* WEB-C 7:8 = GI 7:8 + GI 7:9 (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 7:8, 7:9):** καὶ Ἔδνα ἡ γυνὴ αὐτοῦ καὶ Σάρρα ἡ θυγάτηρ αὐτοῦ ἔκλαυσαν· καὶ ὑπεδέξαντο αὐτοὺς προθύμως. καὶ ἔθυσαν κριὸν προβάτων, καὶ παρέθηκαν ὄψα πλείονα. Εἶπεν δὲ Τωβείας τῷ Ῥαφαήλ Ἀζαρία ἀδελφέ, λάλησον ὑπὲρ ὧν ἔλεγες ἐν τῇ πορείᾳ, καὶ τελεσθήτω τὸ πρᾶγμα.
  - Swete apparatus 7:8: `η γυνπ] pr και A | εκλαυσεν Bᵃᵇ`
  - Swete apparatus 7:9: `om δε A* (superscr Aᵃ?) | Τωβιας BᵇA | πορεια] ενπορια A | τελεσθητω] στητω A`
- **GII (Sinaiticus 7:8, 7:9):** καὶ Ἔδνα ἡ γυνὴ αὐτοῦ ἔκλαυσεν αὐτόν, καὶ Σάρρα ἡ θυγάτηρ αὐτῶν ἔκλαυσεν καὶ αὐτή. καὶ ἔθυσεν κριὸν ἐκ προβάτων καὶ ὑπεδέξατο αὐτοὺς προθύμως. Καὶ ὅτε ἐλούσαντο καὶ ἐνίψαντο καὶ ἀνέπεσαν δειπνῆσαι εἶπεν Τωβείας τῷ Ῥαφαήλ Ἀζαρία ἀδελφέ, εἰπὸν Ῥαγουὴλ ὃπως δῷ μοι Σάρραν τὴν ἀδελφήν μου.
- **Greek, literally:** And Edna his wife and Sarah his daughter wept; and they welcomed them eagerly. And they slaughtered a ram of the flock and set out abundant dishes/food. Then Tobias said to Raphael, 'Brother Azarias, speak about the things you mentioned on the journey, and let the matter be settled.'
- **Suggested:** and Edna his wife and Sarah his daughter wept. They received them gladly, killed a ram of the flock, and set out abundant food before them. But Tobias said to Raphael, 'Brother Azarias, speak of the things you talked about on the journey, and let the matter be settled.'
- **Why:** In modernizing RV's 'set store of meat before them' (GI 7:8 παρέθηκαν ὄψα πλείονα), WEB-C dropped πλείονα ('abundant / large servings') and retained archaic 'meat' for ὄψα ('dishes/food'); 'Brother' and 'Azarias' are tracked under G4/G7.
- **Recension:** WEB-C follows GI; GII differs: substantial. GII adds bathing, washing, and reclining to dine, and has Tobias explicitly tell Raphael to ask Raguel for 'Sarah my sister'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 7:9 translates παρέθηκαν ὄψα πλείονα as 'set out large servings of food'.

### Tobit 7:11 — SIGNIFICANT

*Issue:* silent recension mixing · *confidence:* high

- **WEB-C:** I have given my child to seven men of our relatives, and whenever they came in to her, they died in the night. But for the present be merry.” And Tobias said, “I will taste nothing here, until you all make a covenant and enter into that covenant with me.”
  - *Versification:* WEB-C 7:11 = GI 7:11 (first part) (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 7:11):** ἔδωκα τὸ παιδίον μου ἑπτὰ ἀνδράσιν, καὶ ὁπότε ἐὰν εἰσεπορεύοντο πρὸς αὐτήν, ἀπέθνησκον ὑπὸ νύκτα. ἀλλὰ τὸ νῦν ἔχων ἡδέως γίνου. καὶ εἶπεν Τωβίας Οὐ γεύομαι οὐδὲν ὧδε ἕως ἂν στήσητε καὶ σταθῆτε πρὸς μέ.
  - Swete apparatus 7:11: `παιδιον] παιδαρον A* (παιδειον(ε sup ras] Aᵃ?) | om μου A | εαν] αν A | απεθνησκοσαν ΒaA | νυκτα] pr την A | εχον BᵃᵇA | Τωβιας BᵇA (item 11) | γευσομαι A | om δε 1⁰ A 11 υμιν] ημιν A (υμ. Aa)`
- **GII (Sinaiticus 7:11):** ἔδωκα αὐτὴν ζ᾽ ἀνδράσιν τῶν ἀδελφῶν ἡμῶν, καὶ πάντες ἀπέθανον τὴν νύκτα ὁπότε εἰσεπορεύοντο πρὸς αὐτήν. καὶ νῦν, παιδίον, φάγε καὶ πίε καὶ Κύριος ποιήσει ἐν ὑμῖν. καὶ εἶπεν Τωβείας Οὐ μὴ φάγω ἐντεῦθεν οὐδὲ μὴ πίω ἕως ἂν διαστήσῃς τὰ πρὸς ἐμέ. καὶ εἶπεν αὐτῷ Ῥαγουὴλ ὅτι Ποιῶ, καὶ αὐτὴ δίδοταί σοι κατὰ τὴν κρίσιν τῆς βίβλου Μωυσέως, καὶ ἐκ τοῦ οὐρανοῦ κέκριταί σοι δοθῆναι· κομίζου τὴν ἀδελφήν σου. ἀπὸ τοῦ νῦν σὺ ἀδελφὸς εἶ αὐτῆς καὶ αὐτὴ ἀδελφή σου· δέδοταί σοι ἀπὸ τῆς σήμερον καὶ εἰς τὸν αἰῶνα. καὶ ὁ κύριος τοῦ οὐρανοῦ εὐοδώσει ὑμᾶς, παιδίον, τὴν νύκτα ταύτην καὶ ποιήσαι ἐφ᾽ ὑμᾶς ἔλεος καὶ εἰρήνην.
- **Greek, literally:** I have given my child to seven men, and whenever they went in to her, they died during the night. But for the present be merry. And Tobias said, 'I will taste nothing here until you confirm and are bound to me.'
- **Suggested:** I have given my child to seven men, and whenever they went in to her, they died in the night. But for now, be merry.' And Tobias said, 'I will taste nothing here until you make a binding agreement with me.'
- **Why:** WEB-C silently inserted 'of our relatives' into 'seven men', importing τῶν ἀδελφῶν ἡμῶν from GII 7:11 when neither GI (B/A) nor RV 1895 has it — adding genealogical/legal detail absent from GI.
- **Recension:** WEB-C follows mixed; GII differs: substantial. Follows GI 7:11a (with A's future γεύσομαι), but WEB-C silently imports 'of our relatives' (τῶν ἀδελφῶν ἡμῶν) from GII 7:11, absent from GI and RV 1895.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 7:11 reads simply 'to seven husbands', while 'of our kinsmen' appears only in NETS GII 7:11.

### Tobit 7:12 — MINOR

*Issue:* accuracy · *confidence:* high · *see also:* G4

- **WEB-C:** Raguel said, “Take her to yourself from now on according to custom. You are her relative, and she is yours. The merciful God will give all good success to you.”
  - *Versification:* WEB-C 7:12 = GI 7:11 (last part) (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 7:11):** καὶ εἶπεν Ῥαγουήλ Κομίζου αὐτὴν ἀπὸ τοῦ νῦν κατὰ τὴν κρίσιν· σὺ δὲ ἀδελφὸς εἶ αὐτῆς, καὶ αὐτή σού ἐστιν· ὁ δὲ ἐλεήμων θεὸς εὐοδώσει ὑμῖν τὰ κάλλιστα.
  - Swete apparatus 7:11: `παιδιον] παιδαρον A* (παιδειον(ε sup ras] Aᵃ?) | om μου A | εαν] αν A | απεθνησκοσαν ΒaA | νυκτα] pr την A | εχον BᵃᵇA | Τωβιας BᵇA (item 11) | γευσομαι A | om δε 1⁰ A 11 υμιν] ημιν A (υμ. Aa)`
- **GII (Sinaiticus 7:11):** ἔδωκα αὐτὴν ζ᾽ ἀνδράσιν τῶν ἀδελφῶν ἡμῶν, καὶ πάντες ἀπέθανον τὴν νύκτα ὁπότε εἰσεπορεύοντο πρὸς αὐτήν. καὶ νῦν, παιδίον, φάγε καὶ πίε καὶ Κύριος ποιήσει ἐν ὑμῖν. καὶ εἶπεν Τωβείας Οὐ μὴ φάγω ἐντεῦθεν οὐδὲ μὴ πίω ἕως ἂν διαστήσῃς τὰ πρὸς ἐμέ. καὶ εἶπεν αὐτῷ Ῥαγουὴλ ὅτι Ποιῶ, καὶ αὐτὴ δίδοταί σοι κατὰ τὴν κρίσιν τῆς βίβλου Μωυσέως, καὶ ἐκ τοῦ οὐρανοῦ κέκριταί σοι δοθῆναι· κομίζου τὴν ἀδελφήν σου. ἀπὸ τοῦ νῦν σὺ ἀδελφὸς εἶ αὐτῆς καὶ αὐτὴ ἀδελφή σου· δέδοταί σοι ἀπὸ τῆς σήμερον καὶ εἰς τὸν αἰῶνα. καὶ ὁ κύριος τοῦ οὐρανοῦ εὐοδώσει ὑμᾶς, παιδίον, τὴν νύκτα ταύτην καὶ ποιήσαι ἐφ᾽ ὑμᾶς ἔλεος καὶ εἰρήνην.
- **Greek, literally:** And Raguel said, 'Take her from now on according to the decree/ordinance; you are her brother, and she is yours; and the merciful God will prosper you with the best.'
- **Suggested:** Raguel said, 'Take her from now on according to the decree. You are her kinsman, and she is yours. May the merciful God grant you all good success.'
- **Why:** WEB-C altered RV's 'according to the manner' to 'according to custom' for κατὰ τὴν κρίσιν (GI 7:11b), further obscuring the legal/Mosaic sense of κρίσις ('decree / ordinance / legal right', cf. GII 'decree of the book of Moses'). 'Relative' for ἀδελφός is tracked under G4.
- **Recension:** WEB-C follows GI; GII differs: substantial. GII 7:11b expands Raguel's speech greatly, citing the book of Moses, declaring it decreed from heaven, and pronouncing 'from now on you are her brother and she is your sister, forever'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 7:11 translates κατὰ τὴν κρίσιν as 'according to the decree'.

### Tobit 7:14 — MINOR

*Issue:* archaism, accuracy · *confidence:* high

- **WEB-C:** He called Edna his wife, then took a book, wrote a contract, and sealed it.
  - *Versification:* WEB-C 7:14 = GI 7:13 (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 7:13):** καὶ ἐκάλεσεν Ἔδναν τὴν γυναῖκα αὐτοῦ· καὶ λαβὼν βιβλίον ἔγραψεν συνγραφὴν καὶ ἐσφραγίσαντο.
  - Swete apparatus 7:13: `συγγραφην Bᵃᵇ | εσφραγισατο A`
- **GII (Sinaiticus 7:13):** καὶ ἐκάλεσεν τὴν μητέρα αὐτῆς καὶ εἶπεν ἐνεγκεῖν βιβλίον, καὶ ἔγραψεν συνγραφὴν βιβλίου συνοικήσεως καὶ ὡς δίδωσιν αὐτὴν αὐτῷ γυναῖκα κατὰ τὴν κρίσιν τοῦ Μωυσέως νόμου.
- **Greek, literally:** And he called Edna his wife, and taking a scroll/sheet of papyrus he wrote a contract, and he sealed it [B: they sealed it].
- **Suggested:** He called Edna his wife, took a scroll, wrote out a marriage contract, and sealed it.
- **Why:** WEB-C retains RV's 'took a book' for λαβὼν βιβλίον (GI 7:13); in the context of writing and sealing a legal marriage contract, βιβλίον means a scroll or sheet of papyrus, not a bound book.
- **Recension:** WEB-C follows GI-A; GII differs: minor. Follows A's singular ἐσφραγίσατο ('sealed it') against B's plural ἐσφραγίσαντο ('they sealed it'); GII specifies 'a contract of marriage according to the decree of the law of Moses' and omits sealing.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 7:13 translates βιβλίον as 'a scroll' (and follows B's plural 'they set their seals to it').

### Tobit 9:5 — SIGNIFICANT

*Issue:* accuracy, archaism · *confidence:* high

- **WEB-C:** So Raphael went on his way, and lodged with Gabael, and gave him the handwriting; so he brought forth the bags with their seals, and gave them to him.
- **Greek (GI 9:5):** καὶ ἐπορεύθη Ῥαφαήλ, καὶ ηὐλίσθη παρὰ Γαβαήλ, καὶ ἔδωκεν αὐτῷ τὸ χειρόγραφον· ὃς δὲ προήνεγκεν τὰ θυλάκια ἐν ταῖς σφραγῖσιν καὶ ἔδωκεν αὐτῷ.
  - Swete apparatus 9:5: `Γαβαηλω A`
- **GII (Sinaiticus 9:5):** καὶ ἐπορεύθη Ῥαφαὴλ καὶ οἱ τέσσαρες οἰκέται καὶ αἱ δύο κάμηλοι εἰς Ῥάγας τῆς Μηδίας, καὶ ηὐλίσθησαν παρὰ Γαβαήλῳ, καὶ ἔδωκεν αὐτῷ τὸ χειρόγραφον αὐτοῦ, καὶ ὑπέδειξεν αὐτῷ περὶ Τωβείου τοῦ υἱοῦ Τωβείθ, ὅτι ἔλαβεν γυναῖκα καὶ ὅτι καλεῖ αὐτὸν εἰς τὸν γάμον. καὶ ἀναστὰς παρηρίθμησεν αὐτῷ τὰ θυλάκια σὺν ταῖς σφραγῖσιν καὶ συνέθηκαν αὐτά.
- **Greek, literally:** And Raphael went and stayed with Gabael, and gave him the signed receipt/bond; and he brought out the bags with their seals and gave them to him.
- **Suggested:** So Raphael went on his way, lodged with Gabael, and gave him the signed receipt; so Gabael brought out the bags with their seals and gave them to him.
- **Why:** As at 5:3, WEB-C keeps RV's archaic literalism 'the handwriting' for τὸ χειρόγραφον ('the signed receipt / bond'), which in modern English means penmanship rather than the commercial receipt authorizing release of the sealed money bags.
- **Recension:** WEB-C follows GI; GII differs: substantial. GII adds the four servants and two camels, Raphael informing Gabael of Tobias's marriage and invitation, and Gabael counting and loading the sealed bags.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 9:5 translates τὸ χειρόγραφον as 'the bond'.

### Tobit 10:2 — MINOR

*Issue:* archaism · *confidence:* high

- **WEB-C:** he said, “Is he perchance detained? Or is Gabael perchance dead, and there is no one to give him the money?”
- **Greek (GI 10:2):** εἶπεν Μή ποτε κατῄσχυνται; ἢ μή ποτε ἀπέθανεν Γαβαήλ, καὶ οὐδεὶς δίδωσιν αὐτῷ τὸ ἀργύριον;
  - Swete apparatus 10:2: `ειπεν] + Τωβιας A`
- **GII (Sinaiticus 10:2):** εἶπεν Μή ποτε κατεσχέθη ἐκεῖ; ἢ μή ποτε ἀπέθανεν ὁ Γαβαήλ, καὶ οὐδεὶς αὐτῷ δίδωσιν τὸ ἀργύριον;
- **Greek, literally:** he said, 'Could it be that they have been put to shame/disappointed [GII: he has been detained there]? Or could it be that Gabael has died, and no one is giving him the silver?'
- **Suggested:** he said, 'Could he have been detained? Or has Gabael perhaps died, and there is no one to give him the money?'
- **Why:** WEB-C retains RV's archaic 'perchance' twice for μή ποτε ('perhaps'). Note that WEB-C's adoption of GII's 'detained' (κατεσχέθη) over GI's κατῄσχυνται ('put to shame') is disclosed in a footnote and is therefore not silent recension mixing.
- **Recension:** WEB-C follows mixed; GII differs: minor. Follows GI structure (without GII's ἐκεῖ 'there'), but adopts GII's κατεσχέθη ('detained') in the text while footnoting GI's κατῄσχυνται ('put to shame').
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 10:2 replaces 'perchance' with 'perhaps' (and translates GI's 'disappointed' vs. GII's 'detained').

### Tobit 10:5 — MINOR

*Issue:* ambiguity silently resolved, accuracy · *confidence:* high

- **WEB-C:** “I care about nothing, my child, since I have let you go, the light of my eyes.”
- **Greek (GI 10:5):** Οὐ μέλει μοι, τέκνον, ὅτι ἀφῆκά σε τὸ φῶς τῶν ὀφθαλμῶν μου;
  - Swete apparatus 10:5: `μοι] μ A sup ras A`
- **GII (Sinaiticus 10:5):** Οὐαί μοι, τέκνον, ὅτι ἀφῆκά σε πορευθῆναι, τὸ φῶς τῶν ὀφθαλμῶν μου.
- **Greek, literally:** Does it not matter to me [or: I do not care], child, that I let you go, the light of my eyes?
- **Suggested:** Don't I care, my child, that I let you go, the light of my eyes?
- **Why:** Swete punctuates GI 10:5 as a grief-stricken rhetorical question (Οὐ μέλει μοι, τέκνον, ὅτι ἀφῆκά σε...; 'Do I not care, my child, that I let you go...?'); RV/WEB-C silently turn it into a declarative statement and supply 'about nothing' (absent from the Greek), while footnoting GII's 'Woe is me'.
- **Recension:** WEB-C follows GI; GII differs: minor. GII reads Οὐαί μοι ('Woe to me', noted in WEB-C's footnote) and adds πορευθῆναι ('to go').
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 10:5 renders the verse as a question ('Do I not care, my child, that I let you go...?') without supplying 'nothing'.

### Tobit 10:6 — MINOR

*Issue:* archaism · *confidence:* high

- **WEB-C:** Tobit said to her, “Hold your peace. Don’t worry. He is in good health.”
- **Greek (GI 10:6):** καὶ Τωβεὶτ λέγει αὐτῇ Σίγα, μὴ λόγον ἔχε, ὑγιαίνει.
- **GII (Sinaiticus 10:6):** καὶ Τωβεὶθ ἔλεγεν αὐτῇ Σίγα, μὴ λόγον ἔχε, ἀδελφή, ὑγιαίνει· καὶ μάλα περισπασμὸς αὐτοῖς ἐγένετο ἐκεῖ, καὶ ὁ ἄνθρωπος ὁ πορευθεὶς μετ᾽ αὐτοῦ πιστός ἐστιν καὶ εἷς τῶν ἀδελφῶν ἡμῶν· μὴ λυποῦ περὶ αὐτοῦ, ἀδελφή, ἤδη παρέσται.
- **Greek, literally:** And Tobit says to her, 'Be quiet, do not worry, he is in good health.'
- **Suggested:** Tobit said to her, 'Be quiet! Don't worry; he is in good health.'
- **Why:** WEB-C retains RV's obsolete idiom 'Hold your peace' for Σίγα ('Be quiet / Hush').
- **Recension:** WEB-C follows GI; GII differs: substantial. GII adds a long reassurance from Tobit that they must have been delayed, that Tobias's companion is trustworthy and one of their kin, and that he will arrive soon.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 10:6 translates Σίγα as 'Be quiet'.

### Tobit 10:7 — MINOR

*Issue:* archaism, accuracy · *confidence:* high

- **WEB-C:** And she said to him, “Hold your peace. Don’t deceive me. My child has perished.” And she went out every day into the way by which they went, and ate no bread in the day-time, and didn’t stop bewailing her son Tobias for whole nights, until the fourteen days of the wedding feast were expired, which Raguel had sworn that he should spend there. Then Tobias said to Raguel, “Send me away, for my father and my mother look no more to see me.”
- **Greek (GI 10:7):** καὶ εἶπεν αὐτῷ Σίγα, μὴ πλάνα με· ἀπώλετο τὸ παιδίον μου. καὶ ἐπορεύετο καθ᾽ ἡμέραν εἰς τὴν ὁδὸν ἔξω οἵας ἀπῆλθεν, ἡμέρας τε ἄρτον οὐκ ἤσθιεν, τὰς δὲ νύκτας οὐ διελίμπανεν θρηνοῦσα Τωβείαν τὸν υἱὸν αὐτῆς, ἕως οὗ συνετελέσθησαν αἱ δέκα τέσσαρες ἡμέραι τοῦ γάμου ἃς ὤμοσεν Ῥαγουὴλ ποιῆσαι αὐτὸν ἐκεῖ. Εἶπεν δὲ Τωβείας τῷ Ῥαγουήλ Ἐξαπόστειλόν με, ὅτι ὁ πατήρ μου καὶ ἡ μήτηρ μου οὐκέτι ἐλπίζουσιν ὄψεσθαί με.
  - Swete apparatus 10:7: `απηλθαν A | ησθιε Bᵇ | νυκτας] + ολας A | διελιπανεν B* (-λιμπ.Bᵇ(vid)A) | Τωβιας Bᵇ | τω Ραγουηλ] om τω Bᵃᵇ`
- **GII (Sinaiticus 10:7):** καί εἶπεν αὐτῷ Σίγα ἀπ᾽ ἐμοῦ καὶ μή με πλάνα· ἀπώλετο τὸ παιδίον μου. καὶ ἐκπηδήσασα περιεβλέπετο τὴν ὁδὸν ᾗ ᾤχετο ὁ υἱὸς αὐτῆς καθ᾽ ἡμέραν καὶ οὐκ ἐπείθετο οὐδενί, καὶ ὅτε ἔδυ ὁ ἥλιος εἰσπορευομένη ἐθρήνει καὶ ἔκλαιεν τὴν νύκτα ὅλην καὶ οὐκ εἶχεν ὕπνον. Καὶ ὅτε συνετελέσθησαν αἱ δέκα τέσσαρες ἡμέραι τοῦ γάμου ἃς ὤμοσεν Ῥαγουὴλ ποιῆσαι τῇ θυγατρὶ αὐτοῦ, εἰσῆλθεν πρὸς αὐτὸν Τωβείας καὶ εἶπεν Ἐξαπόστειλόν με, γινώσκω γὰρ ἐγὼ ὅτι ὁ πατήρ μου καὶ ἡ μήτηρ μου οὐ πιστεύουσιν ὅτι ὄψονταί με ἔτι· καί νῦν ἀξιῶ σε, πάτερ, ὅπως ἐξαποστείλῃς με καὶ πορευθῶ πρὸς τὸν πατέρα μου· ἤδη ὑπέδειξά σοι ὡς ἀφῆκα αὐτόν.
- **Greek, literally:** And she said to him, 'Be quiet, do not deceive me; my child has perished.' ... Then Tobias said to Raguel, 'Send me away, because my father and my mother no longer hope to see me.'
- **Suggested:** And she said to him, 'Be quiet! Don't deceive me. My child has perished.' And she went out every day to the road by which they had gone, ate no bread in the daytime, and didn't stop mourning her son Tobias for whole nights, until the fourteen days of the wedding feast were over, which Raguel had sworn he should spend there. Then Tobias said to Raguel, 'Send me away, for my father and my mother no longer hope to see me.'
- **Why:** Retains obsolete 'Hold your peace' for Σίγα ('Be quiet') and archaic 'look no more to see me' for οὐκέτι ἐλπίζουσιν ὄψεσθαί με ('no longer hope/expect to see me').
- **Recension:** WEB-C follows GI-A; GII differs: substantial. Follows A's plural ἀπῆλθαν ('by which they went') and '+ ὅλας' ('whole nights'); GII adds Anna refusing to listen to anyone and getting no sleep, plus Tobias pleading further with Raguel.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 10:7 translates Σίγα as 'Be quiet' and οὐκέτι ἐλπίζουσιν ὄψεσθαί με as 'do not hope to see me again'.

### Tobit 11:8 — MINOR

*Issue:* archaism, accuracy · *confidence:* high

- **WEB-C:** Therefore anoint his eyes with the bile, and being pricked with it, he will rub, and will make the white films fall away. Then he will see you.”
- **Greek (GI 11:8):** σὺ ἔγχρισον τὴν χολὴν εἰς τοὺς ὀφθαλμοὺς αὐτοῦ, καὶ δηχθεὶς διατρίψει καὶ ἀποβαλεῖται τὰ λευκώματα καὶ ὄψεταί σε.
  - Swete apparatus 11:8: `συ] + ουν A | ενχρισον A | απο- | βαλει A`
- **GII (Sinaiticus 11:8):** ἔνπλασον τὴν χολὴν τοῦ ἰχθύος εἰς τοὺς ὀφθαλμοὺς αὐτοῦ, καὶ ἀποστύψει τὸ φάρμακον καὶ ἀπολεπίσει τὰ λευκώματα ἀπὸ τῶν ὀφθαλμῶν αὐτοῦ, καὶ ἀναβλέψει ὁ πατήρ σου καὶ ὄψεται τὸ φῶς.
- **Greek, literally:** You therefore anoint his eyes with the gall, and when stung he will rub [them] and shed the white films, and he will see you.
- **Suggested:** Therefore anoint his eyes with the bile, and when they sting, he will rub them and make the white films peel away. Then he will see you.
- **Why:** WEB-C retains RV's awkward, archaic 'being pricked with it' for δηχθείς ('stung / when he feels the sting'), even though WEB-C modernized the cognate συνεδήχθησαν in 11:12 from RV 'smart' to 'hurt'.
- **Recension:** WEB-C follows GI-A; GII differs: minor. Follows A's '+ οὖν' ('Therefore'); GII says 'plaster the fish's gall', 'the medicine will contract and scale off the white films', and 'he will see the light'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 11:8 renders δηχθείς as 'when he feels the sting'.

### Tobit 11:11 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB-C:** and took hold of his father. He rubbed the bile on his father’s eyes, saying, “Cheer up, my father.”
- **Greek (GI 11:11):** καὶ ἐπελάβετο τοῦ πατρὸς αὐτοῦ, καὶ προσέπασεν τὴν χολὴν ἐπὶ τοὺς ὀφθαλμοὺς τοῦ πατρὸς αὐτοῦ λέγων Θάρσει, πάτερ.
  - Swete apparatus 11:11: `προσεπασεν] α sup ras Aᵃ | επι] εις A`
- **GII (Sinaiticus 11:11):** καὶ ἡ χολὴ τοῦ ἰχθύος ἐν τῇ χειρὶ αὐτοῦ, καὶ ἐνεφύσησεν εἰς τοὺς ὀφθαλμοὺς αὐτοῦ καὶ ἐλάβετο αὐτοῦ καὶ εἶπεν Θάρσει, πάτερ. καὶ ἐπέβαλεν τὸ φάρμακον ἐπ᾽ αὐτὸν καὶ ἐπέδωκεν·
- **Greek, literally:** and he took hold of his father and sprinkled/applied the gall upon his father's eyes, saying, 'Take courage, father.'
- **Suggested:** and took hold of his father. He applied the bile to his father's eyes, saying, 'Take courage, my father.'
- **Why:** WEB-C changed RV's 'strake' (προσέπασεν, 'sprinkled / applied / daubed') to 'rubbed', confusing Tobias's application of the bile with Tobit rubbing his own eyes in 11:12; also 'Cheer up' trivializes Θάρσει ('Take courage', RV 'Be of good cheer').
- **Recension:** WEB-C follows GI; GII differs: substantial. GII says Tobias blew into his father's eyes, took hold of him, applied the medicine, and waited.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 11:11 translates προσέπασεν as 'sprinkled' and Θάρσει as 'Take courage'.

### Tobit 12:6 — MINOR

*Issue:* omission · *confidence:* high · *see also:* G6

- **WEB-C:** Then he called them both privately, and said to them, “Bless God, and give him thanks, and magnify him, and give him thanks in the sight of all that live, for the things which he has done with you. It is good to bless God and exalt his name, showing forth with honor the works of God. Don’t be slack to give him thanks.
- **Greek (GI 12:6):** καὶ καλέσας τοὺς δύο κρυπτῶς εἶπεν αὐτοῖς Εὐλογεῖτε τὸν θεὸν καὶ αὐτῷ ἐξομολογεῖσθε, μεγαλωσύνην δίδοτε αὐτῷ, καὶ ἐξομολογεῖσθε αὐτῷ ἐνώπιον πάντων τῶν ζώντων περὶ ὧν ἐποίησεν μεθ᾽ ὑμῶν. ἀγαθὸν τὸ εὐλογεῖν τὸν θεὸν καὶ ὑψοῖν τὸ ὄνομα αὐτοῦ, τοὺς λόγους τῶν ἔργων τοῦ θεοῦ ἐντίμως ὑποδεικνύοντες· καὶ μὴ ὀκνεῖτε ἐξομολογεῖσθαι αὐτῷ.
  - Swete apparatus 12:6: `και 1⁰] τοτε A | om εξομολογεισθε 1⁰...και 3° A | om αυτω 3° A | υφουν A | υποδειγν. A`
- **GII (Sinaiticus 12:6):** τότε ἐκάλεσεν τοὺς δύο κρυπτῶς καὶ εἶπεν αὐτοῖς Τὸν θεὸν εὐλογεῖτε καὶ αὐτῷ ἐξομολογεῖσθε ἐνώπιον πάντων τῶν ζώντων ἃ ἐποίησεν μεθ᾽ ὑμῶν ἀγαθά, τοῦ εὐλογεῖν καὶ ὑμνεῖν τὸ ὄνομα αὐτοῦ. τοὺς λόγους τοῦ θεοῦ ὑποδείκνυτε πᾶσιν ἀνθρώποις ἐντίμως, καὶ μὴ ὀκνεῖτε ἐξομολογεῖσθαι αὐτῷ.
- **Greek, literally:** And calling the two privately he said to them, 'Bless God and acknowledge him; give him majesty and acknowledge him before all the living for the things he has done with you. It is good to bless God and exalt his name, declaring with honor the words/accounts of the works of God; and do not hesitate to acknowledge him.'
- **Suggested:** Then he called them both privately, and said to them, 'Bless God, give him thanks, magnify him, and give him thanks in the sight of all who live for the things he has done with you. It is good to bless God and exalt his name, declaring with honor the accounts of the works of God. Don't hesitate to give him thanks.'
- **Why:** WEB-C (from RV) omits τοὺς λόγους ('the words/accounts of') in τοὺς λόγους τῶν ἔργων τοῦ θεοῦ ('showing forth with honor the works of God'). 'Give him thanks' (ἐξομολογέομαι) is tracked under G6.
- **Recension:** WEB-C follows GI; GII differs: minor. Follows B's full text (whereas A omits the first ἐξομολογεῖσθε ... καί); GII shortens the opening verbs and reads 'the words of God' without 'of the works'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 12:6 preserves τοὺς λόγους as 'the words of the works of God'.

### Tobit 12:13 — MINOR

*Issue:* accuracy, archaism · *confidence:* high

- **WEB-C:** And when you didn’t delay to rise up, and leave your dinner, that you might go and cover the dead, your good deed was not hidden from me. I was with you.
- **Greek (GI 12:13):** καὶ ὅτε οὐκ ὤκνησας ἀναστῆναι καὶ καταλιπεῖν τὸ ἄριστόν σου ὅπως ἀπελθὼν περιστείλῃς τὸν νεκρόν, οὐκ ἔλαθές με ἀγαθοποιῶν, ἀλλὰ σὺν σοὶ ἤμην.
  - Swete apparatus 12:13: `καταλειπιν A 13 ελαθες με] ς με sup ras A | αγαθοποιων] αγαθον ποιων A`
- **GII (Sinaiticus 12:13):** καὶ ὅτε οὐκ ὤκνησας ἀναστῆναι καὶ καταλιπεῖν σου τὸ ἄριστον καὶ ᾤχου καὶ περιέστειλες τὸν νεκρόν,
- **Greek, literally:** And when you did not hesitate to rise up and leave your dinner so that going out you might prepare for burial/bury the dead man, you were not hidden from me doing good, but I was with you.
- **Suggested:** And when you didn't hesitate to rise up and leave your dinner to go and bury the dead man, your good deed wasn't hidden from me; I was with you.
- **Why:** WEB-C retains RV's overly literal 'cover the dead' for περιστείλῃς τὸν νεκρόν; περιστέλλω is a standard Greek idiom for wrapping/preparing a corpse for burial or burying it (as Tobit did in ch. 2), not merely covering a body.
- **Recension:** WEB-C follows GI; GII differs: substantial. GII omits 'your good deed was not hidden from me, but I was with you', continuing directly into 12:14 ('then I was sent to test you').
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 12:13 translates περιστείλῃς τὸν νεκρόν as 'bury the dead'.

### Tobit 12:22 — MINOR

*Issue:* consistency, archaism · *confidence:* high · *see also:* G6

- **WEB-C:** They confessed the great and wonderful works of God, and how the angel of the Lord had appeared to them.
- **Greek (GI 12:22):** καὶ ἐξομολογοῦντο τὰ ἔργα τὰ μεγάλα καὶ θαυμαστὰ αὐτοῦ, ὡς ὤφθη αὐτοῖς ἄγγελος Κυρίου.
  - Swete apparatus 12:22: `εξωμολογουντο A | αυτου] του θεου και A | αγγελος] pr ο A`
- **GII (Sinaiticus 12:22):** καὶ ηὐλόγουν καὶ ὕμνουν τὸν θεὸν καὶ ἐξωμολογοῦντο αὐτῷ ἐπὶ τὰ ἔργα αὐτοῦ τὰ μεγάλα ταῦτα, ὡς ὤφθη αὐτοῖς ἄγγελος θεοῦ.
- **Greek, literally:** And they acknowledged/praised the great and wonderful works of God, and how the angel of the Lord had appeared to them.
- **Suggested:** They praised the great and wonderful works of God, and how the angel of the Lord had appeared to them.
- **Why:** Everywhere else in chs. 11–14 (10 times) WEB-C renders ἐξομολογέομαι as 'give thanks', but here alone it keeps RV's 'confessed', which in modern English suggests admitting guilt rather than praising or acknowledging God's mighty deeds.
- **Recension:** WEB-C follows GI-A; GII differs: minor. Follows A's τοῦ θεοῦ καί ('of God, and') and ὁ ἄγγελος ('the angel') against B's αὐτοῦ without καί/ὁ; GII adds 'blessing and singing hymns to God'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 12:22 renders ἐξομολογοῦντο consistently with its other occurrences as 'acknowledged'.

### Tobit 13:4 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB-C:** Declare his greatness, there. Extol him before all the living, because he is our Lord, and God is our Father forever.
- **Greek (GI 13:4):** ἐκεῖ ὑποδείξατε τὴν μεγαλωσύνην αὐτοῦ, ὑψοῦτε αὐτὸν ἐνώπιον παντὸς ζῶντος· καθότι αὐτὸς κύριος ἡμῶν, καὶ θεὸς αὐτὸς πατὴρ ἡμῶν εἰς πάντας τοὺς αἰῶνας.
  - Swete apparatus 13:4: `θεος αυτος] ο θς ο A`
- **GII (Sinaiticus 13:4):** καὶ ἐκεῖ ὑπέδειξεν ὑμῖν τὴν μεγαλωσύνην αὐτοῦ· καὶ ὑψοῦτε αὐτὸν ἐνώπιον παντὸς ζῶντος, καθότι αὐτὸς ἡμῶν κύριός ἐστιν, καὶ αὐτὸς θεὸς ἡμῶν καὶ αὐτὸς πατὴρ ἡμῶν καὶ αὐτὸς θεὸς εἰς πάντας τοὺς αἰῶνας.
- **Greek, literally:** There declare his greatness, exalt him before every living being, because he is our Lord and God—he is our Father to all the ages.
- **Suggested:** Declare his greatness there. Extol him before all the living, because he is our Lord and God; he is our Father forever.
- **Why:** GI's καθότι αὐτὸς κύριος ἡμῶν, καὶ θεὸς αὐτὸς πατὴρ ἡμῶν predicates 'Lord', 'God', and 'Father' of the same 'he' (αὐτός); WEB-C's 'because he is our Lord, and God is our Father' awkwardly splits the sentence as if introducing a separate subject 'God'. Also removes the stray comma before 'there'.
- **Recension:** WEB-C follows GI; GII differs: minor. GII has past tense 'he showed you his greatness' and repeats αὐτός four times ('he is our Lord, and he is our God, and he is our Father, and he is God forever').
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 13:4 keeps 'he' as subject of all three predicates: 'because he is our Lord and God; he is our Father for all the ages'.

### Tobit 13:12 — SIGNIFICANT

*Issue:* accuracy, ambiguity silently resolved · *confidence:* high

- **WEB-C:** All those who hate you are cursed. All those who love you forever will be blessed.
- **Greek (GI 13:12):** ἐπικατάρατοι πάντες οἱ μισοῦντές σε, εὐλογημένοι ἔσονται πάντες οἱ ἀγαπῶντές σε εἰς τὸν αἰῶνα.
- **GII (Sinaiticus 13:12):** ἐπικατάρατοι πάντες οἳ ἐροῦσιν λόγον σκληρόν, ἐπικατάρατοι ἔσονται πάντες οἱ καθαιροῦντές σε καὶ κατασπῶντες τὰ τείχη σου, καὶ πάντες οἱ ἀνατρέποντες τούς πύργους σου καὶ ἐμπυρίζοντες τὰς οἰκήσεις σου· καὶ εὐλογητοὶ ἔσονται πάντες εἰς τὸν αἰῶνα οἱ φοβούμενοί σε.
- **Greek, literally:** Cursed are all who hate you; blessed forever will be all who love you.
- **Suggested:** Cursed are all those who hate you. All those who love you will be blessed forever.
- **Why:** By inverting RV's 'Blessed shall be all they that love thee for ever' into 'All those who love you forever will be blessed', WEB-C shifts 'forever' (εἰς τὸν αἰῶνα) from modifying 'will be blessed' to modifying 'love you', changing the meaning (cf. GII where εἰς τὸν αἰῶνα explicitly precedes the participle).
- **Recension:** WEB-C follows GI; GII differs: substantial. GII expands the curses to those who speak harsh words, demolish walls, topple towers, and burn dwellings, and blesses 'those who fear you'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 13:12 unambiguously attaches 'forever' to 'blessed': 'blessed forever will be all who love you'.

### Tobit 13:16 — SIGNIFICANT

*Issue:* accuracy · *confidence:* high

- **WEB-C:** For Jerusalem will be built with sapphires, emeralds, and precious stones; your walls and towers and battlements with pure gold.
- **Greek (GI 13:16):** ὅτι οἰκοδομηθήσεται Ἰερουσαλὴμ σαπφείρῳ καὶ σμαράγδῳ, καὶ λίθῳ ἐντίμῳ τὰ τείχη σου, καὶ οἱ πύργοι καὶ οἱ προμαχῶνες χρυσίῳ καθαρῷ,
  - Swete apparatus 13:16: `οικοδομηθησεται] ι sup ras (seq ras <lb n="1"/> lit) Aᵃ | σαππειρω B σαπηφιρω A | εντιμω] επιτιμω· A | χρυσιω] pr εν A`
- **GII (Sinaiticus 13:16):** ὅτι Ἰερουσαλὴμ οἰκοδομηθήσεται τῇ πόλει οἶκος αὐτοῦ εἰς πάντας τοὺς αἰῶνας. μακάριος ἔσομαι ἂν γένηται τὸ κατάλιμμα τοῦ σπέρματός μου ἰδεῖν τὴν δόξαν σου καὶ ἐξομολογήσασθαι τῷ βασιλεῖ τοῦ οὐρανοῦ. καὶ αἱ θύραι Ἰερουσαλὴμ σαπφείρῳ καὶ σμαράγδῳ οἰκοδομηθήσονται, καὶ λίθῳ τιμίῳ πάντα τὰ τείχη σου· οἱ πύργοι Ἰερουσαλὴμ χρυσίῳ οἰκοδομηθήσονται καὶ οἱ προμαχῶνες αὐτῶν χρυσίῳ καθαρῷ,
- **Greek, literally:** For Jerusalem will be built with sapphire and emerald, and your walls with precious stone, and the towers and the battlements with pure gold,
- **Suggested:** For Jerusalem will be built with sapphires and emeralds, and your walls with precious stone, and the towers and battlements with pure gold.
- **Why:** WEB-C (via RV) misplaces the semicolon after 'precious stones' instead of before it, attaching λίθῳ ἐντίμῳ to Jerusalem rather than τὰ τείχη σου ('your walls') and consequently describing the walls as built of pure gold instead of precious stone.
- **Recension:** WEB-C follows GI; GII differs: substantial. GII adds 'his house will be built for the city forever' and Tobit's beatitude on a remnant of his seed seeing Jerusalem's glory, and specifies 'gates of Jerusalem' with lapis lazuli/emerald.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 13:16 groups 'your walls with precious stone' and keeps 'pure gold' for the towers and battlements.

### Tobit 13:17 — MINOR

*Issue:* archaism · *confidence:* high · *see also:* G7

- **WEB-C:** The streets of Jerusalem will be paved with beryl, carbuncle, and stones of Ophir.
- **Greek (GI 13:17):** καὶ αἱ πλατεῖαι Ἰερουσαλὴμ βηρύλλῳ καὶ ἄνθρακι καὶ λίθῳ ἐκ Σουφεὶρ ψηφολογηθήσονται.
  - Swete apparatus 13:17: `πλατιαι A`
- **GII (Sinaiticus 13:17):** αἱ πλατεῖαι Ἰερουσαλὴμ ἄνθρακι ψηφολογηθήσονται καὶ λίθῳ Σουφείρ.
- **Greek, literally:** And the streets of Jerusalem will be paved with beryl and ruby/garnet and stone from Souphir (Ophir).
- **Suggested:** The streets of Jerusalem will be paved with beryl, ruby, and stones of Ophir.
- **Why:** WEB-C retains RV's archaic gemstone name 'carbuncle' for ἄνθρακι ('ruby / garnet / glowing red stone'); in modern English 'carbuncle' primarily denotes a skin boil/abscess. 'Ophir' for Σουφείρ is tracked under G7.
- **Recension:** WEB-C follows GI; GII differs: minor. GII omits 'beryl'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): partially supported.** NETS GI 13:17 retains 'carbuncle', though NETS GII 13:17 renders the exact same Greek word ἄνθρακι as 'ruby'.

### Tobit 13:18 — MINOR

*Issue:* accuracy, silent recension mixing · *confidence:* high

- **WEB-C:** All her streets will say, ‘Hallelujah!’ and give praise, saying, ‘Blessed be God, who has exalted you forever!’”
- **Greek (GI 13:18):** καὶ ἐροῦσιν πᾶσαι αἱ ῥῦμαι αὐτῆς ἁλληλουιὰ καὶ αἴνεσιν, λέγοντες Εὐλογητὸς ὁ θεὸς ὃς ὕψωσεν πάντας τοὺς αἰῶνας.
  - Swete apparatus 13:18: `αινεσιν] αινεσουσιν (σουσιν sup ras) Aa | λεγοντες] λεγον sup ras Aᵃ | παντας] pr εις A`
- **GII (Sinaiticus 13:18):** καὶ αἱ θύραι Ἰερουσαλὴμ ᾠδὰς ἀγαλλιάματος ἐροῦσιν, καὶ πᾶσαι αἱ οἰκίαι αὐτῆς ἐροῦσιν Ἁλληλουιά, εὐλογητὸς ὁ θεὸς τοῦ Ἰσραήλ· καὶ εὐλογητοὶ εὐλογήσουσιν τὸ ὄνομα τὸ ἅγιον εἰς τὸν αἰῶνα καὶ ἔτι.
- **Greek, literally:** And all her lanes will say 'Hallelujah!' and will give praise [B: and praise], saying, 'Blessed be God, who has exalted [B: all the ages; A: forever].'
- **Suggested:** All her streets will say, 'Hallelujah!' and give praise, saying, 'Blessed be God, who has exalted all the ages!' [or, following A: 'who has exalted (you) forever!']
- **Why:** WEB-C follows A's verb αἰνέσουσιν ('give praise') and prepositional phrase εἰς πάντας τοὺς αἰῶνας ('forever'), and silently supplies the object 'you' ('exalted you') from Vulgate/minuscule tradition (absent in both B and A, where B reads ὃς ὕψωσεν πάντας τοὺς αἰῶνας 'who has exalted all the ages').
- **Recension:** WEB-C follows mixed; GII differs: substantial. Follows GI-A (αἰνέσουσιν, εἰς πάντας τοὺς αἰῶνας) and silently supplies 'you' (from Vulgate/minuscules, absent in B and A); GII has gates singing songs of joy and houses saying 'Hallelujah, blessed be the God of Israel'.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 13:18 follows B's 'who has exalted all the ages', without supplying 'you'.

### Tobit 14:11 — MINOR

*Issue:* archaism · *confidence:* high · *see also:* G2

- **WEB-C:** And now, my children, consider what alms does, and how righteousness delivers.” While he was saying these things, he gave up the ghost in the bed; but he was one hundred fifty eight years old. Tobias buried him magnificently.
- **Greek (GI 14:11):** καὶ νῦν, παιδία, ἴδετε τί ἐλεημοσύνη ποιεῖ καὶ δικαιοσύνη ῥύεται. καὶ ταῦτα αὐτοῦ λέγοντος ἐξέλιπεν αὐτοῦ ἡ ψυχὴ ἐπὶ τῆς κλίνης· ἦν δὲ ἐτῶν ἑκατὸν πεντήκοντα ὀκτώ· καὶ ἔθαψεν αὐτὸν ἐνδόξως.
  - Swete apparatus 14:11: `και 2⁰] + τι A | εξελειπεν A A`
- **GII (Sinaiticus 14:11):** καὶ νῦν, παιδία, ἴδετε τί ποιεῖ ἐλεημοσύνη καὶ τί ποιεῖ ἀδικία, ὅτι ἀποκτέννει. καὶ ἰδοὺ ἡ ψυχή μου ἐκλείπει. καὶ ἔθηκαναὐτὸν ἐπὶ τὴν κλίνην καὶ ἀπέθανεν· καὶ ἐτάφη ἐνδόξως.
- **Greek, literally:** And now, children, see what almsgiving does and how righteousness delivers. And while he was saying these things, his soul/life left him on the bed; he was one hundred fifty-eight years old, and he buried him honorably.
- **Suggested:** And now, my children, consider what alms does, and how righteousness delivers.' While he was saying these things, his life left him on the bed; he was one hundred fifty-eight years old, and Tobias buried him honorably.
- **Why:** WEB-C retains the dated KJV/RV idiom 'he gave up the ghost' for ἐξέλιπεν αὐτοῦ ἡ ψυχή ('his soul/life left him / he breathed his last'), which in modern English sounds colloquial or humorous (usually applied to failing machines). 'Alms' is tracked under G2.
- **Recension:** WEB-C follows GI; GII differs: substantial. GII reads 'see what almsgiving does and what injustice does, for it kills; behold my soul fails; and they laid him on the bed and he died', omitting the age 158 (having given age 112 in 14:1).
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 14:11 renders ἐξέλιπεν αὐτοῦ ἡ ψυχή plainly as 'his soul left him'.

### Tobit 14:15 — MINOR → OK after cross-check

*Issue:* omission · *confidence:* high

- **WEB-C:** Before he died, he heard of the destruction of Nineveh, which Nebuchadnezzar and Ahasuerus took captive. Before his death, he rejoiced over Nineveh.
- **Greek (GI 14:15):** καὶ ἤκουσεν πρὶν ἢ ἀποθανεῖν αὐτὸν τὴν ἀπωλίαν Νινευὴ ἣν ᾐχμαλώτισεν Ναβουχοδονοσὸρ καὶ Ἀσύηρος· ἐχάρη πρὸ τοῦ ἀποθανεῖν ἐπὶ Νινευή. ἀμήν.
  - Swete apparatus 14:15: `απωχειαν Bᵇ(vid)A | ηχμαλωτευσεν A | Αχιαχαρος ℵ*] Ναβουχοδονοσορ ӄ Ασσυηρος ℵc.a | Ασουηρος A | Αθουρειας ℵ*] Ασυεοος ℵc.a | εχαρη] pr και A Subscr Τωβειτ ΒA Τωβειθ ℵ`
- **GII (Sinaiticus 14:15):** καὶ εἶδεν καὶ ἤκουσεν πρὸ τοῦ ἀποθανεῖν αὐτὸν τὴν ἀπωλίαν Νινευή, καὶ εἶδεν τὴν αἰχμαλωσίαν αὐτῆς ἀγομένην εἰς Μηδείαν ἣν ᾐχμαλώτισεν Ἀχιάχαρος ὁ βασιλεὺς τῆς Μηδίας. καὶ εὐλόγησεν τὸν θεὸν ἐν πᾶσιν οἷς ἐποίησεν ἐπὶ τοὺς υἱοὺς Νινευὴ καὶ Ἀθουρείας· ἐχάρη πρὶν τοῦ ἀποθανεῖν ἐπὶ Νινευή, καὶ εὐλόγησεν Κύριον τὸν θεὸν εἰς τοὺς αἰῶνας τῶν αἰώνων. ἀμήν.
- **Greek, literally:** And before he died he heard of the destruction of Nineveh, which Nebuchadnezzar and Asuerus took captive; and before dying he rejoiced over Nineveh. Amen.
- **Suggested:** Before he died, he heard of the destruction of Nineveh, which Nebuchadnezzar and Ahasuerus took captive. Before his death, he rejoiced over Nineveh.
- **Why:** Swete's GI text (both B and A) ends the book with ἀμήν ('Amen.'), which WEB-C (like RV) omits without note; however, cross-checking NETS/Göttingen shows ἀμήν is omitted in modern critical editions of GI as a secondary liturgical closing, so the initial omission flag is downgraded to ok.
- **Recension:** WEB-C follows GI; GII differs: substantial. GII adds that Tobias saw Nineveh's captives led into Media by 'Achiacharus [Cyaxares] king of Media', and appends two doxologies blessing God forever and ever.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): not supported.** NETS GI 14:15 likewise omits 'Amen' (and notes that Hanhart's Göttingen edition omits it in GII as well).

## All verses

| Ref | Verdict | Final | Issue | Recension | Rationale |
|---|---|---|---|---|---|
| 1:1 | ok | ok | (G5) | GI / GII minor | Faithfully renders GI's opening genealogy (Vaticanus, with Aduel and Gabael rather than A's variants); 'seed' for σπέρμα is tracked under G5. |
| 1:2 | ok | ok | (G7) | GI / GII substantial | Accurately renders GI's geographical notice and captivity under Enemessar (footnoted as Shalmaneser); literal 'on the right hand of' reflects Semitic directional idiom (south of). |
| 1:3 | ok | ok | (G2, G4) | GI-A / GII minor | Faithfully translates GI-A; 'alms deeds' (ἐλεημοσύνας) and 'kindred' (ἀδελφοῖς) are tracked as book-wide policy items. |
| 1:4 | minor | minor | silent recension mixing, omission | mixed / GII substantial | WEB-C inherits RV's 'built therein' (importing ἐν αὐτῇ from GII, absent in GI) and compresses εἰς πάσας τὰς γενεὰς τοῦ αἰῶνος ('for all the generations of the age') to 'for all ages'. |
| 1:5 | ok | ok |  | GI / GII substantial | Accurately renders GI's distinctive reading τῇ Βάαλ τῇ δαμάλει ('the heifer Baal') and the apostasy of Naphtali. |
| 1:6 | minor | minor | accuracy | GI / GII substantial | GI 1:6 has καθὼς γέγραπται ('as it is written'), explicitly referencing written Scripture, which RV/WEB-C weaken to 'as it has been ordained'; also 'increase' is archaic for γενημάτων ('produce'). (GI's trailing τῶν γενημάτων in Swete 1:7 belongs grammatically to WEB-C 1:7.) |
| 1:7 | ok | ok |  | GI-A / GII substantial | Faithfully renders GI 1:7b, taking πάντων τῶν γενημάτων (from B^ab/A at the end of the preceding Swete clause) with τὴν δεκάτην as the object of giving to the Levites. |
| 1:8 | ok | ok |  | GI / GII substantial | Accurately renders GI's brief statement about the third tithe and grandmother Deborah's instruction. |
| 1:9 | ok | ok | (G5) | GI / GII minor | Faithfully translates GI, including Anna's name; 'seed' is tracked under G5. |
| 1:10 | ok | ok | (G4) | GI-A / GII minor | Accurately renders GI-A's first-person singular captivity notice; 'kindred' is tracked under G4. |
| 1:11 | ok | ok |  | GI / GII minor | Faithfully translates GI's concise idiomatic συνετήρησα τὴν ψυχήν μου μὴ φαγεῖν ('kept myself from eating'). |
| 1:12 | ok | ok |  | GI / GII minor | Accurately translates GI verbatim. |
| 1:13 | ok | ok | (G7) | GI / GII minor | Faithfully translates GI; modernizes RV 'purveyor' to 'purchasing agent' for ἀγοραστής and retains the footnote ('Gr. beauty.') for μορφήν. |
| 1:14 | ok | ok | (G7) | GI / GII substantial | Faithfully translates GI's deposit notice (note GI itself calls Gabael 'brother of Gabrias' here vs. 'son of Gabrias' in 4:20). |
| 1:15 | ok | ok | (G7) | GI-A / GII minor | Accurately renders GI-A with a helpful footnote ('Gr. his highways were troubled.') explaining the idiomatic rendering of αἱ ὁδοὶ αὐτοῦ. |
| 1:16 | ok | ok | (G2, G4, G7) | GI / GII minor | Faithfully renders GI 1:16 plus the opening clause of GI 1:17 ('I gave my bread to the hungry', an unmapped RV/Swete verse-boundary shift); 'alms deeds' and 'kindred' are tracked under G2/G4. |
| 1:17 | ok | ok |  | GI-A / GII same | Accurately renders GI-A (the opening bread clause stands at the end of WEB-C 1:16 due to RV verse division); WEB-C follows A's ἐπί ('on the wall') and footnotes B's ὀπίσω ('behind'). |
| 1:18 | minor | minor | accuracy | GI-A / GII substantial | WEB-C changed RV's 'privily' to 'privately' for κλέπτων ('stealing away / by stealth'), which in modern English suggests a private family funeral rather than clandestine defiance of the king. |
| 1:19 | ok | ok |  | GI-A / GII minor | Faithfully translates GI-A; 'showed to the king' is mild RV diction but remains clear in context. |
| 1:20 | ok | ok |  | GI-A / GII minor | Faithfully translates GI-A; 'save' ('except') is mildly archaic but clear. |
| 1:21 | significant | significant | accuracy, silent recension mixing | other / GII minor | WEB-C (from RV/KJV) prints 'fifty five days', which has no support in GI (B/A: πεντήκοντα, 50 days) or GII (ℵ*: τεσσεράκοντα, 40 days), deriving instead from late minuscules/Textus Receptus. |
| 1:22 | significant | significant | accuracy | GI / GII minor | WEB-C shortened RV's 'made request for me' (ἠξίωσεν ... περὶ ἐμοῦ, 'interceded on my behalf') to 'requested me', reversing the meaning as if Achiacharus summoned Tobit; also δέ in ἦν δὲ ἐξάδελφός μου is explanatory ('Now'), not adversative ('but'), and ἐκ δευτέρας can mean 'a second time' (reappointed, cf. GII) rather than 'next to himself'. |
| 2:1 | ok | ok |  | GI / GII minor | Accurately translates GI (Vaticanus, with ἀνέπεσα 'sat/reclined to eat'). |
| 2:2 | minor | minor | archaism, accuracy | GI / GII substantial | WEB-C retains RV's archaic 'meat' for ὄψα πολλά ('many dishes / cooked foods'), which in modern English narrows the meaning to animal flesh; 'Behold' and 'kindred' are tracked under G1 and G4. |
| 2:3 | ok | ok |  | GI / GII substantial | Faithfully translates GI's concise report by Tobias. |
| 2:4 | ok | ok |  | GI / GII minor | Faithfully renders GI, modernizing RV's 'aught' to 'anything'. |
| 2:5 | minor | minor | archaism | GI / GII same | WEB-C retains RV's archaic 'in heaviness' for ἐν λύπῃ ('in sorrow / grief'), which in modern English suggests physical weight rather than grief. |
| 2:6 | ok | ok |  | GI / GII minor | Faithfully translates GI's quotation of Amos 8:10 (with εὐφροσύναι 'mirth'). |
| 2:7 | ok | ok |  | GI / GII same | Accurately translates GI (improving on RV's 'made a grave' with 'dug a grave' for ὀρύξας). |
| 2:8 | ok | ok | (G1) | GI / GII minor | Accurately renders GI; 'Behold' is tracked under G1. |
| 2:9 | ok | ok |  | GI / GII substantial | Faithfully translates GI, including μεμιαμμένος ('being polluted / ritually defiled'). |
| 2:10 | ok | ok | (G7) | GI / GII substantial | Accurately renders GI (B), including the curious first-person ἐπορεύθην ('until I went into Elymais') with a footnote noting the variant 'until he went'. |
| 2:11 | significant | significant | accuracy | GI / GII minor | WEB-C retains RV's mistranslation 'in the women's chambers' for ἐν τοῖς γυναικείοις ('at women's work/tasks', cf. GII ἐν τοῖς ἔργοις τοῖς γυναικείοις), and changes RV's 'did spin' to 'wove cloth', over-specifying GI's ἠριθεύετο ('worked for hire / earned wages') by importing weaving from GII 2:12. |
| 2:12 | ok | ok |  | GI / GII substantial | Faithfully renders GI's brief account of Anna delivering her finished work and receiving wages plus a young goat ('kid', see 2:13 for the ambiguity in modern English). |
| 2:13 | minor | minor | archaism, accuracy | GI / GII minor | Combining RV's archaic 'kid' (ἐρίφιον, young goat) with 'began to cry' for κράζειν (here 'bleat') creates jarring confusion with a human child right before Tobit speaks of eating it. |
| 2:14 | significant | significant | accuracy | GI / GII minor | WEB-C altered RV's 'was abashed at her' into 'was ashamed of her' for ἠρυθρίων πρὸς αὐτήν ('I grew red/flushed with anger at her'), changing Tobit's angry confrontation into feeling ashamed of his wife; also 'you and all your works are known' paraphrases γνωστὰ πάντα μετὰ σοῦ (though WEB-C footnotes the literal Greek). 'Behold' and 'alms' are tracked under G1/G2. |
| 3:1 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 3:2 | ok | ok | (G2) | GI / GII minor | Faithfully renders GI (note ἐλεημοσύναι is rendered 'mercy' here when applied to God; tracked under G2). |
| 3:3 | ok | ok |  | GI-A / GII minor | Faithfully translates GI-A ('ignorances' for ἀγνοήμασιν is literal RV wording for unwitting offenses, still clear). |
| 3:4 | ok | ok |  | GI / GII minor | Accurately renders GI, updating RV 'spoil' to 'plunder'. |
| 3:5 | ok | ok |  | GI / GII minor | Accurately translates GI, including 'and the sins of my fathers'. |
| 3:6 | ok | ok |  | GI-A / GII substantial | Faithfully translates GI-A ('more profitable ... rather than' is slightly redundant English from adding 'more' to RV, but faithful in meaning). |
| 3:7 | ok | ok | (G7) | GI / GII minor | Accurately renders GI (plural 'maidservants'). |
| 3:8 | significant | significant | silent recension mixing, omission | mixed / GII minor | WEB-C silently replaced RV's GI B*/A reading 'had no profit of any one of them' (ὠνάσθης) with the GII/B^ab reading 'haven't borne the name of any one of them' (ὠνομάσθης) without a footnote; it also omits GI's ὡς ἐν γυναιξίν ('as is customary with wives'). 'Evil spirit' (fn. 'Gr. demon.') is tracked under G3. |
| 3:9 | ok | ok |  | GI / GII minor | Faithfully renders GI ('go your ways with them' is mild RV idiom for βάδιζε μετ᾽ αὐτῶν). |
| 3:10 | ok | ok |  | GI / GII substantial | Accurately renders GI, with a footnote ('Gr. Hades.') for 'grave'. |
| 3:11 | ok | ok |  | GI / GII minor | Accurately renders GI ('praise' for εὐλογήσαισαν is a standard poetic synonym for 'bless'). |
| 3:12 | ok | ok |  | GI / GII minor | Accurately renders GI. |
| 3:13 | ok | ok |  | GI / GII same | Accurately translates GI. |
| 3:14 | ok | ok |  | GI-A / GII minor | Accurately renders GI-A (omitting B*'s awkward καί). |
| 3:15 | ok | ok | (G4) | GI / GII substantial | Faithfully renders GI, including GI's awkward 'nor son belonging to him' (οὐδὲ ὑπάρχων αὐτῷ υἱός, where GII has 'relative'); 'brother' is tracked under G4. |
| 3:16 | minor | minor | silent recension mixing | mixed / GII minor | WEB-C rightly corrects the famous scribal transposition in GI codices B and A (τοῦ μεγάλου Ῥαφαήλ) to 'the great God' (from GII/versions), but does so silently without a textual footnote explaining the departure from GI. |
| 3:17 | ok | ok | (G3, G7) | mixed / GII substantial | Faithfully renders GI while restoring 'Raphael' as subject (paired with the emendation in 3:16); 'evil spirit' (fn. 'Gr. demon.') is tracked under G3. |
| 4:1 | ok | ok | (G7) | GI / GII same | Accurately renders GI. |
| 4:2 | minor | minor | silent recension mixing | mixed / GII minor | GI has only ἵνα αὐτῷ ὑποδείξω ('that I may tell/inform him'), without 'about the money'; WEB-C (via RV) silently imports 'about the money' from GII (περὶ τοῦ ἀργυρίου τούτου). |
| 4:3 | minor | minor | accuracy, consistency | GI / GII minor | WEB-C retains RV's 'despise' for ὑπερίδῃς ('overlook / neglect / disregard'), which is too strong; and WEB-C changed RV's 'when I die' (with fn. 'Gr. if.') to 'if I die' for temporal ἐὰν ἀποθάνω, making Tobit sound doubtful of his mortality and contradicting WEB-C's own choice at 6:16 ('when' with fn. 'Gr. if.'). |
| 4:4 | ok | ok |  | GI / GII same | Accurately renders GI. |
| 4:5 | ok | ok |  | GI-A / GII minor | Faithfully renders GI-A. |
| 4:6 | ok | ok |  | GI / GII minor | Accurately renders GI ('prosperously succeed' is slightly pleonastic RV style for εὐοδίαι ἔσονται, but faithful). |
| 4:7 | ok | ok | (G2) | GI / GII absent | Accurately translates GI (note 'don't let your eye be envious' is a literal rendering of the biblical idiom μὴ φθονεσάτω σου ὁ ὀφθαλμός, meaning 'do not be begrudging'); 'alms' is tracked under G2. |
| 4:8 | ok | ok | (G2) | GI / GII absent | Accurately renders GI; 'alms' is tracked under G2. |
| 4:9 | ok | ok |  | GI / GII absent | Accurately renders GI. |
| 4:10 | ok | ok | (G2) | GI / GII absent | Accurately renders GI; 'alms-giving' is tracked under G2. |
| 4:11 | ok | ok | (G2) | GI-A / GII absent | Faithfully renders GI-A; 'alms' is tracked under G2. |
| 4:12 | minor | minor | archaism, accuracy | GI / GII absent | WEB-C retains RV's archaic 'a strange wife' for γυναῖκα ἀλλοτρίαν ('a foreign woman / outsider'), which in modern English means an odd or eccentric wife; 'kindred' and 'seed' are tracked under G4/G5. |
| 4:13 | minor | minor | accuracy, archaism | GI / GII absent | Keeping RV's 'don't scorn your kindred ... to take a wife of them' for μὴ ὑπερηφανεύου ... λαβεῖν is obscure in modern English (almost sounding like a prohibition against marrying them); also WEB-C narrows ἀχρεότης ('worthlessness / shiftlessness', RV 'naughtiness') to 'idleness'. 'Kindred' is tracked under G4. |
| 4:14 | significant | significant | accuracy, archaism | GI / GII absent | 'Give it to him out of hand' retains an obsolete RV idiom for παραυτίκα ('at once / immediately') that in modern English means the opposite ('uncontrollably' or 'dismissively'); WEB-C's 'wait with you' also loses μὴ αὐλισθήτω ('stay overnight', echoing Lev 19:13), and 'discreet' narrows πεπαιδευμένος ('disciplined / educated'). |
| 4:15 | ok | ok |  | GI / GII absent | Faithfully translates GI, including the negative Golden Rule. |
| 4:16 | ok | ok | (G2) | GI / GII absent | Accurately renders GI (as at 4:7, 'don't let your eye be envious' literally preserves the Greek idiom for begrudging); 'alms' is tracked under G2. |
| 4:17 | ok | ok |  | GI / GII absent | Faithfully renders GI; WEB-C keeps RV's 'burial' for τάφον ('tomb/grave') but discloses 'Or, tomb' in a footnote. |
| 4:18 | ok | ok |  | GI / GII absent | Accurately translates GI (B). |
| 4:19 | minor | minor | accuracy, consistency | GI-A / GII substantial | 'For every nation has no counsel' is a wooden Hebraism (πᾶν ἔθνος οὐκ ἔχει = 'no nation has') that reads ambiguously in modern English; also ἐκ τῆς καρδίας σου is rendered 'out of your mind' rather than 'heart' (inconsistent with 4:13). |
| 4:20 | ok | ok | (G7) | GI / GII minor | Accurately translates GI (note GI itself calls Gabael 'son of Gabrias' here vs. 'brother of Gabrias' at 1:14). |
| 4:21 | ok | ok |  | GI / GII minor | Faithfully renders GI (B: τὸν θεόν 'God', vs. A's Κύριον). |
| 5:1 | ok | ok |  | GI / GII same | Accurately translates GI. |
| 5:2 | ok | ok |  | GI / GII substantial | Faithfully translates GI. |
| 5:3 | significant | significant | accuracy, archaism | GI / GII substantial | WEB-C retains RV's archaic literalism 'the handwriting' for τὸ χειρόγραφον (a technical commercial term for a signed receipt, bond, or promissory note); in modern English 'handwriting' means penmanship and obscures the physical legal document Tobit hands Tobias. |
| 5:4 | ok | ok |  | GI / GII substantial | Accurately renders the first part of GI 5:4. |
| 5:5 | ok | ok | (G7) | GI / GII substantial | Accurately renders GI 5:4b + 5:5. |
| 5:6 | ok | ok | (G4) | GI / GII substantial | Accurately translates GI; 'brother' is tracked under G4. |
| 5:7 | ok | ok |  | GI-A / GII substantial | Accurately translates GI-A. |
| 5:8 | ok | ok | (G1) | GI / GII substantial | Faithfully renders GI 5:8 + 5:9; 'Behold' is tracked under G1. |
| 5:9 | ok | ok |  | GI / GII substantial | Faithfully renders GI 5:10 ('saluted one another' is mild RV phrasing for ἠσπάσαντο ἀλλήλους 'greeted one another'). |
| 5:10 | ok | ok | (G4) | GI-A / GII minor | Accurately translates GI-A 5:11; 'Brother' is tracked under G4. |
| 5:11 | ok | ok | (G4) | GI / GII minor | Accurately renders GI 5:12; 'brother' is tracked under G4. |
| 5:12 | ok | ok | (G4, G7) | GI / GII same | Accurately translates GI 5:13; 'kindred' and names are tracked under G4/G7. |
| 5:13 | ok | ok | (G4, G7) | GI-A / GII substantial | Faithfully renders GI-A 5:14; 'brother'/'kindred' and names are tracked under G4/G7. |
| 5:14 | ok | ok |  | GI / GII minor | Accurately renders GI 5:15 (the subjunctive 'that be necessary' is mild RV carryover). |
| 5:15 | ok | ok |  | GI / GII substantial | Accurately renders GI 5:16. |
| 5:16 | ok | ok |  | GI-A / GII substantial | Faithfully renders GI-A 5:17 (supplying 'God' as implied agent of passive optative εὐοδωθείητε is natural English). |
| 5:17 | ok | ok |  | GI / GII minor | Accurately translates GI 5:18 (B, retaining 'Anna' omitted by A). |
| 5:18 | minor | minor | accuracy | GI / GII same | GI 5:19 (ἀργύριον τῷ ἀργυρίῳ μὴ φθάσαι) contains no word for greed; RV/WEB-C insert 'Don't be greedy to'. Also περίψημα (literally 'refuse/offscouring') here functions idiomatically as 'ransom / expendable substitute' for the child. |
| 5:19 | ok | ok |  | GI / GII same | Faithfully conveys the sense of GI 5:20 (though 'what the Lord has given us to live [on]' is slightly elliptical). |
| 5:20 | ok | ok | (G4) | GI / GII minor | Accurately renders GI 5:21; Tobit calling his wife Anna 'my sister' is tracked under G4. |
| 5:21 | ok | ok |  | GI / GII same | Accurately renders GI 5:22. |
| 5:22 | ok | ok |  | GI / GII same | Accurately translates GI 6:1. |
| 6:1 | ok | ok |  | GI / GII substantial | Accurately renders GI 6:2, modernizing RV 'eventide' to 'evening'. |
| 6:2 | ok | ok |  | GI / GII substantial | Accurately translates GI 6:3 ('wash himself' and 'swallow up the young man'). |
| 6:3 | ok | ok |  | GI / GII minor | Faithfully translates GI 6:4, updating RV's 'cast it up' to 'hauled it up'. |
| 6:4 | minor | minor | omission, silent recension mixing | mixed / GII substantial | WEB-C changed RV's 'put them up safely' (GI 6:5 θὲς ἀσφαλῶς) to 'keep them with you', dropping ἀσφαλῶς ('safely') and echoing GII's μετὰ σαυτοῦ ('with you'). |
| 6:5 | ok | ok |  | GI / GII substantial | Accurately translates GI 6:6 (including GI's 'Ecbatana', despite 6:9/GI 6:10 saying 'Rages'). |
| 6:6 | ok | ok | (G4, G7) | GI / GII minor | Accurately renders GI 6:7; 'Brother' and 'Azarias' are tracked under G4/G7. |
| 6:7 | minor | minor | omission, silent recension mixing | mixed / GII substantial | WEB-C replaced RV's 'the party shall be no more vexed' (GI 6:8 καὶ οὐ μηκέτι ὀχληθῇ, 'will never again be troubled') with 'the affliction will flee', echoing GII's φεύξεται ἀπ᾽ αὐτοῦ πᾶν ἀπάντημα ('every affliction will flee') while dropping GI's emphatic οὐ μηκέτι ('never again'). 'Demon' is tracked under G3. |
| 6:8 | ok | ok |  | GI / GII minor | Accurately translates GI 6:9, updating RV 'gall' to 'bile'. |
| 6:9 | ok | ok | (G7) | GI / GII substantial | Faithfully translates GI 6:10 (retaining GI's geographical reading 'Rages'). |
| 6:10 | ok | ok | (G4) | GI-A / GII substantial | Faithfully renders GI-A 6:11 + 6:12a; 'Brother' is tracked under G4. |
| 6:11 | ok | ok |  | GI / GII substantial | Accurately translates GI 6:12b. |
| 6:12 | ok | ok | (G7) | GI / GII substantial | Faithfully renders GI 6:12c + 6:13 ('the maid is fair' is mildly archaic RV phrasing for τὸ κοράσιον καλόν, still clear). |
| 6:13 | ok | ok | (G4, G7) | GI / GII substantial | Accurately translates GI 6:14; 'Brother' and 'Azarias' are tracked under G4/G7. |
| 6:14 | ok | ok | (G3) | GI / GII substantial | Faithfully renders GI 6:15, including GI's distinctive 'a demon loves her'; 'demon' is tracked under G3. |
| 6:15 | ok | ok | (G3, G4) | GI / GII minor | Accurately renders GI 6:16; 'brother' and 'demon' are tracked under G3/G4. |
| 6:16 | ok | ok |  | GI / GII minor | Faithfully renders GI 6:17, appropriately translating temporal ἐάν as 'when' with a footnote ('Gr. if.'). |
| 6:17 | ok | ok | (G3) | GI / GII substantial | Faithfully translates GI 6:18, modernizing RV's 'clave to her exceedingly' to 'was strongly joined to her'; 'demon' is tracked under G3. |
| 7:1 | ok | ok |  | GI-A / GII substantial | Accurately translates GI-A, updating RV's 'saluted' to 'greeted'. |
| 7:2 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 7:3 | ok | ok | (G4) | GI-A / GII minor | Accurately renders GI-A ('you two' adds 'two' slightly for plural ἐστέ, harmless); awkward vocative 'kindred' for ἀδελφοί is tracked under G4. |
| 7:4 | ok | ok | (G4) | GI-A / GII minor | Faithfully renders GI-A; 'brother' is tracked under G4. |
| 7:5 | ok | ok |  | GI / GII same | Accurately renders GI. |
| 7:6 | ok | ok |  | GI / GII same | Accurately translates GI. |
| 7:7 | ok | ok |  | GI / GII substantial | Accurately renders GI ('honest and good' renders the classical idiom καλοῦ καὶ ἀγαθοῦ). |
| 7:8 | minor | minor | omission, archaism | GI / GII substantial | In modernizing RV's 'set store of meat before them' (GI 7:8 παρέθηκαν ὄψα πλείονα), WEB-C dropped πλείονα ('abundant / large servings') and retained archaic 'meat' for ὄψα ('dishes/food'); 'Brother' and 'Azarias' are tracked under G4/G7. |
| 7:9 | ok | ok |  | GI / GII substantial | Accurately renders GI 7:10a. |
| 7:10 | ok | ok |  | GI-A / GII substantial | Accurately translates GI-A 7:10b. |
| 7:11 | significant | significant | silent recension mixing | mixed / GII substantial | WEB-C silently inserted 'of our relatives' into 'seven men', importing τῶν ἀδελφῶν ἡμῶν from GII 7:11 when neither GI (B/A) nor RV 1895 has it — adding genealogical/legal detail absent from GI. |
| 7:12 | minor | minor | accuracy | GI / GII substantial | WEB-C altered RV's 'according to the manner' to 'according to custom' for κατὰ τὴν κρίσιν (GI 7:11b), further obscuring the legal/Mosaic sense of κρίσις ('decree / ordinance / legal right', cf. GII 'decree of the book of Moses'). 'Relative' for ἀδελφός is tracked under G4. |
| 7:13 | ok | ok | (G1) | GI / GII substantial | Accurately renders GI 7:12; 'Behold' is tracked under G1. |
| 7:14 | minor | minor | archaism, accuracy | GI-A / GII minor | WEB-C retains RV's 'took a book' for λαβὼν βιβλίον (GI 7:13); in the context of writing and sealing a legal marriage contract, βιβλίον means a scroll or sheet of papyrus, not a bound book. |
| 7:15 | ok | ok |  | GI / GII same | Accurately translates GI 7:14. |
| 7:16 | ok | ok | (G4) | GI / GII same | Accurately translates GI 7:15; Raguel calling his wife Edna 'Sister' is tracked under G4. |
| 7:17 | ok | ok |  | GI / GII minor | Accurately translates GI 7:16, including GI's distinctive ἀπεδέξατο τὰ δάκρυα ('received the tears', vs. GII 'wiped away'). |
| 7:18 | ok | ok |  | GI / GII minor | Accurately renders GI 7:17 (χάριν 'favor', with a helpful footnote noting the variant χαράν 'joy' found in GII). |
| 8:1 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 8:2 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 8:3 | ok | ok | (G3) | GI / GII minor | Faithfully translates GI (the shift from 'it' to 'him' for the demon is a minor English quirk); 'demon' is tracked under G3. |
| 8:4 | ok | ok | (G4) | GI / GII minor | Accurately renders GI; Tobias calling his bride Sarah 'Sister' is tracked under G4. |
| 8:5 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 8:6 | ok | ok | (G5) | GI / GII same | Accurately translates GI, updating RV's 'a stay' to 'support' for στήριγμα; 'seed' is tracked under G5. |
| 8:7 | ok | ok | (G4) | GI / GII minor | Accurately translates GI (including dative αὐτῇ 'grow old with her'); 'sister' for Sarah is tracked under G4. |
| 8:8 | ok | ok |  | GI / GII same | Accurately translates GI 8:8 + 8:9a. |
| 8:9 | ok | ok |  | GI / GII minor | Accurately translates GI 8:9b. |
| 8:10 | ok | ok |  | GI / GII minor | Accurately renders GI ('Lest' is slightly formal RV English for Μή + subjunctive, but clear). |
| 8:11 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 8:12 | ok | ok |  | GI / GII minor | Faithfully renders GI, preserving GI's curious plural εἰδέτωσαν ('let them see') even though one maidservant is sent. |
| 8:13 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 8:14 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 8:15 | ok | ok |  | GI-A / GII substantial | Faithfully translates GI-A. |
| 8:16 | ok | ok |  | GI / GII same | Accurately translates GI. |
| 8:17 | ok | ok |  | GI / GII minor | Faithfully translates GI ('only begotten children of their parents' slightly expands δύο μονογενεῖς 'two only children', clear and defensible). |
| 8:18 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 8:19 | ok | ok |  | GI / GII substantial | Accurately translates GI. |
| 8:20 | ok | ok |  | GI / GII substantial | Accurately translates GI (B, singular αὐτῷ 'to him'). |
| 8:21 | ok | ok |  | GI / GII substantial | Faithfully renders GI, including GI's abrupt shift from indirect to direct speech at the end ('when my wife and I die'). |
| 9:1 | ok | ok |  | GI / GII same | Accurately translates GI. |
| 9:2 | ok | ok | (G4, G7) | GI / GII minor | Accurately translates GI; 'Brother' and proper names are tracked under G4/G7. |
| 9:3 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 9:4 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 9:5 | significant | significant | accuracy, archaism | GI / GII substantial | As at 5:3, WEB-C keeps RV's archaic literalism 'the handwriting' for τὸ χειρόγραφον ('the signed receipt / bond'), which in modern English means penmanship rather than the commercial receipt authorizing release of the sealed money bags. |
| 9:6 | ok | ok |  | GI / GII substantial | Faithfully translates Swete's GI (B and A) literally, including εὐλόγησεν Τωβείας τὴν γυναῖκα αὐτοῦ ('Tobias blessed his wife', where Hanhart/NETS emends from minuscules to 'he blessed Tobias and his wife'). |
| 10:1 | ok | ok |  | GI-A / GII minor | Accurately renders GI-A. |
| 10:2 | minor | minor | archaism | mixed / GII minor | WEB-C retains RV's archaic 'perchance' twice for μή ποτε ('perhaps'). Note that WEB-C's adoption of GII's 'detained' (κατεσχέθη) over GI's κατῄσχυνται ('put to shame') is disclosed in a footnote and is therefore not silent recension mixing. |
| 10:3 | ok | ok |  | GI / GII same | Accurately translates GI. |
| 10:4 | ok | ok |  | GI-A / GII minor | Accurately renders GI-A. |
| 10:5 | minor | minor | ambiguity silently resolved, accuracy | GI / GII minor | Swete punctuates GI 10:5 as a grief-stricken rhetorical question (Οὐ μέλει μοι, τέκνον, ὅτι ἀφῆκά σε...; 'Do I not care, my child, that I let you go...?'); RV/WEB-C silently turn it into a declarative statement and supply 'about nothing' (absent from the Greek), while footnoting GII's 'Woe is me'. |
| 10:6 | minor | minor | archaism | GI / GII substantial | WEB-C retains RV's obsolete idiom 'Hold your peace' for Σίγα ('Be quiet / Hush'). |
| 10:7 | minor | minor | archaism, accuracy | GI-A / GII substantial | Retains obsolete 'Hold your peace' for Σίγα ('Be quiet') and archaic 'look no more to see me' for οὐκέτι ἐλπίζουσιν ὄψεσθαί με ('no longer hope/expect to see me'). |
| 10:8 | ok | ok |  | GI-A / GII minor | Accurately renders GI-A. |
| 10:9 | ok | ok |  | GI-A / GII minor | Accurately translates GI-A. |
| 10:10 | ok | ok |  | GI-A / GII minor | Faithfully translates GI-A (σώματα literally 'bodies', standard Hellenistic Greek for slaves/servants). |
| 10:11 | ok | ok |  | GI / GII substantial | Faithfully translates GI (B: εὐοδώσει 'will prosper', vs. A's εὐλογήσει), preserving GI's abrupt 'before I die'. |
| 10:12 | ok | ok | (G1, G4) | GI-A / GII substantial | Faithfully renders GI-A; 'Behold' and Edna calling Tobias 'dear brother' are tracked under G1/G4. |
| 11:1 | ok | ok |  | GI-A / GII substantial | Accurately translates GI-A. |
| 11:2 | ok | ok | (G4) | GI / GII minor | Accurately translates GI; 'brother' is tracked under G4. |
| 11:3 | ok | ok |  | GI / GII same | Accurately translates GI. |
| 11:4 | ok | ok |  | GI / GII minor | Accurately translates GI, modernizing RV 'gall' to 'bile'. |
| 11:5 | ok | ok |  | GI / GII same | Accurately translates GI. |
| 11:6 | ok | ok | (G1) | GI-A / GII same | Accurately translates GI-A; 'Behold' is tracked under G1. |
| 11:7 | ok | ok |  | GI-A / GII minor | Accurately translates GI-A. |
| 11:8 | minor | minor | archaism, accuracy | GI-A / GII minor | WEB-C retains RV's awkward, archaic 'being pricked with it' for δηχθείς ('stung / when he feels the sting'), even though WEB-C modernized the cognate συνεδήχθησαν in 11:12 from RV 'smart' to 'hurt'. |
| 11:9 | ok | ok |  | GI / GII minor | Faithfully translates GI, idiomatically modernizing ἀπὸ τοῦ νῦν ἀποθανοῦμαι ('from now on I will die') to 'I am ready to die'. |
| 11:10 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 11:11 | minor | minor | accuracy | GI / GII substantial | WEB-C changed RV's 'strake' (προσέπασεν, 'sprinkled / applied / daubed') to 'rubbed', confusing Tobias's application of the bile with Tobit rubbing his own eyes in 11:12; also 'Cheer up' trivializes Θάρσει ('Take courage', RV 'Be of good cheer'). |
| 11:12 | ok | ok |  | GI / GII absent | Accurately translates GI. |
| 11:13 | ok | ok |  | GI / GII minor | Accurately translates GI, modernizing RV 'scaled away' to 'peeled away'. |
| 11:14 | ok | ok |  | GI / GII substantial | Accurately translates GI. |
| 11:15 | ok | ok | (G1) | GI / GII substantial | Accurately translates GI; 'Behold' is tracked under G1. |
| 11:16 | ok | ok |  | GI-A / GII minor | Accurately translates GI-A. |
| 11:17 | ok | ok | (G4, G6) | GI-A / GII substantial | Faithfully translates GI-A; 'kindred' and 'gave thanks' (ἐξωμολογεῖτο) are tracked under G4/G6. |
| 11:18 | ok | ok | (G7) | GI / GII minor | Accurately translates GI's singular ὁ ἐξάδελφος αὐτοῦ ('his brother's son / nephew', consistent with 1:22); names are tracked under G7. |
| 11:19 | ok | ok |  | GI / GII absent | Accurately translates GI. |
| 12:1 | ok | ok |  | GI / GII minor | Faithfully translates GI. |
| 12:2 | ok | ok |  | GI-A / GII minor | Faithfully translates GI-A ('it is no harm to me' is literal RV wording for οὐ βλάπτομαι 'it does me no harm / I lose nothing'). |
| 12:3 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 12:4 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 12:5 | ok | ok |  | GI / GII minor | Accurately translates GI (B plural ἐνηνόχατε, rendered 'ye' in RV and 'you' in WEB-C). |
| 12:6 | minor | minor | omission | GI / GII minor | WEB-C (from RV) omits τοὺς λόγους ('the words/accounts of') in τοὺς λόγους τῶν ἔργων τοῦ θεοῦ ('showing forth with honor the works of God'). 'Give him thanks' (ἐξομολογέομαι) is tracked under G6. |
| 12:7 | ok | ok |  | GI / GII minor | Accurately translates GI (B, retaining 'Do good, and evil won't find you', omitted by A). |
| 12:8 | ok | ok | (G2) | GI / GII substantial | Accurately translates GI, including GI's 'fasting'; 'alms' is tracked under G2. |
| 12:9 | ok | ok | (G2) | GI / GII minor | Accurately translates GI (gnomic present 'purges' for future ἀποκαθαριεῖ is idiomatic English); 'alms' is tracked under G2. |
| 12:10 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 12:11 | ok | ok |  | GI / GII minor | Accurately translates GI, modernizing RV's 'keep close' to 'conceal'. |
| 12:12 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 12:13 | minor | minor | accuracy, archaism | GI / GII substantial | WEB-C retains RV's overly literal 'cover the dead' for περιστείλῃς τὸν νεκρόν; περιστέλλω is a standard Greek idiom for wrapping/preparing a corpse for burial or burying it (as Tobit did in ch. 2), not merely covering a body. |
| 12:14 | ok | ok |  | GI / GII substantial | Accurately translates GI. |
| 12:15 | ok | ok |  | GI / GII substantial | Accurately translates GI, including GI's distinctive angelic intercession clause ('who present the prayers of the saints'). |
| 12:16 | ok | ok |  | GI / GII same | Accurately translates GI. |
| 12:17 | ok | ok |  | GI / GII same | Faithfully translates GI ('You will all' is WEB-C's standard marker for plural ὑμῖν, though addressed to two people). |
| 12:18 | ok | ok |  | GI-A / GII minor | Accurately translates GI-A. |
| 12:19 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 12:20 | ok | ok | (G6) | GI / GII minor | Accurately translates GI; 'give God thanks' (ἐξομολογεῖσθε) is tracked under G6. |
| 12:21 | ok | ok |  | GI-A / GII minor | Accurately translates GI-A. |
| 12:22 | minor | minor | consistency, archaism | GI-A / GII minor | Everywhere else in chs. 11–14 (10 times) WEB-C renders ἐξομολογέομαι as 'give thanks', but here alone it keeps RV's 'confessed', which in modern English suggests admitting guilt rather than praising or acknowledging God's mighty deeds. |
| 13:1 | ok | ok |  | GI / GII minor | Accurately translates GI, including the opening narrative introduction. |
| 13:2 | ok | ok |  | GI / GII minor | Accurately translates GI, with a footnote ('Gr. Hades.') for 'grave'. |
| 13:3 | ok | ok | (G6) | GI / GII same | Accurately translates GI; 'Give thanks' (ἐξομολογεῖσθε) is tracked under G6. |
| 13:4 | minor | minor | accuracy | GI / GII minor | GI's καθότι αὐτὸς κύριος ἡμῶν, καὶ θεὸς αὐτὸς πατὴρ ἡμῶν predicates 'Lord', 'God', and 'Father' of the same 'he' (αὐτός); WEB-C's 'because he is our Lord, and God is our Father' awkwardly splits the sentence as if introducing a separate subject 'God'. Also removes the stray comma before 'there'. |
| 13:5 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 13:6 | ok | ok | (G2, G6) | GI-A / GII substantial | Faithfully translates GI-A; 'have mercy' (ποιήσει ἐλεημοσύνην) and 'Give him thanks' are tracked under G2/G6. |
| 13:7 | ok | ok |  | GI-A / GII absent | Accurately translates GI-A. |
| 13:8 | ok | ok | (G6) | GI / GII absent | Accurately translates GI; 'give him thanks' (ἐξομολογείσθωσαν) is tracked under G6. |
| 13:9 | ok | ok |  | GI-A / GII absent | Accurately translates GI-A. |
| 13:10 | ok | ok | (G6) | GI-A / GII minor | Faithfully translates GI-A; 'Give thanks' is tracked under G6. |
| 13:11 | ok | ok |  | GI-A / GII substantial | Faithfully translates GI-A ('sing songs of rejoicing' is a mild poetic rendering of δώσουσιν ἀγαλλίασιν 'give exultation'). |
| 13:12 | significant | significant | accuracy, ambiguity silently resolved | GI / GII substantial | By inverting RV's 'Blessed shall be all they that love thee for ever' into 'All those who love you forever will be blessed', WEB-C shifts 'forever' (εἰς τὸν αἰῶνα) from modifying 'will be blessed' to modifying 'love you', changing the meaning (cf. GII where εἰς τὸν αἰῶνα explicitly precedes the participle). |
| 13:13 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 13:14 | ok | ok |  | GI-A / GII minor | Accurately translates GI-A (where A places the clause break before ἡ ψυχή μου, assigning ἡ ψυχή μου to 13:15). |
| 13:15 | ok | ok |  | GI-A / GII minor | Accurately translates GI-A (combining ἡ ψυχή μου from the end of Swete B 13:14 with A's third-person imperative εὐλογείτω). |
| 13:16 | significant | significant | accuracy | GI / GII substantial | WEB-C (via RV) misplaces the semicolon after 'precious stones' instead of before it, attaching λίθῳ ἐντίμῳ to Jerusalem rather than τὰ τείχη σου ('your walls') and consequently describing the walls as built of pure gold instead of precious stone. |
| 13:17 | minor | minor | archaism | GI / GII minor | WEB-C retains RV's archaic gemstone name 'carbuncle' for ἄνθρακι ('ruby / garnet / glowing red stone'); in modern English 'carbuncle' primarily denotes a skin boil/abscess. 'Ophir' for Σουφείρ is tracked under G7. |
| 13:18 | minor | minor | accuracy, silent recension mixing | mixed / GII substantial | WEB-C follows A's verb αἰνέσουσιν ('give praise') and prepositional phrase εἰς πάντας τοὺς αἰῶνας ('forever'), and silently supplies the object 'you' ('exalted you') from Vulgate/minuscule tradition (absent in both B and A, where B reads ὃς ὕψωσεν πάντας τοὺς αἰῶνας 'who has exalted all the ages'). |
| 14:1 | ok | ok | (G6) | GI / GII substantial | Accurately translates GI; 'giving thanks' (ἐξομολογούμενος) is tracked under G6. |
| 14:2 | ok | ok | (G2, G6) | GI / GII substantial | Accurately translates GI (B: age 58, not A's 88 or GII's 62); 'alms' and 'gave thanks' are tracked under G2/G6. |
| 14:3 | ok | ok | (G1) | GI-A / GII minor | Accurately translates GI-A; 'Behold' is tracked under G1. |
| 14:4 | ok | ok | (G4) | GI / GII substantial | Faithfully translates GI, including Jonah as the prophet of Nineveh's fall; 'kindred' is tracked under G4. |
| 14:5 | ok | ok |  | GI-A / GII minor | Accurately translates GI-A. |
| 14:6 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 14:7 | ok | ok | (G4, G6) | GI / GII substantial | Accurately translates GI; 'kindred' and 'give thanks' are tracked under G4/G6. |
| 14:8 | ok | ok |  | GI / GII substantial | Accurately translates GI (again naming Jonah). |
| 14:9 | ok | ok |  | GI / GII substantial | Accurately translates GI. |
| 14:10 | ok | ok | (G2, G7) | GI-A / GII substantial | Faithfully translates GI-A (including GI's 'Manasses', a textual quirk of GI itself; WEB-C's 'Don't stay' slightly simplifies RV's 'dwell ye no longer' for μηκέτι αὐλισθῆτε); 'alms' and names are tracked under G2/G7. |
| 14:11 | minor | minor | archaism | GI / GII substantial | WEB-C retains the dated KJV/RV idiom 'he gave up the ghost' for ἐξέλιπεν αὐτοῦ ἡ ψυχή ('his soul/life left him / he breathed his last'), which in modern English sounds colloquial or humorous (usually applied to failing machines). 'Alms' is tracked under G2. |
| 14:12 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 14:13 | ok | ok |  | GI / GII minor | Accurately translates GI. |
| 14:14 | ok | ok |  | GI-A / GII minor | Accurately translates GI-A. |
| 14:15 | minor | ok | omission | GI / GII substantial | Swete's GI text (both B and A) ends the book with ἀμήν ('Amen.'), which WEB-C (like RV) omits without note; however, cross-checking NETS/Göttingen shows ἀμήν is omitted in modern critical editions of GI as a secondary liturgical closing, so the initial omission flag is downgraded to ok. |
