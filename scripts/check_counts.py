#!/usr/bin/env python3
"""Check that every count the project publishes comes from, and agrees with, reviews/derived/stats.json.

1. Rebuilds the derived data in memory and fails if a committed file is stale:
   reviews/derived/stats.json and the README stats block (scripts/build_stats.py),
   reviews/derived/tracks.json (scripts/tracks.py), reviews/derived/suggestions.json
   (scripts/check_suggestions.py) and the Ruth reviewer packet (scripts/make_review_packet.py).
2. If the site has been built (web/dist), checks every number the pages print through the
   <Stat> component (<span data-stat="books.ruth.union.flagged_any" data-fmt="int">32</span>)
   against stats.json, and fails on any difference or unknown key. Pages print counts only
   through <Stat>, so this covers the findings, home, about, read and review-packet pages.
3. Looks in the built pages and the README for "<model> flagged N" phrases and fails if N is
   neither that model's initial nor final flag count for any book (the kind of contradiction
   that once showed 23 and 25 for the same review).

Usage:
  python3 scripts/check_counts.py              # after `cd web && npm run build` for the HTML checks
  python3 scripts/check_counts.py --no-html    # data files only
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys

import build_stats
import check_suggestions
import make_review_packet
import review_data as rd
import tracks

DIST = rd.ROOT / "web" / "dist"
STAT_SPAN = re.compile(r'<span[^>]*\bdata-stat="([^"]+)"[^>]*\bdata-fmt="([^"]+)"[^>]*>([^<]*)</span>')


def format_stat(v, fmt: str) -> str:
    """Must match formatStat() in web/src/lib/stats.ts."""
    if v is None:
        return "—"
    if fmt == "pct":
        return f"{int(v * 100 + 0.5) if v >= 0 else round(v * 100)}%"
    if fmt == "k":
        return f"{v:.2f}"
    return str(v)


def lookup(stats: dict, path: str):
    cur = stats
    for part in path.split("."):
        if isinstance(cur, list):
            if part == "length":
                return len(cur)
            cur = cur[int(part)]
        elif isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            raise KeyError(path)
    if isinstance(cur, list):
        raise KeyError(path)
    return cur


def check_data(errors: list[str]) -> dict:
    s = build_stats.build()
    if not build_stats.OUT.exists() or rd.load_json(build_stats.OUT) != json.loads(json.dumps(s)):
        errors.append("reviews/derived/stats.json is stale: run python3 scripts/build_stats.py")
    readme = build_stats.README.read_text(encoding="utf-8")
    if build_stats.with_readme(readme, build_stats.readme_block(s)) != readme:
        errors.append("README.md stats block is stale: run python3 scripts/build_stats.py")
    t = tracks.build()
    if not tracks.OUT.exists() or rd.load_json(tracks.OUT) != json.loads(json.dumps(t)):
        errors.append("reviews/derived/tracks.json is stale: run python3 scripts/tracks.py")
    sg, _, sg_errors = check_suggestions.build()
    if not check_suggestions.OUT.exists() or rd.load_json(check_suggestions.OUT) != json.loads(json.dumps(sg)):
        errors.append("reviews/derived/suggestions.json is stale: run python3 scripts/check_suggestions.py")
    errors += [f"suggestions: {e}" for e in sg_errors]
    md, csv_text = make_review_packet.packet("ruth")
    for p, txt in ((make_review_packet.OUT_DIR / "ruth-unanimous.md", md), (make_review_packet.OUT_DIR / "ruth-unanimous.csv", csv_text)):
        if not p.exists() or p.read_text(encoding="utf-8") != txt:
            errors.append(f"{rd.rel(p)} is stale: run python3 scripts/make_review_packet.py --book ruth")
    return s


def flagged_phrases(text: str, s: dict, where: str, errors: list[str]) -> None:
    allowed: dict[str, set[int]] = {}
    for b in s["books"].values():
        for m in b["models"].values():
            allowed.setdefault(m["label"], set()).update({m["flagged_final"], m["flagged_initial"]})
    for label, ok in allowed.items():
        for m in re.finditer(re.escape(label) + r"[^.<]{0,30}?\bflagged (\d+)\b", text):
            if int(m.group(1)) not in ok:
                errors.append(f"{where}: \"{m.group(0)}\" contradicts stats.json ({label} flagged {sorted(ok)})")


def check_html(s: dict, errors: list[str]) -> int:
    checked = 0
    pages = sorted(DIST.rglob("*.html"))
    for p in pages:
        t = p.read_text(encoding="utf-8")
        for key, fmt, shown in STAT_SPAN.findall(t):
            checked += 1
            try:
                want = format_stat(lookup(s, key), fmt)
            except (KeyError, IndexError, ValueError):
                errors.append(f"{rd.rel(p)}: data-stat {key} is not in stats.json")
                continue
            if html.unescape(shown).strip() != want:
                errors.append(f"{rd.rel(p)}: {key} shows {shown!r}, stats.json says {want!r}")
        visible = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", "", t)))
        flagged_phrases(visible, s, rd.rel(p), errors)
    return checked


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-html", action="store_true", help="skip the web/dist checks")
    args = ap.parse_args()
    errors: list[str] = []
    s = check_data(errors)
    flagged_phrases(build_stats.README.read_text(encoding="utf-8"), s, "README.md", errors)
    checked = None
    if not args.no_html:
        if DIST.exists():
            checked = check_html(s, errors)
            if checked == 0:
                errors.append("web/dist has no data-stat numbers: is it an old build?")
        else:
            print("note: web/dist not found; build the site (cd web && npm run build) to check the pages")
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    if errors:
        return 1
    print("counts OK: derived files up to date" + (f"; {checked} numbers in web/dist match stats.json" if checked else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
