# Open Catholic Bible — website

A static site generated at build time from the repository's `data/*.aligned.json` and `reviews/**`. No backend.

```sh
cd web
npm ci
npm run dev       # ingest + dev server on http://localhost:4321/
npm run build     # ingest + astro check + static build into web/dist/
npm run preview   # serve web/dist/
```

## How the data gets in

`scripts/ingest.ts` (run automatically before `dev` and `build`, or alone with `npm run ingest`) reads:

- `data/<book>.aligned.json` — WEB-C text, original-language text, variants, versification notes;
- every `reviews/<model>/<book>.review.json` (falling back to `<book>.annotations.json`), plus legacy top-level
  `reviews/<book>.review.json`, attributed from its `reviewer` field;
- every `reviews/comparison/*.json` except `*.judgments.json`: pairwise files (`model_a`/`model_b`, `adjudications`)
  and N-way files (`reviewers: [...]`, per-verse `votes`, `majority_verdict` and an optional `<model>_post_hoc_judgment`).
  Each comparison that resolves every verse becomes an "adjudication" on the site; where two adjudications disagree,
  the findings page says so.

and writes `src/generated/` (git-ignored). **Reviewers are discovered, not configured**: adding a folder such as
`reviews/gpt-6-2-astra/` makes that model appear everywhere (reader panel, charts, pairwise κ, Fleiss' κ for 3+ models). Agreement statistics are recomputed from the review files, so they do not depend on the
comparison files' format; the comparison files supply the written adjudications, spotlights and takeaways.
Labels are derived from folder names (`gpt-6-2-astra` → "GPT 6.2 Astra").
A `suggested_revision` that only says "Retain WEB-C." is treated as no suggestion.

The site never modifies `data/` or `reviews/`.

## Pages

`/` home (pitch, status, three steps) · `/read/` and `/read/<book>/<chapter>/` reader; selecting a verse opens its review
(deep link `#v5`), which leads with the WEB-C text, the suggested revision and one line of consensus, and keeps the original
language, each model's reasoning, cross-checks and adjudication behind "Details" · `/findings/` a few numbers, one chart and the
top flags per book, with the tables behind "More detail" · `/about/` why, roadmap, Church approval, licenses in brief, how to
contribute · `/method/` the full method and blindness provenance from git history · `/sources/` every input and its license ·
`/policy/` the draft translation policy, rendered at build time from `../docs/translation-policy.md` (the single source; the page
adds a header, a contents list and small capitals for LORD, and removes the tooling's `<!-- books: -->` markers).
`/roadmap` and `/contribute` redirect into `/about/`.

## Design

Deliberately plain: neutrals plus one accent, Source Serif 4 for scripture and headings, IBM Plex Sans for interface text
(Hebrew and Greek faces load only in the reader), one spacing scale, and whitespace instead of boxes. Tokens live at the top of
`src/styles/global.css`. Reviewers are named in text rather than colour-coded, so any number of models works without a palette.

## Deploying

Static output in `web/dist/`. The build reads files outside `web/` (`../data`, `../reviews`, `../docs`), so it needs the
whole repository checked out. Vercel uses the root `vercel.json` (repository root as the project root; install
`npm ci --prefix web`, build `npm run build --prefix web`, output `web/dist`). The dev server is allowed to read `..`
(`vite.server.fs.allow` in `astro.config.mjs`) for the policy page. GitHub Pages under a
sub-path: build with `BASE_PATH=/open-catholic-bible SITE_URL=https://<user>.github.io`. The git history is used to show
when each review was committed; on shallow clones that table says "git history unavailable".

**TODO:** set the real repository URL in `src/site.config.ts` (`REPO_URL`); all GitHub links are placeholders until then.
