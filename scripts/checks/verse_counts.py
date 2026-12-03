#!/usr/bin/env python3
"""Verse counts and versification.

Each data/<book>.aligned.json must hold exactly the verses of its English source, once each, in order:

  - the chapter/verse list is compared with three independent sources: a fixed table of the standard
    English versification (below), the \\c/\\v markers of the WEB-C USFM in sources/web-c/, and for Ruth
    the verse osisIDs of the OSHB Hebrew (Hebrew and English numbering coincide in Ruth) or for Tobit the
    RV 1895 USFM (WEB-C's base text, same verse division);
  - no duplicate keys, no gaps (every chapter runs 1..n), `ref`/`book`/`verse_count` agree with the records;
  - Tobit only, against data/versification/tobit.json: every listed WEB-C verse exists, every verse's
    Greek refs are exactly the ones the table maps it to (1:1 otherwise), and every GI verse of Swete
    (sources/swete/Tobit.GI-B.tsv) is used, split pieces included, with no Greek verse used twice whole.
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from checks.common import ROOT, Result, main  # noqa: E402
import review_data as rd  # noqa: E402

# Standard English chapter lengths (KJV/RV tradition, which WEB-C follows). Ruth: 22/23/18/22 = 85.
# Tobit (RV 1895 Apocrypha division, not Swete/Rahlfs; see data/versification/tobit.json) = 244.
EXPECTED = {
    "ruth": [22, 23, 18, 22],
    "tobit": [22, 14, 17, 21, 22, 17, 18, 21, 6, 12, 19, 22, 18, 15],
}
USFM = {"ruth": "sources/web-c/09-RUTeng-web-c.usfm", "tobit": "sources/web-c/41-TOBeng-web-c.usfm"}
SECOND = {"ruth": ("OSHB Ruth.xml", "sources/morphhb/Ruth.xml"), "tobit": ("RV 1895 USFM", "sources/rv1895/41-TOBeng-rv.usfm")}
NAMES = {"ruth": ("RUT", "Ruth"), "tobit": ("TOB", "Tobit")}
KEY = re.compile(r"^(\d+):(\d+)$")


def usfm_keys(path: Path) -> list[str]:
    keys, ch = [], None
    for m in re.finditer(r"\\(c|v) (\d+)(?:-(\d+))?", path.read_text(encoding="utf-8")):
        if m.group(1) == "c":
            ch = int(m.group(2))
        else:
            lo, hi = int(m.group(2)), int(m.group(3) or m.group(2))
            keys += [f"{ch}:{v}" for v in range(lo, hi + 1)]
    return keys


def osis_keys(path: Path) -> list[str]:
    return [f"{c}:{v}" for c, v in re.findall(r'<verse osisID="[^".]+\.(\d+)\.(\d+)"', path.read_text(encoding="utf-8"))]


def expected_keys(slug: str) -> list[str]:
    return [f"{c}:{v}" for c, n in enumerate(EXPECTED[slug], 1) for v in range(1, n + 1)]


def compare(r: Result, label: str, got: list[str], want: list[str], what: str) -> None:
    if got == want:
        return
    gs, ws = set(got), set(want)
    dup = sorted((k for k, n in Counter(got).items() if n > 1), key=rd.key_sort)
    missing = sorted(ws - gs, key=rd.key_sort)
    extra = sorted(gs - ws, key=rd.key_sort)
    parts = []
    if missing:
        parts.append(f"missing {', '.join(missing[:12])}{' …' if len(missing) > 12 else ''}")
    if extra:
        parts.append(f"unexpected {', '.join(extra[:12])}{' …' if len(extra) > 12 else ''}")
    if dup:
        parts.append(f"duplicated {', '.join(dup)}")
    if not parts:
        parts.append("same verses, different order")
    r.fail(f"{label}: does not match {what} ({len(got)} vs {len(want)} verses): {'; '.join(parts)}")


def check_tobit_versification(r: Result, verses: list[dict]) -> None:
    table = rd.load_json(rd.DATA / "versification" / "tobit.json")
    w2g = table["web_to_gi"]
    by_key = {f"{v['chapter']}:{v['verse']}": v for v in verses}
    gi = [line.split("\t", 1)[0] for line in (ROOT / "sources/swete/Tobit.GI-B.tsv").read_text(encoding="utf-8").splitlines() if line.strip()]
    gi_set = set(gi)
    if len(gi) != len(gi_set):
        r.fail("sources/swete/Tobit.GI-B.tsv: duplicate GI verse numbers")
    for k, segs in w2g.items():
        r.checked += 1
        if k not in by_key:
            r.fail(f"data/versification/tobit.json: web_to_gi lists WEB-C {k}, which is not in data/tobit.aligned.json")
        for s in segs:
            if s["ref"] not in gi_set:
                r.fail(f"data/versification/tobit.json: WEB-C {k} maps to GI {s['ref']}, which is not a Swete GI verse")
    whole: Counter = Counter()
    parts: dict[str, list[str]] = {}
    for k, v in by_key.items():
        r.checked += 1
        want = list(dict.fromkeys(s["ref"] for s in w2g.get(k, [{"ref": k}])))
        got = v["greek"]["refs"]
        if got != want:
            r.fail(f"data/tobit.aligned.json {k}: Greek refs {got}, versification table says {want}")
        seg_refs = [s["ref"] for s in v["greek"]["segments"]]
        if seg_refs != [s["ref"] for s in w2g.get(k, [{"ref": k}])]:
            r.fail(f"data/tobit.aligned.json {k}: segments {seg_refs} do not follow the versification table")
        for s in v["greek"]["segments"]:
            if s["part"] == "whole":
                whole[s["ref"]] += 1
            else:
                parts.setdefault(s["ref"], []).append(s["part"])
            if not s.get("text", "").strip():
                r.fail(f"data/tobit.aligned.json {k}: empty Greek segment for GI {s['ref']}")
    for ref in gi:
        if whole[ref] > 1:
            r.fail(f"GI {ref} is assigned whole to {whole[ref]} WEB-C verses")
        if whole[ref] and ref in parts:
            r.fail(f"GI {ref} is assigned both whole and in parts")
        if not whole[ref] and ref not in parts:
            r.fail(f"GI {ref} is not assigned to any WEB-C verse")
        if ref in parts:
            p = parts[ref]
            if p.count("start") != 1 or p.count("end") != 1:
                r.fail(f"GI {ref} is split but its parts are {p} (need one start and one end)")
    used = set(whole) | set(parts)
    for ref in sorted(used - gi_set, key=rd.key_sort):
        r.fail(f"data/tobit.aligned.json uses GI {ref}, which is not in Swete's GI text")
    for k in table.get("gi_to_gii", {}):
        if k not in gi_set:
            r.fail(f"data/versification/tobit.json: gi_to_gii key {k} is not a GI verse")
    for k in table.get("gii_lacunae", {}).get("refs", []):
        if not KEY.match(k):
            r.fail(f"data/versification/tobit.json: bad lacuna ref {k!r}")


def run() -> Result:
    r = Result("verse-counts", "verse counts and versification")
    slugs = sorted(p.name.split(".")[0] for p in rd.DATA.glob("*.aligned.json"))
    for slug in slugs:
        path = rd.DATA / f"{slug}.aligned.json"
        label = rd.rel(path)
        if slug not in EXPECTED:
            r.fail(f"{label}: no expected versification for this book in scripts/checks/verse_counts.py")
            continue
        j = rd.load_json(path)
        verses = j["verses"]
        keys = [f"{v['chapter']}:{v['verse']}" for v in verses]
        r.checked += len(keys)
        code, name = NAMES[slug]
        for v, k in zip(verses, keys):
            if v.get("ref") != f"{name} {k}":
                r.fail(f"{label} {k}: ref is {v.get('ref')!r}, expected {name + ' ' + k!r}")
            if v.get("book") != code:
                r.fail(f"{label} {k}: book is {v.get('book')!r}, expected {code}")
        if j.get("book") != code:
            r.fail(f"{label}: book is {j.get('book')!r}, expected {code}")
        if j.get("verse_count") != len(verses):
            r.fail(f"{label}: verse_count says {j.get('verse_count')}, file has {len(verses)} verses")
        compare(r, label, keys, expected_keys(slug), f"standard versification {EXPECTED[slug]}")
        compare(r, label, keys, usfm_keys(ROOT / USFM[slug]), USFM[slug])
        what, p = SECOND[slug]
        compare(r, label, keys, osis_keys(ROOT / p) if p.endswith(".xml") else usfm_keys(ROOT / p), what)
        chapters = Counter(v["chapter"] for v in verses)
        r.note(f"{name}: {len(verses)} verses, chapters " + "/".join(str(chapters[c]) for c in sorted(chapters)))
        if slug == "tobit":
            check_tobit_versification(r, verses)
    return r


if __name__ == "__main__":
    sys.exit(main(run))
