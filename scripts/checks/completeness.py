#!/usr/bin/env python3
"""Review completeness.

For every book with aligned data and every reviewer (the three pilot reviewers, plus any other reviewer
folder under reviews/):

  - the reviewer's annotations file (reviews/<reviewer>/<book>.annotations.json, or for Claude Opus 5.5's
    Ruth review the legacy top-level reviews/ruth.annotations.json) has exactly one entry per verse;
  - the generated review (<book>.review.json) has the same verses, and its verdicts match the annotations
    (a stale generated file fails);
  - every verse whose final verdicts are not unanimous has exactly one entry in
    reviews/adjudication/<book>.adjudication.json, with the reviewers' actual final votes and the right
    pattern (two_vs_one / three_distinct); an entry for a unanimous verse is a warning;
  - the three-way comparison's unanimous / two_vs_one / three_distinct lists agree with the reviews.
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from checks.common import BOOK_NAMES, Result, books, main  # noqa: E402
import review_data as rd  # noqa: E402

REQUIRED_REVIEWERS = ("claude-opus-5-5", "gemini-4-neon", "gpt-6-2-astra")


def reviewer_ids() -> list[str]:
    folders = {p.name for p in rd.REVIEWS.iterdir() if p.is_dir() and p.name not in rd.SKIP_DIRS}
    return sorted(folders | set(REQUIRED_REVIEWERS))


def annotations_path(rid: str, slug: str) -> Path | None:
    p = rd.REVIEWS / rid / f"{slug}.annotations.json"
    if p.exists():
        return p
    legacy = rd.REVIEWS / f"{slug}.annotations.json"
    if legacy.exists() and rd.label_from_slug(rid).lower() in rd.load_json(legacy).get("reviewer", "").lower():
        return legacy
    return None


def check_set(r: Result, label: str, got: list[str], want: set[str]) -> None:
    dup = sorted((k for k, n in Counter(got).items() if n > 1), key=rd.key_sort)
    missing = sorted(want - set(got), key=rd.key_sort)
    extra = sorted(set(got) - want, key=rd.key_sort)
    if missing:
        r.fail(f"{label}: no entry for {len(missing)} verse(s): {', '.join(missing[:15])}{' …' if len(missing) > 15 else ''}")
    if extra:
        r.fail(f"{label}: entries for verses that do not exist: {', '.join(extra)}")
    if dup:
        r.fail(f"{label}: duplicate entries: {', '.join(dup)}")


def pattern(votes: list[str]) -> str:
    n = len(set(votes))
    return "unanimous" if n == 1 else "two_vs_one" if n == 2 and len(votes) == 3 else "three_distinct" if n == 3 else f"{n}_distinct"


def run() -> Result:
    r = Result("review-completeness", "every verse reviewed by every reviewer; every disagreement adjudicated")
    discovered = rd.discover()
    for slug in books():
        name = BOOK_NAMES.get(slug, slug)
        want = set(rd.aligned(slug))
        finals: dict[str, dict[str, str]] = {}
        for rid in reviewer_ids():
            label = rd.label_from_slug(rid)
            ap = annotations_path(rid, slug)
            if ap is None:
                r.fail(f"{name}: no annotations file for {label} (expected reviews/{rid}/{slug}.annotations.json)")
                continue
            ann = rd.load_json(ap)
            keys = list(ann.get("verses", {}))
            r.checked += len(keys)
            check_set(r, rd.rel(ap), keys, want)
            rev = discovered.get(slug, {}).get(rid)
            if rev is None:
                r.fail(f"{name}: no generated review for {label} (run scripts/build_review.py)")
                continue
            vs = rd.verses(rev["json"])
            check_set(r, rd.rel(rev["path"]), [rd.ref_key(v["chapter"], v["verse"]) for v in rev["json"]["verses"]], want)
            stale = [k for k, a in ann.get("verses", {}).items() if k in vs and (
                vs[k]["verdict"] != a.get("verdict") or rd.final(vs[k]) != a.get("final_verdict", a.get("verdict")))]
            if stale:
                r.fail(f"{rd.rel(rev['path'])}: verdicts differ from {rd.rel(ap)} at {', '.join(sorted(stale, key=rd.key_sort))} "
                       "(stale: rerun scripts/build_review.py)")
            finals[label] = {k: rd.final(v) for k, v in vs.items()}
        if len(finals) < 2:
            continue
        labels = sorted(finals)
        expected = {}
        for k in sorted(want, key=rd.key_sort):
            votes = [finals[lb].get(k) for lb in labels]
            if None in votes:
                continue
            p = pattern(votes)
            if p != "unanimous":
                expected[k] = (p, dict(zip(labels, votes)))
        adj = rd.adjudication(slug)
        adj_label = f"reviews/adjudication/{slug}.adjudication.json"
        if adj is None:
            if expected:
                r.fail(f"{name}: {len(expected)} non-unanimous verses but no {adj_label}")
            continue
        refs = [v["ref"] for v in adj["verses"]]
        r.checked += len(refs)
        dup = sorted((k for k, n in Counter(refs).items() if n > 1), key=rd.key_sort)
        if dup:
            r.fail(f"{adj_label}: duplicate entries for {', '.join(dup)}")
        missing = sorted(set(expected) - set(refs), key=rd.key_sort)
        if missing:
            r.fail(f"{adj_label}: no adjudication for non-unanimous verse(s) {', '.join(missing)}")
        for v in adj["verses"]:
            k = v["ref"]
            if k not in want:
                r.fail(f"{adj_label}: entry for {k}, which is not a verse of {name}")
                continue
            if k not in expected:
                r.warn(f"{adj_label}: {k} is adjudicated but the reviewers' final verdicts are unanimous")
                continue
            p, votes = expected[k]
            if v.get("votes") != votes:
                r.fail(f"{adj_label} {k}: votes {v.get('votes')} differ from the reviews' final verdicts {votes}")
            if v.get("pattern") != p:
                r.fail(f"{adj_label} {k}: pattern {v.get('pattern')!r}, reviews give {p!r}")
        if v_book := adj.get("book"):
            if v_book != name:
                r.fail(f"{adj_label}: book is {v_book!r}, expected {name!r}")
        tw = rd.REVIEWS / "comparison" / f"{slug}.three-way.json"
        if tw.exists():
            t = rd.load_json(tw)
            for key in ("two_vs_one", "three_distinct"):
                want_list = sorted((k for k, (p, _) in expected.items() if p == key), key=rd.key_sort)
                if sorted(t.get(key, []), key=rd.key_sort) != want_list:
                    r.fail(f"{rd.rel(tw)}: {key} list differs from the reviews (stale: rerun scripts/compare_reviews.py)")
            unanimous = sorted(set(want) - set(expected), key=rd.key_sort)
            if sorted(t.get("unanimous", []), key=rd.key_sort) != unanimous:
                r.fail(f"{rd.rel(tw)}: unanimous list differs from the reviews")
        r.note(f"{name}: {len(finals)} reviewers x {len(want)} verses; {len(expected)} non-unanimous, "
               f"{len(set(refs) & set(expected))} adjudicated")
    return r


if __name__ == "__main__":
    sys.exit(main(run))
