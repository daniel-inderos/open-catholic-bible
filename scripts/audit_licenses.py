#!/usr/bin/env python3
"""Audit the per-file licenses in licenses.json against what the committed files actually contain.

For every git-tracked file under data/, sources/, reviews/ and docs/:
  - it must match a pattern in licenses.json (first match wins);
  - a file that contains BOTH Swete's Greek verse text (the GPL-3.0 eliranwong digitization) and
    Swete's apparatus (the CC BY-SA 4.0 First1KGreek file) must be labelled GPL-3.0 and `mixed`;
  - a file labelled CC0 or public domain must not contain a long run of Greek script (more than 200
    characters: embedded Swete text, which is GPL-3.0 or CC BY-SA 4.0 as digitized, rather than short
    quotations) nor OSHB lemmas or morphology (CC BY 4.0). Hebrew text itself is the public-domain
    Westminster Leningrad Codex and may appear anywhere.

Prints the mixed-license files. This is a consistency check, not legal advice.

Usage: python3 scripts/audit_licenses.py
"""
from __future__ import annotations

import fnmatch
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GREEK = r"Ͱ-Ͽἀ-῿"
HEBREW = r"֐-׿"
LONG_GREEK = re.compile(rf"[{GREEK}][{GREEK}\s,.·;:'’\-]{{200,}}")
OSHB = re.compile(r'"(lemma|morph)"\s*:')
# Swete verse text arrives as `greek_text` / `"greek": {"text"` / "**Greek (GI ...)**"; apparatus as `greek_apparatus` / "Swete apparatus".
HAS_SWETE_TEXT = re.compile(r'"greek_text"\s*:\s*"[^"]|"greek"\s*:\s*\{|\*\*Greek \(G')
HAS_APPARATUS = re.compile(r'"greek_apparatus"\s*:\s*\[\s*\{|"apparatus"\s*:\s*\[\s*\{|Swete apparatus \d')


def main() -> int:
    rules = json.loads((ROOT / "licenses.json").read_text(encoding="utf-8"))["files"]
    files = subprocess.run(["git", "ls-files", "data", "sources", "reviews", "docs"], cwd=ROOT, capture_output=True,
                           text=True, check=True).stdout.split()
    files += [str(p.relative_to(ROOT)) for d in ("reviews/derived", "reviews/prompts", "reviews/human", "docs/review-packets")
              for p in (ROOT / d).glob("*") if p.is_file()]
    errors, mixed = [], []
    for f in sorted(set(files)):
        p = ROOT / f
        if not p.exists():
            continue
        rule = next((r for r in rules if fnmatch.fnmatch(f, r["pattern"])), None)
        if not rule:
            errors.append(f"{f}: no license entry in licenses.json")
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        lic = rule["license"]
        if f.startswith("sources/"):
            continue  # inputs carry their own single license
        if HAS_SWETE_TEXT.search(text) and HAS_APPARATUS.search(text):
            if lic != "GPL-3.0" or not rule.get("mixed"):
                errors.append(f"{f}: has Swete text (GPL-3.0) and First1KGreek apparatus (CC BY-SA 4.0) but is labelled {lic}")
        if rule.get("mixed"):
            mixed.append((f, lic))
        if lic in ("CC0 1.0", "public domain") and LONG_GREEK.search(text):
            errors.append(f"{f}: labelled {lic} but embeds a long run of Greek text (Swete digitization)")
        if lic in ("CC0 1.0", "public domain") and OSHB.search(text):
            errors.append(f"{f}: labelled {lic} but embeds OSHB lemmas or morphology (CC BY 4.0)")
    print(f"{len(mixed)} mixed-license files (labelled with the combined license):")
    for f, lic in mixed:
        print(f"  {f}: {lic}")
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
