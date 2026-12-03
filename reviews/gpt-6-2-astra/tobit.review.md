# Tobit — verse-by-verse review of the WEB Catholic Edition against the Greek

*GPT 6.2 Astra*

> **Status: draft.** This is an AI-assisted first pass intended to be checked by human reviewers. Every flag cites the Greek and records whether an independent scholarly source (NETS) supports it. Nothing here has been applied to the text.

## Method

I evaluated the aligned wording before consulting the other reviewers. The brief named eight previously flagged references, and the required comparison script included examples from Ruth. Literal fields give a close gloss of the clause used for the decision. A defensible main-text reading may still warrant a note. GI includes attested Alexandrinus readings. A difference from Vaticanus alone does not warrant changing WEB-C. GII labels describe the supplied parallel segment, including gaps and overlaps. NETS uses its own critical GI text and numbering.

- **English:** World English Bible, Catholic Edition (`eng-web-c`, public domain), a modernization of the Revised Version 1895 Apocrypha (also shown per verse).
- **Greek judged against:** GI (short text) — Swete's Codex Vaticanus text, with Swete's apparatus (Alexandrinus etc.). The long text (GII, Codex Sinaiticus) is shown for comparison.
- **Cross-check:** A New English Translation of the Septuagint, Tobit, parallel Greek forms (https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf). Cited/paraphrased, not reproduced.
- **Machine-readable output:** [`tobit.review.json`](tobit.review.json) (one record per verse). Source of judgments: [`tobit.annotations.json`](tobit.annotations.json).

## Summary

| Verdict | Initial (AI pass) | After cross-check |
|---|---:|---:|
| ok | 224 | 224 |
| minor | 16 | 16 |
| significant | 4 | 4 |
| **total** | **244** | **244** |

| Cross-check result (flagged verses) | Count |
|---|---:|
| supported | 17 |
| partially supported | 2 |
| not supported | 1 |
| not addressed | 0 |

| Issue type (flagged verses; a verse can have several) | Count |
|---|---:|
| accuracy | 10 |
| archaism | 4 |
| silent recension mixing | 3 |
| ambiguity silently resolved | 2 |
| omission | 1 |

| Recension: WEB-C wording follows | Verses |   | GII (Sinaiticus) differs | Verses |
|---|---:|---|---|---:|
| GI | 217 |   | same | 21 |
| GI-A | 22 |   | minor | 125 |
| GII | 1 |   | substantial | 81 |
| mixed | 3 |   | absent | 17 |
| other | 1 |   |  |  |

### Where WEB-C does not simply follow Vaticanus (GI)

- **1:10** (GI-A): A has singular captivity.
- **1:17** (GI-A): A places the body on the wall; WEB-C notes the alternative.
- **1:21** (other): Fifty-five matches neither column. Forty days.
- **3:16** (mixed): God aligns with GII, great with GI. Divine referent.
- **3:17** (mixed): Naming Raphael here tracks GII after switching the referent in the previous sentence; binding the demon tracks GI. Changes the demon clause.
- **4:5** (GI-A): A and a B correction include sinning.
- **4:19** (GI-A): A has the singular verb of willing. Incomplete opening in the aligned long witness.
- **5:10** (GI-A): A asks for family where B asks for homeland.
- **6:7** (mixed): The departure of the affliction resembles GII. Affliction itself flees.
- **6:10** (GI-A): A supplies only-born. Extended family/property information.
- **7:4** (GI-A): A supplies the reply and question missing in B. Extra dialogue.
- **7:14** (GI-A): A makes the sealing singular. More about the contract.
- **8:15** (GI-A): A and corrected B supply pure and holy. Shorter blessing.
- **10:2** (GII): Detention is the GII reading; WEB-C footnotes the alternative. Detention rather than shame.
- **11:6** (GI-A): A reads your son.
- **11:16** (GI-A): A and corrected B give the father’s name.
- **11:17** (GI-A): A gives plural witnesses and singular beneficiary. Expanded welcome and blessing.
- **13:6** (GI-A): A has mouth in place of body. Long witness breaks off.
- **13:9** (GI-A): A has the adjective holy in place of the genitive.
- **13:11** (GI-A): A adds praise. Light and wider address.
- **13:14** (GI-A): A makes the final verb plural.
- **13:15** (GI-A): A has a third-person imperative and attaches my soul here.
- **13:18** (GI-A): A supplies a preposition for the temporal phrase. Expanded acclamations.
- **14:3** (GI-A): A supports the number six.
- **14:5** (GI-A): A and corrected B expand the duration.
- **14:10** (GI-A): A supplies Aman and the passive rescue. Different names and account of rescue.
- **14:14** (GI-A): A adds twenty to 107. Age differs.

## Book-wide issues

These recur across many verses and are better decided once, as a translation-policy question, than verse by verse. Verses affected only by these are marked *ok*.

## Flagged verses

### Tobit 1:19 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB-C:** But one of the Ninevites went and showed to the king concerning me, how I buried them, and hid myself; and when I knew that I was sought for to be put to death, I withdrew myself for fear.
- **Greek (GI 1:19):** πορευθεὶς δὲ εἷς τῶν ἐν Νινευὴ ὑπέδειξε τῷ βασιλεῖ περὶ ἐμοῦ ὅτι θάπτω αὐτούς, καὶ ἐκρύβην· ἐπιγνοὺς δὲ ὅτι ζητοῦμαι ἀποθανεῖν, φοβηθεὶς ἀνεχώρησα.
  - Swete apparatus 1:19: `εν Νινευη] Νινευιτων A | υπεδεξεν A | θαπτω] εθαπτον A`
- **GII (Sinaiticus 1:19):** καὶ ἐπορεύθη εἷς τις τῶν ἐκ τῆς Νινευὴ καὶ ὑπέδειξεν τῷ βασιλεῖ περὶ ἐμοῦ, ὅτι ἐγὼ θάπτω αὐτοὺς καὶ ἐκρύβην· καὶ ὅτε ἐπέγνων ὅτι ἔγνω περὶ ἐμοῦ ὁ βασιλεὺς καὶ ὅτι ζητοῦμαι τοῦ ἀποθανεῖν, ἐφοβήθην καὶ ἀπέδρασα.
- **Greek, literally:** An informer reported my burials and I went into hiding
- **Suggested:** He reported my burials to the king, so I hid.
- **Why:** The punctuation makes the hiding sound like part of the informer's report. The Greek shifts back to the narrator's response.
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS also separates report and reaction.

### Tobit 1:21 — SIGNIFICANT

*Issue:* accuracy · *confidence:* high

- **WEB-C:** No more than fifty five days passed before two of his sons killed him, and they fled into the mountains of Ararat. And Sarchedonus his son reigned in his place; and he appointed Achiacharus my brother Anael’s son over all the accounts of his kingdom, and over all his affairs.
- **Greek (GI 1:21):** καὶ οὐ διῆλθον ἡμέραι πεντήκοντα ἕως οὗ ἀπέκτειναν αὐτὸν οἱ δύο υἱοὶ αὐτοῦ, καὶ ἔφυγον εἰς τὰ ὄρη Ἀραράθ· καὶ ἐβασίλευσεν Σαχερδονὸς ὁ υἱὸς αὐτοῦ ἀντ᾽ αὐτοῦ, καὶ ἔταξεν Ἀχιάχαρον τὸν Ἁναὴλ υἱὸν τοῦ ἀδελφοῦ μου ἐπὶ πᾶσαν τὴν ἐκλογιστείαν τῆς βασιλείας αὐτοῦ καὶ ἐπὶ πᾶσαν τὴν διοίκησιν.
  - Swete apparatus 1:21: `τεσσερακοντα] ν΄ ℵc.a mg | εφυγεν ℵ* (-γον ℵc.a) Αραρατ A | Σαχερδαν A | Αχειαχαρον ℵc.a | υιον] pr τον A | εκλογιστιαν A`
- **GII (Sinaiticus 1:21):** καὶ οὐ διῆλθον ἡμέραι τεσσεράκοντα ἕως οὗ ἀπέκτειναν αὐτὸν οἱ δύο υἱοὶ αὐτοῦ, καὶ ἔφυγον εἰς τὰ ὄρη Ἀραράτ· καὶ ἐβασίλευσεν Σαχερδονὸς υἱὸς αὐτοῦ μετ᾽ αὐτόν, καὶ ἔταξεν Ἀχείχαρον τὸν Ἁναὴλ τὸν τοῦ ἀδελφοῦ μου υἱὸν ἐπὶ πᾶσαν τὴν ἐκλογιστίαν τῆς βασιλείας αὐτοῦ, καὶ αὐτὸς εἶχεν τὴν ἐξουσίαν ἐπὶ πᾶσαν τὴν διοίκησιν.
- **Greek, literally:** Fifty days had not elapsed
- **Suggested:** Before fifty days had passed…
- **Why:** The cardinal is fifty in B and forty in the long form. Neither supplies the additional five.
- **Recension:** WEB-C follows other; GII differs: substantial. Fifty-five matches neither column. Forty days.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS distinguishes the two numbers in its parallel texts.

### Tobit 1:22 — SIGNIFICANT

*Issue:* accuracy · *confidence:* high

- **WEB-C:** Achiacharus requested me, and I came to Nineveh. Now Achiacharus was cupbearer, keeper of the signet, steward, and overseer of the accounts. Sarchedonus appointed him next to himself, but he was my brother’s son.
- **Greek (GI 1:22):** καὶ ἠξίωσεν Ἀχιάχαρος περὶ ἐμοῦ, καὶ ἦλθον εἰς Νινευή. Ἀχιάχαρος δὲ ἦν ὁ οἰνοχόος καὶ ἐπὶ τοῦ δακτυλίου καὶ διοικητὴς καὶ ἐκλογιστής, καὶ κατέστησεν αὐτὸν ὁ Σαχερδονός, υἱὸς ἐκ δευτέρας· ἦν δὲ ἐξάδελφός μου.
  - Swete apparatus 1:22: `οινοχοος] οινοδοχος A | βασιλεως] βασιλεα ℵc.a | Σαχερδονοσος A ο Σαχ. ℵc.a (om ο ℵ*) | ην] η ℵ*`
- **GII (Sinaiticus 1:22):** τότε ἠξίωσεν Ἀχείχαρος περὶ ἐμοῦ, καὶ κατῆλθον εἰς τὴν Νινευή. Ἀχείχαρος γὰρ ἦν ὁ ἀρχιοινοχόος καὶ ἐπὶ τοῦ δακτυλίου καὶ διοικητὴς καὶ ἐκλογιστὴς ἐπὶ Σενναχηρεὶμ βασιλέως Ἀσσυρίων, καὶ κατέστησεν αὐτὸν Σαχερδονὸς ἐκ δευτέρας. ἦν δὲ ἐξάδελφός μου καὶ ἐκ τῆς συγγενίας μου.
- **Greek, literally:** Achiacharus petitioned on my behalf
- **Suggested:** Achiacharus interceded for me, and I came to Nineveh.
- **Why:** Peri emou marks the beneficiary of a petition. Requested me makes Tobit its object and obscures the cause of his return.
- **Recension:** WEB-C follows GI; GII differs: substantial. Extra career history.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS depicts advocacy in both forms.

### Tobit 2:2 — MINOR

*Issue:* archaism · *confidence:* high

- **WEB-C:** I saw abundance of meat, and I said to my son, “Go and bring whatever poor man you find of our kindred, who is mindful of the Lord. Behold, I wait for you.”
- **Greek (GI 2:2):** καὶ ἐθεασάμην ὄψα πολλά, καὶ εἶπα τῷ υἱῷ μου Βάδισον καὶ ἄγαγε ὃν ἐὰν εὕρῃς τῶν ἀδελφῶν ἡμῶν ἐνδεῆ ὃς μέμνηται τοῦ κυρίου, καὶ ἰδοὺ μένω σε.
  - Swete apparatus 2:2: `om ενδεη ος μεμνηται A | ιδε ℵ*] ιδου ℵc.a`
- **GII (Sinaiticus 2:2):** καὶ παρετέθη μοι ἡ τράπεζα καὶ παρετέθη μοι ὀψάρια πλείονα, καὶ εἶπα τῷ Τωβείᾳ τῷ υἱῷ μου Παιδίον, βάδιζε καὶ ὃν ἂν εὕρῃς πτωχὸν τῶν ἀδελφῶν ἡμῶν ἐκ Νινευητῶν αἰχμαλώτων ὃς μέμνηται ἐν ὅλῃ καρδίᾳ αὐτοῦ, καὶ ἄγαγε αὐτὸν καὶ φάγεται κοινῶς μετ᾽ ἐμοῦ· καὶ ἴδε προσμενῶ σε, παιδίον, μέχρι τοῦ σε ἐλθεῖν.
- **Greek, literally:** Seeing many dishes I sent for a poor kinsman
- **Suggested:** I saw plenty of food.
- **Why:** Opsa can cover prepared dishes generally. Meat now suggests specifically animal flesh.
- **Recension:** WEB-C follows GI; GII differs: substantial. More detailed invitation.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS uses a broad term for the provisions.

### Tobit 2:11 — MINOR

*Issue:* ambiguity silently resolved · *confidence:* medium

- **WEB-C:** My wife Anna wove cloth in the women’s chambers,
- **Greek (GI 2:11):** Καὶ ἡ γυνή μου Ἅννα ἠριθεύετο ἐν τοῖς γυναικείοις·
  - Swete apparatus 2:11: `γυναικιοις A`
- **GII (Sinaiticus 2:11):** Καὶ ἐν τῷ χρόνῳ ἐκείνῳ Ἅννα ἡ γυνή μου ἠριθεύετο ἐν τοῖς ἔργοις τοῖς γυναικίοις·
- **Greek, literally:** Anna earned wages at women's work
- **Suggested:** My wife Anna earned her living doing women's work.
- **Why:** The paid activity is clearer than the specific craft or workroom. The next verse establishes the wage arrangement.
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS leaves the trade unspecified in GI. GII mentions weaving in the following scene.

### Tobit 2:14 — MINOR

*Issue:* accuracy · *confidence:* medium

- **WEB-C:** But she said, “It has been given to me for a gift more than the wages.” I didn’t believe her, and I asked her to return it to the owners; and I was ashamed of her. But she answered and said to me, “Where are your alms and your righteous deeds? Behold, you and all your works are known.”
- **Greek (GI 2:14):** ἡ δὲ εἶπεν Δῶρον δέδοταί μοι ἐπὶ τῷ μισθῷ. καὶ οὐκ ἐπίστευον αὐτῇ, καὶ ἔλεγον ἀποδιδόναι αὐτὸ τοῖς κυρίοις, καὶ ἠρυθρίων πρὸς αὐτήν· ἡ δὲ ἀποκριθεῖσα εἶπέν μοι Ποῦ εἰσιν αἱ ἐλεημοσύναι σου καὶ αἱ δικαιοσύναι σου; ἰδοὺ γνωστὰ πάντα μετὰ σοῦ.
  - Swete apparatus 2:14: `ιδε ℵ*] ιδου ℵc.a`
- **GII (Sinaiticus 2:14):** καὶ λέγει μοι αὐτή Δόσει δέδοταί μοι ἐπὶ τῷ μισθῷ. καὶ οὐκ ἐπίστευον αὐτῇ, καὶ ἔλεγον ἀποδοῦναι τοῖς κυρίοις, καὶ προσηρυθρίων χάριν τούτου πρὸς αὐτήν. εἶτα ἀποκριθεῖσα λέγει μοι Καὶ ποῦ εἰσιν αἱ ἐλεημοσύναι σου; ποῦ εἰσιν αἱ δικαιοσύναι σου; ἴδε ταῦτα μετὰ σοῦ γνωστά ἐστιν.
- **Greek, literally:** I flushed toward her and she questioned my righteous deeds
- **Suggested:** I flushed as I confronted her.
- **Why:** The color verb describes his reaction directed toward Anna. Ashamed of her confidently assigns a particular motive.
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): partially supported.** NETS interprets his flush as anger toward Anna.

### Tobit 3:3 — MINOR

*Issue:* archaism · *confidence:* high

- **WEB-C:** Remember me, and look at me. Don’t take vengeance on me for my sins and my ignorances, and the sins of my fathers who sinned before you.
- **Greek (GI 3:3):** μνήσθητί μου καὶ ἐπίβλεψον ἐπ᾽ ἐμέ· μὴ ἐκδικῇς ταῖς ἁμαρτίαις μου καὶ τοῖς ἀγνοήμασίν μου καὶ τῶν πατέρων μου, ἃ ἥμαρτον ἐνώπιόν σου.
  - Swete apparatus 3:3: `μη] + με A | εκδικησης A | α] οι ℵc.aA`
- **GII (Sinaiticus 3:3):** καὶ νῦν σύ, Κύριε, μνήσθητί μου καὶ ἐπίβλεψον, καὶ μή με ἐκδικήσῃς ταῖς ἁμαρτίαις μου καὶ ἐν τοῖς ἀγνοήμασίν μου καὶ τῶν πατέρων μου. ἥμαρτον ἐναντίον σου
- **Greek, literally:** Do not punish my sins or unwitting offenses
- **Suggested:** Do not punish my sins or my unwitting offenses.
- **Why:** The plural denotes acts done unknowingly. Ignorances can suggest gaps in Tobit's knowledge.
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS treats them as offenses.

### Tobit 3:8 — SIGNIFICANT

*Issue:* accuracy · *confidence:* high

- **WEB-C:** because that she had been given to seven husbands, and Asmodaeus the evil spirit killed them, before they had lain with her. And they said to her, “Do you not know that you strangle your husbands? You have had already seven husbands, and you haven’t borne the name of any one of them.
- **Greek (GI 3:8):** ὅτι ἦν δεδομένη ἀνδράσιν ἑπτά, καὶ Ἀσμόδαυς τὸ πονηρὸν δαιμόνιον ἀπέκτεινεν αὐτοὺς πρὶν ἢ γενέσθαι αὐτοὺς μετ᾽ αὐτῆς ὡς ἐν γυναιξίν· καὶ εἶπαν αὐτῇ Οὐ συνίεις ἀποπνίγουσά σου τοὺς ἄνδρας; ἤδη ἑπτὰ ἔσχες, καὶ ἑνὸς αὐτῶν οὐκ ὠνάσθης.
  - Swete apparatus 3:8: `Ασμοδεος | Ασμοδαιος A | ειπαν] ειπεν A | ωνασθης] ωνομασθης Bᵃ? b)`
- **GII (Sinaiticus 3:8):** διότι ἦν ἐκδεδομένη ἀνδράσιν ἑπτά, καὶ Ἀσμοδαῖος τὸ δαιμόνιον τὸ πονηρὸν ἀπέκτεννεν αὐτοὺς πρὶν ἢ γενέσθαι αὐτοὺς μετ᾽ αὐτῆς, καθάπερ ἀποδεδιγμένον ἐστὶν ταῖς γυναιξίν. καὶ εἶπεν αὐτῇ ἡ παιδίσκη Σὺ εἶ ἡ ἀποκτέννουσα τοὺς ἄνδρας σου· ἰδοὺ ἤδη ἀπεκδέδοσαι ἑπτὰ ἀνδράσιν, καὶ ἑνὸς αὐτῶν οὐκ ὠνομάσθης.
- **Greek, literally:** You gained nothing from any one of the seven
- **Suggested:** You have gained nothing from any of them. Note the alternative reading about bearing a name.
- **Why:** B's verb denotes benefit. A possible B correction resembles the GII naming verb, so borrowing from GII is uncertain.
- **Recension:** WEB-C follows GI; GII differs: substantial. The naming wording is also a possible correction within B. One accuser and a different final taunt.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): partially supported.** NETS differentiates the benefit reading in GI from naming in GII.

### Tobit 3:16 — SIGNIFICANT

*Issue:* silent recension mixing · *confidence:* high

- **WEB-C:** The prayer of both was heard before the glory of the great God.
- **Greek (GI 3:16):** Καὶ εἰσηκούσθη προσευχὴ ἀμφοτέρων ἐνώπιον τῆς δόξης τοῦ μεγάλου Ῥαφαήλ,
  - Swete apparatus 3:16: `εισηκουσθη] εισηκουσεν κς A | προσευχη Ba] προσευχης B* της προσευχης A`
- **GII (Sinaiticus 3:16):** Ἐν αὐτῷ τῷ καιρῷ εἰσηκούσθη ἡ προσευχὴ ἀμφοτέρων ἐνώπιον τῆς δόξης τοῦ θεοῦ,
- **Greek, literally:** Both prayers were heard before the glory of great Raphael
- **Suggested:** Both prayers were heard before the glory of great Raphael. Note the alternate reading referring to God.
- **Why:** WEB-C has the great modifier of GI with the divine referent of GII. A critical GI translation should document the decision.
- **Recension:** WEB-C follows mixed; GII differs: substantial. God aligns with GII, great with GI. Divine referent.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS places Raphael here in GI and God in GII.

### Tobit 3:17 — MINOR

*Issue:* silent recension mixing · *confidence:* high

- **WEB-C:** Raphael also was sent to heal them both, to scale away the white films from Tobit’s eyes, and to give Sarah the daughter of Raguel for a wife to Tobias the son of Tobit; and to bind Asmodaeus the evil spirit; because it belonged to Tobias that he should inherit her. At that very time, Tobit returned and entered into his house, and Sarah the daughter of Raguel came down from her upper chamber.
- **Greek (GI 3:17):** καὶ ἀπεστάλη ἰάσασθαι τοὺς δύο, τοῦ Τωβεὶτ λεπίσαι τὰ λευκώματα, καὶ Σάρραν τὴν τοῦ Ῥαγουὴλ δοῦναι Τωβίᾳ τῷ υἱῷ Τωβεὶτ γυναῖκα, καὶ δῆσαι Ἀσμόδαυν τὸ πονηρὸν δαιμόνιον, διότι Τωβίᾳ ἐπιβάλλει κληρονομῆσαι αὐτήν. ἐν αὐτῷ τῷ καιρῷ ἐπιστρέψας Τωβεὶτ εἰσῆλθεν εἰς τὸν οἶκον αὐτοῦ, καὶ Σάρρα ἡ τοῦ Ῥαγουὴλ κατέβη ἐκ τοῦ ὑπερῴου αὐτῆς.
  - Swete apparatus 3:17: `Τωβιτ A (ter ; ita ubique) | λεπισαι] λιπεισαι A* ras λι A? | Σαρρα ℵ* (Σαρραν ℵ¹) | τη Ραγουηλ ℵ* την του Ραγ. ℵc.a | Τωβειτ 2⁰] pr του A | Ασμοδαιον A`
- **GII (Sinaiticus 3:17):** καὶ ἀπεστάλη Ῥαφαὴλ ἰάσασθαι τοὺς δύο· Τωβείθ, ἀπολῦσαι τὰ λευκώματα ἀπὸ τῶν ὀφθαλμῶν αὐτοῦ ἵνα ἴδῃ τοῖς ὀφθαλμοῖς τὸ φῶς τοῦ θεοῦ, καὶ Σάρρᾳ τῇ Ῥαγουήλ, δοῦναι αὐτὴν Τωβείᾳ τῷ υἱῷ Τωβεὶθ γυναῖκα, καὶ λῦσαι Ἀσμοδαῖον τὸ δαιμόνιον τὸ πονηρὸν ἀπ᾽ αὐτῆς, διότι Τωβίᾳ ἐπιβάλλει κληρονομῆσαι αὐτὴν παρὰ πάντας τοὺς θέλοντας λαβεῖν αὐτήν. ἐν ἐκείνῳ τῷ καιρῷ ἐπέστρεψεν Τωβεὶθ ἀπὸ τῆς αὐλῆς εἰς τὸν οἶκον αὐτοῦ, καὶ Σάρρα ἡ τοῦ Ῥαγουὴλ καὶ αὐτὴ κατέβη ἐκ τοῦ ὑπερῴου.
- **Greek, literally:** He was sent to heal the two and bind the demon
- **Suggested:** He was sent to heal them both (following the GI wording in 3:16).
- **Why:** Moving the explicit angel name to this clause completes the shift begun in 3:16.
- **Recension:** WEB-C follows mixed; GII differs: substantial. Naming Raphael here tracks GII after switching the referent in the previous sentence; binding the demon tracks GI. Changes the demon clause.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS names the agent in the preceding GI verse and at the start of this GII verse.

### Tobit 4:6 — MINOR

*Issue:* ambiguity silently resolved · *confidence:* medium

- **WEB-C:** For if you do what is true, your deeds will prosperously succeed for you, and for all those who do righteousness.
- **Greek (GI 4:6):** διότι ποιοῦντός σου τὴν ἀλήθειαν εὐοδίαι ἔσονται ἐν τοῖς ἔργοις σου καὶ πᾶσι τοῖς ποιοῦσι τὴν δικαιοσύνην.
  - Swete apparatus 4:6: `αληθιαν B*ℵA ( -θειαν Bᵃᵇ)`
- **GII (Sinaiticus 4:6):** διότι οἱ ποιοῦντες ἀλήθειαν εὐοδωθήσονται ἐν τοῖς ἔργοις αὐτῶν. καὶ πᾶσιν τοῖς ποιοῦσιν δικαιοσύνην,
- **Greek, literally:** Success attends doing truth; to all who practice justice…
- **Suggested:** If you practice truth, your undertakings will prosper. Consider linking the next words to the command to give alms.
- **Why:** The dative phrase can introduce the recipients in verse 7. WEB-C instead extends the promise of success.
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS attaches the beneficiaries to the following command.

### Tobit 4:14 — MINOR

*Issue:* archaism · *confidence:* high

- **WEB-C:** Don’t let the wages of any man who works for you wait with you, but give it to him out of hand. If you serve God, you will be rewarded. Take heed to yourself, my child, in all your works, and be discreet in all your behavior.
- **Greek (GI 4:14):** μισθὸς παντὸς ἀνθρώπου ὃς ἐὰν ἐργάσηται παρὰ σοὶ μὴ αὐλισθήτω, ἀλλὰ ἀπόδος αὐτῷ παραυτίκα· ἐὰν δουλεύσῃς τῷ θεῷ, ἀποδοθήσεταί σοι. πρόσεχε σεαυτῷ, παιδίον, ἐν πᾶσι τοῖς ἔργοις σου, καὶ ἴσθι πεπαιδευμένος ἐν πάσῃ ἀναστροφῇ σου.
  - Swete apparatus 4:14: `εαν 2⁰] pr και A`
- **GII (Sinaiticus):** not extant
- **Greek, literally:** Do not let a worker's pay lodge overnight
- **Suggested:** Pay workers immediately, before their wages stay with you overnight.
- **Why:** Out of hand has shifted in everyday use. The time contrast is the point of parautika and aulisthēto.
- **Recension:** WEB-C follows GI; GII differs: absent.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS retains the overnight limit and immediate payment.

### Tobit 5:3 — MINOR

*Issue:* archaism · *confidence:* high

- **WEB-C:** He gave him the handwriting, and said to him, “Seek a man who will go with you, and I will give him wages, while I still live; and go and receive the money.”
- **Greek (GI 5:3):** καὶ ἔδωκεν αὐτῷ τὸ χειρόγραφον, καὶ εἶπεν αὐτῷ Ζήτησον σεαυτῷ ἄνθρωπον ὃς συμπορεύσεταί σοι, καὶ δώσω αὐτῷ μισθὸν ἕως ζῶ, καὶ λάβε πορευθεὶς τὸ ἀργύριον.
- **GII (Sinaiticus 5:3):** τότε ἀποκριθεὶς Τωβεὶθ εἶπεν Τωβίᾳ τῷ υἱῷ αὐτοῦ Χειρόγραφον αὐτοῦ ἔδωκέν μοι καὶ χειρόγραφον ἔδωκα αὐτῷ, καὶ διεῖλον εἰς δύο καὶ ἐλάβομεν ἑκάτερος ἓν καὶ ἔθηκα μετὰ τοῦ ἀργυρίου· καὶ νῦν ἰδοὺ ἔτη εἴκοσι ἀφ᾽ οὗ παρεθέμην τὸ ἀργύριον τοῦτο ἐγώ. καὶ νῦν, παιδίον, ζήτησον σεαυτῷ ἄνθρωπον πιστὸν ὃς πορεύσεται μετὰ σοῦ, καὶ δώσομεν αὐτῷ μισθὸν ἕως ὅτου ἔλθῃς, καὶ λάβε παρ᾽ αὐτοῦ τὸ ἀργύριον τοῦτο.
- **Greek, literally:** He gave him the written bond and told him to find a companion
- **Suggested:** He handed him the bond.
- **Why:** Cheirographon is the written instrument needed to collect the deposit. Handwriting can mean merely a person's script.
- **Recension:** WEB-C follows GI; GII differs: substantial. Divided bond and time elapsed.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS identifies the document as a bond.

### Tobit 5:8 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB-C:** He said to him, “Go, and don’t wait.” And he went in and said to his father, “Behold, I have found someone who will go with me.” But he said, “Call him to me, that I may know of what tribe he is, and whether he be a trustworthy man to go with you.”
  - *Versification:* WEB-C 5:8 = GI 5:8 + GI 5:9 (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 5:8, 5:9):** καὶ εἶπεν αὐτῷ Πορεύου καὶ μὴ χρονίσῃς. Καὶ εἰσελθὼν εἶπεν τῷ πατρί Ἰδοὺ εὕρηκα ὃς συνπορεύσεταί μοι. ὁ δὲ εἶπεν Φώνησον αὐτὸν πρὸς μέ, ἵνα ἐπιγνῶ ποίας φυλῆς ἐστιν, καὶ εἰ πιστὸς τοῦ πορευθῆναι μετὰ σοῦ.
  - Swete apparatus 5:9: `συμπορευσεται BᵇA | πιστος] + εστιν A`
- **GII (Sinaiticus 5:8, 5:9):** καὶ εἶπεν αὐτῷ Ἰδοὺ ἐγὼ προσκαρτερῶ, μόνον μὴ χρονίσῃς. Καὶ εἰσελθὼν Τωβείας ὑπέδειξεν Τωβεὶθ τῷ πατρὶ αὐτοῦ καὶ εἶπεν αὐτῷ Ἰδοὺ ἄνθρωπον εὗρον τῶν ἀδελφῶν ἡμῶν τῶν υἱῶν Ἰσραήλ. καὶ εἶπεν αὐτῷ Κάλεσόν μοι τὸν ἄνθρωπον, ὅπως ἐπιγνῷ τί τὸ γένος αὐτοῦ καὶ ἐκ ποίας φυλῆς ἐστιν, καὶ εἰ πιστός ἐστιν ἵνα πορευθῇ μετὰ σοῦ, παιδίον. καὶ ἐξῆλθεν Τωβείας καὶ ἐκάλεσεν αὐτὸν καὶ εἶπεν αὐτῷ Νεανίσκε, ὁ πατὴρ καλεῖ σε.
- **Greek, literally:** Go and do not linger
- **Suggested:** Go, but do not take long.
- **Why:** Chronizein concerns taking too much time. Don't wait can mean start at once and misses the request for a prompt return.
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS warns Tobias against delay.

### Tobit 6:7 — MINOR

*Issue:* silent recension mixing · *confidence:* medium

- **WEB-C:** He said to him, “About the heart and the liver: If a demon or an evil spirit troubles anyone, we must burn those and make smoke of them before the man or the woman, and the affliction will flee.
  - *Versification:* WEB-C 6:7 = GI 6:8 (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 6:8):** καὶ εἶπεν αὐτῷ Ἡ καρδία καὶ τὸ ἧπαρ, ἐάν τινα ὀχλῇ δαιμόνιον ἢ πνεῦμα πονηρόν· ταῦτα δὲ καπνίσαι ἐνώπιον ἀνθρώπου ἢ γυναικός, καὶ οὐ μηκέτι ὀχληθῇ.
  - Swete apparatus 6:8: `η καρδια ℵ*c.b] την καρδιαν ℵc.a | αυτου ιχθ. ℵ* (του ιχθ. ℵc.a⁽ᵛⁱᵈ) | δε] εδει A | καπνισον ℵ* (καπνισαι ℵc.a) | ου μηκετι] ουκετι ου μη A`
- **GII (Sinaiticus 6:8):** καὶ εἶπεν αὐτῷ Ἡ καρδία καὶ τὸ ἧπαρ τοῦ ἰχθύος κάπνισον ἐνώπιον ἀνθρώπου ἢ γυναικός, ᾧ ἀπάντημα δαιμονίου ἢ πνεύματος πονηροῦ· καὶ φεύξεται ἀπ᾽ αὐτοῦ πᾶν ἀπάντημα καὶ οὐ μὴ μείνωσιν μετ᾽ αὐτοῦ εἰς τὸν αἰῶνα.
- **Greek, literally:** The afflicted person will no longer be troubled
- **Suggested:** Make smoke before the afflicted person, who will no longer be troubled.
- **Why:** The English closing clause makes the affliction flee as in GII. B describes the person's future freedom from disturbance. Dependence is plausible but cannot be proved from the metaphor alone.
- **Recension:** WEB-C follows mixed; GII differs: substantial. The departure of the affliction resembles GII. Affliction itself flees.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS confirms the change of grammatical subject across the columns.

### Tobit 10:2 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB-C:** he said, “Is he perchance detained? Or is Gabael perchance dead, and there is no one to give him the money?”
- **Greek (GI 10:2):** εἶπεν Μή ποτε κατῄσχυνται; ἢ μή ποτε ἀπέθανεν Γαβαήλ, καὶ οὐδεὶς δίδωσιν αὐτῷ τὸ ἀργύριον;
  - Swete apparatus 10:2: `ειπεν] + Τωβιας A`
- **GII (Sinaiticus 10:2):** εἶπεν Μή ποτε κατεσχέθη ἐκεῖ; ἢ μή ποτε ἀπέθανεν ὁ Γαβαήλ, καὶ οὐδεὶς αὐτῷ δίδωσιν τὸ ἀργύριον;
- **Greek, literally:** Perhaps they have been put to shame?
- **Suggested:** Perhaps they have been put to shame? Keep the alternate detention reading in a note.
- **Why:** WEB-C selects the long-form explanation for the delay. Its existing note does disclose the other sense, though without naming the forms.
- **Recension:** WEB-C follows GII; GII differs: substantial. Detention is the GII reading; WEB-C footnotes the alternative. Detention rather than shame.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS contrasts a plural expression of disappointment with detention in GII.

### Tobit 10:5 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB-C:** “I care about nothing, my child, since I have let you go, the light of my eyes.”
- **Greek (GI 10:5):** Οὐ μέλει μοι, τέκνον, ὅτι ἀφῆκά σε τὸ φῶς τῶν ὀφθαλμῶν μου;
  - Swete apparatus 10:5: `μοι] μ A sup ras A`
- **GII (Sinaiticus 10:5):** Οὐαί μοι, τέκνον, ὅτι ἀφῆκά σε πορευθῆναι, τὸ φῶς τῶν ὀφθαλμῶν μου.
- **Greek, literally:** Do I not care that I let you go, light of my eyes?
- **Suggested:** My child, do I not care that I let you go, the light of my eyes?
- **Why:** Swete punctuates the words as a question. WEB-C supplies nothing as the scope of her indifference.
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS also reads a rhetorical question in GI.

### Tobit 13:16 — MINOR

*Issue:* accuracy · *confidence:* high

- **WEB-C:** For Jerusalem will be built with sapphires, emeralds, and precious stones; your walls and towers and battlements with pure gold.
- **Greek (GI 13:16):** ὅτι οἰκοδομηθήσεται Ἰερουσαλὴμ σαπφείρῳ καὶ σμαράγδῳ, καὶ λίθῳ ἐντίμῳ τὰ τείχη σου, καὶ οἱ πύργοι καὶ οἱ προμαχῶνες χρυσίῳ καθαρῷ,
  - Swete apparatus 13:16: `οικοδομηθησεται] ι sup ras (seq ras <lb n="1"/> lit) Aᵃ | σαππειρω B σαπηφιρω A | εντιμω] επιτιμω· A | χρυσιω] pr εν A`
- **GII (Sinaiticus 13:16):** ὅτι Ἰερουσαλὴμ οἰκοδομηθήσεται τῇ πόλει οἶκος αὐτοῦ εἰς πάντας τοὺς αἰῶνας. μακάριος ἔσομαι ἂν γένηται τὸ κατάλιμμα τοῦ σπέρματός μου ἰδεῖν τὴν δόξαν σου καὶ ἐξομολογήσασθαι τῷ βασιλεῖ τοῦ οὐρανοῦ. καὶ αἱ θύραι Ἰερουσαλὴμ σαπφείρῳ καὶ σμαράγδῳ οἰκοδομηθήσονται, καὶ λίθῳ τιμίῳ πάντα τὰ τείχη σου· οἱ πύργοι Ἰερουσαλὴμ χρυσίῳ οἰκοδομηθήσονται καὶ οἱ προμαχῶνες αὐτῶν χρυσίῳ καθαρῷ,
- **Greek, literally:** Your walls with precious stone and towers with pure gold
- **Suggested:** Jerusalem will be built with sapphires and emeralds, your walls with precious stone, and your towers and battlements with pure gold.
- **Why:** WEB-C's punctuation assigns gold to the walls as well. The precious stone belongs with the walls in this sequence.
- **Recension:** WEB-C follows GI; GII differs: substantial. Longer rebuilding imagery.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS pairs the walls with stone and the fortifications with gold.

### Tobit 13:18 — MINOR

*Issue:* accuracy · *confidence:* medium

- **WEB-C:** All her streets will say, ‘Hallelujah!’ and give praise, saying, ‘Blessed be God, who has exalted you forever!’”
- **Greek (GI 13:18):** καὶ ἐροῦσιν πᾶσαι αἱ ῥῦμαι αὐτῆς ἁλληλουιὰ καὶ αἴνεσιν, λέγοντες Εὐλογητὸς ὁ θεὸς ὃς ὕψωσεν πάντας τοὺς αἰῶνας.
  - Swete apparatus 13:18: `αινεσιν] αινεσουσιν (σουσιν sup ras) Aa | λεγοντες] λεγον sup ras Aᵃ | παντας] pr εις A`
- **GII (Sinaiticus 13:18):** καὶ αἱ θύραι Ἰερουσαλὴμ ᾠδὰς ἀγαλλιάματος ἐροῦσιν, καὶ πᾶσαι αἱ οἰκίαι αὐτῆς ἐροῦσιν Ἁλληλουιά, εὐλογητὸς ὁ θεὸς τοῦ Ἰσραήλ· καὶ εὐλογητοὶ εὐλογήσουσιν τὸ ὄνομα τὸ ἅγιον εἰς τὸν αἰῶνα καὶ ἔτι.
- **Greek, literally:** God who exalted all ages
- **Suggested:** Blessed be God, who has exalted all ages. Note the possibility of understanding an implied object and an expression of duration.
- **Why:** B has an accusative after exalted, with no explicit second-person object. The A preposition facilitates the temporal reading.
- **Recension:** WEB-C follows GI-A; GII differs: substantial. A supplies a preposition for the temporal phrase. Expanded acclamations.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS treats the ages as the object in GI.

### Tobit 14:15 — MINOR

*Issue:* omission · *confidence:* high

- **WEB-C:** Before he died, he heard of the destruction of Nineveh, which Nebuchadnezzar and Ahasuerus took captive. Before his death, he rejoiced over Nineveh.
- **Greek (GI 14:15):** καὶ ἤκουσεν πρὶν ἢ ἀποθανεῖν αὐτὸν τὴν ἀπωλίαν Νινευὴ ἣν ᾐχμαλώτισεν Ναβουχοδονοσὸρ καὶ Ἀσύηρος· ἐχάρη πρὸ τοῦ ἀποθανεῖν ἐπὶ Νινευή. ἀμήν.
  - Swete apparatus 14:15: `απωχειαν Bᵇ(vid)A | ηχμαλωτευσεν A | Αχιαχαρος ℵ*] Ναβουχοδονοσορ ӄ Ασσυηρος ℵc.a | Ασουηρος A | Αθουρειας ℵ*] Ασυεοος ℵc.a | εχαρη] pr και A Subscr Τωβειτ ΒA Τωβειθ ℵ`
- **GII (Sinaiticus 14:15):** καὶ εἶδεν καὶ ἤκουσεν πρὸ τοῦ ἀποθανεῖν αὐτὸν τὴν ἀπωλίαν Νινευή, καὶ εἶδεν τὴν αἰχμαλωσίαν αὐτῆς ἀγομένην εἰς Μηδείαν ἣν ᾐχμαλώτισεν Ἀχιάχαρος ὁ βασιλεὺς τῆς Μηδίας. καὶ εὐλόγησεν τὸν θεὸν ἐν πᾶσιν οἷς ἐποίησεν ἐπὶ τοὺς υἱοὺς Νινευὴ καὶ Ἀθουρείας· ἐχάρη πρὶν τοῦ ἀποθανεῖν ἐπὶ Νινευή, καὶ εὐλόγησεν Κύριον τὸν θεὸν εἰς τοὺς αἰῶνας τῶν αἰώνων. ἀμήν.
- **Greek, literally:** He heard of Nineveh's capture and rejoiced before death; amen
- **Suggested:** Add Amen after the final rejoicing, or note its presence in B.
- **Why:** The aligned GI ends with an acclamation omitted from WEB-C.
- **Recension:** WEB-C follows GI; GII differs: substantial. Different conqueror and closing praise.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): not supported.** NETS ends GI without this acclamation; the case for a note rests on Swete.

## All verses

| Ref | Verdict | Final | Issue | Recension | Rationale |
|---|---|---|---|---|---|
| 1:1 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: tobit's line reaches Asiel in Naphtali. |
| 1:2 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: taken from Thisbe on the right of Kedesh. |
| 1:3 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i practiced charity among my exiled kin. |
| 1:4 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: naphtali withdrew from the chosen sanctuary. |
| 1:5 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: they sacrificed to Baal the heifer. |
| 1:6 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: i took first produce, tithes and first shearings to Jerusalem. |
| 1:7 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: i sold the second tithe and spent it in Jerusalem. |
| 1:8 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: i gave the third as my paternal grandmother directed. |
| 1:9 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: anna of our clan bore me Tobias. |
| 1:10 | ok | ok |  | GI-A / GII minor | A has singular captivity. Retain this attested short-form reading. |
| 1:11 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i guarded myself from eating. |
| 1:12 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: i remembered God with my whole soul. |
| 1:13 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i became the king's buyer. |
| 1:14 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: ten talents were entrusted to Gabael, Gabrias's brother. |
| 1:15 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: under his successor the roads became unsettled. |
| 1:16 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i gave bread to those who hungered. |
| 1:17 | ok | ok |  | GI-A / GII minor | A places the body on the wall; WEB-C notes the alternative. Retain this attested short-form reading. |
| 1:18 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: i buried the king's victims secretly. |
| 1:19 | minor | minor | accuracy | GI / GII minor | The punctuation makes the hiding sound like part of the informer's report. The Greek shifts back to the narrator's response. |
| 1:20 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: nothing remained except my wife and son. |
| 1:21 | significant | significant | accuracy | other / GII substantial | The cardinal is fifty in B and forty in the long form. Neither supplies the additional five. |
| 1:22 | significant | significant | accuracy | GI / GII substantial | Peri emou marks the beneficiary of a petition. Requested me makes Tobit its object and obscures the cause of his return. |
| 2:1 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: my family was restored to me and I reclined at Pentecost. |
| 2:2 | minor | minor | archaism | GI / GII substantial | Opsa can cover prepared dishes generally. Meat now suggests specifically animal flesh. |
| 2:3 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: a strangled kinsman lay in the marketplace. |
| 2:4 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i rose without tasting the meal and moved the body indoors. |
| 2:5 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: i washed and ate in sorrow. |
| 2:6 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: amos foretold mourning in place of festivities. |
| 2:7 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: at sundown I dug and buried him. |
| 2:8 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: the neighbors mocked the man who had fled yet buried again. |
| 2:9 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: defiled, I slept outdoors with my face exposed. |
| 2:10 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: the doctors did not help and my relative supported me until I went to Elymais. |
| 2:11 | minor | minor | ambiguity silently resolved | GI / GII minor | The paid activity is clearer than the specific craft or workroom. The next verse establishes the wage arrangement. |
| 2:12 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: her employers added a young goat to her pay. |
| 2:13 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: return it if stolen, for stolen food is forbidden. |
| 2:14 | minor | minor | accuracy | GI / GII minor | The color verb describes his reaction directed toward Anna. Ashamed of her confidently assigns a particular motive. |
| 3:1 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i wept in grief and prayed in pain. |
| 3:2 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: your ways are mercy and truth. |
| 3:3 | minor | minor | archaism | GI / GII minor | The plural denotes acts done unknowingly. Ignorances can suggest gaps in Tobit's knowledge. |
| 3:4 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: our disobedience led to dispersal and reproach. |
| 3:5 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: your judgments are true because we broke your commands. |
| 3:6 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: take my spirit and do not turn away your face. |
| 3:7 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: her father's maids also reproached Sarah that day. |
| 3:8 | significant | significant | accuracy | GI / GII substantial | B's verb denotes benefit. A possible B correction resembles the GII naming verb, so borrowing from GII is uncertain. |
| 3:9 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: why beat us? May we see no children from you. |
| 3:10 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: she thought of her father's grief and disgrace. |
| 3:11 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: she prayed at the window and blessed God's name. |
| 3:12 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: i have directed my eyes and face toward you. |
| 3:13 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: release me from the earth and the taunts. |
| 3:14 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: you know my innocence regarding a man. |
| 3:15 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i am an only child without a near heir for marriage. |
| 3:16 | significant | significant | silent recension mixing | mixed / GII substantial | WEB-C has the great modifier of GI with the divine referent of GII. A critical GI translation should document the decision. |
| 3:17 | minor | minor | silent recension mixing | mixed / GII substantial | Moving the explicit angel name to this clause completes the shift begun in 3:16. |
| 4:1 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: tobit recalled the silver deposited at Rages. |
| 4:2 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: let me tell my son before I die. |
| 4:3 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: honor your mother and do not cause her pain. |
| 4:4 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: bury her with me in one tomb. |
| 4:5 | ok | ok |  | GI-A / GII minor | A and a B correction include sinning. Retain this attested short-form reading. |
| 4:6 | minor | minor | ambiguity silently resolved | GI / GII minor | The dative phrase can introduce the recipients in verse 7. WEB-C instead extends the promise of success. |
| 4:7 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: give alms and do not avert your face from a poor person. |
| 4:8 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: give in proportion even when you have little. |
| 4:9 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: you are storing treasure against need. |
| 4:10 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: alms rescue from death and darkness. |
| 4:11 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: giving alms is a good gift before the Most High. |
| 4:12 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: the ancestors married within their kin and received offspring. |
| 4:13 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: pride brings ruin and uselessness brings want. |
| 4:14 | minor | minor | archaism | GI / GII absent | Out of hand has shifted in everyday use. The time contrast is the point of parautika and aulisthēto. |
| 4:15 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: do to no one what you hate. |
| 4:16 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: share bread, clothes and surplus without grudging. |
| 4:17 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: pour out bread on the grave of the righteous. |
| 4:18 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: seek prudent advice and value useful counsel. |
| 4:19 | ok | ok |  | GI-A / GII substantial | A has the singular verb of willing. Retain this attested short-form reading. |
| 4:20 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i deposited ten talents with Gabael at Rages. |
| 4:21 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: you have much if you fear God and avoid sin. |
| 5:1 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: i will do all you charged me. |
| 5:2 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: how can I obtain the money without knowing him?. |
| 5:3 | minor | minor | archaism | GI / GII substantial | Cheirographon is the written instrument needed to collect the deposit. Handwriting can mean merely a person's script. |
| 5:4 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: he found Raphael, an angel. |
| 5:5 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: he did not know this and asked about the road to Rages. |
| 5:6 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: i have lodged with Gabael and know the road. |
| 5:7 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: wait while I tell my father. |
| 5:8 | minor | minor | accuracy | GI / GII minor | Chronizein concerns taking too much time. Don't wait can mean start at once and misses the request for a prompt return. |
| 5:9 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: they greeted each other. |
| 5:10 | ok | ok |  | GI-A / GII minor | A asks for family where B asks for homeland. Retain this attested short-form reading. |
| 5:11 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: are you seeking a clan or a hired companion?. |
| 5:12 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: i am Azarias son of the great Ananias. |
| 5:13 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i knew the brothers who brought firstlings and tithes with us. |
| 5:14 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: a drachma daily plus provisions like my son's?. |
| 5:15 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i will add to the pay if both return well. |
| 5:16 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: he blessed the journey and the boy's dog followed. |
| 5:17 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: is our child not the staff in our hand?. |
| 5:18 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: let money be refuse compared with our child. |
| 5:19 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: what the Lord gave for living suffices. |
| 5:20 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: you will see him return safely. |
| 5:21 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: a good angel will accompany him. |
| 5:22 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: she stopped weeping. |
| 6:1 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: they lodged by the Tigris in the evening. |
| 6:2 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: a fish sought to swallow the boy. |
| 6:3 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: he seized the fish and drew it ashore. |
| 6:4 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: keep the heart, liver and gall safe. |
| 6:5 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: they roasted the fish and approached Ecbatana. |
| 6:6 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: what are those organs for?. |
| 6:7 | minor | minor | silent recension mixing | mixed / GII substantial | The English closing clause makes the affliction flee as in GII. B describes the person's future freedom from disturbance. Dependence is plausible but cannot be proved from the metaphor alone. |
| 6:8 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: gall is for someone with white films on the eyes. |
| 6:9 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: as they neared Rhage. |
| 6:10 | ok | ok |  | GI-A / GII substantial | A supplies only-born. Retain this attested short-form reading. |
| 6:11 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: her inheritance falls to you alone of her family. |
| 6:12 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: we will celebrate the marriage on returning from Rages. |
| 6:13 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: all seven died in the bridal chamber. |
| 6:14 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: i am an only son and fear leaving my parents without burial. |
| 6:15 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: remember your father's instruction to marry among your kin. |
| 6:16 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: on entering the chamber use the heart and liver on incense embers. |
| 6:17 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: the demon will flee and the couple should pray together. |
| 7:1 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: sarah met the travelers and led them in. |
| 7:2 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: the youth resembles my cousin Tobit. |
| 7:3 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: we are Naphtalite captives from Nineveh. |
| 7:4 | ok | ok |  | GI-A / GII substantial | A supplies the reply and question missing in B. Retain this attested short-form reading. |
| 7:5 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: he lives and is well; he is my father. |
| 7:6 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: raguel sprang up, kissed him and wept. |
| 7:7 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: he blessed the son and mourned Tobit's lost sight. |
| 7:8 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: the women wept and the guests were welcomed with a ram. |
| 7:9 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: he conveyed the matter to Raguel. |
| 7:10 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: it falls to you to take my child. |
| 7:11 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: tobias refuses food until they settle the agreement. |
| 7:12 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: take her according to the ruling as her kinsman. |
| 7:13 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: he gave Sarah by the hand under Moses' law. |
| 7:14 | ok | ok |  | GI-A / GII substantial | A makes the sealing singular. Retain this attested short-form reading. |
| 7:15 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: they began to eat. |
| 7:16 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: prepare the other room and bring her there. |
| 7:17 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: edna wept and received her daughter's tears. |
| 7:18 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: may heaven's Lord grant favor in exchange for this sorrow. |
| 8:1 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: after supper they brought Tobias to her. |
| 8:2 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: he remembered Raphael's instructions and made smoke. |
| 8:3 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: the demon fled to upper Egypt and the angel bound it. |
| 8:4 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: they rose to pray for mercy. |
| 8:5 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: may the heavens and all creation bless you. |
| 8:6 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: eve was given to Adam as helper and support. |
| 8:7 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i take her in sincerity and ask to grow old with her. |
| 8:8 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: she joined his amen and both slept. |
| 8:9 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: raguel went and dug a grave. |
| 8:10 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: for fear this one too might die. |
| 8:11 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: raguel returned to his house. |
| 8:12 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: send a maid to see whether he lives. |
| 8:13 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: she found both asleep. |
| 8:14 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: she reported that he lived. |
| 8:15 | ok | ok |  | GI-A / GII substantial | A and corrected B supply pure and holy. Retain this attested short-form reading. |
| 8:16 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: what I feared did not happen. |
| 8:17 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: show mercy to two only children and complete their lives in health. |
| 8:18 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: he ordered the servants to fill the grave. |
| 8:19 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: he held a fourteen-day wedding. |
| 8:20 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: he made him swear to stay the full fourteen days. |
| 8:21 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: take half now and the rest after our deaths. |
| 9:1 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: tobias called Raphael. |
| 9:2 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: take a servant and two camels and bring Gabael to the wedding. |
| 9:3 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: raguel has sworn I may not leave. |
| 9:4 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: my father counts the days and delay will grieve him. |
| 9:5 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: the bond was exchanged for sealed bags. |
| 9:6 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: they came together and Tobias blessed his wife. |
| 10:1 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: his father counted each day of the journey. |
| 10:2 | minor | minor | accuracy | GII / GII substantial | WEB-C selects the long-form explanation for the delay. Its existing note does disclose the other sense, though without naming the forms. |
| 10:3 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: he grieved greatly. |
| 10:4 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: his mother concluded that delay meant death. |
| 10:5 | minor | minor | accuracy | GI / GII minor | Swete punctuates the words as a question. WEB-C supplies nothing as the scope of her indifference. |
| 10:6 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: be quiet and do not fret; he is well. |
| 10:7 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: she watched the road by day and wept by night; Tobias asked to leave. |
| 10:8 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: stay and I will send news to your father. |
| 10:9 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: send me to my father. |
| 10:10 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: raguel gave Sarah and half his property. |
| 10:11 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: the God of heaven will prosper you before my death. |
| 10:12 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: honor your new parents; Edna entrusted Sarah to Tobias. |
| 11:1 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: he blessed God and his in-laws on leaving. |
| 11:2 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: you know how you left your father. |
| 11:3 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: let us run ahead and prepare the house. |
| 11:4 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: take the gall; the dog followed them. |
| 11:5 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: anna watched the road for her child. |
| 11:6 | ok | ok |  | GI-A / GII minor | A reads your son. Retain this attested short-form reading. |
| 11:7 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i know your father will open his eyes. |
| 11:8 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: he will rub his eyes and shed the white films. |
| 11:9 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: anna embraced her son and both wept. |
| 11:10 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: tobit stumbled toward the door. |
| 11:11 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: his son supported him and applied the gall. |
| 11:12 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: his eyes stung and he rubbed them. |
| 11:13 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: the films peeled from the eye corners and he embraced his son. |
| 11:14 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: blessed be God, his name and his holy angels. |
| 11:15 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: you afflicted me and showed mercy; now I see my son. |
| 11:16 | ok | ok |  | GI-A / GII minor | A and corrected B give the father’s name. Retain this attested short-form reading. |
| 11:17 | ok | ok |  | GI-A / GII substantial | A gives plural witnesses and singular beneficiary. Retain this attested short-form reading. |
| 11:18 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: achiacharus and his relative Nasbas arrived. |
| 11:19 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: seven days of wedding rejoicing followed. |
| 12:1 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: see to the man's wages and add something. |
| 12:2 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: giving half will not harm me. |
| 12:3 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: he brought me safely back, healed you both and fetched the money. |
| 12:4 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: the elder said he deserved it. |
| 12:5 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: take half of what you brought. |
| 12:6 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: praise God openly for his works among you. |
| 12:7 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: keep royal secrets but disclose God's deeds. |
| 12:8 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: prayer with fasting, charity and righteousness is good. |
| 12:9 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: alms cleanse sin and deliver from death. |
| 12:10 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: sinners act as enemies of their own lives. |
| 12:11 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i shall hide nothing from you. |
| 12:12 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i presented the memorial of your joint prayer. |
| 12:13 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: i was with you when you left dinner to bury the dead. |
| 12:14 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: god sent me to heal you and Sarah. |
| 12:15 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: i am one of seven who present the holy ones' prayers. |
| 12:16 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: both fell face down in fear. |
| 12:17 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: peace will be yours; bless God forever. |
| 12:18 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i came through God's will. |
| 12:19 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: you saw a vision and I did not eat or drink. |
| 12:20 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: i ascend to my sender; record what happened. |
| 12:21 | ok | ok |  | GI / GII same | The English preserves the clause’s central sense: they rose and could no longer see him. |
| 12:22 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: they acknowledged the wonders and the angel's appearance. |
| 13:1 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: tobit wrote a prayer of joy blessing God's kingdom. |
| 13:2 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: he brings down to Hades and raises up. |
| 13:3 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: give thanks among the nations where he dispersed us. |
| 13:4 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: show his greatness among the living. |
| 13:5 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: he chastises and regathers us. |
| 13:6 | ok | ok |  | GI-A / GII substantial | A has mouth in place of body. Retain this attested short-form reading. |
| 13:7 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: my soul exalts heaven's king. |
| 13:8 | ok | ok |  | GI / GII absent | The English preserves the clause’s central sense: let all acknowledge him in Jerusalem. |
| 13:9 | ok | ok |  | GI-A / GII absent | A has the adjective holy in place of the genitive. Retain this attested short-form reading. |
| 13:10 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: may the tent be rebuilt and the afflicted loved there. |
| 13:11 | ok | ok |  | GI-A / GII substantial | A adds praise. Retain this attested short-form reading. |
| 13:12 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: blessed are those who love you forever. |
| 13:13 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: rejoice that the righteous ones' children gather. |
| 13:14 | ok | ok |  | GI-A / GII minor | A makes the final verb plural. Retain this attested short-form reading. |
| 13:15 | ok | ok |  | GI-A / GII minor | A has a third-person imperative and attaches my soul here. Retain this attested short-form reading. |
| 13:16 | minor | minor | accuracy | GI / GII substantial | WEB-C's punctuation assigns gold to the walls as well. The precious stone belongs with the walls in this sequence. |
| 13:17 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: streets paved with beryl and stones from Ophir. |
| 13:18 | minor | minor | accuracy | GI-A / GII substantial | B has an accusative after exalted, with no explicit second-person object. The A preposition facilitates the temporal reading. |
| 14:1 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: tobit ceased giving thanks. |
| 14:2 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: sight lost at fifty-eight was restored after eight years. |
| 14:3 | ok | ok |  | GI-A / GII minor | A supports the number six. Retain this attested short-form reading. |
| 14:4 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: jonah foretold Nineveh's fall, and the sanctuary will burn. |
| 14:5 | ok | ok |  | GI-A / GII minor | A and corrected B expand the duration. Retain this attested short-form reading. |
| 14:6 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: the nations turn to fear God and bury their idols. |
| 14:7 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: the Lord exalts his people and the nations bless him. |
| 14:8 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: leave Nineveh, for Jonah's word stands. |
| 14:9 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: keep the law and practice mercy. |
| 14:10 | ok | ok |  | GI-A / GII substantial | A supplies Aman and the passive rescue. Retain this attested short-form reading. |
| 14:11 | ok | ok |  | GI / GII substantial | The English preserves the clause’s central sense: tobit died at one hundred fifty-eight after praising charity. |
| 14:12 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: anna was buried with him and Tobias moved to Raguel. |
| 14:13 | ok | ok |  | GI / GII minor | The English preserves the clause’s central sense: he buried his in-laws and inherited both estates. |
| 14:14 | ok | ok |  | GI-A / GII substantial | A adds twenty to 107. Retain this attested short-form reading. |
| 14:15 | minor | minor | omission | GI / GII substantial | The aligned GI ends with an acclamation omitted from WEB-C. |
