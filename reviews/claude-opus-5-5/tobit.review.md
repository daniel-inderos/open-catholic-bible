# Tobit — verse-by-verse review of the WEB Catholic Edition against the Greek

*AI-assisted pass (Claude Opus 5.5), 2026-12-02 — requires human review*

> **Status: draft.** This is an AI-assisted first pass intended to be checked by human reviewers. Every flag cites the Greek and records whether an independent scholarly source (NETS) supports it. Nothing here has been applied to the text.

## Method

Each verse of WEB-C Tobit was compared against the Greek form it translates: GI, the short text, read in Swete's edition of Codex Vaticanus (B) together with Swete's apparatus for the B corrector and Alexandrinus (A). GI is judged as a family: where WEB-C follows an A or B-corrector reading, the verse is marked recension GI-A and is not counted as an error. Where WEB-C's wording comes from GII (Codex Sinaiticus, Swete's lower text) or from no printed Greek text, that is recorded as mixed/other and flagged when no footnote discloses it. Verdicts: ok = faithful; minor = defensible but improvable (nuance, archaism, consistency, undisclosed reading choice); significant = the English conveys a different meaning from GI. Each verse also records how far GII differs. Every flag was then cross-checked against the NETS translation of Tobit (A. A. Di Lella), which translates both GI and GII; NETS is cited by verse and paraphrased only. This review was written blind: no other model's Tobit or Ruth review files were read before it was committed.

- **English:** World English Bible, Catholic Edition (`eng-web-c`, public domain), a modernization of the Revised Version 1895 Apocrypha (also shown per verse).
- **Greek judged against:** GI (short text) — Swete's Codex Vaticanus text, with Swete's apparatus (Alexandrinus etc.). The long text (GII, Codex Sinaiticus) is shown for comparison.
- **Cross-check:** A New English Translation of the Septuagint (NETS), Tobit, tr. Alexander A. Di Lella (https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf). Cited/paraphrased, not reproduced.
- **Machine-readable output:** [`tobit.review.json`](tobit.review.json) (one record per verse). Source of judgments: [`tobit.annotations.json`](tobit.annotations.json).

## Summary

| Verdict | Initial (AI pass) | After cross-check |
|---|---:|---:|
| ok | 223 | 223 |
| minor | 20 | 20 |
| significant | 1 | 1 |
| **total** | **244** | **244** |

| Cross-check result (flagged verses) | Count |
|---|---:|
| supported | 21 |
| partially supported | 0 |
| not supported | 0 |
| not addressed | 0 |

| Issue type (flagged verses; a verse can have several) | Count |
|---|---:|
| accuracy | 15 |
| silent recension mixing | 5 |
| archaism | 5 |
| ambiguity silently resolved | 2 |
| consistency | 1 |

| Recension: WEB-C wording follows | Verses |   | GII (Sinaiticus) differs | Verses |
|---|---:|---|---|---:|
| GI | 205 |   | same | 9 |
| GI-A | 32 |   | minor | 120 |
| GII | 0 |   | substantial | 98 |
| mixed | 5 |   | absent | 17 |
| other | 2 |   |  |  |

### Where WEB-C does not simply follow Vaticanus (GI)

- **1:7** (GI-A): WEB-C 1:7 = second half of Swete 1:7. GII lists wine, grain, oil, pomegranates, figs and a second tithe converted to silver.
- **1:15** (GI-A): B reads Achēreil; A and GII read Sennacherib.
- **1:17** (GI-A): B and GII read "behind"; A "on". Footnoted.
- **1:18** (GI-A): Name as in A (Sennacherib); GII adds the divine judgment for his blasphemies.
- **1:20** (GI-A): B reads "Tobit" for the son; A has Tobias.
- **1:21** (other): B: 50 days; ℵ: 40 days; WEB-C: 55, from the KJV/RV textual tradition (minuscule/Latin-influenced). Silent departure from GI.
- **3:6** (GI-A): B: "to die than to live" without mallon; A adds mallon ("rather"). GII also has mallon.
- **3:8** (mixed): WEB-C revised the RV here toward GII's "you were not named after any of them" (ℵ, Bᵃ?), against B's "had no benefit" — a silent switch introduced by WEB-C itself.
- **3:14** (GI-A): B* has kai; the B corrector and A omit it. GII: "pure from all uncleanness with a man".
- **3:16** (mixed): B: "glory of the great Raphael"; A: "the Lord heard"; GII: "glory of God", with Raphael named as the one sent. WEB-C (inherited from RV) mixes GI and GII silently.
- **3:17** (mixed): Explicit "Raphael" as subject comes from GII (GI has "and he was sent", after naming Raphael in 3:16). GII adds "that he might see the light of God" and "release" instead of "bind".
- **4:5** (GI-A): B lacks "to sin and"; the B-corrector margin and A add hamartanein kai. GII: "to sin and to transgress his commandments".
- **5:10** (GI-A): Versification: = Swete 5:11.
- **5:13** (GI-A): Versification: = Swete 5:14. GII differs in detail (Nathan, Semelias).
- **6:7** (mixed): Versification: = Swete 6:8. WEB-C changed RV toward GII's "every affliction (apantēma) will flee from him".
- **6:10** (GI-A): Versification: = Swete 6:11 + start of 6:12. GII is much fuller (Tobias the nearest heir; Sarah "sensible, brave and very beautiful").
- **7:1** (GI-A): GII: Raguel is found sitting at the courtyard door and greets them first; WEB-C follows GI's "Sarah met them".
- **7:4** (GI-A): B lacks the exchange; A has it (as does GII). A legitimate GI reading.
- **7:11** (mixed): WEB-C changed RV ("seven men") toward GII ("seven men of our kinsmen").
- **8:15** (GI-A): B lacks "pure and holy"; A has it. GII is shorter.
- **10:2** (other): The text "detained" matches GII's kateschethē ekei; the footnote gives GI's "put to shame". Documented, so not silent mixing.
- **10:9** (GI-A): B* lacks "No"; Bab and A add ouchi. GII: Mēdamōs ("By no means").
- **11:6** (GI-A): B: "my son"; A and GII: "your son".
- **11:7** (GI-A): B lacks "Tobias"; A adds it. GII is a narrative aside ("Raphael said to Tobias before he came near").
- **11:16** (GI-A): B* "Tobias"; Bab/A "Tobit". GII: people marvel that he walks unaided.
- **11:17** (GI-A): GII expands the blessing and says the joy was "among all the Jews in Nineveh".
- **12:18** (GI-A): B has no verb; A adds ēlthon.
- **12:21** (GI-A): B: "did not see him"; A adds eti ("no more"). GII: "could no longer see him".
- **12:22** (GI-A): B: "his great and wonderful works"; A: "of God". GII: "angel of God".
- **13:6** (GI-A): B: "with your whole body"; A, GII: "mouth". Sinaiticus breaks off after "the King of the ages".
- **13:9** (GI-A): Sinaiticus lacuna. B: "city of the Holy One"; A: "holy city".
- **13:11** (GI-A): B: "generations of generations will give you joy"; A adds "will praise you". GII adds "a bright light will shine to all the ends of the earth".
- **13:14** (GI-A): Verse boundary: Swete's B text ends 13:14 with "and my soul will be glad forever"; A reads the plural and joins "my soul" to 13:15 (as Rahlfs, Hanhart and NETS do).
- **13:15** (GI-A): B: eulogei ("bless!", addressed to the soul); A: eulogeitō ("let ... bless"). GII: "my soul blesses the Lord".
- **13:18** (GI-A): B: hypsōsen pantas tous aiōnas; A adds eis. GII: "Blessed be the God of Israel".
- **14:3** (GI-A): B: "his son and his (son's) sons". GII: "when he was dying ...".
- **14:5** (GI-A): B text lacks "for all generations of the age"; Bab(mg) and A add it.
- **14:10** (GI-A): B: "Adam"; A: "Aman"; GII: "Nadab". GII also adds the warning about Nineveh's injustice.
- **14:14** (GI-A): B: 107; A: 127; GII: 117.

## Book-wide issues

These recur across many verses and are better decided once, as a translation-policy question, than verse by verse. Verses affected only by these are marked *ok*.

### G1. Proper names in traditional (RV/KJV) or Hebraized forms  
*consistency* · verses: 1:2, 1:14, 9:2, 11:18, 13:17, 14:10

WEB-C keeps the RV's spellings (Achiacharus, Aman, Gabael, Rages, Kedesh Naphtali, Ophir for Soupheir) and its identifications of GI place names. They are defensible, but the book needs one naming policy (Greek form vs. Hebrew equivalent, e.g. Ahikar, Ecbatana/Rages) applied throughout, with footnotes where GI's name is an obvious slip.

### G2. eleēmosynē rendered "alms" / "alms deeds"  
*archaism* · verses: 1:3, 1:16, 2:14, 4:7, 4:8, 4:10, 4:11, 4:16, 12:8, 12:9, 14:2, 14:10

Eleēmosynē is Tobit's key word (almsgiving, acts of mercy). "Alms" is still current Catholic usage, but "alms deeds" is archaic; "almsgiving" or "acts of charity" fits better. Decide once, book-wide.

### G3. ek dexiōn "on the right hand" = to the south  
*archaism* · verses: 1:2

A Semitic orientation idiom (facing east, the right hand is south). Literal "on the right hand of" is defensible but opaque; a footnote or "south of" would help.

### G4. patēr / pateres = ancestor(s)  
*consistency* · verses: 1:4, 1:5, 3:3, 4:12, 4:13

"My father" for Naphtali (1:4-5), "our fathers" (4:12) and similar mean ancestors. WEB-C keeps "father(s)"; modern Catholic usage would say "ancestor(s)" where the sense is genealogical.

### G5. "meat" in the old sense "food"  
*archaism* · verses: 2:2, 7:8

At 2:2 and 7:8 "meat" renders opsa / food in general (RV). Today it suggests flesh only; "food" or "dishes" is clearer.

### G6. idou rendered "Behold"  
*archaism* · verses: 2:2, 2:8, 2:14, 5:8, 7:13, 10:12, 11:6, 11:15

As in Ruth, WEB-C keeps "Behold" (2:2, 2:8, 2:14, 5:8, 7:13, 10:12, 11:6, 11:15, 14:3). Decide once, book-wide ("look", "see", or omit).

### G7. daimonion rendered "evil spirit" and "demon"  
*consistency* · verses: 3:8, 3:17, 6:7, 6:14, 6:15, 6:17, 8:3

Asmodaeus is to daimonion to ponēron "the evil demon". WEB-C says "evil spirit" at 3:8 and 3:17 but "demon" at 6:14-17 and 8:3, and at 6:7 lists both for daimonion ē pneuma ponēron. Use "demon" for daimonion and "evil spirit" for pneuma ponēron.

### G8. adelphos / adelphē for kin and spouse ("brother", "sister")  
*consistency* · verses: 5:6, 5:10, 5:12, 5:13, 5:20, 6:10, 7:3, 7:4, 7:12, 7:16, 8:4, 8:7, 9:2, 10:12, 11:2, 11:17

Tobit uses adelphos for any fellow Israelite or kinsman and adelphē for a wife ("my sister", 5:20, 7:16, 8:4, 8:7). WEB-C keeps the literal terms, sometimes switching to "kindred" (11:17, 14:4, 14:7). Literal is defensible (it carries the endogamy theme), but a policy and a first-occurrence footnote are needed.

## Flagged verses

### Tobit 1:6 — MINOR

*Issue:* accuracy · *confidence:* medium

- **WEB-C:** I alone went often to Jerusalem at the feasts, as it has been ordained to all Israel by an everlasting decree, having the first fruits and the tenths of my increase, and that which was first shorn; and I gave them at the altar to the priests the sons of Aaron.
  - *Versification:* WEB-C 1:6 = GI 1:6 + GI 1:7 (first part) (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 1:6, 1:7):** κἀγὼ μόνος ἐπορευόμην πλεονάκις ἐν Ἰεροσολύμοις ταῖς ἑορταῖς, καθὼς γέγραπται παντὶ τῷ Ἰσραὴλ ἐν προστάγματι αἰωνίῳ, τὰς ἀπαρχὰς καὶ τὰς δεκάτας τῶν γενημάτων καὶ τὰς προκουρίας ἔχων· καὶ ἐδίδουν αὐτὰς τοῖς ἱερεῦσιν τοῖς υἱοῖς Ἀαρὼν πρὸς τὸ θυσιαστήριον τῶν γενημάτων·
  - Swete apparatus 1:6: `καγω] και εγω A | εν Ιεροσολυμοις B* ᵛⁱᵈ] εις Ιεροσολυμα BᵃᵇA | ταις εορτ.] pr εν BᵃᵇA (om B*ᵛⁱᵈ) | τας προκουριας] post τας seq ras in B ; π B?ᵐᵍ sin sinistr τ. πρωτοκυριας A`
  - Swete apparatus 1:7: `αυτας] αυτα A | Αρων A | θυσιαστηριον] + παντων των γενηματων ℵc.a ᵐᵍ | των γεν.] των των γεν, B* παντων των γεν. BᵃᵇA | του σοτου και του οινου ℵc.a | ελαιων ℵ* ελαιου ℵc.a | και 6⁰] + των κυκων κ ℵc.a ᵐᵍᵍ | κροδρυων ℵ* (ακρ. ℵc.a) | om εις A`
- **GII (Sinaiticus 1:6, 1:7):** κἀγὼ μονώτατος ἐπορευόμην πολλάκις εἰς Ἰεροσόλυμα ἐν ταῖς ἑορταῖς, καθὼς γέγραπται ἐν παντὶ Ἰσραὴλ ἐν προστάγματι αἰωνίῳ. τὰς ἀπαρχὰς καὶ τὰ πρωτογενήματα καὶ τὰς δεκάτας τῶν κτηνῶν καὶ τὰς πρωτοκουρὰς τῶν προβάτων ἔχων ἀπέτρεχον εἰς Ἰεροσόλυμα· καὶ ἐδίδουν αὐτὰ τοῖς ἱερεῦσιν τοῖς υἱοῖς Ἀαρὼν πρὸς τὸ θυσιαστήριον, καὶ τὴν δεκάτην τοῦ οἴνου καὶ τοῦ σίτου καὶ ἐλαιῶν καὶ ῥοῶν καὶ τῶν λοιπῶν ἀκροδρύων τοῖς υἱοῖς Λευεὶ τοῖς θεράπουσιν ἐν Ἰερουσαλήμ. καὶ τὴν δεκάτην τὴν δευτέραν ἀπεδεκάτιζον ἀργυρίῳ τῶν ἓξ ἐτῶν, καὶ ἐπορευόμην καὶ ἐδαπάνων αὐτὰ ἐν Ἰερουσαλὴμ καθ᾽ ἕκαστον ἐνιαυτόν·
- **Greek, literally:** And I alone went often to Jerusalem for the feasts, as it is written for all Israel in an everlasting decree, having the first fruits and the tithes of the produce and the first shearings; and I gave them to the priests, the sons of Aaron, at the altar.
- **Suggested:** I alone went often to Jerusalem for the feasts, as it is written for all Israel in an everlasting decree, bringing the first fruits and the tithes of the produce and the first shearings; and I gave them to the priests, the sons of Aaron, at the altar.
- **Why:** Gegraptai is "it is written" (a pointer to the Torah); WEB-C/RV "it has been ordained" loses the appeal to Scripture.
- **Recension:** WEB-C follows GI; GII differs: substantial. Versification: the last clause is Swete/Rahlfs 1:7. GII expands the list of offerings.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 1.6 renders the verb as "as it is written for all Israel".

### Tobit 1:21 — MINOR

*Issue:* silent recension mixing, accuracy · *confidence:* medium

- **WEB-C:** No more than fifty five days passed before two of his sons killed him, and they fled into the mountains of Ararat. And Sarchedonus his son reigned in his place; and he appointed Achiacharus my brother Anael’s son over all the accounts of his kingdom, and over all his affairs.
- **Greek (GI 1:21):** καὶ οὐ διῆλθον ἡμέραι πεντήκοντα ἕως οὗ ἀπέκτειναν αὐτὸν οἱ δύο υἱοὶ αὐτοῦ, καὶ ἔφυγον εἰς τὰ ὄρη Ἀραράθ· καὶ ἐβασίλευσεν Σαχερδονὸς ὁ υἱὸς αὐτοῦ ἀντ᾽ αὐτοῦ, καὶ ἔταξεν Ἀχιάχαρον τὸν Ἁναὴλ υἱὸν τοῦ ἀδελφοῦ μου ἐπὶ πᾶσαν τὴν ἐκλογιστείαν τῆς βασιλείας αὐτοῦ καὶ ἐπὶ πᾶσαν τὴν διοίκησιν.
  - Swete apparatus 1:21: `τεσσερακοντα] ν΄ ℵc.a mg | εφυγεν ℵ* (-γον ℵc.a) Αραρατ A | Σαχερδαν A | Αχειαχαρον ℵc.a | υιον] pr τον A | εκλογιστιαν A`
- **GII (Sinaiticus 1:21):** καὶ οὐ διῆλθον ἡμέραι τεσσεράκοντα ἕως οὗ ἀπέκτειναν αὐτὸν οἱ δύο υἱοὶ αὐτοῦ, καὶ ἔφυγον εἰς τὰ ὄρη Ἀραράτ· καὶ ἐβασίλευσεν Σαχερδονὸς υἱὸς αὐτοῦ μετ᾽ αὐτόν, καὶ ἔταξεν Ἀχείχαρον τὸν Ἁναὴλ τὸν τοῦ ἀδελφοῦ μου υἱὸν ἐπὶ πᾶσαν τὴν ἐκλογιστίαν τῆς βασιλείας αὐτοῦ, καὶ αὐτὸς εἶχεν τὴν ἐξουσίαν ἐπὶ πᾶσαν τὴν διοίκησιν.
- **Greek, literally:** And not fifty days passed before his two sons killed him, and they fled into the mountains of Ararat; and Sacherdonus his son reigned in his place, and he appointed Achiacharus, the son of Anael my brother, over all the accounts of his kingdom and over all the administration.
- **Suggested:** But fifty days had not passed before his two sons killed him and fled to the mountains of Ararat. Then his son Sarchedonus became king in his place, and he appointed Achiacharus, the son of my brother Anael, over all the accounts of his kingdom and over the whole administration.
- **Why:** GI (Vaticanus, as also NETS/Hanhart's GI) reads "fifty days"; Sinaiticus reads forty. WEB-C's "fifty five" (from RV "five and fifty", inherited from the KJV tradition) has no support in either printed Greek form and is not footnoted.
- **Recension:** WEB-C follows other; GII differs: minor. B: 50 days; ℵ: 40 days; WEB-C: 55, from the KJV/RV textual tradition (minuscule/Latin-influenced). Silent departure from GI.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 1.21 has "fifty days"; GII "forty".

### Tobit 1:22 — MINOR

*Issue:* accuracy · *confidence:* medium

- **WEB-C:** Achiacharus requested me, and I came to Nineveh. Now Achiacharus was cupbearer, keeper of the signet, steward, and overseer of the accounts. Sarchedonus appointed him next to himself, but he was my brother’s son.
- **Greek (GI 1:22):** καὶ ἠξίωσεν Ἀχιάχαρος περὶ ἐμοῦ, καὶ ἦλθον εἰς Νινευή. Ἀχιάχαρος δὲ ἦν ὁ οἰνοχόος καὶ ἐπὶ τοῦ δακτυλίου καὶ διοικητὴς καὶ ἐκλογιστής, καὶ κατέστησεν αὐτὸν ὁ Σαχερδονός, υἱὸς ἐκ δευτέρας· ἦν δὲ ἐξάδελφός μου.
  - Swete apparatus 1:22: `οινοχοος] οινοδοχος A | βασιλεως] βασιλεα ℵc.a | Σαχερδονοσος A ο Σαχ. ℵc.a (om ο ℵ*) | ην] η ℵ*`
- **GII (Sinaiticus 1:22):** τότε ἠξίωσεν Ἀχείχαρος περὶ ἐμοῦ, καὶ κατῆλθον εἰς τὴν Νινευή. Ἀχείχαρος γὰρ ἦν ὁ ἀρχιοινοχόος καὶ ἐπὶ τοῦ δακτυλίου καὶ διοικητὴς καὶ ἐκλογιστὴς ἐπὶ Σενναχηρεὶμ βασιλέως Ἀσσυρίων, καὶ κατέστησεν αὐτὸν Σαχερδονὸς ἐκ δευτέρας. ἦν δὲ ἐξάδελφός μου καὶ ἐκ τῆς συγγενίας μου.
- **Greek, literally:** And Achiacharus interceded for me, and I came to Nineveh. Now Achiacharus was cupbearer and keeper of the signet and steward and accountant, and Sarchedonus appointed him second (to himself); and he was my nephew.
- **Suggested:** Achiacharus interceded for me, and I returned to Nineveh. Now Achiacharus was chief cupbearer, keeper of the signet, steward, and overseer of the accounts; Sarchedonus had made him second to himself. He was my nephew.
- **Why:** "But he was my brother's son" turns the connective de ("now") into a contrast that the Greek does not make; exadelphos is "nephew/cousin", and the clause simply explains why Achiacharus helped Tobit.
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 1.22 ends simply "Now he was my nephew."

### Tobit 2:11 — MINOR

*Issue:* accuracy · *confidence:* medium

- **WEB-C:** My wife Anna wove cloth in the women’s chambers,
- **Greek (GI 2:11):** Καὶ ἡ γυνή μου Ἅννα ἠριθεύετο ἐν τοῖς γυναικείοις·
  - Swete apparatus 2:11: `γυναικιοις A`
- **GII (Sinaiticus 2:11):** Καὶ ἐν τῷ χρόνῳ ἐκείνῳ Ἅννα ἡ γυνή μου ἠριθεύετο ἐν τοῖς ἔργοις τοῖς γυναικίοις·
- **Greek, literally:** And my wife Anna worked for hire at women's work.
- **Suggested:** My wife Anna earned money doing women's work, such as weaving,
- **Why:** Ērithueto en tois gynaikeiois means she worked for wages at "women's work" (GII: "women's works"), not "in the women's chambers"; the hired status matters for the next verses (she is paid wages and a bonus).
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 2.11: she "earned money in women's things"; GII "in women's works".

### Tobit 2:14 — MINOR

*Issue:* accuracy, ambiguity silently resolved · *confidence:* medium · *see also:* G2, G6

- **WEB-C:** But she said, “It has been given to me for a gift more than the wages.” I didn’t believe her, and I asked her to return it to the owners; and I was ashamed of her. But she answered and said to me, “Where are your alms and your righteous deeds? Behold, you and all your works are known.”
- **Greek (GI 2:14):** ἡ δὲ εἶπεν Δῶρον δέδοταί μοι ἐπὶ τῷ μισθῷ. καὶ οὐκ ἐπίστευον αὐτῇ, καὶ ἔλεγον ἀποδιδόναι αὐτὸ τοῖς κυρίοις, καὶ ἠρυθρίων πρὸς αὐτήν· ἡ δὲ ἀποκριθεῖσα εἶπέν μοι Ποῦ εἰσιν αἱ ἐλεημοσύναι σου καὶ αἱ δικαιοσύναι σου; ἰδοὺ γνωστὰ πάντα μετὰ σοῦ.
  - Swete apparatus 2:14: `ιδε ℵ*] ιδου ℵc.a`
- **GII (Sinaiticus 2:14):** καὶ λέγει μοι αὐτή Δόσει δέδοταί μοι ἐπὶ τῷ μισθῷ. καὶ οὐκ ἐπίστευον αὐτῇ, καὶ ἔλεγον ἀποδοῦναι τοῖς κυρίοις, καὶ προσηρυθρίων χάριν τούτου πρὸς αὐτήν. εἶτα ἀποκριθεῖσα λέγει μοι Καὶ ποῦ εἰσιν αἱ ἐλεημοσύναι σου; ποῦ εἰσιν αἱ δικαιοσύναι σου; ἴδε ταῦτα μετὰ σοῦ γνωστά ἐστιν.
- **Greek, literally:** But she said, "It was given to me as a gift in addition to the wages." And I did not believe her, and I told her to give it back to the owners, and I flushed (with anger) at her. But she answered and said to me, "Where are your alms and your righteous deeds? Look, all things are known about you!"
- **Suggested:** But she said, "It was given to me as a gift, in addition to my wages." I did not believe her, and told her to return it to the owners, and I was angry with her. Then she answered me, "Where are your acts of charity? Where are your righteous deeds? See, everything about you is known!"
- **Why:** Ērythriōn pros autēn is "I reddened (in anger) at her", not "I was ashamed of her"; and epi tō misthō is "in addition to the wages", which "more than the wages" blurs. The footnote already gives the literal "all things are known with you".
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 2.14: "a gift in addition to the wages" and "I blushed in anger against her".

### Tobit 3:3 — MINOR

*Issue:* archaism · *confidence:* medium · *see also:* G4

- **WEB-C:** Remember me, and look at me. Don’t take vengeance on me for my sins and my ignorances, and the sins of my fathers who sinned before you.
- **Greek (GI 3:3):** μνήσθητί μου καὶ ἐπίβλεψον ἐπ᾽ ἐμέ· μὴ ἐκδικῇς ταῖς ἁμαρτίαις μου καὶ τοῖς ἀγνοήμασίν μου καὶ τῶν πατέρων μου, ἃ ἥμαρτον ἐνώπιόν σου.
  - Swete apparatus 3:3: `μη] + με A | εκδικησης A | α] οι ℵc.aA`
- **GII (Sinaiticus 3:3):** καὶ νῦν σύ, Κύριε, μνήσθητί μου καὶ ἐπίβλεψον, καὶ μή με ἐκδικήσῃς ταῖς ἁμαρτίαις μου καὶ ἐν τοῖς ἀγνοήμασίν μου καὶ τῶν πατέρων μου. ἥμαρτον ἐναντίον σου
- **Greek, literally:** Remember me and look upon me; do not punish me for my sins and my unwitting offences, and those of my fathers, which they committed before you.
- **Suggested:** Remember me and look on me. Do not punish me for my sins and my unwitting offenses, or for those of my ancestors, who sinned against you.
- **Why:** "Ignorances" (agnoēmata) is obsolete English for sins committed unknowingly; a modern reader will not recognize it as a category of sin.
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 3.3: "my unwitting offenses".

### Tobit 3:8 — MINOR

*Issue:* silent recension mixing, accuracy · *confidence:* medium · *see also:* G7

- **WEB-C:** because that she had been given to seven husbands, and Asmodaeus the evil spirit killed them, before they had lain with her. And they said to her, “Do you not know that you strangle your husbands? You have had already seven husbands, and you haven’t borne the name of any one of them.
- **Greek (GI 3:8):** ὅτι ἦν δεδομένη ἀνδράσιν ἑπτά, καὶ Ἀσμόδαυς τὸ πονηρὸν δαιμόνιον ἀπέκτεινεν αὐτοὺς πρὶν ἢ γενέσθαι αὐτοὺς μετ᾽ αὐτῆς ὡς ἐν γυναιξίν· καὶ εἶπαν αὐτῇ Οὐ συνίεις ἀποπνίγουσά σου τοὺς ἄνδρας; ἤδη ἑπτὰ ἔσχες, καὶ ἑνὸς αὐτῶν οὐκ ὠνάσθης.
  - Swete apparatus 3:8: `Ασμοδεος | Ασμοδαιος A | ειπαν] ειπεν A | ωνασθης] ωνομασθης Bᵃ? b)`
- **GII (Sinaiticus 3:8):** διότι ἦν ἐκδεδομένη ἀνδράσιν ἑπτά, καὶ Ἀσμοδαῖος τὸ δαιμόνιον τὸ πονηρὸν ἀπέκτεννεν αὐτοὺς πρὶν ἢ γενέσθαι αὐτοὺς μετ᾽ αὐτῆς, καθάπερ ἀποδεδιγμένον ἐστὶν ταῖς γυναιξίν. καὶ εἶπεν αὐτῇ ἡ παιδίσκη Σὺ εἶ ἡ ἀποκτέννουσα τοὺς ἄνδρας σου· ἰδοὺ ἤδη ἀπεκδέδοσαι ἑπτὰ ἀνδράσιν, καὶ ἑνὸς αὐτῶν οὐκ ὠνομάσθης.
- **Greek, literally:** because she had been given to seven husbands, and Asmodaeus the evil demon had killed them before they had been with her as (is the way) with wives. And they said to her, "Do you not understand that you are strangling your husbands? You have already had seven, and you have had no benefit from one of them."
- **Suggested:** because she had been given in marriage to seven husbands, and Asmodaeus, the evil demon, had killed each of them before he could lie with her as a husband. The maids said to her, "Don't you realize that you strangle your husbands? You have already had seven, and not one of them has done you any good."
- **Why:** GI (Vaticanus) has ōnasthēs, "you have had no benefit" (RV: "thou hast had no profit of any one of them"); WEB-C changed this to "you haven't borne the name of any one of them", the Sinaiticus reading ōnomasthēs (also a B-corrector reading), without a note.
- **Recension:** WEB-C follows mixed; GII differs: substantial. WEB-C revised the RV here toward GII's "you were not named after any of them" (ℵ, Bᵃ?), against B's "had no benefit" — a silent switch introduced by WEB-C itself.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 3.8 has "had no advantage from one of them"; GII has the "named" reading.

### Tobit 3:15 — MINOR

*Issue:* accuracy, archaism · *confidence:* medium

- **WEB-C:** and that I never polluted my name or the name of my father in the land of my captivity. I am the only daughter of my father, and he has no child that will be his heir, nor brother near him, nor son belonging to him, that I should keep myself for a wife to him. Seven husbands of mine are dead already. Why should I live? If it doesn’t please you to kill me, command some regard to be had of me, and pity taken of me, and that I hear no more reproach.”
- **Greek (GI 3:15):** καὶ οὐκ ἐμόλυνα τὸ ὄνομά μου οὐδὲ τὸ ὄνομα τοῦ πατρός μου ἐν τῇ γῇ τῆς αἰχμαλωσίας μου. μονογενής εἰμι τῷ πατρί μου, καὶ οὐχ ὑπάρχει αὐτῷ παιδίον ὃ κληρονομήσει αὐτόν, οὐδὲ ἀδελφὸς ἐγγὺς οὐδὲ ὑπάρχων αὐτῷ υἱὸς ἵνα συντηρήσω ἐμαυτὴν αὐτῷ γυναῖκα. ἤδη ἀπώλοντό μοι ἑπτά· ἵνα τί μοι ζῇν; καὶ εἰ μὴ δοκεῖ σοι ἀποκτεῖναί με, ἐπίταξον ἐπιβλέψαι ἐπ᾽ ἐμὲ καὶ ἐλεῆσαί με, καὶ μηκέτι ἀκοῦσαί με ὀνειδισμόν.
  - Swete apparatus 3:15: `της αιχμ.] om της A | υιος ινα] υιος ι sup ras A | αυτην ℵ* (εμαυτην ℵc.a) | αυτω γυ sup ras ℵ¹ αυτω γυναι sup ras Aa (seq ras 2 litt) | κα (pro κε) ℵedit`
- **GII (Sinaiticus 3:15):** καὶ οὐχὶ ἐμόλυνά μου τὸ ὄνομα καὶ οὐδὲ τὸ ὄνομα τοῦ πατρός μου ἐν τῇ γῇ τῆς αἰχμαλωσίας μου. μονογενής εἰμι τῷ πατρί μου, καὶ οὐχ ὑπάρχει αὐτῷ ἕτερον τέκνον ἵνα κληρονομήσῃ αὐτόν, οὐδὲ ἀδελφὸς αὐτῷ ἐγγὺς οὔτε συγγενὴς αὐτῷ ὑπάρχει ἵνα συντηρήσω ἐμαυτὴν αὐτῷ γυναῖκα. ἤδη ἀπώλοντό μοι ἑπτά, καὶ ἵνα τί μοί ἐστιν ἔτι ζῇν; καὶ εἰ μή σοι δοκεῖ ἀποκτεῖναί με, Κύριε, νῦν εἰσάκουσον ὀνειδισμόν μου.
- **Greek, literally:** and that I did not defile my name or my father's name in the land of my captivity. I am my father's only child, and he has no child to inherit from him, nor a near kinsman, nor a son of one, for whom I should keep myself as wife. Seven have already died on me; why should I live? And if it does not seem good to you to kill me, command that you look upon me and have mercy on me, and that I no longer hear reproach.
- **Suggested:** and that I have not defiled my name or my father's name in the land of my captivity. I am my father's only child; he has no other child to be his heir, nor any close relative or relative's son for whom I should keep myself as a wife. Seven husbands of mine have already died; why should I go on living? But if it does not please you to kill me, then look on me with favor and have mercy on me, and let me hear no more reproach.
- **Why:** Adelphos engys is "a near kinsman" (the levirate-type relative she could marry), which "nor brother near him" obscures; "command some regard to be had of me, and pity taken of me" is opaque archaic English for "look on me and have mercy on me".
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 3.15: "nor has he a near kinsman or son of his" and "command that some regard be shown to me and mercy be given to me".

### Tobit 3:16 — SIGNIFICANT

*Issue:* silent recension mixing, accuracy · *confidence:* medium

- **WEB-C:** The prayer of both was heard before the glory of the great God.
- **Greek (GI 3:16):** Καὶ εἰσηκούσθη προσευχὴ ἀμφοτέρων ἐνώπιον τῆς δόξης τοῦ μεγάλου Ῥαφαήλ,
  - Swete apparatus 3:16: `εισηκουσθη] εισηκουσεν κς A | προσευχη Ba] προσευχης B* της προσευχης A`
- **GII (Sinaiticus 3:16):** Ἐν αὐτῷ τῷ καιρῷ εἰσηκούσθη ἡ προσευχὴ ἀμφοτέρων ἐνώπιον τῆς δόξης τοῦ θεοῦ,
- **Greek, literally:** And the prayer of both was heard before the glory of the great Raphael,
- **Suggested:** The prayer of both of them was heard in the presence of the glory of the great Raphael,
- **Why:** GI reads "before the glory of the great Raphael" (B; A has "the Lord heard"), and the next clause "and he was sent" has Raphael as subject. WEB-C/RV's "the great God", followed by "Raphael also was sent", silently combines GII's "glory of God ... Raphael was sent" with GI's "great". The reading is odd and may be corrupt, but replacing it without a note changes who stands in glory.
- **Recension:** WEB-C follows mixed; GII differs: substantial. B: "glory of the great Raphael"; A: "the Lord heard"; GII: "glory of God", with Raphael named as the one sent. WEB-C (inherited from RV) mixes GI and GII silently.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 3.16 renders "in the presence of the glory of the great Raphael. And he was sent ..."; NETS GII has "glory of God".

### Tobit 4:12 — MINOR

*Issue:* archaism · *confidence:* medium · *see also:* G4

- **WEB-C:** Beware, my child, of all fornication, and take first a wife of the seed of your fathers. Don’t take a strange wife, who is not of your father’s tribe; for we are the descendants of the prophets. Remember, my child, that Noah, Abraham, Isaac, and Jacob, our fathers of old time, all took wives of their kindred, and were blessed in their children, and their seed will inherit the land.
- **Greek (GI 4:12):** πρόσεχε σεαυτῷ, παιδίον, ἀπὸ πάσης πορνείας, καὶ γυναῖκα πρῶτον λάβε ἀπὸ τοῦ σπέρματος τῶν πατέρων σου· μὴ λάβῃς γυναῖκα ἀλλοτρίαν ἣ οὐκ ἔστιν ἐκ τῆς φυλῆς τοῦ πατρός σου, διότι υἱοὶ προφητῶν ἐσμεν. Νῶε, Ἀβραάμ, Ἰσαάκ, Ἰακώβ, οἱ πατέρες ἡμῶν ἀπὸ τοῦ αἰῶνος, μνήσθητι, παιδίον, ὅτι αὐτοὶ πάντες ἔλαβον γυναῖκας ἐκ τῶν ἀδελφῶν αὐτῶν, καὶ εὐλογήθησαν ἐν τοῖς τέκνοις αὐτῶν, καὶ τὸ σπέρμα αὐτῶν κληρονομήσει γῆν.
  - Swete apparatus 4:12: `μη] pr και A | Ισαακ] pr | και A | Ιακωβ] pr και A | αυτοι] ουτοι A | ηυλογισθησαν A`
- **GII (Sinaiticus):** not extant
- **Greek, literally:** Beware, my child, of all sexual immorality; and first take a wife from the descendants of your fathers; do not take a foreign wife who is not of your father's tribe, for we are sons of prophets. Noah, Abraham, Isaac, Jacob, our fathers from of old — remember, my child, that they all took wives from among their kindred, and they were blessed in their children, and their descendants will inherit the land.
- **Suggested:** Beware, my child, of all sexual immorality. Above all, marry a woman from among the descendants of your ancestors. Do not marry a foreign woman, one who is not of your father's tribe, for we are descendants of the prophets. Remember, my child, that Noah, Abraham, Isaac, and Jacob, our ancestors of old, all took wives from among their kindred, and they were blessed in their children, and their descendants will inherit the land.
- **Why:** "A strange wife" (gynaika allotrian) now reads as "an odd wife"; the Greek means a foreign woman, outside the tribe, as the next clause explains.
- **Recension:** WEB-C follows GI; GII differs: absent. Sinaiticus lacuna.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 4.12: "do not take a foreign woman".

### Tobit 5:3 — MINOR

*Issue:* archaism · *confidence:* low

- **WEB-C:** He gave him the handwriting, and said to him, “Seek a man who will go with you, and I will give him wages, while I still live; and go and receive the money.”
- **Greek (GI 5:3):** καὶ ἔδωκεν αὐτῷ τὸ χειρόγραφον, καὶ εἶπεν αὐτῷ Ζήτησον σεαυτῷ ἄνθρωπον ὃς συμπορεύσεταί σοι, καὶ δώσω αὐτῷ μισθὸν ἕως ζῶ, καὶ λάβε πορευθεὶς τὸ ἀργύριον.
- **GII (Sinaiticus 5:3):** τότε ἀποκριθεὶς Τωβεὶθ εἶπεν Τωβίᾳ τῷ υἱῷ αὐτοῦ Χειρόγραφον αὐτοῦ ἔδωκέν μοι καὶ χειρόγραφον ἔδωκα αὐτῷ, καὶ διεῖλον εἰς δύο καὶ ἐλάβομεν ἑκάτερος ἓν καὶ ἔθηκα μετὰ τοῦ ἀργυρίου· καὶ νῦν ἰδοὺ ἔτη εἴκοσι ἀφ᾽ οὗ παρεθέμην τὸ ἀργύριον τοῦτο ἐγώ. καὶ νῦν, παιδίον, ζήτησον σεαυτῷ ἄνθρωπον πιστὸν ὃς πορεύσεται μετὰ σοῦ, καὶ δώσομεν αὐτῷ μισθὸν ἕως ὅτου ἔλθῃς, καὶ λάβε παρ᾽ αὐτοῦ τὸ ἀργύριον τοῦτο.
- **Greek, literally:** And he gave him the bond (cheirographon) and said to him, "Seek for yourself a man who will go with you, and I will give him wages while I live; and go and get the money."
- **Suggested:** Then Tobit gave him the signed bond and said to him, "Find yourself a man to go with you, and I will pay him wages as long as I live. Go and get the money."
- **Why:** "The handwriting" for cheirographon is opaque today; the word means a signed bond or receipt (GII explains it was cut in two, each party keeping half).
- **Recension:** WEB-C follows GI; GII differs: substantial. GII adds the history of the bond (twenty years, divided in two).
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 5.3: "gave him the bond".

### Tobit 5:18 — MINOR

*Issue:* ambiguity silently resolved · *confidence:* medium

- **WEB-C:** Don’t be greedy to add money to money; but let it be as refuse compared to our child.
  - *Versification:* WEB-C 5:18 = GI 5:19 (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 5:19):** ἀργύριον τῷ ἀργυρίῳ μὴ φθάσαι, ἀλλὰ περίψημα τοῦ παιδίου ἡμῶν γένοιτο.
- **GII (Sinaiticus 5:19):** ἀργύριον τῷ ἀργυρίῳ μὴ φθάσαι, ἀλλὰ περίψημα τοῦ παιδίου ἡμῶν γένοιτο.
- **Greek, literally:** Let not money be added to money, but let it be a ransom (peripsēma) for our child.
- **Suggested:** Do not add money to money; let it rather be a ransom for our child.
- **Why:** Peripsēma tou paidiou can mean "offscouring/refuse" or "ransom, scapegoat for" (cf. 1 Cor 4:13); WEB-C/RV's "as refuse compared to our child" picks one sense without a note. Anna's point that the money should be given up for the boy reads more naturally as "ransom" (NETS).
- **Recension:** WEB-C follows GI; GII differs: same. Versification: = Swete 5:19. GII identical.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 5.19 (= WEB-C 5:18): "let it be a ransom for our child".

### Tobit 6:7 — MINOR

*Issue:* silent recension mixing, accuracy · *confidence:* medium · *see also:* G7

- **WEB-C:** He said to him, “About the heart and the liver: If a demon or an evil spirit troubles anyone, we must burn those and make smoke of them before the man or the woman, and the affliction will flee.
  - *Versification:* WEB-C 6:7 = GI 6:8 (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 6:8):** καὶ εἶπεν αὐτῷ Ἡ καρδία καὶ τὸ ἧπαρ, ἐάν τινα ὀχλῇ δαιμόνιον ἢ πνεῦμα πονηρόν· ταῦτα δὲ καπνίσαι ἐνώπιον ἀνθρώπου ἢ γυναικός, καὶ οὐ μηκέτι ὀχληθῇ.
  - Swete apparatus 6:8: `η καρδια ℵ*c.b] την καρδιαν ℵc.a | αυτου ιχθ. ℵ* (του ιχθ. ℵc.a⁽ᵛⁱᵈ) | δε] εδει A | καπνισον ℵ* (καπνισαι ℵc.a) | ου μηκετι] ουκετι ου μη A`
- **GII (Sinaiticus 6:8):** καὶ εἶπεν αὐτῷ Ἡ καρδία καὶ τὸ ἧπαρ τοῦ ἰχθύος κάπνισον ἐνώπιον ἀνθρώπου ἢ γυναικός, ᾧ ἀπάντημα δαιμονίου ἢ πνεύματος πονηροῦ· καὶ φεύξεται ἀπ᾽ αὐτοῦ πᾶν ἀπάντημα καὶ οὐ μὴ μείνωσιν μετ᾽ αὐτοῦ εἰς τὸν αἰῶνα.
- **Greek, literally:** And he said to him, "The heart and the liver: if a demon or an evil spirit troubles anyone, one must make smoke of these before the man or woman, and he will no longer be troubled."
- **Suggested:** He said to him, "As for the heart and the liver, if a demon or an evil spirit troubles someone, you burn them to make smoke in front of the man or woman, and that person will never be troubled again."
- **Why:** GI ends "and he will never again be troubled" (ou mēketi ochlēthē; RV "the party shall be no more vexed"). WEB-C's revision "the affliction will flee" imports the wording of GII ("every affliction will flee from him") without a note.
- **Recension:** WEB-C follows mixed; GII differs: substantial. Versification: = Swete 6:8. WEB-C changed RV toward GII's "every affliction (apantēma) will flee from him".
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 6.8: "he will never be troubled again"; the "flee" wording is in NETS GII only.

### Tobit 7:11 — MINOR

*Issue:* silent recension mixing · *confidence:* medium

- **WEB-C:** I have given my child to seven men of our relatives, and whenever they came in to her, they died in the night. But for the present be merry.” And Tobias said, “I will taste nothing here, until you all make a covenant and enter into that covenant with me.”
  - *Versification:* WEB-C 7:11 = GI 7:11 (first part) (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 7:11):** ἔδωκα τὸ παιδίον μου ἑπτὰ ἀνδράσιν, καὶ ὁπότε ἐὰν εἰσεπορεύοντο πρὸς αὐτήν, ἀπέθνησκον ὑπὸ νύκτα. ἀλλὰ τὸ νῦν ἔχων ἡδέως γίνου. καὶ εἶπεν Τωβίας Οὐ γεύομαι οὐδὲν ὧδε ἕως ἂν στήσητε καὶ σταθῆτε πρὸς μέ.
  - Swete apparatus 7:11: `παιδιον] παιδαρον A* (παιδειον(ε sup ras] Aᵃ?) | om μου A | εαν] αν A | απεθνησκοσαν ΒaA | νυκτα] pr την A | εχον BᵃᵇA | Τωβιας BᵇA (item 11) | γευσομαι A | om δε 1⁰ A 11 υμιν] ημιν A (υμ. Aa)`
- **GII (Sinaiticus 7:11):** ἔδωκα αὐτὴν ζ᾽ ἀνδράσιν τῶν ἀδελφῶν ἡμῶν, καὶ πάντες ἀπέθανον τὴν νύκτα ὁπότε εἰσεπορεύοντο πρὸς αὐτήν. καὶ νῦν, παιδίον, φάγε καὶ πίε καὶ Κύριος ποιήσει ἐν ὑμῖν. καὶ εἶπεν Τωβείας Οὐ μὴ φάγω ἐντεῦθεν οὐδὲ μὴ πίω ἕως ἂν διαστήσῃς τὰ πρὸς ἐμέ. καὶ εἶπεν αὐτῷ Ῥαγουὴλ ὅτι Ποιῶ, καὶ αὐτὴ δίδοταί σοι κατὰ τὴν κρίσιν τῆς βίβλου Μωυσέως, καὶ ἐκ τοῦ οὐρανοῦ κέκριταί σοι δοθῆναι· κομίζου τὴν ἀδελφήν σου. ἀπὸ τοῦ νῦν σὺ ἀδελφὸς εἶ αὐτῆς καὶ αὐτὴ ἀδελφή σου· δέδοταί σοι ἀπὸ τῆς σήμερον καὶ εἰς τὸν αἰῶνα. καὶ ὁ κύριος τοῦ οὐρανοῦ εὐοδώσει ὑμᾶς, παιδίον, τὴν νύκτα ταύτην καὶ ποιήσαι ἐφ᾽ ὑμᾶς ἔλεος καὶ εἰρήνην.
- **Greek, literally:** I have given my child to seven men, and whenever they went in to her, they died in the night. But for now be merry." And Tobias said, "I will taste nothing here until you make a binding agreement and stand by it with me."
- **Suggested:** I have given my daughter in marriage to seven men, and whenever one of them went in to her, he died that night. But for now, enjoy yourself." But Tobias said, "I will not eat anything here until you make a binding agreement with me."
- **Why:** GI has "seven men" only; "of our relatives" is GII's ton adelphōn hēmōn ("of our kinsmen"). WEB-C added it to the RV wording without a note. "Make a covenant and enter into that covenant" is serviceable for stēsēte kai stathēte pros me ("make a binding agreement with me").
- **Recension:** WEB-C follows mixed; GII differs: substantial. WEB-C changed RV ("seven men") toward GII ("seven men of our kinsmen").
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 7.11: "seven husbands"; NETS footnotes the agreement phrase as "possibly make a binding agreement with me".

### Tobit 7:12 — MINOR

*Issue:* accuracy · *confidence:* medium · *see also:* G8

- **WEB-C:** Raguel said, “Take her to yourself from now on according to custom. You are her relative, and she is yours. The merciful God will give all good success to you.”
  - *Versification:* WEB-C 7:12 = GI 7:11 (last part) (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 7:11):** καὶ εἶπεν Ῥαγουήλ Κομίζου αὐτὴν ἀπὸ τοῦ νῦν κατὰ τὴν κρίσιν· σὺ δὲ ἀδελφὸς εἶ αὐτῆς, καὶ αὐτή σού ἐστιν· ὁ δὲ ἐλεήμων θεὸς εὐοδώσει ὑμῖν τὰ κάλλιστα.
  - Swete apparatus 7:11: `παιδιον] παιδαρον A* (παιδειον(ε sup ras] Aᵃ?) | om μου A | εαν] αν A | απεθνησκοσαν ΒaA | νυκτα] pr την A | εχον BᵃᵇA | Τωβιας BᵇA (item 11) | γευσομαι A | om δε 1⁰ A 11 υμιν] ημιν A (υμ. Aa)`
- **GII (Sinaiticus 7:11):** ἔδωκα αὐτὴν ζ᾽ ἀνδράσιν τῶν ἀδελφῶν ἡμῶν, καὶ πάντες ἀπέθανον τὴν νύκτα ὁπότε εἰσεπορεύοντο πρὸς αὐτήν. καὶ νῦν, παιδίον, φάγε καὶ πίε καὶ Κύριος ποιήσει ἐν ὑμῖν. καὶ εἶπεν Τωβείας Οὐ μὴ φάγω ἐντεῦθεν οὐδὲ μὴ πίω ἕως ἂν διαστήσῃς τὰ πρὸς ἐμέ. καὶ εἶπεν αὐτῷ Ῥαγουὴλ ὅτι Ποιῶ, καὶ αὐτὴ δίδοταί σοι κατὰ τὴν κρίσιν τῆς βίβλου Μωυσέως, καὶ ἐκ τοῦ οὐρανοῦ κέκριταί σοι δοθῆναι· κομίζου τὴν ἀδελφήν σου. ἀπὸ τοῦ νῦν σὺ ἀδελφὸς εἶ αὐτῆς καὶ αὐτὴ ἀδελφή σου· δέδοταί σοι ἀπὸ τῆς σήμερον καὶ εἰς τὸν αἰῶνα. καὶ ὁ κύριος τοῦ οὐρανοῦ εὐοδώσει ὑμᾶς, παιδίον, τὴν νύκτα ταύτην καὶ ποιήσαι ἐφ᾽ ὑμᾶς ἔλεος καὶ εἰρήνην.
- **Greek, literally:** And Raguel said, "Take her from now on, according to the ordinance; you are her brother, and she is yours. And the merciful God will prosper you both with the best things."
- **Suggested:** Raguel said, "Take her from now on, as the law prescribes. You are her kinsman, and she is yours. May the merciful God give you both every success."
- **Why:** Kata tēn krisin is "according to the ordinance / decree" (the legal right of the next of kin, cf. 6:12-13 and GII's "the decree of the book of Moses"), not mere "custom"; WEB-C's revision (RV had "according to the manner") weakens the legal claim.
- **Recension:** WEB-C follows GI; GII differs: substantial. Versification: = end of Swete 7:11. GII: "according to the decree of the book of Moses ... decided from heaven".
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 7.11: "according to the decree".

### Tobit 7:14 — MINOR

*Issue:* accuracy · *confidence:* medium

- **WEB-C:** He called Edna his wife, then took a book, wrote a contract, and sealed it.
  - *Versification:* WEB-C 7:14 = GI 7:13 (English KJV/RV verse division differs from Swete/Rahlfs).
- **Greek (GI 7:13):** καὶ ἐκάλεσεν Ἔδναν τὴν γυναῖκα αὐτοῦ· καὶ λαβὼν βιβλίον ἔγραψεν συνγραφὴν καὶ ἐσφραγίσαντο.
  - Swete apparatus 7:13: `συγγραφην Bᵃᵇ | εσφραγισατο A`
- **GII (Sinaiticus 7:13):** καὶ ἐκάλεσεν τὴν μητέρα αὐτῆς καὶ εἶπεν ἐνεγκεῖν βιβλίον, καὶ ἔγραψεν συνγραφὴν βιβλίου συνοικήσεως καὶ ὡς δίδωσιν αὐτὴν αὐτῷ γυναῖκα κατὰ τὴν κρίσιν τοῦ Μωυσέως νόμου.
- **Greek, literally:** And he called Edna his wife, and taking a scroll (biblion) he wrote a contract, and they sealed it.
- **Suggested:** He called his wife Edna, took a scroll, wrote out the marriage contract, and they sealed it.
- **Why:** Biblion here is a sheet/scroll to write on, not a "book"; "took a book, wrote a contract" misleads. (The plural "they sealed" is B; A has "he sealed".)
- **Recension:** WEB-C follows GI; GII differs: substantial. Versification: = Swete 7:13. GII: "a contract of cohabitation".
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 7.13: "taking a scroll, he wrote out a contract, and they set their seals to it".

### Tobit 9:5 — MINOR

*Issue:* archaism · *confidence:* low

- **WEB-C:** So Raphael went on his way, and lodged with Gabael, and gave him the handwriting; so he brought forth the bags with their seals, and gave them to him.
- **Greek (GI 9:5):** καὶ ἐπορεύθη Ῥαφαήλ, καὶ ηὐλίσθη παρὰ Γαβαήλ, καὶ ἔδωκεν αὐτῷ τὸ χειρόγραφον· ὃς δὲ προήνεγκεν τὰ θυλάκια ἐν ταῖς σφραγῖσιν καὶ ἔδωκεν αὐτῷ.
  - Swete apparatus 9:5: `Γαβαηλω A`
- **GII (Sinaiticus 9:5):** καὶ ἐπορεύθη Ῥαφαὴλ καὶ οἱ τέσσαρες οἰκέται καὶ αἱ δύο κάμηλοι εἰς Ῥάγας τῆς Μηδίας, καὶ ηὐλίσθησαν παρὰ Γαβαήλῳ, καὶ ἔδωκεν αὐτῷ τὸ χειρόγραφον αὐτοῦ, καὶ ὑπέδειξεν αὐτῷ περὶ Τωβείου τοῦ υἱοῦ Τωβείθ, ὅτι ἔλαβεν γυναῖκα καὶ ὅτι καλεῖ αὐτὸν εἰς τὸν γάμον. καὶ ἀναστὰς παρηρίθμησεν αὐτῷ τὰ θυλάκια σὺν ταῖς σφραγῖσιν καὶ συνέθηκαν αὐτά.
- **Greek, literally:** And Raphael went and lodged with Gabael and gave him the bond (cheirographon); and he brought out the bags with their seals and gave them to him.
- **Suggested:** So Raphael went and stayed with Gabael and gave him the signed bond. Gabael brought out the money bags, still sealed, and gave them to him.
- **Why:** As at 5:3, "the handwriting" for cheirographon is opaque; it is a signed bond or receipt.
- **Recension:** WEB-C follows GI; GII differs: substantial. GII: Raphael tells Gabael about the wedding, and Gabael counts out the bags.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 9.5: "gave him the bond".

### Tobit 10:2 — MINOR

*Issue:* accuracy · *confidence:* medium

- **WEB-C:** he said, “Is he perchance detained? Or is Gabael perchance dead, and there is no one to give him the money?”
- **Greek (GI 10:2):** εἶπεν Μή ποτε κατῄσχυνται; ἢ μή ποτε ἀπέθανεν Γαβαήλ, καὶ οὐδεὶς δίδωσιν αὐτῷ τὸ ἀργύριον;
  - Swete apparatus 10:2: `ειπεν] + Τωβιας A`
- **GII (Sinaiticus 10:2):** εἶπεν Μή ποτε κατεσχέθη ἐκεῖ; ἢ μή ποτε ἀπέθανεν ὁ Γαβαήλ, καὶ οὐδεὶς αὐτῷ δίδωσιν τὸ ἀργύριον;
- **Greek, literally:** he said, "Perhaps they have been put to shame (katēschyntai)? Or perhaps Gabael has died, and no one is giving him the money?"
- **Suggested:** he said, "Could they have been put to shame? Or could Gabael be dead, with no one to give him the money?"
- **Why:** Vaticanus (and Swete's GI) reads katēschyntai, "they are put to shame / disappointed"; WEB-C's text "detained" follows the variant katescheitai, closer to GII's kateschethē ("detained there"). The RV footnote kept in WEB-C records the GI reading, so the choice is documented, but the main text does not translate the GI base text.
- **Recension:** WEB-C follows other; GII differs: minor. The text "detained" matches GII's kateschethē ekei; the footnote gives GI's "put to shame". Documented, so not silent mixing.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 10.2: "Perhaps they were disappointed?"; "detained" belongs to NETS GII.

### Tobit 10:5 — MINOR

*Issue:* accuracy · *confidence:* medium

- **WEB-C:** “I care about nothing, my child, since I have let you go, the light of my eyes.”
- **Greek (GI 10:5):** Οὐ μέλει μοι, τέκνον, ὅτι ἀφῆκά σε τὸ φῶς τῶν ὀφθαλμῶν μου;
  - Swete apparatus 10:5: `μοι] μ A sup ras A`
- **GII (Sinaiticus 10:5):** Οὐαί μοι, τέκνον, ὅτι ἀφῆκά σε πορευθῆναι, τὸ φῶς τῶν ὀφθαλμῶν μου.
- **Greek, literally:** "Do I not care, my child, that I let you go, the light of my eyes?"
- **Suggested:** "Do I not care, my child, that I let you go, you, the light of my eyes?"
- **Why:** Swete prints ou melei moi ... as a question ("Am I not anxious, that I let you go?"); WEB-C/RV's "I care about nothing, my child, since I have let you go" turns Anna's rhetorical question into a statement of indifference. The footnote "Some authorities read Woe is me" correctly reports GII's ouai moi.
- **Recension:** WEB-C follows GI; GII differs: minor.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 10.5: "Do I not care, my child, that I let you go ...?"

### Tobit 11:11 — MINOR

*Issue:* accuracy, consistency · *confidence:* medium

- **WEB-C:** and took hold of his father. He rubbed the bile on his father’s eyes, saying, “Cheer up, my father.”
- **Greek (GI 11:11):** καὶ ἐπελάβετο τοῦ πατρὸς αὐτοῦ, καὶ προσέπασεν τὴν χολὴν ἐπὶ τοὺς ὀφθαλμοὺς τοῦ πατρὸς αὐτοῦ λέγων Θάρσει, πάτερ.
  - Swete apparatus 11:11: `προσεπασεν] α sup ras Aᵃ | επι] εις A`
- **GII (Sinaiticus 11:11):** καὶ ἡ χολὴ τοῦ ἰχθύος ἐν τῇ χειρὶ αὐτοῦ, καὶ ἐνεφύσησεν εἰς τοὺς ὀφθαλμοὺς αὐτοῦ καὶ ἐλάβετο αὐτοῦ καὶ εἶπεν Θάρσει, πάτερ. καὶ ἐπέβαλεν τὸ φάρμακον ἐπ᾽ αὐτὸν καὶ ἐπέδωκεν·
- **Greek, literally:** and he took hold of his father, and he sprinkled (prosepasen) the gall on his father's eyes, saying, "Take courage, father."
- **Suggested:** and took hold of his father. He sprinkled the bile on his father's eyes, saying, "Take courage, father."
- **Why:** Prosepasen is "sprinkled on". WEB-C's revision changed RV's "strake" to "rubbed", which duplicates 11:12 "he rubbed them" (dietripse, Tobit's own reaction when his eyes smarted) and makes Tobias do what the text assigns to Tobit.
- **Recension:** WEB-C follows GI; GII differs: substantial. GII: Tobias blows into his eyes and applies the medicine.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 11.11: "he sprinkled the gall on his father's eyes"; 11.12 "he rubbed them".

### Tobit 13:16 — MINOR

*Issue:* accuracy · *confidence:* medium

- **WEB-C:** For Jerusalem will be built with sapphires, emeralds, and precious stones; your walls and towers and battlements with pure gold.
- **Greek (GI 13:16):** ὅτι οἰκοδομηθήσεται Ἰερουσαλὴμ σαπφείρῳ καὶ σμαράγδῳ, καὶ λίθῳ ἐντίμῳ τὰ τείχη σου, καὶ οἱ πύργοι καὶ οἱ προμαχῶνες χρυσίῳ καθαρῷ,
  - Swete apparatus 13:16: `οικοδομηθησεται] ι sup ras (seq ras <lb n="1"/> lit) Aᵃ | σαππειρω B σαπηφιρω A | εντιμω] επιτιμω· A | χρυσιω] pr εν A`
- **GII (Sinaiticus 13:16):** ὅτι Ἰερουσαλὴμ οἰκοδομηθήσεται τῇ πόλει οἶκος αὐτοῦ εἰς πάντας τοὺς αἰῶνας. μακάριος ἔσομαι ἂν γένηται τὸ κατάλιμμα τοῦ σπέρματός μου ἰδεῖν τὴν δόξαν σου καὶ ἐξομολογήσασθαι τῷ βασιλεῖ τοῦ οὐρανοῦ. καὶ αἱ θύραι Ἰερουσαλὴμ σαπφείρῳ καὶ σμαράγδῳ οἰκοδομηθήσονται, καὶ λίθῳ τιμίῳ πάντα τὰ τείχη σου· οἱ πύργοι Ἰερουσαλὴμ χρυσίῳ οἰκοδομηθήσονται καὶ οἱ προμαχῶνες αὐτῶν χρυσίῳ καθαρῷ,
- **Greek, literally:** For Jerusalem will be built with sapphire and emerald, and your walls with precious stone, and the towers and the battlements with pure gold.
- **Suggested:** For Jerusalem will be built with sapphire and emerald, and your walls with precious stones, and the towers and battlements with pure gold.
- **Why:** The Greek pairs "your walls" with "precious stone" and "the towers and battlements" with "pure gold". WEB-C/RV's punctuation ("sapphires, emeralds, and precious stones; your walls and towers and battlements with pure gold") moves the walls into the gold clause.
- **Recension:** WEB-C follows GI; GII differs: substantial. GII: Jerusalem's gates of sapphire and emerald, walls of precious stone, towers of gold.
- **Cross-check ([NETS](https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf)): supported.** NETS GI 13.16: "and your walls with precious stone, and the towers and battlements with pure gold".

## All verses

| Ref | Verdict | Final | Issue | Recension | Rationale |
|---|---|---|---|---|---|
| 1:1 | ok | ok |  | GI / GII substantial | Faithful to GI's genealogy. |
| 1:2 | ok | ok | (G1, G3) | GI / GII substantial | Faithful. "Kedesh Naphtali" interprets GI Kydios (a reasonable identification, as in RV); "on the right hand of" is literal for ek dexiōn (Semitic idiom for "south of"). |
| 1:3 | ok | ok | (G2) | GI / GII minor | Faithful; "alms deeds" for eleēmosynas (see G2). |
| 1:4 | ok | ok | (G4) | GI / GII substantial | Faithful; "my father" for Naphtali is the Greek's tou patros mou (= ancestor, G4). "Therein" is an implicit English addition already in RV, harmless. |
| 1:5 | ok | ok | (G4) | GI / GII substantial | Faithful ("sacrificed to the heifer Baal"). |
| 1:6 | minor | minor | accuracy | GI / GII substantial | Gegraptai is "it is written" (a pointer to the Torah); WEB-C/RV "it has been ordained" loses the appeal to Scripture. |
| 1:7 | ok | ok |  | GI-A / GII substantial | Faithful. "Of all my increase" reflects the GI reading "all the produce" (Swete's apparatus: B corrector and Alexandrinus). |
| 1:8 | ok | ok |  | GI / GII substantial | Faithful. |
| 1:9 | ok | ok |  | GI / GII minor | Faithful. |
| 1:10 | ok | ok |  | GI / GII minor | Faithful. |
| 1:11 | ok | ok |  | GI / GII minor | Faithful ("kept my soul from eating" idiomatically rendered). |
| 1:12 | ok | ok |  | GI / GII minor | Faithful. |
| 1:13 | ok | ok |  | GI / GII minor | Faithful; the footnote "Gr. beauty" on morphē is helpful; "purchasing agent" is a good modernization of agorastēs. |
| 1:14 | ok | ok | (G1) | GI / GII minor | Faithful (word order adjusted). |
| 1:15 | ok | ok |  | GI-A / GII minor | Faithful. "Sennacherib" follows Alexandrinus (Sennachereim) against Vaticanus' corrupt Achēreil; the footnote "Gr. his highways" is accurate. |
| 1:16 | ok | ok | (G2) | GI / GII minor | Faithful. |
| 1:17 | ok | ok |  | GI-A / GII minor | Faithful. "On the wall" follows Alexandrinus (epi) and the footnote gives Vaticanus' "behind" (opisō) — a documented choice. |
| 1:18 | ok | ok |  | GI-A / GII substantial | Faithful; "privately" for kleptōn ("by stealth") is adequate. |
| 1:19 | ok | ok |  | GI / GII minor | Faithful (slightly archaic "showed to the king concerning me"). |
| 1:20 | ok | ok |  | GI-A / GII minor | Faithful. "My son Tobias" follows A (B has the slip "Tobit"). |
| 1:21 | minor | minor | silent recension mixing, accuracy | other / GII minor | GI (Vaticanus, as also NETS/Hanhart's GI) reads "fifty days"; Sinaiticus reads forty. WEB-C's "fifty five" (from RV "five and fifty", inherited from the KJV tradition) has no support in either printed Greek form and is not footnoted. |
| 1:22 | minor | minor | accuracy | GI / GII minor | "But he was my brother's son" turns the connective de ("now") into a contrast that the Greek does not make; exadelphos is "nephew/cousin", and the clause simply explains why Achiacharus helped Tobit. |
| 2:1 | ok | ok |  | GI / GII minor | Faithful. |
| 2:2 | ok | ok | (G5, G6) | GI / GII substantial | Faithful; "abundance of meat" uses "meat" in the old sense "food" (opsa, G5); "Behold" (G6). |
| 2:3 | ok | ok |  | GI / GII substantial | Faithful. |
| 2:4 | ok | ok |  | GI / GII minor | Faithful. |
| 2:5 | ok | ok |  | GI / GII same | Faithful ("in heaviness" = en lypē, in grief). |
| 2:6 | ok | ok |  | GI / GII minor | Faithful quotation of Amos 8:10 as GI has it ("mirth"). (The "+ 2:6 Amos 8:10" in the aligned text is a USFM cross-reference marker leaking into the extracted text, not part of WEB-C's wording.) |
| 2:7 | ok | ok |  | GI / GII same | Faithful. |
| 2:8 | ok | ok | (G6) | GI / GII minor | Faithful ("mocked" for epegelōn, laughed at). |
| 2:9 | ok | ok |  | GI / GII minor | Faithful; "being polluted" (memiammenos, ritually defiled) is dated but accurate. |
| 2:10 | ok | ok |  | GI / GII substantial | Faithful. "Until I went" follows Vaticanus; the footnote gives the other GI reading "until he went" (Hanhart/NETS). |
| 2:11 | minor | minor | accuracy | GI / GII minor | Ērithueto en tois gynaikeiois means she worked for wages at "women's work" (GII: "women's works"), not "in the women's chambers"; the hired status matters for the next verses (she is paid wages and a bonus). |
| 2:12 | ok | ok |  | GI / GII substantial | Faithful. |
| 2:13 | ok | ok |  | GI / GII minor | Faithful. |
| 2:14 | minor | minor | accuracy, ambiguity silently resolved | GI / GII minor | Ērythriōn pros autēn is "I reddened (in anger) at her", not "I was ashamed of her"; and epi tō misthō is "in addition to the wages", which "more than the wages" blurs. The footnote already gives the literal "all things are known with you". |
| 3:1 | ok | ok |  | GI / GII minor | Faithful. |
| 3:2 | ok | ok |  | GI / GII minor | Faithful. |
| 3:3 | minor | minor | archaism | GI / GII minor | "Ignorances" (agnoēmata) is obsolete English for sins committed unknowingly; a modern reader will not recognize it as a category of sin. |
| 3:4 | ok | ok |  | GI / GII minor | Faithful. |
| 3:5 | ok | ok |  | GI / GII minor | Faithful. |
| 3:6 | ok | ok |  | GI-A / GII minor | Faithful; "rather than" reflects A's mallon. |
| 3:7 | ok | ok |  | GI / GII minor | Faithful. |
| 3:8 | minor | minor | silent recension mixing, accuracy | mixed / GII substantial | GI (Vaticanus) has ōnasthēs, "you have had no benefit" (RV: "thou hast had no profit of any one of them"); WEB-C changed this to "you haven't borne the name of any one of them", the Sinaiticus reading ōnomasthēs (also a B-corrector reading), without a note. |
| 3:9 | ok | ok |  | GI / GII minor | Faithful ("scourge" for mastigois is strong but literal). |
| 3:10 | ok | ok |  | GI / GII substantial | Faithful; "grave" with footnote "Gr. Hades" is acceptable. |
| 3:11 | ok | ok |  | GI / GII minor | Faithful. |
| 3:12 | ok | ok |  | GI / GII minor | Faithful. |
| 3:13 | ok | ok |  | GI / GII same | Faithful. |
| 3:14 | ok | ok |  | GI-A / GII minor | Faithful ("pure from all sin with man" = B-corrector/A without kai). |
| 3:15 | minor | minor | accuracy, archaism | GI / GII minor | Adelphos engys is "a near kinsman" (the levirate-type relative she could marry), which "nor brother near him" obscures; "command some regard to be had of me, and pity taken of me" is opaque archaic English for "look on me and have mercy on me". |
| 3:16 | significant | significant | silent recension mixing, accuracy | mixed / GII substantial | GI reads "before the glory of the great Raphael" (B; A has "the Lord heard"), and the next clause "and he was sent" has Raphael as subject. WEB-C/RV's "the great God", followed by "Raphael also was sent", silently combines GII's "glory of God ... Raphael was sent" with GI's "great". The reading is odd and may be corrupt, but replacing it without a note changes who stands in glory. |
| 3:17 | ok | ok | (G7) | mixed / GII substantial | Faithful to GI's content (heal both, scale away the white films, give Sarah to Tobias, bind Asmodaeus); naming "Raphael" as subject follows from the change made in 3:16. |
| 4:1 | ok | ok |  | GI / GII same | Faithful. |
| 4:2 | ok | ok |  | GI / GII minor | Faithful; "about the money" makes explicit the object implied by 4:1 (RV already had it). |
| 4:3 | ok | ok |  | GI / GII substantial | Faithful. |
| 4:4 | ok | ok |  | GI / GII minor | Faithful. |
| 4:5 | ok | ok |  | GI-A / GII minor | Faithful; "to sin and to transgress" follows the B-corrector/A reading. |
| 4:6 | ok | ok |  | GI / GII substantial | Faithful in substance ("for when you do the truth, there will be success in your works, and so for all who do righteousness"). |
| 4:7 | ok | ok | (G2) | GI / GII absent | Faithful; "don't let your eye be envious" is a literal and recognized rendering of mē phthonesatō sou ho ophthalmos (begrudge). |
| 4:8 | ok | ok | (G2) | GI / GII absent | Faithful, if slightly awkward ("as your possessions are ... according to your abundance"). |
| 4:9 | ok | ok |  | GI / GII absent | Faithful. |
| 4:10 | ok | ok | (G2) | GI / GII absent | Faithful. |
| 4:11 | ok | ok | (G2) | GI / GII absent | Faithful. |
| 4:12 | minor | minor | archaism | GI / GII absent | "A strange wife" (gynaika allotrian) now reads as "an odd wife"; the Greek means a foreign woman, outside the tribe, as the next clause explains. |
| 4:13 | ok | ok | (G4) | GI / GII absent | Faithful; WEB-C usefully modernized RV's "naughtiness" to "idleness" for achreotēs. |
| 4:14 | ok | ok |  | GI / GII absent | Faithful. |
| 4:15 | ok | ok |  | GI / GII absent | Faithful. |
| 4:16 | ok | ok | (G2) | GI / GII absent | Faithful. |
| 4:17 | ok | ok |  | GI / GII absent | Faithful; the footnote "Or, tomb" for taphon is right (the literal sense is "on the tomb of the righteous"). |
| 4:18 | ok | ok |  | GI / GII absent | Faithful. |
| 4:19 | ok | ok |  | GI / GII substantial | Faithful; "every nation has no counsel" is a literal Hebraism (= no nation has counsel) that a revision could smooth. |
| 4:20 | ok | ok |  | GI / GII minor | Faithful. |
| 4:21 | ok | ok |  | GI / GII minor | Faithful. |
| 5:1 | ok | ok |  | GI / GII minor | Faithful. |
| 5:2 | ok | ok |  | GI / GII substantial | Faithful. |
| 5:3 | minor | minor | archaism | GI / GII substantial | "The handwriting" for cheirographon is opaque today; the word means a signed bond or receipt (GII explains it was cut in two, each party keeping half). |
| 5:4 | ok | ok |  | GI / GII substantial | Faithful (WEB-C ends the verse before "and he did not know it", which RV/KJV put in 5:5). |
| 5:5 | ok | ok |  | GI / GII substantial | Faithful. |
| 5:6 | ok | ok | (G8) | GI / GII substantial | Faithful; "our brother Gabael" = our kinsman (G8). |
| 5:7 | ok | ok |  | GI / GII minor | Faithful. |
| 5:8 | ok | ok | (G6) | GI / GII substantial | Faithful (WEB-C 5:8 = Swete 5:8-9). |
| 5:9 | ok | ok |  | GI / GII substantial | Faithful ("saluted one another" = greeted each other). |
| 5:10 | ok | ok | (G8) | GI-A / GII minor | Faithful; "family" follows A's patrias (B: patridos, "homeland"). |
| 5:11 | ok | ok |  | GI / GII minor | Faithful. |
| 5:12 | ok | ok | (G8) | GI / GII same | Faithful. |
| 5:13 | ok | ok | (G8) | GI-A / GII substantial | Faithful; "Welcome" for hygiainōn elthois is fine; "of a great stock" follows A (megalēs) against B (kalēs, "good"). |
| 5:14 | ok | ok |  | GI / GII minor | Faithful. |
| 5:15 | ok | ok |  | GI / GII substantial | Faithful. |
| 5:16 | ok | ok |  | GI / GII substantial | Faithful. |
| 5:17 | ok | ok |  | GI / GII minor | Faithful ("staff of our hand"). |
| 5:18 | minor | minor | ambiguity silently resolved | GI / GII same | Peripsēma tou paidiou can mean "offscouring/refuse" or "ransom, scapegoat for" (cf. 1 Cor 4:13); WEB-C/RV's "as refuse compared to our child" picks one sense without a note. Anna's point that the money should be given up for the boy reads more naturally as "ransom" (NETS). |
| 5:19 | ok | ok |  | GI / GII minor | Faithful. |
| 5:20 | ok | ok | (G8) | GI / GII substantial | Faithful; "my sister" for adelphē of a wife (G8). |
| 5:21 | ok | ok |  | GI / GII minor | Faithful. |
| 5:22 | ok | ok |  | GI / GII minor | Faithful. |
| 6:1 | ok | ok |  | GI / GII substantial | Faithful. |
| 6:2 | ok | ok |  | GI / GII minor | Faithful. |
| 6:3 | ok | ok |  | GI / GII minor | Faithful ("grab", "hauled" are acceptable modernizations). |
| 6:4 | ok | ok |  | GI / GII minor | Faithful; "keep them with you" for thes asphalōs ("put them away safely") is a slight loosening of RV's "put them up safely". |
| 6:5 | ok | ok |  | GI / GII substantial | Faithful. |
| 6:6 | ok | ok |  | GI / GII minor | Faithful. |
| 6:7 | minor | minor | silent recension mixing, accuracy | mixed / GII substantial | GI ends "and he will never again be troubled" (ou mēketi ochlēthē; RV "the party shall be no more vexed"). WEB-C's revision "the affliction will flee" imports the wording of GII ("every affliction will flee from him") without a note. |
| 6:8 | ok | ok |  | GI / GII minor | Faithful ("bile" is a good modern equivalent of cholē, gall). |
| 6:9 | ok | ok |  | GI / GII substantial | Faithful to GI, which reads "Rages" here although the travellers are near Ecbatana (6:5); WEB-C follows its text without comment. A footnote would help. |
| 6:10 | ok | ok | (G8) | GI-A / GII substantial | Faithful; "only daughter" follows A's added monogenēs. |
| 6:11 | ok | ok |  | GI / GII substantial | Faithful. |
| 6:12 | ok | ok |  | GI / GII substantial | Faithful. |
| 6:13 | ok | ok |  | GI / GII substantial | Faithful. |
| 6:14 | ok | ok | (G7) | GI / GII substantial | Faithful. |
| 6:15 | ok | ok | (G7) | GI / GII minor | Faithful. |
| 6:16 | ok | ok |  | GI / GII minor | Faithful; the footnote "Gr. if" is accurate. |
| 6:17 | ok | ok | (G7) | GI / GII substantial | Faithful. |
| 7:1 | ok | ok |  | GI-A / GII substantial | Faithful; the plurals ("They came", "met them ... and they her") follow Alexandrinus (B has singulars). |
| 7:2 | ok | ok |  | GI / GII minor | Faithful ("cousin" for anepsios). |
| 7:3 | ok | ok | (G8) | GI / GII minor | Faithful. |
| 7:4 | ok | ok | (G8) | GI-A / GII minor | Faithful to GI as printed by Hanhart/NETS; "They said, 'We know him.' Then he said, 'Is he in good health?'" is absent from Vaticanus but present in Alexandrinus (Swete's apparatus) and GII. |
| 7:5 | ok | ok |  | GI / GII minor | Faithful. |
| 7:6 | ok | ok |  | GI / GII same | Faithful. |
| 7:7 | ok | ok |  | GI / GII substantial | Faithful. |
| 7:8 | ok | ok | (G5) | GI / GII substantial | Faithful (WEB-C 7:8 = Swete 7:8-9); "served them meat" = food (G5); "in the way" = on the journey. |
| 7:9 | ok | ok |  | GI / GII substantial | Faithful. |
| 7:10 | ok | ok |  | GI / GII substantial | Faithful. |
| 7:11 | minor | minor | silent recension mixing | mixed / GII substantial | GI has "seven men" only; "of our relatives" is GII's ton adelphōn hēmōn ("of our kinsmen"). WEB-C added it to the RV wording without a note. "Make a covenant and enter into that covenant" is serviceable for stēsēte kai stathēte pros me ("make a binding agreement with me"). |
| 7:12 | minor | minor | accuracy | GI / GII substantial | Kata tēn krisin is "according to the ordinance / decree" (the legal right of the next of kin, cf. 6:12-13 and GII's "the decree of the book of Moses"), not mere "custom"; WEB-C's revision (RV had "according to the manner") weakens the legal claim. |
| 7:13 | ok | ok | (G6) | GI / GII substantial | Faithful. |
| 7:14 | minor | minor | accuracy | GI / GII substantial | Biblion here is a sheet/scroll to write on, not a "book"; "took a book, wrote a contract" misleads. (The plural "they sealed" is B; A has "he sealed".) |
| 7:15 | ok | ok |  | GI / GII minor | Faithful. |
| 7:16 | ok | ok | (G8) | GI / GII minor | Faithful ("Sister" for his wife, G8). |
| 7:17 | ok | ok |  | GI / GII minor | Faithful to GI's odd "received (apedexato) the tears of her daughter". |
| 7:18 | ok | ok |  | GI / GII minor | Faithful; "favor" (charin) with the footnote "Many ancient authorities read joy" (charan, GII) documents the variant. |
| 8:1 | ok | ok |  | GI / GII minor | Faithful. |
| 8:2 | ok | ok |  | GI / GII minor | Faithful. |
| 8:3 | ok | ok | (G7) | GI / GII substantial | Faithful (WEB-C mixes "it fled" and "bound him" for the neuter daimonion — a small pronoun inconsistency). |
| 8:4 | ok | ok | (G8) | GI / GII minor | Faithful ("Sister" for his bride, G8). |
| 8:5 | ok | ok |  | GI / GII minor | Faithful. |
| 8:6 | ok | ok |  | GI / GII minor | Faithful. |
| 8:7 | ok | ok | (G8) | GI / GII minor | Faithful ("not for lust", dia porneian; "in truth", i.e. with sincerity). |
| 8:8 | ok | ok |  | GI / GII minor | Faithful. |
| 8:9 | ok | ok |  | GI / GII minor | Faithful. |
| 8:10 | ok | ok |  | GI / GII minor | Faithful. |
| 8:11 | ok | ok |  | GI / GII minor | Faithful. |
| 8:12 | ok | ok |  | GI / GII minor | Faithful. |
| 8:13 | ok | ok |  | GI / GII minor | Faithful. |
| 8:14 | ok | ok |  | GI / GII minor | Faithful. |
| 8:15 | ok | ok |  | GI-A / GII substantial | Faithful; "pure and holy" follows the B-corrector margin and A. |
| 8:16 | ok | ok |  | GI / GII same | Faithful. |
| 8:17 | ok | ok |  | GI / GII minor | Faithful. |
| 8:18 | ok | ok |  | GI / GII minor | Faithful. |
| 8:19 | ok | ok |  | GI / GII substantial | Faithful. |
| 8:20 | ok | ok |  | GI / GII substantial | Faithful. |
| 8:21 | ok | ok |  | GI / GII substantial | Faithful. |
| 9:1 | ok | ok |  | GI / GII minor | Faithful. |
| 9:2 | ok | ok | (G1, G8) | GI / GII substantial | Faithful ("Brother Azarias", G8). |
| 9:3 | ok | ok |  | GI / GII substantial | Faithful. |
| 9:4 | ok | ok |  | GI / GII minor | Faithful. |
| 9:5 | minor | minor | archaism | GI / GII substantial | As at 5:3, "the handwriting" for cheirographon is opaque; it is a signed bond or receipt. |
| 9:6 | ok | ok |  | GI / GII substantial | Faithful to B ("Tobias blessed his wife"); NETS reads "he blessed Tobias and his wife" (Gabael blessing), a different construal of the same Greek tradition. Not a WEB-C error against Swete's B. |
| 10:1 | ok | ok |  | GI / GII substantial | Faithful. |
| 10:2 | minor | minor | accuracy | other / GII minor | Vaticanus (and Swete's GI) reads katēschyntai, "they are put to shame / disappointed"; WEB-C's text "detained" follows the variant katescheitai, closer to GII's kateschethē ("detained there"). The RV footnote kept in WEB-C records the GI reading, so the choice is documented, but the main text does not translate the GI base text. |
| 10:3 | ok | ok |  | GI / GII minor | Faithful. |
| 10:4 | ok | ok |  | GI / GII substantial | Faithful. |
| 10:5 | minor | minor | accuracy | GI / GII minor | Swete prints ou melei moi ... as a question ("Am I not anxious, that I let you go?"); WEB-C/RV's "I care about nothing, my child, since I have let you go" turns Anna's rhetorical question into a statement of indifference. The footnote "Some authorities read Woe is me" correctly reports GII's ouai moi. |
| 10:6 | ok | ok |  | GI / GII substantial | Faithful ("Don't worry" for mē logon eche is a good modernization). |
| 10:7 | ok | ok |  | GI / GII substantial | Faithful. |
| 10:8 | ok | ok |  | GI / GII minor | Faithful. |
| 10:9 | ok | ok |  | GI-A / GII minor | Faithful; "No." follows the ouchi of the B corrector and A. |
| 10:10 | ok | ok |  | GI / GII substantial | Faithful. |
| 10:11 | ok | ok |  | GI / GII substantial | Faithful. |
| 10:12 | ok | ok | (G6, G8) | GI / GII substantial | Faithful ("in special trust" for en parakatathēkē is good). |
| 11:1 | ok | ok |  | GI / GII substantial | Faithful. |
| 11:2 | ok | ok | (G8) | GI / GII minor | Faithful. |
| 11:3 | ok | ok |  | GI / GII minor | Faithful. |
| 11:4 | ok | ok |  | GI / GII minor | Faithful. |
| 11:5 | ok | ok |  | GI / GII minor | Faithful. |
| 11:6 | ok | ok | (G6) | GI-A / GII minor | Faithful; "your son" follows A (sou) against B (mou, "my son"). |
| 11:7 | ok | ok |  | GI-A / GII substantial | Faithful; the vocative "Tobias" follows A. |
| 11:8 | ok | ok |  | GI / GII substantial | Faithful. |
| 11:9 | ok | ok |  | GI / GII minor | Faithful ("I am ready to die" for apo tou nyn apothanoumai is an acceptable idiom). |
| 11:10 | ok | ok |  | GI / GII minor | Faithful. |
| 11:11 | minor | minor | accuracy, consistency | GI / GII substantial | Prosepasen is "sprinkled on". WEB-C's revision changed RV's "strake" to "rubbed", which duplicates 11:12 "he rubbed them" (dietripse, Tobit's own reaction when his eyes smarted) and makes Tobias do what the text assigns to Tobit. |
| 11:12 | ok | ok |  | GI / GII absent | Faithful. |
| 11:13 | ok | ok |  | GI / GII minor | Faithful. |
| 11:14 | ok | ok |  | GI / GII substantial | Faithful. |
| 11:15 | ok | ok | (G6) | GI / GII substantial | Faithful. |
| 11:16 | ok | ok |  | GI-A / GII substantial | Faithful; "Tobit" follows the B corrector and A (B* has "Tobias", an obvious slip). |
| 11:17 | ok | ok | (G8) | GI-A / GII substantial | Faithful ("Welcome, daughter"; "kindred" for adelphois is a good revision). "Before them" and "on him" follow A (tōn, ton) over B (autou, autous). |
| 11:18 | ok | ok | (G1) | GI / GII minor | Faithful; "his brother's son" for exadelphos (nephew) is accurate. |
| 11:19 | ok | ok |  | GI / GII absent | Faithful. |
| 12:1 | ok | ok |  | GI / GII minor | Faithful. |
| 12:2 | ok | ok |  | GI / GII minor | Faithful. |
| 12:3 | ok | ok |  | GI / GII minor | Faithful ("led me for you in safety" = brought me back to you safe). |
| 12:4 | ok | ok |  | GI / GII substantial | Faithful. |
| 12:5 | ok | ok |  | GI / GII minor | Faithful. |
| 12:6 | ok | ok |  | GI / GII minor | Faithful. |
| 12:7 | ok | ok |  | GI / GII minor | Faithful. |
| 12:8 | ok | ok | (G2) | GI / GII substantial | Faithful. |
| 12:9 | ok | ok | (G2) | GI / GII minor | Faithful; the future "will purge away" (apokathariei) became present "purges" in WEB-C, a harmless change. |
| 12:10 | ok | ok |  | GI / GII minor | Faithful. |
| 12:11 | ok | ok |  | GI / GII minor | Faithful. |
| 12:12 | ok | ok |  | GI / GII minor | Faithful. |
| 12:13 | ok | ok |  | GI / GII minor | Faithful. |
| 12:14 | ok | ok |  | GI / GII substantial | Faithful. |
| 12:15 | ok | ok |  | GI / GII substantial | Faithful; "present the prayers of the saints" (prosanapherousin) is GI only. |
| 12:16 | ok | ok |  | GI / GII same | Faithful. |
| 12:17 | ok | ok |  | GI / GII minor | Faithful. |
| 12:18 | ok | ok |  | GI-A / GII minor | Faithful; the verb "I came" follows A (+ēlthon). |
| 12:19 | ok | ok |  | GI / GII minor | Faithful. |
| 12:20 | ok | ok |  | GI / GII minor | Faithful. |
| 12:21 | ok | ok |  | GI-A / GII minor | Faithful; "no more" follows A (+eti). |
| 12:22 | ok | ok |  | GI-A / GII minor | Faithful; "of God" follows A (tou theou) for B's autou. |
| 13:1 | ok | ok |  | GI / GII minor | Faithful. |
| 13:2 | ok | ok |  | GI / GII substantial | Faithful; "grave" with the footnote "Gr. Hades" is accurate. |
| 13:3 | ok | ok |  | GI / GII minor | Faithful. |
| 13:4 | ok | ok |  | GI / GII substantial | Faithful. |
| 13:5 | ok | ok |  | GI / GII minor | Faithful. |
| 13:6 | ok | ok |  | GI-A / GII substantial | Faithful; "with your whole mouth" follows A (stomati; also GII and NETS "with full voice") against B's sōmati ("body"). |
| 13:7 | ok | ok |  | GI / GII absent | Faithful. |
| 13:8 | ok | ok |  | GI / GII absent | Faithful. |
| 13:9 | ok | ok |  | GI-A / GII absent | Faithful; "the holy city" follows A (hagia) against B (hagiou, "city of the Holy One"). |
| 13:10 | ok | ok |  | GI / GII substantial | Faithful; "with goodness" is a stiff rendering of agathōs ("worthily, well"), and "forever" compresses "for all the generations of the age". |
| 13:11 | ok | ok |  | GI-A / GII substantial | Faithful; "will praise you, and sing songs of rejoicing" follows A (ainesousin soi kai dōsousin agalliasin) against B ("will give you exultation"). |
| 13:12 | ok | ok |  | GI / GII substantial | Faithful. |
| 13:13 | ok | ok |  | GI / GII minor | Faithful. |
| 13:14 | ok | ok |  | GI-A / GII minor | Faithful; "they will be made glad forever" follows A's plural, leaving "my soul" to begin 13:15. |
| 13:15 | ok | ok |  | GI-A / GII minor | Faithful; "Let my soul bless" = A's eulogeitō. |
| 13:16 | minor | minor | accuracy | GI / GII substantial | The Greek pairs "your walls" with "precious stone" and "the towers and battlements" with "pure gold". WEB-C/RV's punctuation ("sapphires, emeralds, and precious stones; your walls and towers and battlements with pure gold") moves the walls into the gold clause. |
| 13:17 | ok | ok | (G1) | GI / GII minor | Faithful ("Ophir" for Soupheir is the standard identification). |
| 13:18 | ok | ok |  | GI-A / GII substantial | Faithful to A's eis pantas tous aiōnas ("forever"), with "you" supplied for Jerusalem; B reads "who has exalted all the ages" (NETS). |
| 14:1 | ok | ok |  | GI / GII substantial | Faithful. |
| 14:2 | ok | ok | (G2) | GI / GII substantial | Faithful; "fifty-eight" follows B (A has 80). |
| 14:3 | ok | ok |  | GI-A / GII substantial | Faithful; "the six sons of his son" follows A's hex huious. |
| 14:4 | ok | ok |  | GI / GII substantial | Faithful; GI names Jonah. |
| 14:5 | ok | ok |  | GI-A / GII substantial | Faithful; "forever" follows the B-corrector margin and A's addition (eis pasas tas geneas tou aiōnos). |
| 14:6 | ok | ok |  | GI / GII substantial | Faithful. |
| 14:7 | ok | ok |  | GI / GII substantial | Faithful. |
| 14:8 | ok | ok |  | GI / GII substantial | Faithful. |
| 14:9 | ok | ok |  | GI / GII substantial | Faithful. |
| 14:10 | ok | ok | (G1, G2) | GI-A / GII substantial | Faithful; "Aman" and "Achiacharus was saved" follow A (B reads "Adam" and "he saved Achiacharus"); NETS GI also reads Haman. "Manasses" is GI's name (GII: "by my giving alms Ahikar escaped"). |
| 14:11 | ok | ok |  | GI / GII substantial | Faithful; "Tobias" is supplied as the subject of "buried". |
| 14:12 | ok | ok |  | GI / GII minor | Faithful. |
| 14:13 | ok | ok |  | GI / GII minor | Faithful. |
| 14:14 | ok | ok |  | GI-A / GII substantial | Faithful; "one hundred twenty seven" follows A (+eikosi) against B's 107; NETS GI has 127. |
| 14:15 | ok | ok |  | GI / GII substantial | Faithful; WEB-C (with RV) omits the closing "Amen" of B and A, a scribal subscription. "Nebuchadnezzar and Ahasuerus" is GI's reading. |
