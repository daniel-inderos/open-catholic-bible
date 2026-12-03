---
title: Catholic translation policy
version: "0.1"
status: draft
date: "2026-12-02"
---

# Catholic translation policy

> **DRAFT v0.1 (2 December 2026). Open to correction.** This is a first draft written to guide AI-assisted
> reviews. It has not been examined by a priest, bishop or biblical scholar, and it has no ecclesiastical
> approval of any kind. Every rule below is **provisional**. Corrections from priests, religious, catechists and
> scholars are wanted; see [§2](#2-how-to-propose-a-correction). Places where this draft is unsure of a fact are
> marked **(verify)** and collected in [§13](#13-claims-marked-verify).

Section numbers (§) are stable identifiers. Reviews cite them, so a section is never renumbered: a withdrawn
section is marked *withdrawn* and a new one gets the next free number.

## 1. Purpose and scope

1.1 This policy says how the Open Catholic Bible decides what the English should say: which original-language
texts it follows, how it renders the divine name and a set of doctrinally sensitive passages, what register it
aims for, and how disputed readings are recorded. It applies to every review of the World English Bible, Catholic
Edition (WEB-C) and to any revised text that comes out of those reviews.

1.2 The project's text is not a liturgical translation. Liturgiam Authenticam (LA, 2001) governs translations for
the liturgy, but this policy adopts its principles as a guide wherever they bear on a Bible for reading, study and
prayer, because a Catholic reader should not meet a different Bible in church and at home without reason (LA
no. 36 encourages a full Bible that corresponds to the lectionary text).

1.3 The policy is conservative. WEB-C is a careful public-domain text; a rule here is a reason to flag a verse
only where the original-language text, read in the Church's tradition, actually requires something different.
Stylistic preference alone is not a flag (see the project README, *Principles*).

## 2. How to propose a correction

2.1 Open a GitHub issue at <https://github.com/daniel-inderos/open-catholic-bible/issues> with the label
`policy`. Name the section (for example "§8.3"), say what should change, and give your reasons: the Hebrew or
Greek, a Church document, or published scholarship. Cite copyrighted works; do not paste long extracts.

2.2 Or open a pull request that edits `docs/translation-policy.md` (and `docs/glossary.json` if a key term is
affected). Keep section numbers stable (see the note above §1). Add a line to the change log in §14.

2.3 If you are a priest, deacon, religious or a scholar and are willing to be named as a reviewer of this policy,
say so in the issue. Reviewers' names and decisions will be recorded with the section they reviewed.

2.4 Contributions are dedicated to the public domain under CC0 1.0, like the rest of the project's own work.

## 3. The governing rule: people decide

3.1 **AI is advisory.** AI models review verses, flag problems, propose wording and adjudicate disagreements
between reviews. All of that is a draft. No AI output changes the text.

3.2 **A qualified human decides every change.** Each change to the revised text must be approved by a named,
qualified person (for doctrinally sensitive passages, §8, ideally a Catholic biblical scholar or a priest with the
relevant languages), and the decision is recorded in the repository with the reviewer's name, the date, the
reason and the policy section relied on.

3.3 **No claim of approval.** Nothing produced by this project claims an *imprimatur*, *nihil obstat*, or any
other ecclesiastical approval, and nothing may be presented as approved by the Church.

3.4 **Approval is a separate, future track.** Canon 825 §1 of the 1983 Code of Canon Law requires that books of
Sacred Scripture be approved by the Apostolic See or a conference of bishops, and that vernacular translations
also be approved by that authority and carry necessary and sufficient annotations. Canon 825 §2 allows Catholics,
with the permission of the conference of bishops, to prepare and publish annotated translations in collaboration
with other Christians. Seeking approval would require an ecclesiastical sponsor, a finished human-reviewed text
and suitable notes. This policy is written so that such a request would be possible later; it does not start one.

3.5 **This policy is itself subject to the same rule.** It was drafted with AI assistance and is provisional until
reviewed by qualified people.

## 4. Base texts

### 4.1 Protocanonical Old Testament (Hebrew and Aramaic)

4.1.1 The base text is the Masoretic Text as represented by the **Westminster Leningrad Codex**, taken from the
**Open Scriptures Hebrew Bible** (morphhb: WLC text, public domain; lemmas and morphology CC BY 4.0). Where the
Masoretes mark a *qere*, the reading text is the *qere*; the *ketiv* is recorded in the data (as already done for
Ruth).

4.1.2 Dei Verbum no. 22 asks for translations "especially from the original texts", and LA no. 24 requires that
translations be made directly from the Hebrew, Aramaic or Greek rather than from other translations. Reviews
therefore judge the English against the Hebrew, not against the Vulgate or another English version.

### 4.2 When a Greek (Septuagint) or Latin (Vulgate, Nova Vulgata) reading may be preferred

4.2.1 A reading of the Septuagint (LXX), the Vulgate or the Nova Vulgata may be preferred to the Masoretic Text
only when one of the following holds, and a reviewer must say which:

- **(a) Textual:** the Hebrew is evidently damaged or unintelligible, and an ancient version or a Qumran manuscript
  attests a better text. This is ordinary textual criticism (§9) and is footnoted.
- **(b) Canonical and liturgical:** for the delimitation of the canonical text, and where manuscript traditions
  differ, LA no. 37 makes the Nova Vulgata the point of reference for liturgical translation. The project follows
  the same tradition where a choice of text form is open (see the deuterocanonical books below).
- **(c) Interpretive tradition:** where the Hebrew genuinely admits more than one rendering, LA no. 41(a) and (b)
  advise being guided by the Nova Vulgata and consulting the Septuagint, so that the translation can carry the
  traditional Christological, typological and spiritual sense of texts such as the Psalms and the readings of the
  principal feasts. This permits choosing among renderings the Hebrew can bear; it never permits translating words
  that are not there.

4.2.2 **Every such choice is flagged and footnoted.** The footnote names the source of the reading (e.g. "Greek",
"Latin", "Hebrew reads ...") and the review record cites this section. A silent switch of base text is itself an
error (compare the review issue type `silent recension mixing`).

### 4.3 Deuterocanonical books and the Greek parts of Esther and Daniel

4.3.1 The deuterocanonical books (Tobit, Judith, 1-2 Maccabees, Wisdom, Sirach, Baruch, and the Greek parts of
Esther and Daniel) are translated from the Greek (the Catholic canon of 73 books; Catechism no. 120). The Greek
text used must be openly licensed or public domain. For the pilot this is Swete's edition (1907, public domain) in
open digitizations; see `LICENSES.md`.

4.3.2 **Tobit.** Tobit survives in two Greek forms: GI, the short text (Codex Vaticanus, with Alexandrinus), and
GII, the long text (Codex Sinaiticus), which the Qumran fragments of Tobit support.

- *What the project does now.* WEB-C's Tobit is a light modernization of the Revised Version (1895) Apocrypha and,
  like it, translates **GI**. The data (`data/tobit.aligned.json`) align each WEB-C verse with Swete's Vaticanus
  text plus Swete's apparatus, and show Swete's Sinaiticus text (GII) alongside, with an explicit versification
  table (`data/versification/tobit.json`). Reviews judge WEB-C's accuracy **against GI** (GI readings attested by
  Alexandrinus count as GI), record per verse how far GII differs, and flag any place where WEB-C silently
  imports a GII or Vulgate reading.
- **Target text: GI, the short text.** The project follows its base text's choice: WEB-C translates GI and the
  data align WEB-C to GI, so the revised Tobit is a translation of GI (Vaticanus, read together with the GI
  witnesses in Swete's apparatus, chiefly Alexandrinus). Every suggested revision for a Tobit verse must translate
  GI.
- **No cross-recension suggestions.** A suggestion may not import GII wording into a GI-based verse (or GI wording
  into a GII-based verse, should the target ever change). GII readings belong in the review's note or
  alternatives, never in the suggested text. A reviewer or adjudicator who meets a suggestion that crosses
  recensions marks it **invalid** (it is not a candidate for adoption, whatever its merits). *Known example:* at
  Tobit 3:16 GI reads "before the glory of the great Raphael" and GII "before the glory of God"; WEB-C's "the great
  God" already mixes the two, and one pilot review's suggestion kept GII's "God". The valid GI options were to
  translate GI as transmitted, or, if GI is judged corrupt, to propose an emendation of GI as a `textual choice`
  (§9) for a human to decide, with GII cited as evidence in the note.
- *Why not GII.* The Nova Vulgata's Tobit follows the long text: at places checked for this draft it has forty
  days at 1:21, four servants at 9:2 and Nadab at 11:18, all GII readings where GI has fifty-five days, one servant
  and Nasbas. NABRE also follows GII, and LA no. 37 would point a liturgical translation the same way (§4.2.1(b)).
  Switching the whole book to GII is therefore a live option, but it would mean a new alignment and new reviews,
  not verse-by-verse changes. It is **reserved for a human, book-wide decision**; until then the target is GI.
- The Vulgate (Jerome's) Tobit is a different, freer text with its own numbering. It is not mapped and is not a
  base text.

4.3.3 **Sirach.** The base is the Greek translation, including the translator's Prologue. Hebrew manuscripts
(Cairo Geniza, Masada, Qumran) cover much of the book. A Hebrew reading may be preferred under §4.2.1(a) where the
Greek is evidently corrupt, and is then footnoted. The expanded Greek and Latin form (often called GII) and its
extra lines are given in footnotes, not silently merged. The Greek manuscripts transpose two blocks in chapters
30-36 relative to the Latin and Hebrew order used in English Catholic Bibles; the project follows the order of
WEB-C and maps the Greek numbering in a versification table (exact ranges: verify when Sirach is aligned).

4.3.4 **Esther.** The Hebrew (Masoretic) text is the base for the parts it contains; the Greek additions (usually
lettered A-F) are translated from the Greek and kept in their narrative positions. The Greek also differs from the
Hebrew within the shared chapters, and there are two Greek forms (the Septuagint text and the so-called
Alpha-text); the Septuagint text is the one used. *Current state:* WEB-C translates the whole book from the Greek,
marks the additions with square brackets and merges them into existing verses (1:1, after 3:13, 4:17, 8:12 and
10:3), as its introduction explains. A review of Esther must therefore align WEB-C with both the Hebrew and the
Greek, and record which one each verse follows.

4.3.5 **Daniel.** The Hebrew and Aramaic text is the base for the protocanonical chapters. The Greek additions
(the Prayer of Azariah and the Song of the Three Young Men, inserted as 3:24-90 in Catholic numbering; Susanna,
chapter 13; Bel and the Dragon, chapter 14) are translated from the Greek of Theodotion, the form the Church has
traditionally read, with significant Old Greek differences footnoted. WEB-C's "Daniel (Greek)" has fourteen
chapters and a 97-verse chapter 3, consistent with the 3:24-90 insertion.

4.3.6 **Baruch.** Greek. Chapter 6 is the Letter of Jeremiah, as in the Vulgate and in WEB-C.

4.3.7 **1-2 Maccabees.** Greek. The Hebrew original of 1 Maccabees is lost; 2 Maccabees was written in Greek.

4.3.8 **Wisdom.** Greek, its original language.

4.3.9 **Judith.** Greek. The Vulgate is a markedly different, shorter text and is not a base text.

### 4.4 New Testament

4.4.1 *Current state.* WEB-C's New Testament follows the **Byzantine Majority Text** (its preface says so, and its
footnotes mark readings of the Textus Receptus and the Nestle-Aland/UBS critical text). Like Tobit, it will first
be reviewed against the Greek it actually translates, so that the review measures WEB-C's accuracy, not its choice
of text.

4.4.2 *Provisional rule for the revised text.* Where the Byzantine text and the modern critical text differ, the
revised text follows the **critical text**, as modern Catholic translations do, and footnotes the Byzantine
reading where it matters to readers (e.g. Luke 1:28, where the Byzantine text adds "Blessed are you among women",
which the critical text and the Nova Vulgata have only at 1:42). The openly licensed critical edition to be used
has not been chosen; candidates must be vetted for license as carefully as the Tobit sources were (see
`LICENSES.md`). Where critical consensus is lacking, the choice reflected in the Nova Vulgata is given particular
weight (LA no. 38).

### 4.5 Versification

4.5.1 References in the data and reviews use **WEB-C's own chapter and verse numbers**, so that a reference never
changes meaning between reviews.

4.5.2 Wherever WEB-C's numbering differs from the original-language edition, a hand-maintained table in
`data/versification/<book>.json` maps the two, as is already done for Tobit (WEB-C follows the RV's verse
divisions, which differ from Swete/Rahlfs at 1:6-7, 1:16-17, 5:4-6:17, 7:8-18, 8:8-9 and 13:14-15). The alignment
script checks that every original-language word is assigned to exactly one English verse.

4.5.3 Known cases still to map: Psalm titles (counted as verses in Hebrew, unnumbered in WEB-C) and the Greek and
Latin psalm numbering; Joel and Malachi chapter divisions; Esther's additions; Daniel 3; Sirach 30-36.

4.5.4 Whether the published text adopts the Nova Vulgata's verse numbering (LA no. 37 calls this helpful though
not obligatory) is deferred to the human-review stage.

### 4.6 The Vulgate and the Nova Vulgata

4.6.1 **Role: a witness, not the base text.** The Vulgate and the Nova Vulgata are consulted as witnesses to the
text and, above all, to how the Church has read it: LA no. 24 calls the Nova Vulgata an auxiliary tool for
maintaining the Latin tradition of interpretation, no. 37 makes it the point of reference for the extent of the
canonical text, no. 38 gives its choices weight where critical consensus is lacking, and no. 41(a) advises being
guided by it when choosing among possible renderings. Divino Afflante Spiritu (nos. 20-22) explains that the
Vulgate's authenticity is juridical, for public use in the Latin Church, and does not diminish the authority of
the original texts.

4.6.2 **Not the base text unless a book says so.** No book in this project is currently translated from the
Latin. If that ever changes for a book, §4.3 will say so for that book, explicitly.

4.6.3 **When its reading may be followed.** Only under §4.2.1: (a) as textual evidence where the Hebrew or Greek is
damaged; (b) for the extent and arrangement of the canonical text; (c) to choose, among renderings the original
can bear, the one that carries the Church's traditional reading. A Latin reading is never used to add words the
original does not have.

4.6.4 **How it is footnoted and recorded.** The footnote names the source ("Latin (Nova Vulgata): ...", or
"Vulgate" for Jerome's text and its Clementine edition) and gives what the Hebrew or Greek has. The review record
uses the issue type `textual choice` and cites §4.6 together with the §4.2.1 ground relied on.

## 5. The divine name

5.1 **YHWH is rendered "the LORD"**, with LORD set in small capitals where typography allows (on the website it is
shown as small capitals). When YHWH follows *Adonai* ("Lord"), it is rendered "GOD" in the same style ("the Lord
GOD"). *YHWH tseva'ot* is "the LORD of hosts".

5.2 The name is never written "Yahweh", "Jehovah" or with any vocalization, in the text or in headings. A footnote
may explain that LORD stands for the four-letter name.

5.3 Grounds: LA no. 41(c) directs that the tetragrammaton, rendered *Dominus* in Latin, be rendered by a word
equivalent in meaning, following a tradition already visible in the Septuagint. A 2008 letter of the Congregation
for Divine Worship to bishops' conferences on "the name of God" directed that the tetragrammaton not be vocalized
in the liturgy and be rendered by the equivalent of *Adonai*/*Kyrios* (details: verify). The Catechism explains
the tradition of reading YHWH as *Adonai*/*Kyrios*, "Lord" (nos. 209 and 446).

5.4 *WEB-C's existing practice already conforms.* The "Classic" WEB writes "Yahweh"; WEB-C writes `LORD` in capitals
(`GOD` after "Lord"), with a footnote explaining that the capitalized word translates God's
proper name (e.g. Ruth 1:6, its first occurrence in Ruth). The revised text keeps this and only changes the typography to small capitals.

5.5 Other names: *Elohim* "God"; *El Shaddai* / *Shaddai* "God Almighty" / "the Almighty" (as WEB-C in Ruth 1:20-21);
*'Elyon* "the Most High". In Greek books and the New Testament, *Kyrios* is "Lord" (ordinary case), including in
Old Testament quotations, since the Greek does not distinguish.

5.6 In this pilot the data keep WEB-C's spelling (`LORD`); the website renders it in small capitals.

## 6. Gender language

6.1 **Keep generic terms where the original uses them.** Where the Hebrew *'adam*, the Greek *anthrōpos* or a
masculine generic expresses the relation of the individual to the whole human family, the translation keeps that
property (LA no. 30). "Man" and "mankind" remain available for *'adam*/*anthrōpos*; "human being", "person" or "one"
are acceptable where no such interplay is at stake.

6.2 **No mechanical solutions.** Do not systematically turn singulars into plurals, split a collective term into
"he or she", or substitute abstract nouns to avoid a masculine pronoun (LA no. 31). Example: Psalm 1:1 has a
singular ("the man"), and the singular stays.

6.3 **Do not obscure Christological or typological readings.** "Son of man" is rendered exactly wherever it occurs,
including Psalm 8:4, which Hebrews 2:6-8 applies to Christ (LA no. 31(b) and no. 41). Likewise "the woman" and "her
offspring" in Genesis 3:15 (§8.5), and the singular "he" where the New Testament reads a text of Christ.

6.4 **God** is referred to with masculine pronouns, following the tradition and established usage of English (LA
no. 31(a)). "Fathers" referring to the patriarchs or kings stays "fathers" (no. 31(c)); elsewhere *patēr* /
*pateres* meaning forebears may be "ancestors" (a Tobit book-wide issue). The Church may be "she" (no. 31(d)).
Angels, demons and pagan gods keep the grammatical gender of the original where possible (no. 31(f)).

6.5 **Kinship words keep their gender** when context makes it clear (no. 31(e)): "brother", "sister", "son",
"daughter".

6.6 **adelphoi in address.** In the epistles and Acts, the plural *adelphoi* addressing a congregation is rendered
"brothers" by default. "Brothers and sisters" is permitted **only where the context clearly includes both** (for
example, a passage that names women among those addressed, or a letter to a whole community where nothing limits
the address to men), and the choice is footnoted ("Greek *adelphoi*"). It is not used where the Greek itself
specifies men (*andres adelphoi*, e.g. Acts 2:29; 13:26). This rule is
**provisional** and is one of the first sections that needs human review. For the "brothers" of Jesus see §8.2.

## 7. Register and consistency

7.1 **Modern, dignified, readable, proclaimable.** The English should be current, clear when read aloud in church,
and free of both archaism and slang. LA asks for language that is easily understood yet preserves dignity, beauty
and doctrinal precision (no. 25), and warns against servile adherence to passing fashions of speech (nos. 27, 32).

7.2 **Archaism.** Avoid "thee/thou", "-eth", "behold" as a routine connective, "meat" for food, "alms deeds",
"Bethlehem Judah" and the like. **Exception:** fixed phrases the faithful know from the liturgy and from devotional
prayer are kept (LA no. 40), e.g. "Behold, the Lamb of God" (John 1:29), "Behold, the handmaid of the Lord" (Luke
1:38, where WEB-C has "servant"), "Woman, behold, your son" (John 19:26). Hebrew *hinneh* and Greek *idou* are
otherwise rendered by context ("look", "see", "here is", "now", or not at all).

7.3 **Slang and informality.** WEB-C's preface describes its style as informal, spoken English that uses
contractions freely. The revised text keeps contractions natural in dialogue but avoids them in narration,
prayer, hymns, laws and solemn discourse. Existing contractions are not flagged verse by verse; this is a
book-wide decision.

7.4 **Consistency of key terms.** One Hebrew or Greek term of theological weight gets one English rendering
throughout a book (and, where possible, the canon), unless context clearly requires otherwise, in which case the
variation is deliberate and noted. The glossary (§10 and `docs/glossary.json`) is the list of such terms. Concrete
images and anthropomorphisms ("hand", "arm", "face", "flesh", "seed", "visit") are translated concretely, not
abstracted (LA no. 43); explanatory additions are avoided (no. 28).

7.5 **Proper names.** One spelling per person or place throughout the Bible, following the form most familiar
from Catholic usage unless that would misrepresent the original. Until a book-wide decision is made, WEB-C's
spelling is the baseline and inconsistencies within WEB-C are flagged (e.g. *Ioudas* in Mark 6:3 is "Judah" but in
Matthew 13:55 "Judas"). The Tobit names (WEB-C keeps the RV's forms such as Achiacharus, Azarias, Asmodaeus,
Enemessar, Sarchedonus) are a pending book-wide question; see the glossary.

7.6 **Capitalization.** Pronouns referring to God are not capitalized (WEB-C's practice); titles and divine names
are (LA no. 33 asks that honorific capitalization be kept where the language allows).

## 8. Doctrinally sensitive passages

For each passage: the issue, the original-language terms, how two approved Catholic translations render it, how
WEB-C renders it, and the provisional rule. "RSV-2CE" is the Revised Standard Version, Second Catholic Edition
(Ignatius Press, 2006); "NABRE" is the New American Bible, Revised Edition (2011). Their renderings are given as
short phrases for comparison only; where this draft is not certain of a rendering it says **(verify)**. WEB-C is
quoted from the eBible.org files. In every case the rule is provisional and the final wording is a human decision
(§3).

### 8.1 Luke 1:28: *kecharitōmenē*
<!-- books: LUK -->

- **Issue.** The angel's address to Mary is the scriptural root of "full of grace" and is cited by the Catechism in
  its teaching on the Immaculate Conception (nos. 490-491).
- **Original.** *chaire, kecharitōmenē* (perfect passive participle of *charitoō*, "to grace, to bestow favor"):
  one who has been, and remains, graced. Vulgate and Nova Vulgata: *Ave, gratia plena*.
- **RSV-2CE:** "Hail, full of grace". **NABRE:** "Hail, favored one". **WEB-C:** "Rejoice, you highly favored
  one!", and adds "Blessed are you among women!" (Byzantine text).
- **Rule.** "Hail, full of grace! The Lord is with you." Footnote: the Greek perfect participle; the alternative
  "favored one"; that *chaire* is also an invitation to rejoice. "Blessed are you among women" belongs at 1:42 and
  is footnoted at 1:28 as a Byzantine addition (§4.4.2).

### 8.2 The "brothers" of Jesus: *adelphoi*
<!-- books: MAT, MRK, LUK, JHN, ACT, 1CO, GAL -->

- **Passages.** Matthew 12:46-50; 13:55-56; Mark 3:31-35; 6:3; Luke 8:19-21; John 2:12; 7:3-10; Acts 1:14;
  1 Corinthians 9:5; Galatians 1:19.
- **Issue.** The Church teaches Mary's perpetual virginity and reads these "brothers and sisters" as close
  relatives (Catechism nos. 499-501; no. 500 identifies James and Joseph (Joses) as sons of another Mary, cf. Matthew 27:56).
- **Original.** *adelphos* / *adelphē*. Like Hebrew *'aḥ*, it covers kin more widely than siblings: Abram
  tells his nephew Lot "we are brothers" (Genesis 13:8; Septuagint *adelphoi*; cf. 14:14), and Tobit uses *adelphos*/*adelphē* for
  kinsmen and spouses (the Tobit reviews' book-wide issue on kinship terms).
- **RSV-2CE:** "brothers", "sisters". **NABRE:** "brothers", "sisters", with notes on the wider sense (verify note
  wording). **WEB-C:** "brothers", "sisters" (Mark 6:3 "brother of James, Joses, Judah, and Simon").
- **Rule.** Keep "brother(s)" and "sister(s)" in the text: the Greek says it, and "cousins" or "relatives" in the
  text would be interpretation passed off as translation. Add a footnote at the first occurrence in each Gospel
  (and at Mark 6:3) explaining the wider use of *adelphos* and pointing to the Church's teaching. Never render
  in a way that asserts that Mary had other children (e.g. "his mother's other sons").

### 8.3 Isaiah 7:14 and Matthew 1:23: *'almah* / *parthenos*
<!-- books: ISA, MAT -->

- **Issue.** Matthew 1:23 quotes Isaiah 7:14 in the Septuagint form as fulfilled in the virginal conception of
  Jesus (Catechism nos. 496-498; verify the exact number that cites Isaiah 7:14).
- **Original.** Hebrew *ha'almah*: "the young woman", a girl of marriageable age, not a technical term for virginity
  but used of unmarried girls (e.g. Rebekah in Genesis 24:43). Septuagint *hē parthenos*, "the virgin". Vulgate and
  Nova Vulgata: *virgo*. Matthew: *hē parthenos*.
- **RSV-2CE:** Isaiah "a virgin" (verify), Matthew "a virgin". **NABRE:** Isaiah "the young woman", Matthew "the
  virgin". **WEB-C:** Isaiah "the virgin", Matthew "the virgin".
- **Rule.** Isaiah 7:14: "the virgin" (keeping the article), under §4.2.1(c) and LA no. 41(a)-(b): the Hebrew can
  bear it, and the Septuagint, the Vulgate, the Nova Vulgata and Matthew's reading give it the Christological sense
  the Church has always heard here. Footnote: Hebrew *'almah* means a young woman of marriageable age; the Greek
  and Matthew 1:23 have "virgin". Matthew 1:23: "the virgin". This is one of the passages most in need of human
  review, because it chooses a rendering on interpretive grounds.

### 8.4 Matthew 16:18: *Petros* / *petra*
<!-- books: MAT, JHN, 1CO, GAL -->

- **Issue.** Christ's promise to Peter; the foundation of the Church's teaching on Peter's office (Catechism nos.
  552-553, 881).
- **Original.** *sy ei Petros, kai epi tautē tē petra oikodomēsō mou tēn ekklēsian*. *Petros* (masculine, a name)
  and *petra* (feminine, "rock") are a play on one word; in Aramaic both would be *kēpha*, the name Paul uses
  ("Cephas") and John 1:42 explains. Vulgate/Nova Vulgata: *Tu es Petrus, et super hanc petram*.
- **RSV-2CE:** "you are Peter, and on this rock I will build my church". **NABRE:** "you are Peter, and upon this
  rock I will build my church". **WEB-C:** "you are Peter, and on this rock I will build my assembly".
- **Rule.** "You are Peter, and on this rock I will build my Church." Footnote the wordplay (Greek *Petros* /
  *petra*; Aramaic *Kepha*). Do not render so as to separate the rock from Peter (e.g. "pebble" vs. "rock", or a
  paraphrase that makes the rock Peter's confession alone). *ekklēsia* is "church" here and wherever it denotes the
  Christian community (§8.8); WEB-C's "assembly" is flagged.

### 8.5 Genesis 3:15: "he", "it" or "she"
<!-- books: GEN -->

- **Issue.** The *protoevangelium*, the first announcement of the Redeemer, read in tradition with the Woman as
  Mary, the new Eve (Catechism nos. 410-411).
- **Original.** Hebrew: *hu' yeshufkha rosh*. *hu'* is masculine singular, agreeing with *zera'* ("seed, offspring"),
  which is masculine and can be collective or individual. The same verb *shuf* is used for both actions. The
  Septuagint has *autos* (masculine "he"), although *sperma* is neuter, which is read as pointing to an individual.
  Many Latin manuscripts and the Clementine Vulgate read *ipsa* ("she"), the basis of a long Marian tradition; the
  Nova Vulgata reads *ipsum* ("it", the offspring).
- **RSV-2CE:** "he shall bruise your head, and you shall bruise his heel". **NABRE:** "They will strike at your
  head, while you strike at their heel". **WEB-C:** "He will bruise your head, and you will bruise his heel."
- **Rule.** "He will strike your head, and you will strike his heel" (or "bruise" in both clauses; the same English
  verb for the same Hebrew verb). Keep the singular "he" (Hebrew *hu'*, Greek *autos*; LA no. 41) rather than "they",
  which loses the individual reading. Keep "the woman" and "her offspring" (or "seed"). Footnote: the Hebrew and
  Greek pronouns, the Latin *ipsa* tradition and its Marian reading, and the Nova Vulgata's *ipsum*. Do not put
  "she" in the text, since the Hebrew does not say it.

### 8.6 John 6: "eat" and *trōgō*; "true food"
<!-- books: JHN -->

- **Issue.** The Bread of Life discourse is the Gospel's teaching on the Eucharist (Catechism nos. 1336, 1384).
- **Original.** From 6:54 the verb shifts from *phagein* / *esthiō* ("eat") to *trōgō* (6:54, 56, 57, 58), a
  concrete verb ("chew, munch, feed on"). John also uses *trōgō* without special force in 13:18 (quoting Psalm
  41:9), so the shift should be noted, not exaggerated. 6:55: critical text *alēthēs brōsis ... alēthēs posis*
  ("true food ... true drink"); Byzantine *alēthōs* ("truly / indeed"). Nova Vulgata: *verus est cibus ... verus
  est potus*.
- **RSV-2CE:** 6:55 "food indeed ... drink indeed" (verify). **NABRE:** 6:55 "true food ... true drink"; *trōgō* is
  "eat" (verify). **WEB-C:** 6:54, 56 "eats", 6:57 "feeds on", 6:55 "food indeed ... drink indeed".
- **Rule.** *esthiō*/*phagein* "eat"; *trōgō* "feed on", consistently in 6:54-58, with a footnote on the change of
  verb. 6:55 "my flesh is true food, and my blood is true drink" (critical text; footnote the Byzantine reading).
  Never weaken to metaphor in the text ("take me in", "believe in me").

### 8.7 Romans 3-5: justification, *pistis Christou*, Romans 5:12
<!-- books: ROM, GAL, PHP -->

- **Issue.** The language of justification is where Catholic and Protestant readings have historically diverged
  (Council of Trent, Session VI; Catechism nos. 1987-1995). A Catholic translation must render Paul accurately
  without importing either side's systematic vocabulary.
- **Original.**
  - *dikaioō* "justify"; *dikaiosynē* "righteousness" (also "justice"); *dikaios* "righteous, just".
  - *pistis Iēsou Christou* (Romans 3:22, 26; Galatians 2:16; Philippians 3:9): grammatically "faith of Jesus
    Christ"; read either as "faith in Christ" (objective genitive) or "the faithfulness of Christ" (subjective
    genitive).
  - Romans 3:28 *dikaiousthai pistei anthrōpon chōris ergōn nomou*: no word for "alone".
  - Romans 5:12 *eph' hō pantes hēmarton*: most modern scholarship reads "because all sinned"; the Vulgate *in quo
    omnes peccaverunt* ("in whom all sinned") shaped the Western, Augustinian reading. The Church's doctrine of
    original sin is taught from the whole passage (5:12-21) and does not stand or fall on this phrase (Catechism
    nos. 402-404).
- **RSV-2CE:** 3:22 "through faith in Jesus Christ"; 3:28 "justified by faith apart from works of law"; 5:12
  "because all men sinned". **NABRE:** 3:22 "through faith in Jesus Christ" (verify any note); 3:28 "justified by
  faith apart from works of the law"; 5:12 "inasmuch as all sinned" (verify). **WEB-C:** 3:22 "through faith in
  Jesus Christ"; 3:28 "justified by faith apart from the works of the law"; 5:12 "because all sinned".
- **Rule.** *dikaioō* is always "justify" (in Paul and in James, §8.10, so readers can see they use the same verb);
  *dikaiosynē* is "righteousness" in Paul, with "justice" kept for contexts of judgment where English requires it,
  and the variation noted. *pistis Christou*: "faith in Christ" in the text, footnote "or the faithfulness of
  Christ". Never add "alone" or "only" to Romans 3:28 or elsewhere in Paul. Romans 5:12: "because all sinned" (or
  "inasmuch as all sinned"), footnote the Latin *in quo* and its place in the tradition.

### 8.8 *presbyteros*, *episkopos*, *diakonos*, *ekklēsia*
<!-- books: MAT, ACT, ROM, 1CO, PHP, 1TI, TIT, JAS, 1PE, 2JN, 3JN, REV -->

- **Issue.** These words name the Church's ordained ministries (Catechism no. 1554 on the three degrees of
  bishops, presbyters and deacons), but in the New Testament they are still also ordinary words ("old man", "overseer",
  "servant"). A translation must not read the later, fully developed offices into every occurrence, nor erase them.
- **Original.** *presbyteros* "elder, older man; presbyter"; *episkopos* "overseer; bishop"; *diakonos* "servant,
  minister; deacon"; *ekklēsia* "assembly; church".
- **RSV-2CE:** "elders" (Acts 14:23; James 5:14); "bishop(s)" (Philippians 1:1; 1 Timothy 3:2); "deacons" (1 Timothy
  3:8); Romans 16:1 Phoebe "deaconess"; Acts 20:28 "guardians" (verify all RSV-2CE readings here). **NABRE:**
  "presbyters" (Acts 14:23; Titus 1:5; James 5:14); "bishop" (1 Timothy 3:2), "overseers" (Acts 20:28; Philippians
  1:1); Romans 16:1 "minister" (verify). **WEB-C:** "elders", "overseer(s)", "servants" (also for 1 Timothy 3:8 and
  Philippians 1:1), "assembly" for *ekklēsia* throughout.
- **Rule (provisional).**
  - *ekklēsia*: "church" wherever it denotes the Christian community, local or universal; "assembly" only for
    secular or Old Testament gatherings (e.g. Acts 19:32, 39, 41; Acts 7:38).
  - *presbyteros*: "elder(s)" for age and for Jewish elders; "presbyter(s)" where it names an office in the church
    (Acts 14:23; 15; 20:17; 1 Timothy 5:17, 19; Titus 1:5; James 5:14; 1 Peter 5:1), with a first-occurrence note
    ("or elders").
  - *episkopos*: "bishop" where it names the church office (Philippians 1:1; 1 Timothy 3:2; Titus 1:7), with a note
    ("or overseer"); "overseer" in Acts 20:28 and 1 Peter 2:25 (of Christ) where the function is meant.
  - *diakonos*: "deacon(s)" where it names an office alongside bishops (Philippians 1:1; 1 Timothy 3:8, 12);
    "servant" or "minister" elsewhere. Romans 16:1 (Phoebe): "minister" with a note giving the Greek; this verse is
    reserved for human decision.

### 8.9 Other Marian texts: Luke 1:42, 1:48; John 2:4; John 19:26-27; Revelation 12
<!-- books: LUK, JHN, REV -->

- **Luke 1:42.** *eulogēmenē sy en gynaixin, kai eulogēmenos ho karpos tēs koilias sou*. RSV-2CE "Blessed are you
  among women, and blessed is the fruit of your womb"; NABRE "Most blessed are you among women, and blessed is the
  fruit of your womb"; WEB-C the same as RSV-2CE. **Rule:** keep "Blessed ... blessed" (one Greek verb, twice) and
  "the fruit of your womb" (concrete, LA no. 43; the words of the Hail Mary, LA no. 40). Do not flatten to "your
  child".
- **Luke 1:48.** *makariousin me pasai hai geneai*. RSV-2CE "all generations will call me blessed"; NABRE "all ages
  call me blessed" (verify); WEB-C "all generations will call me blessed". **Rule:** "all generations will call me
  blessed"; footnote that *makarizō* here differs from *eulogeō* in 1:42.
- **John 2:4.** *ti emoi kai soi, gynai?* RSV-2CE "O woman, what have you to do with me?"; NABRE "Woman, how does
  your concern affect me?"; WEB-C "Woman, what does that have to do with you and me?" **Rule:** keep "Woman": it
  is a respectful address (Jesus uses it from the cross, 19:26) and ties John's Gospel to "the woman" of Genesis 3:15
  and Revelation 12 (LA no. 41). Do not soften to "Dear woman" or "Mother". Render the idiom literally ("what is
  that to me and to you?") and footnote that it is a Semitic idiom whose tone depends on context, not a rebuke.
- **John 19:26-27.** *Gynai, ide ho huios sou ... Ide hē mētēr sou*. RSV-2CE and NABRE both keep "Woman, behold,
  your son" and "Behold, your mother"; WEB-C "Woman, behold, your son!" / "Behold, your mother!" **Rule:** keep
  "Woman" and "Behold" (§7.2, a fixed devotional phrase).
- **Revelation 12.** *sēmeion mega ... gynē peribeblēmenē ton hēlion* (12:1); *huion arsen* (12:5). RSV-2CE
  "portent" (verify); NABRE "a great sign" (verify); WEB-C "A great sign was seen in heaven: a woman clothed with the
  sun", "a son, a male child". **Rule:** "a great sign", "a woman clothed with the sun", "a son, a male child".
  Do not decide in the text between the Marian and the ecclesial reading of the woman; the Church holds both, and a
  note may say so. Note that 11:19 (the ark of the covenant seen in heaven) leads directly into 12:1.

### 8.10 James 2:24
<!-- books: JAS -->

- **Original.** *ex ergōn dikaioutai anthrōpos kai ouk ek pisteōs monon*. The only place in Scripture where "faith"
  and "alone/only" stand together, and it denies justification by faith alone.
- **RSV-2CE:** "a man is justified by works and not by faith alone". **NABRE:** "a person is justified by works and
  not by faith alone" (verify). **WEB-C:** "by works a man is justified, and not only by faith".
- **Rule.** "A person is justified by works and not by faith alone." Use the same verb "justify" as in Paul (§8.7).
  Do not soften to "shown to be righteous".

### 8.11 1 Corinthians 11:27
<!-- books: 1CO -->

- **Original.** *hos an esthiē ton arton ē pinē to potērion tou kyriou anaxiōs, enochos estai tou sōmatos kai tou
  haimatos tou kyriou*. *ē* is "or", not "and"; *enochos* "liable, guilty, answerable for".
- **RSV-2CE:** "eats the bread or drinks the cup of the Lord in an unworthy manner will be guilty of profaning the
  body and blood of the Lord". **NABRE:** "will have to answer for the body and blood of the Lord" (verify).
  **WEB-C:** "eats this bread or drinks the Lord's cup in a way unworthy of the Lord will be guilty of the body and
  the blood of the Lord".
- **Rule.** Keep "or" (the Church's understanding of Christ received whole under either kind, Catechism no. 1390,
  verify). "Will be answerable for (or guilty of) the body and blood of the Lord"; do not add "profaning" in the text
  (a note may explain the sense). Catechism no. 1385 cites 1 Corinthians 11:27-29.

### 8.12 Matthew 26:26-28 (and the other institution narratives)
<!-- books: MAT, MRK, LUK, 1CO -->

- **Original.** *touto estin to sōma mou*; *touto gar estin to haima mou tēs diathēkēs* (Byzantine adds *kainēs*,
  "new"); *to peri pollōn ekchynnomenon eis aphesin hamartiōn*.
- **RSV-2CE:** "this is my body"; "this is my blood of the covenant, which is poured out for many for the forgiveness
  of sins". **NABRE:** "this is my body"; "my blood of the covenant, which will be shed on behalf of many for the
  forgiveness of sins" (verify). **WEB-C:** "this is my body"; "this is my blood of the new covenant, which is poured
  out for many for the remission of sins".
- **Rule.** "This is my body", "this is my blood": *estin* is "is", never "represents" or "means". "For many" (*peri
  pollōn*; the Church's liturgical translation also says "for many", verify the 2006 Congregation for Divine Worship
  letter on *pro multis*). "Covenant" with "new" only where the base text has *kainēs* (Luke 22:20; 1 Corinthians
  11:25), with the Byzantine reading at Matthew 26:28 and Mark 14:24 footnoted. "Forgiveness of sins".

### 8.13 Other passages to add

Candidates for the next revision of this section: Psalm 22:16 (Hebrew "like a lion" / Greek "they pierced");
Psalm 16:10; Isaiah 9:6; Micah 5:2; Matthew 1:25 ("until"); Luke 2:7 ("firstborn"); John 1:1, 14; John 20:22-23;
Acts 2:38; 1 Timothy 2:15; Hebrews 10:5 (Psalm 40:6 in the Greek); 2 Maccabees 12:42-46 (prayer for the dead);
Tobit 12:12, 15 (angelic intercession). Proposals are welcome (§2).

## 9. Disputed readings and textual criticism

9.1 **How to choose.** A reading of a different manuscript, version or edition replaces the base text (§4) only
for a reason stated in §4.2.1. The criteria are the usual ones: the reading best explains the others, it fits the
author's language and context, and it has early and diverse support. For passages without critical consensus,
give particular weight to the reading of the Nova Vulgata (LA no. 38). A difference from one manuscript alone (for
Tobit, from Vaticanus where Alexandrinus or the corrector supports WEB-C) is not a reason to change the text.

9.2 **When to footnote.** Footnote (a) every departure from the base text; (b) every reading that changes the
sense and that a reader will meet in other Catholic Bibles or in the liturgy (e.g. Luke 1:28, Matthew 26:28);
(c) every place where a doctrinally sensitive rendering (§8) chooses among possible meanings. Do not footnote
trivial orthographic variants.

9.3 **How to record it.** In a review's annotations, a verse whose problem is a choice of text gets the issue type
`textual choice` (or `silent recension mixing` when WEB-C made the choice without saying so), track `accuracy`
(§11.2), the reading chosen and its witnesses in the rationale, the proposed footnote in `footnote`, and the policy
section in the `policy` field (e.g. `["§4.2", "§9.2"]`). In a book with two text forms, an emendation is proposed
within the target form; the other form is cited as evidence, not imported (§4.3.2). A book-wide
choice of text form (e.g. Tobit GI vs. GII) is a global issue that cites §4.3. When a human reviewer decides, the
decision record names the reading adopted, the footnote text and the reviewer.

## 10. Key-term glossary

The machine-readable version is [`docs/glossary.json`](https://github.com/daniel-inderos/open-catholic-bible/blob/main/docs/glossary.json),
with each term's language, preferred and disallowed renderings, the books it applies to, and a note. It will feed
automated key-term and proper-name checks. "Flagged" renderings are not forbidden but require a reason.

| Term | Preferred | Disallowed / flagged | Notes |
|---|---|---|---|
| YHWH (Hebrew) | the LORD; GOD after "Lord" | disallowed: Yahweh, Jehovah | §5 |
| *Adonai YHWH* | the Lord GOD | disallowed: Lord Yahweh | §5.1 |
| *Shaddai* | the Almighty; God Almighty | | Ruth 1:20-21 |
| *hesed* | kindness, loyal love, steadfast love, mercy (by context) | flagged: lovingkindness, loving kindness | One rendering per context type; Ruth global issue |
| *go'el* (Ruth) | kinsman-redeemer; redeem; right of redemption | flagged: near kinsman, kinsman (for *go'el*) | Ruth global issue; WEB-C's "kinsman" in 3:2 renders a different word |
| *hinneh* / *idou* | look, see, here is, now, or untranslated | flagged: behold (except fixed phrases) | §7.2 |
| *kecharitōmenē* | full of grace | flagged: favored one, highly favored one | §8.1 |
| *adelphos*, *adelphoi* | brother(s); brothers and sisters only where §6.6 allows | disallowed: cousins (for the brothers of Jesus) | §6.6, §8.2 |
| *parthenos* / *'almah* (Isa 7:14) | virgin | flagged: young woman (in text) | §8.3 |
| *Petros* / *petra* | Peter / rock | disallowed: pebble | §8.4 |
| *ekklēsia* | church | flagged: assembly, congregation (for the Christian community) | §8.8 |
| *episkopos* | bishop (office), overseer (function) | | §8.8 |
| *presbyteros* | presbyter (office), elder (age, Jewish elders) | | §8.8 |
| *diakonos* | deacon (office), servant / minister | | §8.8 |
| *dikaioō* | justify | flagged: declare righteous, make righteous | §8.7, §8.10 |
| *dikaiosynē* | righteousness (justice where needed) | | §8.7 |
| *pistis* | faith; faithfulness (of God, or by context) | disallowed: faith alone (Rom 3:28) | §8.7 |
| *trōgō* (John 6) | feed on | | §8.6 |
| *amēn legō hymin* | Amen, I say to you | flagged: most certainly I tell you | Liturgical familiarity (LA no. 40); provisional |
| *huios tou anthrōpou* | Son of Man (NT); son of man (OT) | disallowed: human being, mortal | LA no. 31(b) |
| *eleēmosynē* (Tobit) | almsgiving (the practice), alms (the gift) | flagged: alms deeds, charity | Tobit global issue; provisional |
| *daimonion* (Tobit) | demon | flagged: evil spirit | Tobit global issue |

Proper names in Ruth and Tobit (WEB-C's spellings, with the Hebrew or Greek and the alternatives found in other
Catholic Bibles) are listed in `glossary.json`. Their status is provisional: WEB-C's spelling is the baseline until
the book-wide naming question is decided (§7.5).

## 11. How reviews use this policy

11.1 **The brief.** The review brief (generated by `scripts/make_brief.py`) includes the sections of this policy
that apply to the book under review and the glossary entries scoped to it.

11.2 **Two flag tracks.** Every flag belongs to exactly one track, recorded in the verse's `track` field:

- **`accuracy`**: the English does not say what the target text says. Meaning changed, words omitted or added,
  a mistranslation, an ambiguity silently resolved, or the wrong textual base (including silent recension
  mixing, §4.3.2, and undisclosed textual choices, §9). Issue types: `accuracy`, `omission`, `addition`,
  `ambiguity silently resolved`, `silent recension mixing`, `textual choice`.
- **`policy`**: the English is faithful but does not follow this policy's choices of style and wording: archaism
  (e.g. "Behold" for *hinneh*, §7.2), register (§7.1, §7.3), gender language (§6), consistency of key terms or
  names (§7.4, §7.5, the glossary), or the renderings prescribed for doctrinally sensitive passages (§8). Issue
  types: `archaism`, `register`, `gender language`, `consistency`, `key term`.

A flag with issues of both kinds is tracked as `accuracy`, and the policy issues are listed with it. A
`policy`-track flag is normally `minor`; `significant` is reserved for meaning, except where a §8 rule is at
stake. Keeping the tracks apart lets comparisons count them separately, so that agreement on accuracy is not hidden by
disagreement about style.

11.3 **Citing the policy.** When a flag relies on a rule in this policy, the reviewer cites the section in the
verse's `policy` field (e.g. `"policy": ["§8.1"]`) and may mention it in the rationale. Every `policy`-track flag
cites at least one section. An `accuracy` flag must rest on what the original says; a policy citation explains
which rendering the project prefers and is never a substitute for evidence.

11.4 **One suggestion, complete.** `suggested` is a single, complete replacement text for the verse (or the part
of it the flag concerns, stated as such in the rationale), ready to be adopted as is. It contains no inline
alternatives ("(or: ...)", "/"), no ellipses or truncation, no bracketed notes and no footnote text. Alternative
renderings go in the separate `alternatives` list; proposed footnotes in `footnote`.

11.5 **Stay in the target text.** A suggestion translates the book's target text (§4); for Tobit that is GI
(§4.3.2). For Greek books the reviewer records `recension.suggestion_follows`. A suggestion that crosses
recensions is invalid and must be flagged as such by anyone comparing or adjudicating reviews.

11.6 **Disagreeing with the policy.** A reviewer who thinks a rule is wrong for a verse says so in the rationale.
That is useful evidence for revising the policy, and it is how the policy gets better.

11.7 **Checks.** `scripts/build_review.py` checks that every cited section exists in this document and, for
reviews written to this brief (annotations with `"schema_version": 2`), that each flag has a valid track matching
its issue types, that suggestions contain no inline alternatives or ellipses, and that Greek-book suggestions stay
in the target recension.

## 12. Sources

Church documents (Vatican web addresses checked 2 December 2026):

- Second Vatican Council, Dogmatic Constitution on Divine Revelation ***Dei Verbum*** (18 November 1965), esp.
  nos. 11 (inspiration and truth), 12 (interpretation: the human authors' intention, literary forms, the unity of
  Scripture, the living Tradition and the analogy of faith), 13 (the "condescension" of divine wisdom) and 22
  (translations, especially from the original texts; the Septuagint and Vulgate; cooperation with other Christians).
  <https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19651118_dei-verbum_en.html>
- Pius XII, Encyclical ***Divino Afflante Spiritu*** (30 September 1943), esp. nos. 14-16 (study of the original
  languages and texts) and 20-22 (the authority of the Vulgate is juridical, for public use in the Latin Church,
  and does not diminish the authority of the original texts).
  <https://www.vatican.va/content/pius-xii/en/encyclicals/documents/hf_p-xii_enc_30091943_divino-afflante-spiritu.html>
- Congregation for Divine Worship and the Discipline of the Sacraments, Fifth Instruction ***Liturgiam
  Authenticam*** (28 March 2001), esp. nos. 24-25, 27-28, 30-33, 36-38, 40-43.
  <https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20010507_liturgiam-authenticam_en.html>
- Congregation for Divine Worship and the Discipline of the Sacraments, letter to the conferences of bishops on
  "the name of God" (29 June 2008; Prot. N. 213/08/L) (verify date, protocol number and an official URL).
- Congregation for Divine Worship and the Discipline of the Sacraments, letter on the translation of *pro multis*
  (2006) (verify date and reference).
- ***Nova Vulgata Bibliorum Sacrorum Editio***, promulgated by John Paul II with the Apostolic Constitution
  *Scripturarum Thesaurus* (25 April 1979); second typical edition 1986.
  <https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_index_lt.html>;
  constitution: <https://www.vatican.va/content/john-paul-ii/la/apost_constitutions/documents/hf_jp-ii_apc_19790425_scripturarum-thesaurus.html>
- ***Code of Canon Law*** (1983), can. 825.
  <https://www.vatican.va/archive/cod-iuris-canonici/eng/documents/cic_lib3-cann822-833_en.html>
- ***Catechism of the Catholic Church*** (2nd ed.; Latin typical edition 1997), nos. 101-141 (Sacred Scripture), 120 (canon), 209 and 446
  (the divine name), 402-404, 410-411, 490-501, 552-553, 881, 1336, 1384-1385, 1554, 1987-1995.
  <https://www.vatican.va/archive/ENG0015/_INDEX.HTM>

Translations compared (copyrighted; cited by short phrase only, never copied at length):

- ***Revised Standard Version, Second Catholic Edition*** (RSV-2CE). San Francisco: Ignatius Press, 2006.
- ***New American Bible, Revised Edition*** (NABRE). Confraternity of Christian Doctrine, 2011 (Old Testament
  translation 2010; New Testament revised 1986; Psalms revised 2010).
- ***World English Bible, Catholic Edition*** (WEB-C), eBible.org, public domain: the project's base text.
  <https://ebible.org/eng-web-c/>

Base texts and other sources: see `LICENSES.md`.

## 13. Claims marked "verify"

These statements are believed true but were not checked against a primary source for this draft. They must be
confirmed or corrected before this policy leaves draft status.

1. §5.3, §12: the 2008 Congregation for Divine Worship letter on the name of God: exact date (29 June 2008),
   protocol number (213/08/L), wording of its directives, and an official URL.
2. §8.12, §12: the 2006 Congregation for Divine Worship letter on *pro multis*: date, reference and content.
3. §8.3: RSV-2CE's rendering of Isaiah 7:14 ("a virgin"), and which Catechism paragraph cites Isaiah 7:14.
4. §8.2: the wording of NABRE's notes on the "brothers" of Jesus.
5. §8.6: RSV-2CE at John 6:55 and NABRE's rendering of *trōgō*.
6. §8.7: NABRE at Romans 3:22 (and any note on *pistis Christou*) and at Romans 5:12 ("inasmuch as all sinned").
7. §8.8: RSV-2CE at Acts 14:23, 20:28, Philippians 1:1, 1 Timothy 3:2, 3:8, James 5:14 and Romans 16:1; NABRE at
   Romans 16:1.
8. §8.9: NABRE at Luke 1:48; RSV-2CE and NABRE at Revelation 12:1.
9. §8.10: NABRE at James 2:24.
10. §8.11: NABRE at 1 Corinthians 11:27; Catechism no. 1390 on communion under one kind.
11. §8.12: NABRE at Matthew 26:28.
12. §4.3.3: the exact ranges of the Sirach 30-36 transposition.
13. §4.3.2: the Nova Vulgata's Tobit was checked at 1:21, 5:13, 9:2 and 11:18 only; that it follows GII
    throughout is an inference.

Checked for this draft against the primary text: Dei Verbum nos. 11-13, 22; Divino Afflante Spiritu nos. 14-16,
20-22; Liturgiam Authenticam nos. 24-43; can. 825; the Nova Vulgata at Genesis 3:15, Isaiah 7:14, Matthew 16:18,
Luke 1:28, 1:42 and John 6:55; WEB-C at every passage quoted.

## 14. Change log

- **v0.1, 2026-12-02.** First draft, AI-assisted; not yet reviewed by a qualified person. Includes, at the
  owner's request after an external review of the site: Tobit's target text stated (GI) and cross-recension
  suggestions forbidden (§4.3.2, §11.5); the position on the Vulgate and Nova Vulgata (§4.6); the accuracy and
  policy flag tracks (§11.2); single, complete suggestions (§11.4).
