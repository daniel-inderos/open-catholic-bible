#!/usr/bin/env python3
"""Proper-name consistency.

The glossary (docs/glossary.json, kind "proper-name") gives one spelling per name: WEB-C's. This check
looks for other spellings of those names (the glossary's `disallowed` list plus the variants known from
other Bibles in KNOWN_VARIANTS below, e.g. Tobiah, Reuel, Ecbatane, Gabelus, Ahikar, Asmodeus, Ninive,
Kilion, Mahalon) in, per book:

  - the WEB-C text (data/<book>.aligned.json)                   -> failure
  - adjudication recommended texts                              -> failure
  - suggestions in policy-brief (schema_version 2) annotations  -> failure
  - human `modified_text` decisions                             -> failure
  - legacy reviewer suggestions, normalized                     -> warning (they are history)
    (reviews/derived/suggestions.json)

Matching is case-sensitive and on whole words, so "Sara" does not match "Sarah". A variant that is also
the preferred spelling of another name in the same book is ignored.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from checks.common import BOOK_CODES, Result, main, targets  # noqa: E402
import policy  # noqa: E402

# Spellings of the glossary's names found in other Bibles and editions (NABRE, NRSV, Douay, Vulgate, RV
# 1895, Aramaic/Hebrew forms), in addition to each entry's `disallowed` list.
KNOWN_VARIANTS: dict[str, list[str]] = {
    "name-tob-tobias": ["Tobiah"],
    "name-tob-raguel": ["Reuel", "Raguël"],
    "name-tob-ecbatana": ["Ecbatane", "Ecbatanis"],
    "name-tob-gabael": ["Gabelus", "Gabaël"],
    "name-tob-achiacharus": ["Ahikar", "Ahiqar", "Akhikar", "Achior"],
    "name-tob-asmodaeus": ["Asmodeus", "Asmodaios"],
    "name-tob-nineveh": ["Ninive", "Nineve"],
    "name-tob-sarah": ["Sara", "Sarra"],
    "name-tob-raphael": ["Rafael"],
    "name-tob-azarias": ["Azariah"],
    "name-tob-naphtali": ["Nephthali", "Nephtali", "Nephthalim"],
    "name-rut-chilion": ["Kilion", "Chelion"],
    "name-rut-mahlon": ["Mahalon", "Maalon"],
    "name-rut-naomi": ["Noemi", "Noomi"],
    "name-rut-boaz": ["Booz"],
    "name-rut-orpah": ["Orpha"],
    "name-rut-elimelech": ["Elimelek"],
}


def word_re(s: str) -> re.Pattern:
    return re.compile(r"(?<![\w-])" + re.escape(s) + r"(?![\w-])")


def variants_for(code: str) -> list[tuple[str, str, re.Pattern]]:
    """[(variant, preferred spelling, compiled pattern)] for the proper names in scope for a book."""
    entries = [e for e in policy.glossary_for(policy.load_glossary(), code) if e["kind"] == "proper-name"]
    preferred = {e["preferred"][0] for e in entries}
    out = []
    for e in entries:
        for v in dict.fromkeys([*e.get("disallowed", []), *KNOWN_VARIANTS.get(e["id"], [])]):
            if v not in preferred:
                out.append((v, e["preferred"][0], word_re(v)))
    return out


def run() -> Result:
    r = Result("proper-names", "proper names use the glossary (WEB-C) spelling")
    cache: dict[str, list] = {}
    for t in targets(include_web=True):
        code = BOOK_CODES.get(t.slug)
        if code is None:
            continue
        if code not in cache:
            cache[code] = variants_for(code)
            r.note(f"{t.slug}: {len(cache[code])} variant spellings of "
                   f"{len({p for _, p, _ in cache[code]})} names checked")
        r.checked += 1
        for variant, pref, rx in cache[code]:
            if rx.search(t.text):
                msg = f"{t.where}: \"{variant}\" (glossary spelling: {pref})"
                (r.fail if t.strict else r.warn)(msg)
    return r


if __name__ == "__main__":
    sys.exit(main(run))
