# Licenses

## This project's own work — CC0 1.0

Scripts, data derived by this project, review annotations and reports are dedicated to the public domain under
[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/) — see `LICENSE`.

Note: `data/ruth.aligned.json` and `reviews/ruth.review.json` contain Hebrew words, lemmas and morphology codes taken
from the Open Scriptures Hebrew Bible (CC BY 4.0, below). Those embedded portions remain under CC BY 4.0 and require
attribution when redistributed; the CC0 dedication covers only this project's own contributions.

Likewise, `data/tobit.aligned.json` and the generated Tobit review JSON embed Greek text from two digitizations of
Swete's (public-domain) edition: the verse text from **eliranwong/LXX-Swete-1930 (GPL-3.0)** and Swete's critical
apparatus from **First1KGreek (CC BY-SA 4.0)**. The 1907 printed edition is in the public domain, and a faithful
transcription of a public-domain text probably attracts no new copyright in the US; but we honour the digitizers'
licenses: those embedded Greek portions are redistributed under GPL-3.0 / CC BY-SA 4.0 respectively (CC BY-SA 4.0 is
one-way compatible with GPL-3.0), not CC0. Our English review text, annotations and scripts remain CC0.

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
