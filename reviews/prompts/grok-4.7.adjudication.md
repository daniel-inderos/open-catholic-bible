# Adjudication prompt: Independent adjudication (Grok 4.7) of Ruth + Tobit disagreements

- Model: `grok-4.7` (provider instance `grok`, via T3 Code)
- Effort / reasoning setting: reasoningEffort: xhigh
- Runtime mode: full-access
- Thread created: 2026-12-03T01:50:09.289Z (UTC)
- Exported verbatim from the first user message of the T3 Code thread on 2026-12-02.

## Prompt (verbatim)

````text
You are the INDEPENDENT ADJUDICATOR for the Open Catholic Bible pilot (this checkout, branch main). You are Grok 4.7 (xAI). The three original reviewers were Claude Opus 5.5 (Anthropic), Gemini 4 Neon (Google) and GPT 6.2 Astra (OpenAI); you did not take part in any review, which is why you were chosen.

Read first: README.md, docs/translation-policy.md (draft v0.1 — binding for you, esp. §4.3.2 Tobit target text = GI and the no-cross-recension rule, §11 flag tracks accuracy|policy, §11 suggestion rules), docs/glossary.json, data/ruth.aligned.json and data/tobit.aligned.json (source Hebrew/Greek + WEB-C), data/versification/tobit.json, the three reviews (reviews/ruth.* is Claude's Ruth review; reviews/claude-opus-5-5/tobit.*; reviews/gemini-4-neon/*; reviews/gpt-6-2-astra/*), and reviews/comparison/{ruth,tobit}.three-way.json (fields unanimous, two_vs_one, three_distinct, solo_flags, verses).

INDEPENDENCE RULE: do NOT open reviews/comparison/*judgments*.json or the existing adjudication text in the comparison .md files or on the website — those rulings were produced by the reviewer models themselves, which is exactly the methodological flaw you are fixing. Form your own judgment from source text, WEB-C, the three reviews and the policy. (After you have written your rulings you MAY compare with the old judgments and report agreement stats.)

SCOPE: every verse where the reviewers' verdicts are not unanimous: all `two_vs_one` and `three_distinct` verses in both books (Ruth ≈25, Tobit ≈46 including the three-way ties 4:14, 7:11, 9:5). Compute the exact list from the JSON; don't guess.

FOR EACH VERSE record: book, ref, the three reviewer verdicts, your verdict (ok|minor|significant), track (accuracy|policy, per policy §11.2; null if ok), which reviewers you side with, a concise rationale grounded in the Hebrew/Greek (cite words) and policy section numbers where relevant, for each reviewer suggestion whether it is valid/adoptable (invalid if it crosses recensions, has inline '(or: ...)' alternatives, is truncated, or is wrong), and if verdict != ok a single recommended replacement text (complete verse, no alternatives inline; alternatives go in a `note`) or null if no change should be made despite a minor note. Add confidence (high|medium|low). Never claim certainty you lack; mark 'needs human decision' where appropriate. Remember a human decides every change — your output is advisory.

OUTPUT: reviews/adjudication/{ruth,tobit}.adjudication.json (with a header: adjudicator model id 'grok-4.7', provider xAI via T3 Code, reasoning effort xhigh, date 2026-12-02, policy version, input file list, the independence rule, and a summary block: counts by final verdict, by track, how often you sided with each reviewer, ties resolved, invalid suggestions found) and a readable reviews/adjudication/{ruth,tobit}.adjudication.md. Also reviews/adjudication/README.md explaining method and limitations: Grok is a different model family/provider from all three reviewers, but all large models share overlapping public training data (likely including NET notes and standard commentaries), so independence is partial, and agreement is not accuracy. Then optionally a short comparison vs the old reviewer-made judgments (agreement rate).

SITE (web/, Astro; keep the existing simple design exactly — no restyling): update web/scripts/ingest.ts to load reviews/adjudication/*.json; show the independent adjudication on the findings page (summary numbers + per-verse ruling list, clearly labeled 'Independent adjudicator: Grok 4.7 (xAI)') and in the verse panel in the reader (verdict, track, rationale, recommended text); the old reviewer-made judgments may stay but must be labeled as 'reviewer-model judgments (not independent)' and the independent ruling should be primary. Update the Method page section about adjudication accordingly, honestly describing the limitation above. Update README.

VERIFY: cd web && npm run build (and astro check if present) must pass; spot-check generated HTML for /findings/ and /read/tobit/4/ (verse 14). Run scripts' tests (python tests under scripts/ if any). Commit on main with clear messages and `git push origin main` (owner approved publishing). Don't delete branches/worktrees.

FINAL ANSWER: list of verses adjudicated per book, summary counts (verdicts, tracks, sides taken, the three tie rulings with one-line reasons, invalid suggestions), agreement with old reviewer-model judgments, files changed, commit hashes, build result, any problems.
````
