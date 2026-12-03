# Review prompt: Tobit two-model review pilot

- Model: `claude-opus-5-5` (provider instance `claudeAgent`, via T3 Code)
- Effort / reasoning setting: not recorded in T3 thread metadata (provider default unless set)
- Runtime mode: full-access
- Thread created: 2026-12-02T23:29:53.936Z (UTC)
- Exported verbatim from the first user message of the T3 Code thread on 2026-12-02.

## Prompt (verbatim)

````text
Open Catholic Bible pilot, part 2: Tobit. This repo already has a Ruth pilot (WEB-C vs Hebrew) reviewed blind by Claude Opus 5.5 and Gemini 4 Neon, with a comparison script (scripts/compare_reviews.py). Read README, scripts/, and reviews/comparison/ruth.claude-vs-gemini.md to learn the formats. Now do the same for Tobit, a deuterocanonical book whose source is Greek.

STEP 1 - Sources & alignment. Fetch WEB-C Tobit (ebible.org eng-web-c USFM) and openly licensed Greek texts of Tobit. Tobit has two main Greek forms: the short text (GI, Vaticanus/Alexandrinus) and the long text (GII, Sinaiticus), which most modern Catholic translations (NABRE, NJB, RSV-2CE notes) follow. Find which form WEB-C actually translates from (check its preface/notes; it may follow the short text or something else) and record that. Get both Greek forms if openly available (e.g. Rahlfs LXX texts on GitHub such as eliranwong/LXX-Rahlfs-1935 or CCAT LXX morphology; Swete's public-domain LXX; check licenses and record them in LICENSES.md). Extend the alignment script to produce data/tobit.aligned.json with per-verse WEB-C text, the Greek of the form WEB-C follows, the other Greek form where it exists, and morphology if available. Handle verse-numbering differences explicitly and document them. Update the fetch script so it's reproducible. Commit.

STEP 2 - Two blind reviews in parallel. Use delegate_task to start a child task on provider antigravity, model gemini-4-neon (thought_level high) that does a blind review of Tobit into reviews/gemini-4-neon/tobit.review.json and .md (plus annotations), told NOT to read any other review files for Tobit or Ruth before committing its own. At the same time, do your own blind review into reviews/claude-opus-5-5/tobit.review.json and .md (move nothing from Ruth; just use this directory for Tobit), and do NOT read Gemini's Tobit files until yours is committed. Both reviews use the same per-verse format as Ruth: verdict ok/minor/significant, issue type, what the Greek literally says, suggested revision, rationale, confidence. Add a recension field: where WEB-C's reading differs from the other Greek form, note it, but judge accuracy against the form WEB-C follows unless WEB-C mixes them silently (that itself is a flag). Cross-check flags against a public scholarly source where possible (NET Bible has no Tobit; try the NETS translation of the LXX at ccat.sas.upenn.edu/nets, which is free to read; cite/paraphrase only, don't store copyrighted text) and mark whether each held up.

STEP 3 - Compare. After both are committed, run/extend compare_reviews.py for Tobit and write reviews/comparison/tobit.claude-vs-gemini.md (+ JSON): verdict counts, exact and binary agreement with kappa, confusion table, both-flagged / only-one-flagged with judgment of who's right, and how Tobit compares with Ruth (flag rate, agreement). Commit.

Finish with a summary: which Greek form WEB-C follows and how that affected things, source/license issues, both models' counts, agreement vs Ruth, the most interesting flags, confirmation that blindness held for both, and what this means for doing all 7 deuterocanonical books.
````
