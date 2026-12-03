# Open Catholic Bible (pilot)

An open, AI-assisted, modern-English **Catholic Bible (73 books)** released into the public domain under **CC0**, in which **every translation decision is documented per verse**.

The starting point is the **World English Bible, Catholic Edition** (WEB-C), which is already public domain. Rather than translating from scratch, the project reviews WEB-C verse by verse against the original-language texts, records what the original actually says, flags where the English drifts, archaizes or silently resolves an ambiguity, and proposes revisions — with the reasoning and the evidence saved as data alongside the text.

> **Status:** pilot on two books: **Ruth** (Hebrew; 4 chapters, 85 verses) and **Tobit** (Greek, deuterocanonical; 14 chapters, 244 verses). Nothing here is a finished translation. All review output is an AI-assisted first pass that needs human (ideally credentialed) review.

## What is in the pilot

| Path | What it is |
|---|---|
| `sources/web-c/` | WEB Catholic Edition USFM for Ruth + eBible.org copyright page (public domain). |
| `sources/morphhb/` | Open Scriptures Hebrew Bible `Ruth.xml` (Westminster Leningrad Codex + lemmas + morphology, CC BY 4.0) and its license. |
| `scripts/fetch_sources.sh` | Re-downloads the sources and checks SHA-256 hashes. |
| `scripts/align.py` | Parses USFM + OSIS and aligns English and Hebrew per verse → `data/ruth.aligned.json`. |
| `scripts/build_review.py` | Merges aligned text with review annotations, validates them, writes per-verse JSON + Markdown report. |
| `data/ruth.aligned.json` | One record per verse: WEB text and footnotes; Hebrew reading text (qere), written text (ketiv), every word with lemma + morphology, ketiv/qere variants. |
| `reviews/ruth.annotations.json` | **The only hand-edited review file**: verdict, issue type, literal Hebrew, suggested revision, rationale, confidence, cross-check result per verse; plus book-wide issues. |
| `reviews/ruth.review.json` | Generated: one complete record per verse (texts + review). |
| `reviews/ruth.review.md` | Generated: readable report. **Start here.** |
| `LICENSES.md` | Licenses of every input and of this project's own work. |
| `docs/translation-policy.md` | **Draft** Catholic translation policy (v0.1): base texts, the divine name, gender language, register, doctrinally sensitive passages, textual decisions, flag tracks. Rendered on the site at `/policy/`. |
| `docs/glossary.json` | The policy's key terms and the Ruth/Tobit proper names as data (preferred / disallowed / flagged renderings, scope, WEB-C's current form), for automated checks. |
| `scripts/make_brief.py` | Generates the review brief for a book from the policy and glossary. |
| [`reviews/prompts/`](reviews/prompts/) | **The verbatim prompt each model received** for each review run and for the adjudication, exported from T3 Code, with [`index.json`](reviews/prompts/index.json) recording model, provider, effort setting and creation time. Claude Opus 5.5's effort setting was not recorded. Published on the site at `/prompts/`. |
| `reviews/manifest.json` | Provenance manifest (`scripts/build_manifest.py`): for every review, comparison, adjudication, prompt, human-verdict and policy file, the first and last commit (hash, ISO date with offset) and a SHA-256 of its contents, so the site can show the ordering without git history. Commit dates are author-controlled; see the Method page. |
| `reviews/derived/` | Generated, never hand-edited: `tracks.json` (every existing flag retro-classified into the accuracy or policy track, `scripts/tracks.py`), `suggestions.json` (suggestions normalized under policy §11.4, `scripts/check_suggestions.py`), `stats.json` (**every count the site and this README show**, `scripts/build_stats.py`). |
| `reviews/human/` | Human verdicts on AI flags (`ruth.json`, empty until a person fills it in; `schema.json`). |
| `docs/review-packets/` | Printable reviewer packet for the Ruth verses all three models flagged (`ruth-unanimous.md`, `.csv`; also at `/review-packet/ruth/`). `scripts/make_review_packet.py`. |
| `licenses.json` | One license per file, machine-readable; checked by `scripts/audit_licenses.py`. `scripts/export_english.py` writes English-only text (no Greek or Hebrew) for the planned CC0 release. |

### Tobit (Greek)

| Path | What it is |
|---|---|
| `sources/web-c/41-TOBeng-web-c.usfm` | WEB-C Tobit (public domain). |
| `sources/rv1895/` | Revised Version 1895 Apocrypha, Tobit: **WEB-C's base text** (public domain). |
| `sources/swete/Tobit.GI-B.tsv`, `Tobit.GII-S.tsv` | Swete's Greek Tobit, both forms: GI (short text, Codex Vaticanus) and GII (long text, Codex Sinaiticus), extracted from eliranwong/LXX-Swete-1930 (GPL-3.0) by `scripts/extract_swete.py`. |
| `sources/first1kgreek/` | First1KGreek TEI of Swete's Tobit (CC BY-SA 4.0), used for Swete's apparatus (Alexandrinus readings etc.). |
| `sources/SHA256SUMS.tobit` | Checksums verified by `fetch_sources.sh`. |
| `data/versification/tobit.json` | **Hand-maintained verse mapping** WEB-C ↔ GI ↔ GII (see below). |
| `data/tobit.aligned.json` | One record per WEB-C verse: WEB-C text + notes, RV 1895 text, the GI Greek it translates (with segments and Swete apparatus), the GII Greek where extant, and a versification note. |

**Which Greek does WEB-C translate?** The **short text, GI** (Vaticanus/Alexandrinus). WEB-C's Tobit is a light modernization of the RV 1895 Apocrypha (same verse division, same marginal notes), and the RV, like the KJV, follows GI. Most modern Catholic translations (NABRE, NJB; also NRSV) follow the long text, **GII** (Sinaiticus), which Qumran supports. Reviews therefore judge WEB-C against GI, note where GII differs, and flag any place where WEB-C silently mixes in GII (or Vulgate) readings.

**Morphology:** not included in committed data. The only Tobit morphology found derives from the CATSS/Rahlfs text, whose license chain is not open (see `LICENSES.md`). Opt-in local use: `scripts/fetch_sources.sh --with-morph` then `python3 scripts/align.py --book TOB --morph-dir sources/lxx-morph` (writes git-ignored `data/local/`).

## Reproduce

```sh
scripts/fetch_sources.sh          # optional: sources are already committed
python3 scripts/align.py          # -> data/ruth.aligned.json
python3 scripts/align.py --book TOB   # -> data/tobit.aligned.json
python3 scripts/build_review.py   # -> reviews/ruth.review.{json,md}
# Tobit reviews (one annotations file per model) and the comparison:
for m in claude-opus-5-5 gemini-4-neon; do
  python3 scripts/build_review.py --aligned data/tobit.aligned.json \
    --annotations reviews/$m/tobit.annotations.json \
    --json-out reviews/$m/tobit.review.json --md-out reviews/$m/tobit.review.md
done
python3 scripts/compare_reviews.py \
  --review-a reviews/claude-opus-5-5/tobit.review.json --review-b reviews/gemini-4-neon/tobit.review.json \
  --judgments reviews/comparison/tobit.judgments.json --baseline reviews/comparison/ruth.claude-vs-gemini.json \
  --json-out reviews/comparison/tobit.claude-vs-gemini.json --md-out reviews/comparison/tobit.claude-vs-gemini.md
```

## Results so far

Every count below is generated by `scripts/build_stats.py` into [`reviews/derived/stats.json`](reviews/derived/stats.json),
the single file the website also reads; `scripts/check_counts.py` fails if either is stale.

<!-- stats:begin -->
<!-- Generated by scripts/build_stats.py from reviews/derived/stats.json; do not edit by hand. -->

| Book | Verses | Reviewer | Initial flags | Flags after cross-check | of which significant | accuracy / policy track |
|---|---:|---|---:|---:|---:|---|
| Ruth | 85 | Claude Opus 5.5 | 25 | 23 | 2 | 16 / 7 |
| Ruth | 85 | Gemini 4 Neon | 28 | 28 | 3 | 23 / 5 |
| Ruth | 85 | GPT 6.2 Astra | 12 | 12 | 2 | 12 / 0 |
| Tobit | 244 | Claude Opus 5.5 | 21 | 21 | 1 | 17 / 4 |
| Tobit | 244 | Gemini 4 Neon | 43 | 42 | 11 | 36 / 6 |
| Tobit | 244 | GPT 6.2 Astra | 20 | 20 | 4 | 16 / 4 |

| Book | Fleiss' κ, all flags (3 verdicts / flagged or not) | Fleiss' κ, accuracy flags only | Flagged by all reviewers | Adjudicated (Grok 4.7) |
|---|---|---|---:|---:|
| Ruth | 0.49 / 0.49 | 0.50 / 0.51 | 8 | 25 |
| Tobit | 0.37 / 0.48 | 0.35 / 0.46 | 11 | 46 |

The independent rulings match GPT 6.2 Astra's earlier post-hoc judgments on 55 of 71 adjudicated verses (20 of 25 in Ruth, 35 of 46 in Tobit).
Initial flags include those withdrawn after the cross-check; every other count uses final verdicts.
<!-- stats:end -->

The three-model comparisons are in [`reviews/comparison/ruth.three-way.md`](reviews/comparison/ruth.three-way.md) and
[`reviews/comparison/tobit.three-way.md`](reviews/comparison/tobit.three-way.md). Their prose was written by a reviewer
model and some of its counts use initial verdicts; where they differ from the table above, the table is right. Every verse
where the three final verdicts disagree is adjudicated in [`reviews/adjudication/`](reviews/adjudication/README.md) by
Grok 4.7 (xAI), a model that did not take part in the reviews. The ruling is advisory. A human decides every change.

Grok is a different model family and a different provider from the three reviewers. Large models still share overlapping
public training data, likely including the NET notes and the standard commentaries, so the independence is partial and
agreement is not accuracy. The independent rulings were not changed to match GPT 6.2 Astra's earlier post-hoc judgments,
which were not an input.

After any change to the reviews, regenerate the derived files and check them:

```sh
python3 scripts/tracks.py && python3 scripts/check_suggestions.py --quiet && python3 scripts/build_stats.py
python3 scripts/make_review_packet.py --book ruth
python3 scripts/audit_licenses.py
(cd web && npm run build) && python3 scripts/check_counts.py   # fails if any count is stale or contradicted
# after committing review, prompt or policy files:
python3 scripts/build_manifest.py && git commit reviews/manifest.json -m "Update provenance manifest"
```

Python 3.9+, standard library only (the schema check also needs `jsonschema`, see below). Tests: `python3 -m unittest discover -s scripts/tests`.

## Automated checks

Every push and pull request runs [`.github/workflows/checks.yml`](.github/workflows/checks.yml), which runs
`scripts/run_checks.py`. The checks are deterministic scripts over the committed files: **no AI model is involved**,
and nothing is sent anywhere. Run them locally the same way:

```sh
pip install -r requirements-ci.txt     # jsonschema, pinned
python3 scripts/run_checks.py          # everything; exit status 1 on any failure
python3 scripts/run_checks.py --group data             # data checks only (a few seconds)
python3 scripts/run_checks.py --group site --no-install   # site build with the existing node_modules
```

| Check | What fails it |
|---|---|
| `verse-counts` ([`scripts/checks/verse_counts.py`](scripts/checks/verse_counts.py)) | An aligned file whose verses differ from the standard English versification (Ruth 22/23/18/22 = 85; Tobit 244, RV division), from the WEB-C USFM, or from the OSHB (Ruth) / RV 1895 (Tobit) verse lists; duplicate or missing verses; a Tobit verse whose Greek refs differ from `data/versification/tobit.json`, or a GI verse that is unassigned or assigned twice. |
| `review-completeness` ([`completeness.py`](scripts/checks/completeness.py)) | A verse missing from any reviewer's annotations or generated review (Claude Opus 5.5's Ruth review is the legacy `reviews/ruth.*`); generated verdicts that differ from the annotations; a non-unanimous verse with no adjudication, or an adjudication whose votes or pattern differ from the reviews; a stale three-way comparison. |
| `json-schemas` ([`schemas.py`](scripts/checks/schemas.py), [`schemas/`](schemas/)) | Any project JSON file that is invalid against its JSON Schema (2020-12) or that no schema covers: aligned data, versification, annotations (legacy and `schema_version` 2), generated reviews, comparisons, judgments, adjudications, derived files, human verdicts (`reviews/human/schema.json`), manifest, prompts index, glossary, licenses. |
| `proper-names` ([`names.py`](scripts/checks/names.py)) | Another spelling of a glossary name (the glossary's `disallowed` list plus known variants such as Tobiah, Reuel, Ecbatane, Gabelus, Ahikar, Asmodeus, Ninive, Kilion, Mahalon) in WEB-C, an adjudication recommended text, a policy-brief suggestion or a human decision. In legacy reviewer suggestions it is a warning. |
| `key-terms` ([`key_terms.py`](scripts/checks/key_terms.py)) | A glossary `disallowed` rendering (e.g. "Yahweh" for YHWH, "LORD" for *kyrios*) in a recommended or policy-brief text of a verse where the source word occurs (found by Strong's number and morphology in the Hebrew, by inflected form in the Greek). Flagged renderings ("Moabitess", "behold", "evil spirit") and a missing preferred rendering are warnings. |
| `suggestions` | `scripts/check_suggestions.py --check`: a recommended text that breaks policy §11.4, or a stale `reviews/derived/suggestions.json`. Legacy suggestion violations are warnings. |
| `derived-counts`, `built-counts` | `scripts/check_counts.py`: a stale derived file or README block; after the site build, any number on a page that differs from `reviews/derived/stats.json`. |
| `manifest` | `scripts/build_manifest.py --check` (the workflow checks out the full history so commits are compared too). |
| `licenses` | `scripts/audit_licenses.py`. |
| `python-tests` | `python3 -m unittest discover -s scripts/tests`. |
| `npm-ci`, `site-build` | `cd web && npm ci && npm run build` (the build runs `astro check` first). |

Warnings never fail the run. They mark the pre-policy review files, which are history and are not rewritten
(e.g. the legacy issue type "accuracy (nuance)" in `reviews/ruth.annotations.json`, which the legacy annotations
schema allows), and wording in recommended texts that a person should look at.

## Translation policy and review briefs

[`docs/translation-policy.md`](docs/translation-policy.md) is a **draft** (v0.1, 2 December 2026), open to correction
by priests and scholars through GitHub issues (label `policy`) or pull requests. It states, among other things, that
Tobit's target text is **GI** (the short text WEB-C translates) and that suggestions may not cross recensions, how the
Vulgate and Nova Vulgata are used (as witnesses, not as base texts), how YHWH is rendered ("the LORD"), and provisional
renderings for doctrinally sensitive passages (Luke 1:28, the "brothers" of Jesus, Isaiah 7:14, Matthew 16:18, Genesis
3:15, John 6, Romans 3-5 and others). AI review is advisory; a qualified person decides every change, and nothing
here claims ecclesiastical approval. Section numbers (§) are stable and are cited by reviews.

Future reviews start from a generated brief, which quotes the policy sections and glossary entries that apply to the book:

```sh
python3 scripts/make_brief.py --book TOB --reviewer-slug <model-slug> --out tobit.brief.md
```

Reviews written to this brief set `"schema_version": 2` in their annotations file, which makes `build_review.py`
enforce the rules below. Existing reviews (written before the policy) are unchanged and still validate.

## Review scheme

Each verse gets:

- **verdict** — `ok` (faithful; no change needed), `minor` (defensible but improvable), `significant` (the English conveys a different meaning from the Hebrew);
- **issue types** — `accuracy`, `omission`, `ambiguity silently resolved`, `archaism`, `consistency`, `silent recension mixing` (Greek books);
- **hebrew_literal** / **greek_literal** — what the Hebrew/Greek says, as literally as is readable (for flagged verses);
- **suggested_revision** and a one-line **rationale**;
- **confidence** — `high` / `medium` / `low`;
- **cross_check** — whether an independent scholarly source (for the pilot: NET Bible translators' and text-critical notes) supports the flag: `supported`, `partially_supported`, `not_supported`, `not_addressed`;
- **final_verdict** — the verdict after the cross-check (a flag that did not hold up is downgraded, but kept on record).
- **recension** (Greek books with two text forms, i.e. Tobit) — `follows`: which Greek form WEB-C's wording follows here (`GI` = Vaticanus short text; `GI-A` = a GI reading attested by Alexandrinus/other GI witnesses rather than Vaticanus; `GII` = the Sinaiticus long text; `mixed`; `other`, e.g. Vulgate or no Greek support), `gii_differs` (`same`/`minor`/`substantial`/`absent`) and a `note`. Accuracy is judged against GI; WEB-C silently importing a GII (or Vulgate) reading is itself a flag (issue type `silent recension mixing`). Tobit cross-checks use **NETS** (Di Lella's parallel GI/GII translation), cited and paraphrased only.

Issues that recur across a book (e.g. how to render *go'el*, "Behold") are recorded once as **global issues** (`G1`, `G2`, …) and referenced from each verse, so they can be settled as translation policy rather than re-litigated verse by verse.

Added for reviews written to the policy brief (`"schema_version": 2`; policy §11):

- **track** (every flag) — `accuracy` (meaning, omission, addition, mistranslation, textual base; issue types `accuracy`, `omission`, `addition`, `ambiguity silently resolved`, `silent recension mixing`, `textual choice`) or `policy` (faithful but not following the policy's style and wording choices; issue types `archaism`, `register`, `gender language`, `consistency`, `key term`). Global issues carry a track too.
- **policy** — the policy sections a flag relies on, e.g. `["§8.1"]`; required for `policy`-track flags. `build_review.py` checks that every cited section exists (for any review that cites one).
- **suggested** must be one complete replacement text: no inline "(or: ...)" alternatives, ellipses or bracketed notes. Other renderings go in **alternatives** (a list), a proposed note in **footnote**.
- **recension.suggestion_follows** (Greek books) — the text form the suggestion translates; it must be the target form (Tobit: `GI` or `GI-A`). Suggestions that cross recensions are invalid (policy §4.3.2; the known example is Tobit 3:16).

## Principles

1. **Public domain in, public domain out.** Only public-domain or openly licensed inputs; the project's own output is CC0. Copyrighted scholarship (e.g. NET notes) is *cited and paraphrased*, never copied into the repo.
2. **Every decision is data.** A verse's text should never change without a record explaining why, citing the original.
3. **Conservative by default.** WEB-C is a good base. Flags must point at something the Hebrew/Greek actually says; stylistic preference alone is not a flag.
4. **Show uncertainty.** Confidence levels, unresolved cruxes, and flags that failed cross-checking stay visible.
5. **Catholic canon and tradition.** 73 books; deuterocanonical books from Greek (LXX) sources; Vulgate readings noted where they diverge, since they matter for Catholic usage.

## Versification

Ruth's English and Hebrew verse numbers coincide, so `align.py` maps 1:1. Many books (Psalms titles, Joel, Malachi, Daniel, Esther with Greek additions, etc.) differ.

**Tobit** uses an explicit table, `data/versification/tobit.json`. WEB-C (via the RV/KJV) divides verses differently from Swete/Rahlfs/Göttingen (whose numbers NETS, NABRE and NRSV share) at **1:6-7, 1:16-17, 5:4-6:17, 7:8-18, 8:8-9 and 13:14-15**: e.g. Greek 6:1 ("and she stopped weeping") is WEB-C 5:22, so WEB-C 6:1-17 = Greek 6:2-18, and WEB-C splits Greek 7:10 and 7:11 in two each. Splits are made at anchor phrases in the Greek, and `align.py` checks that every Greek word is assigned to exactly one WEB-C verse, so nothing can silently drop out. GII (Sinaiticus) follows GI's numbers except where noted in the table (GI 11:1 = GII 10:13 + 11:1; no GII 11:19); its lacunae (4:7-18, 11:12, 13:7-9) are kept as empty, not filled. The Vulgate/Douay Tobit is a different text with its own numbering and is not mapped.

## Name

"World English Bible" is a trademark of eBible.org; a modified text must not be called the WEB. Any revised text produced here will ship under a different name.
