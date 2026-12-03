#!/usr/bin/env python3
"""Retro-classify every existing reviewer flag into a track (translation policy §11.2).

The reviews in reviews/ were written before the policy existed, so their flags carry
issue types but no `track`. This script assigns one deterministically from the issue types
and writes the result to reviews/derived/tracks.json. The review files are not modified.

Rule (policy §11.2):
  - accuracy issue types: accuracy, omission, addition, ambiguity silently resolved,
    silent recension mixing, textual choice
  - policy issue types: archaism (e.g. "Behold" for hinneh), register, gender language,
    consistency (key terms, names), key term
  - a flag with issue types of both kinds is `accuracy` (mixed -> accuracy)
  - a flag with only policy issue types is `policy`
  - a flag with no recognised issue type is `accuracy` (the conservative default; none exist today)

A "flag" is a verse whose verdict is not `ok`. Both the initial verdict and the final verdict
(after the cross-check) are recorded, so a flag that was later withdrawn still has a track.

Usage:
  python3 scripts/tracks.py            # write reviews/derived/tracks.json
  python3 scripts/tracks.py --check    # exit 1 if the committed file is stale
"""
from __future__ import annotations

import argparse
import json
import sys

import review_data as rd

ACCURACY_ISSUES = {"accuracy", "omission", "addition", "ambiguity silently resolved", "silent recension mixing",
                   "textual choice"}
# Synonyms seen in the policy text are accepted too.
POLICY_ISSUES = {"archaism", "register", "gender language", "gender-language", "consistency", "term consistency",
                 "term-consistency", "key term"}
OUT = rd.DERIVED / "tracks.json"


def classify(issue_types) -> str:
    issues = {str(x).strip().lower() for x in issue_types or []}
    if issues & ACCURACY_ISSUES:
        return "accuracy"
    if issues and issues <= POLICY_ISSUES:
        return "policy"
    return "accuracy"


def build() -> dict:
    out = {
        "generated_by": "scripts/tracks.py",
        "policy": "docs/translation-policy.md §11.2",
        "rule": "accuracy if any accuracy issue type (mixed -> accuracy); policy if only policy issue types; "
                "accuracy if no recognised issue type",
        "accuracy_issue_types": sorted(ACCURACY_ISSUES),
        "policy_issue_types": sorted(POLICY_ISSUES),
        "books": {},
    }
    for slug, revs in rd.discover().items():
        book = {}
        for rid, r in revs.items():
            flags = {}
            for key, v in rd.verses(r["json"]).items():
                if v["verdict"] == "ok" and rd.final(v) == "ok":
                    continue
                flags[key] = {
                    "verdict": v["verdict"],
                    "final_verdict": rd.final(v),
                    "issue_types": v.get("issue_types") or [],
                    "track": classify(v.get("issue_types")),
                }
            book[rid] = {"source": rd.rel(r["path"]), "flags": dict(sorted(flags.items(), key=lambda kv: rd.key_sort(kv[0])))}
        out["books"][slug] = book
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="fail if reviews/derived/tracks.json is stale")
    args = ap.parse_args()
    data = build()
    if args.check:
        if not OUT.exists() or rd.load_json(OUT) != json.loads(json.dumps(data)):
            print(f"{rd.rel(OUT)} is stale: run python3 scripts/tracks.py", file=sys.stderr)
            return 1
        print(f"{rd.rel(OUT)} is up to date")
        return 0
    rd.write_json(OUT, data)
    n = sum(len(r["flags"]) for b in data["books"].values() for r in b.values())
    print(f"wrote {rd.rel(OUT)}: {n} flags classified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
