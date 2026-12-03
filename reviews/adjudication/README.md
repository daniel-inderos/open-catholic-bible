# Independent adjudication

Grok 4.7 (xAI via T3 Code), reasoning effort xhigh, judged the non-unanimous verses of the Ruth and Tobit pilot on 2 December 2026. The binding policy is draft v0.1 (`docs/translation-policy.md`). The output is advisory. A human decides every change (§3).

## What was judged

Only verses whose three final verdicts are not unanimous: the `two_vs_one` and `three_distinct` lists in `reviews/comparison/ruth.three-way.json` and `reviews/comparison/tobit.three-way.json`. Unanimous verses were not re-opened. For each verse the record gives the three votes, a verdict (`ok`, `minor`, or `significant`), a track (`accuracy` or `policy`, empty when the verdict is `ok`), who is sided with, a rationale grounded in the Hebrew or Greek, a judgment of each suggestion, and at most one recommended replacement.

A verdict is `significant` only when the English changes the meaning, or when a §8 rule is at stake. A policy flag is normally `minor`. When a verse has both kinds of problem, the track is `accuracy` (§11.2). Stylistic preference alone is not a flag (§1.3).

A suggestion is invalid when it crosses recensions (§4.3.2, §11.5), contains an inline alternative, an ellipsis, or a bracketed note (§11.4), or is wrong. Wrong includes abstracting a concrete word the policy keeps concrete (§7.4) and replacing a kinship word the policy keeps gendered (§6.5, §8.2). Tobit suggestions stay inside GI. Greek clauses are not moved across WEB-C's verse boundaries (§4.5). Where Alexandrinus supports WEB-C against Vaticanus alone, that difference is not a reason to change (§9.1).

## Independence

Rulings were made from the Hebrew or Greek, WEB-C, the three blind reviews, docs/glossary.json, data/versification/tobit.json, and the vote lists in reviews/comparison/{ruth,tobit}.three-way.json. The reviewer-model judgments (reviews/comparison/*judgments*.json and the adjudication prose in the comparison reports and on the website) were not opened until these rulings had been written, and they were not used as an input. gpt_post_hoc_judgment fields inside the three-way JSON were not used.

## Limitation

Grok is a different model family, and a different provider, from all three reviewers (Claude Opus 5.5 from Anthropic, Gemini 4 Neon from Google, GPT 6.2 Astra from OpenAI). That is why it was asked to adjudicate. The independence is still partial. Large language models share overlapping public training data, which likely includes the NET Bible notes and the standard commentaries on Ruth and Tobit. A ruling can reproduce a note from that shared material without having seen the other models' files. Agreement with a reviewer, or with the older reviewer-model judgments, is not accuracy. A person who knows the languages has to decide.

## Counts

### Ruth

25 verses. Verdicts: ok 4, minor 20, significant 1.

Tracks: accuracy 15, policy 6, null 4.

Sided with: Claude Opus 5.5 17, Gemini 4 Neon 21, GPT 6.2 Astra 6, none 0.

Invalid suggestions: 30. Needs a human decision: 1:15, 2:7, 3:16, 4:4.

### Tobit

46 verses. Verdicts: ok 4, minor 33, significant 9.

Tracks: accuracy 35, policy 7, null 4.

Sided with: Claude Opus 5.5 15, Gemini 4 Neon 33, GPT 6.2 Astra 15, none 1.

Ties:

- 4:14 → significant. “Out of hand” now means the opposite of παραυτίκα “at once,” and μὴ αὐλισθήτω is “do not let it stay overnight,” so the English reverses the command.
- 7:11 → significant. WEB-C adds GII’s “of our relatives” (τῶν ἀδελφῶν ἡμῶν), which GI and the RV do not have.
- 9:5 → minor. “Handwriting” is the same archaism as 5:3 (χειρόγραφον is the bond) and does not change the scene enough to be significant.

Invalid suggestions: 27. Needs a human decision: 2:11, 3:16, 3:17, 4:6, 5:18, 13:12, 13:18.

## Files

- `ruth.adjudication.json`, `ruth.adjudication.md`
- `tobit.adjudication.json`, `tobit.adjudication.md`

The JSON is the record. The Markdown is the same record for reading. A later `post_hoc_agreement` block, if present, was computed after the rulings were written and was not an input.

## Agreement with the older reviewer-model judgments

This section was added after the rulings above were written. It was not an input, and no verdict was changed to increase the agreement.

The comparable record is `reviews/comparison/ruth.three-way.judgments.json` and `reviews/comparison/tobit.three-way.judgments.json`: GPT 6.2 Astra’s post-hoc judgments of the same non-unanimous verses. GPT is one of the three reviewers, which is the dependence this adjudication exists to avoid.


- Ruth: 20 of 25 (80.0%).
- Tobit: 35 of 46 (76.1%).
- Both books: 55 of 71 (77.5%).

The two-model files (`ruth.judgments.json`, `tobit.judgments.json`, and the adjudication prose in the Claude-vs-Gemini reports) are narrative rulings by a reviewer model. They do not give a verdict field for this same verse list, so no second rate was computed from them. The Tobit two-model file’s book-wide counts (42 of 244 verses) are a different scope: every verse, judged by Claude, not these 46 disagreements.

Disagreements are listed in each JSON file under `post_hoc_agreement`. Where the two records differ, this file is the independent ruling and the older file remains the reviewer-model judgment.
