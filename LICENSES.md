# Licenses

## This project's own work — CC0 1.0

Scripts, data derived by this project, review annotations and reports are dedicated to the public domain under
[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/) — see `LICENSE`.

Note: `data/ruth.aligned.json` and `reviews/ruth.review.json` contain Hebrew words, lemmas and morphology codes taken
from the Open Scriptures Hebrew Bible (CC BY 4.0, below). Those embedded portions remain under CC BY 4.0 and require
attribution when redistributed; the CC0 dedication covers only this project's own contributions.

## Inputs

| Source | Files | License | Notes |
|---|---|---|---|
| **World English Bible, Catholic Edition** (`eng-web-c`), eBible.org — <https://ebible.org/eng-web-c/> | `sources/web-c/09-RUTeng-web-c.usfm`, `sources/web-c/copr.htm` | **Public domain** | "World English Bible" is a trademark of eBible.org: if the text is changed, the result must not be called the World English Bible. Downloaded from `https://ebible.org/Scriptures/eng-web-c_usfm.zip` (HTML generated 24 Nov 2026). |
| **Westminster Leningrad Codex** (WLC 4.20), J. Alan Groves Center | consonants, vowels and accents inside `sources/morphhb/Ruth.xml` | **Public domain** | |
| **Open Scriptures Hebrew Bible** (morphhb) — <https://github.com/openscriptures/morphhb> | `sources/morphhb/Ruth.xml`, `sources/morphhb/LICENSE.md` | **CC BY 4.0** (lemmas, morphology, markup) | Required attribution: *"Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb"*. |

## Consulted, not redistributed

| Source | Use | License |
|---|---|---|
| **NET Bible** notes — <https://netbible.org> (© 1996–2019 Biblical Studies Press) | Cross-checking flags. Notes are cited by verse and paraphrased in `reviews/`; no note text is stored in this repository. | Copyrighted; not CC0-compatible. |
| **American Standard Version** (1901), eBible.org | Checking which WEB renderings are inherited from its ASV base. | Public domain (not committed; can be fetched from <https://ebible.org/Scriptures/eng-asv_usfm.zip>). |

## Checksums of committed sources (SHA-256)

```
5d018c3ee8eb9f9c064def6eb787403eccf81f528920c0ad77da32c9fb9bbdb7  sources/web-c/09-RUTeng-web-c.usfm
fb6a2660383c7176941cb87b2be182ef634b66d49d057635869f4d9cb1f0a11e  sources/morphhb/Ruth.xml
```
