# Review prompt: Ruth AI review pilot

- Model: `claude-opus-5-5` (provider instance `claudeAgent`, via T3 Code)
- Effort / reasoning setting: not recorded in T3 thread metadata (provider default unless set)
- Runtime mode: full-access
- Thread created: 2026-12-02T21:50:37.668Z (UTC)
- Exported verbatim from the first user message of the T3 Code thread on 2026-12-02.

## Prompt (verbatim)

````text
Pilot for the 'Open Catholic Bible' idea: an open, AI-assisted, 73-book modern-English Catholic Bible released into the public domain (CC0), where every translation decision is documented per verse. Base text: World English Bible Catholic Edition (public domain, https://ebible.org/eng-web-c/ ; ebible.org has downloadable USFM/VPL/text zips). Pilot book: Ruth (4 chapters).

1. Initialize this folder as a git repo with a README explaining the project and a sensible layout (e.g. sources/, data/, reviews/, scripts/). Download the WEB Catholic Edition Ruth text and an openly licensed Hebrew source (e.g. Open Scriptures Hebrew Bible / morphhb on GitHub, Westminster Leningrad Codex with lemmas and morphology). Record licenses in the repo.
2. Write a small script that aligns WEB and Hebrew per verse into structured data.
3. Review every verse of Ruth: WEB English vs the Hebrew. Per verse record: WEB text, Hebrew text, verdict (ok / minor / significant), issue type if any (accuracy, omission, ambiguity silently resolved, archaism, consistency), suggested revision, and a one-line rationale. Be conservative; don't invent problems; mark uncertainty.
4. For each flagged verse, cite what the Hebrew literally says, and where possible cross-check against a public scholarly reference (e.g. NET Bible notes at netbible.org) and mark whether the flag held up.
5. Save results as JSON (one record per verse) plus a readable markdown report in reviews/. Commit.

Finish with a summary: counts by verdict, the 5-8 most interesting flags (WEB vs suggested wording and why), weaknesses of the AI review itself (false positives, things it couldn't judge), and an honest take on scaling to all 73 books (deuterocanonical books need Greek/LXX sources).
````
