# Review prompt: Ruth review pilot: Gemini 4 Neon pass

- Model: `gemini-4-neon` (provider instance `antigravity`, via T3 Code)
- Effort / reasoning setting: thought_level: high
- Runtime mode: full-access
- Thread created: 2026-12-02T23:09:56.279Z (UTC)
- Exported verbatim from the first user message of the T3 Code thread on 2026-12-02.

## Prompt (verbatim)

````text
This repo is the Open Catholic Bible pilot: an AI-assisted review of the World English Bible Catholic Edition (WEB-C) against the Hebrew, starting with Ruth. A previous model already reviewed Ruth; your job is an INDEPENDENT second review so we can measure agreement between models.

PHASE 1 (blind): Do NOT open or read anything in reviews/ (ruth.annotations.json, ruth.review.json, ruth.review.md) or git history/diffs of those files until Phase 1 is committed. You may use README, LICENSES.md, scripts/, sources/, and data/ruth.aligned.json (WEB-C + Hebrew per verse, 85 verses).
For every verse of Ruth, compare WEB English against the Hebrew and record: verse ref, verdict (ok / minor / significant), issue type if any (accuracy, omission, ambiguity silently resolved, archaism, consistency), what the Hebrew literally says, suggested revision, one-line rationale, and confidence (low/medium/high). Be conservative; don't invent problems. Where possible cross-check flags against a public scholarly reference (e.g. NET Bible notes at netbible.org; cite/paraphrase, don't store copyrighted text) and mark whether each flag held up. Save as reviews/gemini-4-neon/ruth.review.json (one record per verse) and reviews/gemini-4-neon/ruth.review.md. Commit with message 'Ruth: blind Gemini 4 Neon review'.

PHASE 2 (compare): Now read the earlier review in reviews/ (ruth.review.json / ruth.annotations.json). Write reviews/comparison/ruth.claude-vs-gemini.md (and a small script in scripts/ that computes it, e.g. scripts/compare_reviews.py, outputting JSON too) covering: verdict counts for each model, per-verse agreement rate, a confusion table of verdicts, verses both flagged, verses only one flagged (with your judgment of who's right for each), and whether Gemini caught the known earlier miss at 2:20 and the earlier false positive at 1:18. Don't edit the earlier review files. Commit.

Finish with a summary: Gemini's counts by verdict, agreement rate, the most important disagreements and who's right, anything new Gemini caught that the first model missed, and what this says about using two models as a check.
````
