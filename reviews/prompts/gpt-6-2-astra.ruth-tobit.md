# Review prompt: GPT 6.2 Astra blind review: Ruth + Tobit

- Model: `gpt-6.2-astra` (provider instance `codex`, via T3 Code)
- Effort / reasoning setting: reasoningEffort: high
- Runtime mode: full-access
- Thread created: 2026-12-03T00:13:09.472Z (UTC)
- Exported verbatim from the first user message of the T3 Code thread on 2026-12-02.

## Prompt (verbatim)

````text
Open Catholic Bible pilot: add a THIRD independent AI reviewer, you (GPT 6.2 Astra), for Ruth (WEB-C vs Hebrew) and Tobit (WEB-C vs short Greek text GI). Claude Opus 5.5 and Gemini 4 Neon already reviewed both books blind.

PHASE 1 (blind): Do NOT open, list, cat, grep, or git-diff/log anything under reviews/ (no ls of reviews/ either), and don't read reviews/comparison. You may read README (skim; skip any results summaries in it if present), LICENSES.md, scripts/, sources/, data/ (ruth.aligned.json, tobit.aligned.json, versification). To learn the output format, read scripts/build_review.py and scripts/compare_reviews.py (code only). Review every verse of both books: verdict ok/minor/significant, issue type, what the original literally says, suggested revision, rationale, confidence; for Tobit also the recension field and judge against GI unless WEB-C silently mixes forms (that's a flag). Cross-check your flags against public scholarly sources (NET Bible notes for Ruth; NETS for Tobit, ccat.sas.upenn.edu/nets; cite/paraphrase only, store no copyrighted text in the repo) and mark whether each held up. Write reviews/gpt-6-2-astra/{ruth,tobit}.{annotations.json,review.json,review.md}. Commit ('Ruth + Tobit: blind GPT 6.2 Astra review').

PHASE 2 (compare): Now read the other reviews. Extend compare_reviews.py to handle 3 reviewers (pairwise exact/binary agreement + kappa, Fleiss' kappa across all three, majority-vote verdict per verse, verses where all three agree, 2-vs-1 splits, and verses only one model flagged). Write reviews/comparison/{ruth,tobit}.three-way.md + JSON. Keep existing two-way outputs byte-identical. For the 2-vs-1 and solo flags, give your judgment of who's right (label it as GPT's post-hoc judgment). Commit, then merge your branch into main (fast-forward or merge commit; resolve conflicts carefully, another thread may be adding a web/ folder on main) and don't push.

Finish with a summary: your counts per book, agreement stats vs the other two, how many verses the majority vote says need changes, notable catches only you made, which known flags you missed (e.g. Ruth 4:5, 4:11, 2:20; Tobit 1:21, 1:22, 2:11, 2:14, 3:8), confirmation of blindness, and a recommendation for how a 3-model pipeline should combine verdicts.
````
