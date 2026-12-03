# Licenses

## This project's own work — CC0 1.0

Scripts, data derived by this project, review annotations and reports are dedicated to the public domain under
[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/) — see `LICENSE`.

Some files are not entirely the project's own work: they embed openly licensed original-language material. Each such
file has **one** license, the one that governs the file as a whole, listed below and, machine-readably, in
[`licenses.json`](licenses.json) (checked by `scripts/audit_licenses.py`). The CC0 dedication covers only this project's
own contributions inside them.

## One license per file

| File(s) | License of the file | Why |
|---|---|---|
| `data/tobit.aligned.json` | **GPL-3.0** | Mixed: Swete's Greek text from the **eliranwong/LXX-Swete-1930** digitization (GPL-3.0) together with Swete's apparatus from **First1KGreek** (CC BY-SA 4.0), plus public-domain English (WEB-C, RV 1895) and CC0 alignment. |
| `reviews/<model>/tobit.review.json` (3 files) | **GPL-3.0** | Mixed, as above: each embeds the Greek verse text and the apparatus for every verse, plus CC0 review annotations. |
| `reviews/<model>/tobit.review.md` (3 files) | **GPL-3.0** | Mixed, as above: the reports quote the Greek text and the apparatus lines of the flagged verses. |
| `data/ruth.aligned.json` | **CC BY 4.0** | Open Scriptures Hebrew Bible lemmas and morphology (CC BY 4.0) with the public-domain WLC text and WEB-C. Not mixed with a share-alike license. Attribution: *"Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb"*. |
| `reviews/**/ruth.review.{json,md}`, `docs/review-packets/*` | **CC0 1.0** | Project work plus the public-domain WLC Hebrew text and WEB-C; no OSHB lemmas or morphology. |
| `data/versification/tobit.json`, the comparison and adjudication files, `docs/*`, `reviews/derived/*` | **CC0 1.0** | Project work. They quote short Greek or Hebrew words and phrases (a few words at a time) from public-domain editions, as commentary. |
| `sources/swete/*` | GPL-3.0 | Input, unchanged license. |
| `sources/first1kgreek/*` | CC BY-SA 4.0 | Input, unchanged license. |
| `sources/morphhb/*` | CC BY 4.0 | Input, unchanged license. |
| `sources/web-c/*`, `sources/rv1895/*` | public domain | Inputs. |
| The built website's Tobit reader pages (`/read/tobit/...`) | GPL-3.0 | They show the Greek text and the apparatus. The rest of the site is CC0. |

**Why GPL-3.0 for the mixed files.** CC BY-SA 4.0 lists GPLv3 as a compatible license, so CC BY-SA 4.0 material may be
included in a GPL-3.0 work (the reverse is not allowed). A file that combines the First1KGreek apparatus with the
eliranwong Greek text is therefore distributed under GPL-3.0 as a whole, with attribution to both: *Swete, ed.;
digitized by Eliran Wong (LXX-Swete-1930), GPL-3.0; apparatus from First1KGreek, Open Greek and Latin / Harvard College
Library, CC BY-SA 4.0.* The 1907 printed edition is in the public domain, and a faithful transcription of a public-domain
text probably attracts no new copyright in the US; the project honours the digitizers' licenses anyway.

> **This is not legal advice.** It is the maintainer's reading of the licenses, written for transparency. If you plan to
> redistribute these files, check the licenses yourself or ask a lawyer.

## The English text (planned CC0 release)

The project's eventual revised English text will be released as a **CC0, English-only** file, with no Hebrew, Greek or
other source-language text in it, so that it carries none of the licenses above. `scripts/export_english.py` builds that
file from the English alone (today: WEB-C, unchanged, public domain) and refuses to write any line that contains Greek or
Hebrew characters; WEB-C footnotes that quote the Hebrew are left out. The revised text will not be called the "World
English Bible" (an eBible.org trademark).

## Inputs

| Source | Files | License | Notes |
|---|---|---|---|
| **World English Bible, Catholic Edition** (`eng-web-c`), eBible.org — <https://ebible.org/eng-web-c/> | `sources/web-c/09-RUTeng-web-c.usfm`, `sources/web-c/copr.htm` | **Public domain** | "World English Bible" is a trademark of eBible.org: if the text is changed, the result must not be called the World English Bible. Downloaded from `https://ebible.org/Scriptures/eng-web-c_usfm.zip` (HTML generated 24 Nov 2026). |
| **Westminster Leningrad Codex** (WLC 4.20), J. Alan Groves Center | consonants, vowels and accents inside `sources/morphhb/Ruth.xml` | **Public domain** | |
| **Open Scriptures Hebrew Bible** (morphhb) — <https://github.com/openscriptures/morphhb> | `sources/morphhb/Ruth.xml`, `sources/morphhb/LICENSE.md` | **CC BY 4.0** (lemmas, morphology, markup) | Required attribution: *"Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb"*. |
| **World English Bible, Catholic Edition** — Tobit | `sources/web-c/41-TOBeng-web-c.usfm` | **Public domain** | Same download as Ruth. WEB-C's Tobit is a modernization of the RV 1895 (below). |
| **Revised Version 1895 with Apocrypha** (`eng-rv`), eBible.org — <https://ebible.org/eng-rv/> | `sources/rv1895/41-TOBeng-rv.usfm`, `sources/rv1895/copr.htm` | **Public domain** | WEB-C's base text for Tobit; committed so reviewers can tell WEB-C's own edits from inherited RV readings. From `https://ebible.org/Scriptures/eng-rv_usfm.zip`. |
| **H. B. Swete, *The Old Testament in Greek according to the Septuagint***, vol. II, 3rd ed. (Cambridge, 1907) | (printed source of the two files below) | **Public domain** | Prints Tobit twice: Codex Vaticanus (B, short text GI) above, Codex Sinaiticus (ℵ, long text GII) below. Scan: <https://archive.org/details/oldtestamenting02swet>. |
| **LXX-Swete-1930** digitization by Eliran Wong (text supplied by Pasquale Amicarelli) — <https://github.com/eliranwong/LXX-Swete-1930>, commit `1d3efc3` | `sources/swete/Tobit.GI-B.tsv`, `sources/swete/Tobit.GII-S.tsv` (Tobit extracted by `scripts/extract_swete.py`), `sources/swete/LICENSE` | **GPL-3.0** (repository license) | The only openly licensed digital text found that contains Swete's **Sinaiticus** Tobit. Used for both Greek forms so tokenization and verse numbers are consistent. |
| **First1KGreek** TEI of Swete's Tobit (B text + apparatus), Harvard/Leipzig, corrected by Digital Divide Data — <https://github.com/OpenGreekAndLatin/First1KGreek>, commit `ed91552`, `tlg0527.tlg021` | `sources/first1kgreek/tlg0527.tlg021.1st1K-grc1.xml` | **CC BY-SA 4.0** | Used only for Swete's critical apparatus (Alexandrinus and corrector readings), which the eliranwong text lacks. Its verse text has OCR noise (apparatus fragments inline, 1:7-8 merged), so it is not used as the main text. Attribution: *Swete, ed.; First1KGreek, Open Greek and Latin / Harvard College Library, CC BY-SA 4.0.* |

## Evaluated and not committed (Tobit)

| Source | Why not |
|---|---|
| **Rahlfs 1935 / CATSS LXX morphology** (CCAT, <http://ccat.sas.upenn.edu/gopher/text/religion/biblical/lxxmorph/>) and **eliranwong/LXX-Rahlfs-1935** | CATSS requires a signed user declaration; the eliranwong derivative is **CC BY-NC-SA 4.0**. Neither is open (non-commercial, restricted), so neither can feed a CC0 project. The Rahlfs text itself is also claimed by the Deutsche Bibelgesellschaft. |
| **OpenScriptorium/lxx-morph** (Rahlfs-based lemma/parsing for both Tobit forms) — <https://github.com/OpenScriptorium/lxx-morph> | Labelled CC BY 4.0, but its tokens derive from the eliranwong Rahlfs edition (CC BY-NC-SA, from CATSS), so the open label is doubtful; its parsing is also partly machine-generated (`confidence`/`source` fields). Available **opt-in only**: `scripts/fetch_sources.sh --with-morph` downloads it to git-ignored `sources/lxx-morph/`, and `align.py --book TOB --morph-dir sources/lxx-morph` writes git-ignored `data/local/tobit.aligned+morph.json`. |
| **Codex Sinaiticus Project** transcription (<https://codexsinaiticus.org>) | Not openly licensed for redistribution; Swete's printed ℵ text serves instead. |

## Consulted, not redistributed

| Source | Use | License |
|---|---|---|
| **NET Bible** notes — <https://netbible.org> (© 1996–2019 Biblical Studies Press) | Cross-checking flags. Notes are cited by verse and paraphrased in `reviews/`; no note text is stored in this repository. | Copyrighted; not CC0-compatible. |
| **NETS** — *A New English Translation of the Septuagint* (© 2007 International Organization for Septuagint and Cognate Studies / Oxford University Press), Tobit by Alexander A. Di Lella — <https://ccat.sas.upenn.edu/nets/edition/> | Cross-checking Tobit flags (it translates GI and GII in parallel). Cited by verse and paraphrased in `reviews/`; no NETS text is stored in this repository. | Copyrighted; free to read online. |
| **American Standard Version** (1901), eBible.org | Checking which WEB renderings are inherited from its ASV base. | Public domain (not committed; can be fetched from <https://ebible.org/Scriptures/eng-asv_usfm.zip>). |

## Checksums of committed sources (SHA-256)

```
5d018c3ee8eb9f9c064def6eb787403eccf81f528920c0ad77da32c9fb9bbdb7  sources/web-c/09-RUTeng-web-c.usfm
fb6a2660383c7176941cb87b2be182ef634b66d49d057635869f4d9cb1f0a11e  sources/morphhb/Ruth.xml
```

Tobit sources: see `sources/SHA256SUMS.tobit` (checked by `scripts/fetch_sources.sh`).
