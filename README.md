# Open Catholic Bible (pilot)

An open, AI-assisted, modern-English **Catholic Bible (73 books)** released into the public domain under **CC0**, in which **every translation decision is documented per verse**.

The starting point is the **World English Bible, Catholic Edition** (WEB-C), which is already public domain. Rather than translating from scratch, the project reviews WEB-C verse by verse against the original-language texts, records what the original actually says, flags where the English drifts, archaizes or silently resolves an ambiguity, and proposes revisions — with the reasoning and the evidence saved as data alongside the text.

> **Status:** pilot on one book, **Ruth** (4 chapters, 85 verses). Nothing here is a finished translation. All review output is an AI-assisted first pass that needs human (ideally credentialed) review.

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

## Reproduce

```sh
scripts/fetch_sources.sh          # optional: sources are already committed
python3 scripts/align.py          # -> data/ruth.aligned.json
python3 scripts/build_review.py   # -> reviews/ruth.review.{json,md}
```

Python 3.9+, standard library only.

## Review scheme

Each verse gets:

- **verdict** — `ok` (faithful; no change needed), `minor` (defensible but improvable), `significant` (the English conveys a different meaning from the Hebrew);
- **issue types** — `accuracy`, `omission`, `ambiguity silently resolved`, `archaism`, `consistency`;
- **hebrew_literal** — what the Hebrew says, as literally as is readable (for flagged verses);
- **suggested_revision** and a one-line **rationale**;
- **confidence** — `high` / `medium` / `low`;
- **cross_check** — whether an independent scholarly source (for the pilot: NET Bible translators' and text-critical notes) supports the flag: `supported`, `partially_supported`, `not_supported`, `not_addressed`;
- **final_verdict** — the verdict after the cross-check (a flag that did not hold up is downgraded, but kept on record).

Issues that recur across a book (e.g. how to render *go'el*, "Behold") are recorded once as **global issues** (`G1`, `G2`, …) and referenced from each verse, so they can be settled as translation policy rather than re-litigated verse by verse.

## Principles

1. **Public domain in, public domain out.** Only public-domain or openly licensed inputs; the project's own output is CC0. Copyrighted scholarship (e.g. NET notes) is *cited and paraphrased*, never copied into the repo.
2. **Every decision is data.** A verse's text should never change without a record explaining why, citing the original.
3. **Conservative by default.** WEB-C is a good base. Flags must point at something the Hebrew/Greek actually says; stylistic preference alone is not a flag.
4. **Show uncertainty.** Confidence levels, unresolved cruxes, and flags that failed cross-checking stay visible.
5. **Catholic canon and tradition.** 73 books; deuterocanonical books from Greek (LXX) sources; Vulgate readings noted where they diverge, since they matter for Catholic usage.

## Versification

Ruth's English and Hebrew verse numbers coincide, so `align.py` maps 1:1. Many books (Psalms titles, Joel, Malachi, Daniel, Esther with Greek additions, etc.) differ; a mapping table must be added before scaling.

## Name

"World English Bible" is a trademark of eBible.org; a modified text must not be called the WEB. Any revised text produced here will ship under a different name.
