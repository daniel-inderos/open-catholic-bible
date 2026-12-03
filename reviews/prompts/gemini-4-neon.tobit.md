# Review prompt: Tobit blind review — Gemini 4 Neon

- Model: `gemini-4-neon` (provider instance `antigravity`, via T3 Code)
- Effort / reasoning setting: thought_level: high
- Runtime mode: full-access
- Thread created: 2026-12-02T23:42:32.321Z (UTC)
- Exported verbatim from the first user message of the T3 Code thread on 2026-12-02.

## Prompt (verbatim)

````text
Act as the review sub-agent for this task.

You are doing an independent, BLIND, verse-by-verse review of the book of Tobit in the WEB Catholic Edition (WEB-C) against the Greek, for the "Open Catholic Bible" repo (this checkout). Another model is reviewing the same book at the same time; the two reviews will be compared afterwards, so independence matters.

## Blindness rules (strict)
- Do NOT open, read, grep, cat, list-contents-of or otherwise look at ANY existing file under `reviews/` (that includes all Ruth reviews, `reviews/comparison/`, `reviews/claude-opus-5-5/` and anything else there). The only files under `reviews/` you may touch are the three you create: `reviews/gemini-4-neon/tobit.annotations.json`, `reviews/gemini-4-neon/tobit.review.json`, `reviews/gemini-4-neon/tobit.review.md`. (Use exact paths; don't `ls reviews/` or glob it.)
- Do not look at git history/diffs of `reviews/` either.
- Everything else (README.md, LICENSES.md, scripts/, data/, sources/) you may read freely.

## What to read first
- `README.md` (project principles, review scheme, the Tobit section and Versification section).
- `data/tobit.aligned.json` — your input. One record per WEB-C verse (244): `web` (WEB-C text + footnotes), `rv1895` (the Revised Version 1895 text that WEB-C modernizes), `greek` (the GI short-text Greek that WEB-C translates: Swete's Codex Vaticanus text, with `segments` and `apparatus` = Swete's OCR'd critical apparatus, mainly Alexandrinus "A" readings; apparatus split per verse heuristically, may be noisy), `greek_other` (GII long text, Codex Sinaiticus, where extant; lacunae marked), `versification_note` (WEB-C/RV verse divisions differ from Swete/Rahlfs at 1:6-7, 5:4-6:17, 7:8-18, 8:8-9; the mapping is in `data/versification/tobit.json`).
- `scripts/build_review.py` — builds the review JSON/MD from your annotations and validates them.

## Key fact
WEB-C's Tobit follows the SHORT Greek text (GI, Vaticanus/Alexandrinus), via the RV 1895. Most modern Catholic translations (NABRE, NJB) follow the LONG text (GII, Sinaiticus). Judge accuracy against GI (Vaticanus, or an Alexandrinus/GI reading shown in the apparatus). Where WEB-C's reading differs from GII, note it in the recension field. If WEB-C silently follows GII (or the Vulgate, or no Greek at all) instead of GI, that is itself a flag (issue type `silent recension mixing`). Do not flag WEB-C merely for following GI rather than GII.

## Rubric (per verse)
- `verdict`: `ok` (faithful; no change needed), `minor` (defensible but improvable: nuance, archaism, consistency, unannotated choice), `significant` (English conveys a different meaning from the Greek, or adds/omits meaningful content).
- Be conservative: WEB-C is a good base. A flag must point at something the Greek actually says; pure stylistic preference is not a flag. Recurring matters (e.g. a recurring rendering, archaic forms like "Behold", how to render δαιμόνιον, ἐλεημοσύνη "alms", ἀδελφός/ἀδελφή used of kin and spouses, names) go in book-wide `global_issues` (G1, G2, …) and verses affected only by those are `ok` with the G id listed in `global`.
- Compare WEB-C against RV 1895 too: where WEB-C changed the RV wording and thereby changed the meaning, that is a WEB-C error worth flagging.

## Annotation file format — write `reviews/gemini-4-neon/tobit.annotations.json`
```json
{
 "book": "TOB",
 "reviewer": "Independent blind AI review by Gemini 4 Neon, 2026-12-02 — requires human review",
 "method": "<one paragraph: how you reviewed, against what, how you cross-checked>",
 "cross_check_source": {"name": "NETS — A New English Translation of the Septuagint, Tobit (tr. A. A. Di Lella), © 2007 IOSCS/Oxford University Press", "short": "NETS", "url": "https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf"},
 "global_issues": {
   "G1": {"title": "...", "issue_type": "archaism", "verses": ["1:3", "..."], "note": "..."}
 },
 "verses": {
   "1:1": {
     "verdict": "ok|minor|significant",
     "final_verdict": "ok|minor|significant",
     "issues": ["accuracy" | "omission" | "ambiguity silently resolved" | "archaism" | "consistency" | "silent recension mixing"],
     "confidence": "high|medium|low",
     "literal": "what the Greek (GI) literally says, readable English",
     "suggested": "suggested revision of the WEB-C verse",
     "rationale": "one or two sentences (required for every verse, including ok ones)",
     "global": ["G1"],
     "recension": {"follows": "GI|GI-A|GII|mixed|other", "gii_differs": "same|minor|substantial|absent", "note": "..."},
     "xref": {"result": "supported|partially_supported|not_supported|not_addressed", "note": "what NETS shows, paraphrased, with verse"}
   }
 }
}
```
Rules: every one of the 244 WEB-C verse keys ("c:v", WEB-C numbering) must be present. `rationale`, `confidence` and `recension` are required on every verse. For any verse whose `verdict` is not `ok`, `issues`, `literal`, `suggested`, `rationale` and `xref` are required. `recension.follows`: `GI` = Vaticanus text; `GI-A` = WEB-C follows an Alexandrinus/other-GI reading shown in the apparatus rather than Vaticanus; `GII` = follows Sinaiticus; `mixed`; `other` (Vulgate / no Greek support). `recension.note` is required when `follows` is not `GI` or when `gii_differs` is `substantial`. `final_verdict` is the verdict after the cross-check: if NETS clearly shows your flag was wrong, downgrade (e.g. minor → ok) but keep the record; omit it or set it equal to `verdict` otherwise. For `ok` verses `issues` may be `[]` and literal/suggested/xref may be omitted.

## Cross-check with NETS
Download the NETS Tobit PDF (free to read, copyrighted) to a temporary directory OUTSIDE the repo, e.g. `mkdir -p /tmp/nets-gemini && curl -fsSL -A "Mozilla/5.0" -o /tmp/nets-gemini/tobit.pdf https://ccat.sas.upenn.edu/nets/edition/19-tobit-nets.pdf && pdftotext -layout /tmp/nets-gemini/tobit.pdf /tmp/nets-gemini/tobit.txt`. NETS prints GII and GI in parallel columns with Swete/Rahlfs/Göttingen verse numbers (which differ from WEB-C's in places — use the versification note). For every flagged verse, check NETS's GI rendering (and GII where relevant) and record whether it supports your flag. NEVER copy NETS text into the repo: paraphrase, and quote at most a few words. Do not commit the PDF or its text.

## Build, validate, commit
```sh
python3 scripts/build_review.py --aligned data/tobit.aligned.json \
  --annotations reviews/gemini-4-neon/tobit.annotations.json \
  --json-out reviews/gemini-4-neon/tobit.review.json \
  --md-out reviews/gemini-4-neon/tobit.review.md
```
It must run without "annotation errors". Do not modify scripts/, data/ or sources/; if you hit a genuine bug, describe it in your final message rather than working around it. Then commit ONLY your three files on this worktree's branch (`git add reviews/gemini-4-neon/tobit.annotations.json reviews/gemini-4-neon/tobit.review.json reviews/gemini-4-neon/tobit.review.md && git commit -m "Tobit: blind Gemini 4 Neon review"` — the commit message must end with a blank line and then `Co-Authored-By: Gemini 4 Neon <noreply@google.com>`). Do not push, do not merge, do not open a PR.

Do the actual review of all 244 verses with care: read each verse's Greek, not just the English. Budget your effort so the whole book gets the same attention (chapters 10-14 as much as 1-3).

## Final message
Report: the commit SHA and branch; initial and final verdict counts (ok/minor/significant); number of flagged verses and cross-check result counts; recension counts (follows / gii_differs); your top 5 most important flags with one line each; the global issues; any tooling problems; and an explicit statement confirming you did not read any file under reviews/ other than the three you wrote.
````
