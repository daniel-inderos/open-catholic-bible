#!/usr/bin/env python3
"""Run every automated check of the project and print a summary. No AI, no network (except `npm ci`).

Groups (all three by default, in this order):

  data   the data checks in scripts/checks/ and the existing check scripts:
           verse-counts         verse counts vs the versification (scripts/checks/verse_counts.py)
           review-completeness  every verse reviewed by every reviewer, disagreements adjudicated
           json-schemas         every JSON file valid against schemas/*.schema.json
           proper-names         names use the glossary (WEB-C) spelling
           key-terms            glossary preferred / disallowed renderings of key terms
           suggestions          scripts/check_suggestions.py --check (policy §11.4 / §11.5)
           derived-counts       scripts/check_counts.py --no-html (derived files up to date)
           manifest             scripts/build_manifest.py --check
           licenses             scripts/audit_licenses.py
           python-tests         python -m unittest discover -s scripts/tests
  site   cd web && npm ci && npm run build   (the build runs `astro check` first)
  built  scripts/check_counts.py against the built pages in web/dist

A failure in any check makes the exit status 1. Warnings are reported but do not fail: they mark legacy
review files (history, never rewritten) and wording a person should look at.

Usage:
  python3 scripts/run_checks.py                 # everything
  python3 scripts/run_checks.py --group data    # one group (repeatable)
  python3 scripts/run_checks.py --no-install    # site group without `npm ci` (use the existing node_modules)
  python3 scripts/run_checks.py --verbose       # every warning, not the first 25 per check

On GitHub Actions the summary table is also written to the job summary ($GITHUB_STEP_SUMMARY).
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import time
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parent
sys.path.insert(0, str(SCRIPTS))

from checks import completeness, key_terms, names, schemas, verse_counts  # noqa: E402
from checks.common import Result, print_result  # noqa: E402

PY = sys.executable
NATIVE = [verse_counts, completeness, schemas, names, key_terms]
SCRIPTS_DATA = [
    ("suggestions", "suggestions valid and reviews/derived/suggestions.json up to date",
     [PY, "scripts/check_suggestions.py", "--check"], "."),
    ("derived-counts", "derived files and README counts up to date", [PY, "scripts/check_counts.py", "--no-html"], "."),
    ("manifest", "provenance manifest hashes and commits", [PY, "scripts/build_manifest.py", "--check"], "."),
    ("licenses", "per-file licenses match the file contents", [PY, "scripts/audit_licenses.py"], "."),
    ("python-tests", "unit tests (scripts/tests)", [PY, "-m", "unittest", "discover", "-s", "scripts/tests"], "."),
]


def run_cmd(name: str, title: str, cmd: list[str], cwd: str, quiet_ok: bool = True) -> Result:
    r = Result(name, title)
    t0 = time.monotonic()
    p = subprocess.run(cmd, cwd=ROOT / cwd, capture_output=True, text=True)
    out = (p.stdout or "") + (p.stderr or "")
    r.checked = 1
    # Existing scripts print "warning: ..." for legacy findings; carry them over as warnings.
    for line in out.splitlines():
        if re.match(r"^\s*warning:", line):
            r.warn(line.split("warning:", 1)[1].strip())
    if p.returncode != 0:
        tail = [ln for ln in out.strip().splitlines() if ln.strip()][-40:]
        r.fail(f"`{' '.join(Path(c).name if i == 0 else c for i, c in enumerate(cmd))}` exited {p.returncode}"
               + ("".join(f"\n      | {ln}" for ln in tail)))
    else:
        lines = [ln.strip() for ln in out.strip().splitlines() if ln.strip() and not re.match(r"^\s*warning:", ln)]
        key = [ln for ln in lines if re.match(r"^(Ran \d+ tests|\d+ mixed-license|counts OK|reviews/manifest)", ln)]
        if key or lines:
            r.note((key or lines)[-1][:200])
    r.note(f"{time.monotonic() - t0:.1f}s")
    return r


def group_data() -> list[Result]:
    results = []
    for mod in NATIVE:
        try:
            results.append(mod.run())
        except Exception as e:  # a crash in a check is a failure, not a silent pass
            r = Result(mod.__name__.split(".")[-1], "crashed")
            r.fail(f"{type(e).__name__}: {e}")
            results.append(r)
        print_result(results[-1], LIMIT)
    for name, title, cmd, cwd in SCRIPTS_DATA:
        results.append(run_cmd(name, title, cmd, cwd))
        print_result(results[-1], LIMIT)
    return results


def group_site(install: bool) -> list[Result]:
    results = []
    if install:
        results.append(run_cmd("npm-ci", "install the site's locked dependencies", ["npm", "ci", "--no-audit", "--no-fund"], "web"))
        print_result(results[-1], LIMIT)
        if results[-1].failures:
            return results
    results.append(run_cmd("site-build", "astro check + astro build (web/dist)", ["npm", "run", "build"], "web"))
    print_result(results[-1], LIMIT)
    return results


def group_built() -> list[Result]:
    if not (ROOT / "web" / "dist").exists():
        r = Result("built-counts", "every number on the built pages matches stats.json")
        r.fail("web/dist not found: run the site group first (cd web && npm run build)")
        return [r]
    r = run_cmd("built-counts", "every number on the built pages matches stats.json", [PY, "scripts/check_counts.py"], ".")
    print_result(r, LIMIT)
    return [r]


def summary(results: list[Result]) -> str:
    rows = ["| Check | Status | Checked | Failures | Warnings |", "|---|---|---:|---:|---:|"]
    for r in results:
        rows.append(f"| {r.name} | {r.status} | {r.checked} | {len(r.failures)} | {len(r.warnings)} |")
    c = {s: sum(r.status == s for r in results) for s in ("pass", "warn", "fail")}
    rows.append("")
    rows.append(f"**{c['pass']} pass, {c['warn']} pass with warnings, {c['fail']} fail** "
                f"({sum(len(r.warnings) for r in results)} warnings in all)")
    return "\n".join(rows)


LIMIT: int | None = 25


def main() -> int:
    global LIMIT
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--group", action="append", choices=["data", "site", "built"], help="run only this group (repeatable)")
    ap.add_argument("--no-install", action="store_true", help="site group: skip `npm ci`")
    ap.add_argument("--verbose", action="store_true", help="print every warning")
    args = ap.parse_args()
    LIMIT = None if args.verbose else 25
    groups = args.group or ["data", "site", "built"]
    results: list[Result] = []
    for g in groups:
        print(f"\n=== {g} ===")
        if g == "data":
            results += group_data()
        elif g == "site":
            results += group_site(install=not args.no_install)
        else:
            results += group_built()
    text = summary(results)
    print("\n=== summary ===\n" + text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(f"### Checks: {', '.join(groups)}\n\n{text}\n\n")
    return 1 if any(r.failures for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
