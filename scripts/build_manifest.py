#!/usr/bin/env python3
"""Write reviews/manifest.json: when each review, comparison, adjudication, prompt, human-verdict and
policy file entered the repository, and a SHA-256 of its current contents.

Vercel (and any shallow clone) builds without git history, so the website cannot ask git when a
review was committed. This manifest is generated from the full history and committed, so the
Method page can show the ordering anyway.

For each file:
  first_commit  the commit that added it (hash, author date in ISO 8601 with UTC offset, committer date, subject)
  last_commit   the most recent commit that changed it
  sha256        of the file as it is now (so a reader can check the copy they have)

What it proves and what it does not: it records the order in which files were committed to this
repository. Commit dates are set by whoever makes the commit and can be changed before pushing, so
they are claims, not timestamps from a third party. And a review being committed before another
does not show that the second model never saw the first: models share training data, and the
sessions are documented only by the exported prompts (reviews/prompts/).

The manifest describes committed files, so it is regenerated in a commit after the files it lists:
  git commit ...                      # the reviews / prompts / policy change
  python3 scripts/build_manifest.py   # then record it
  git commit reviews/manifest.json

Usage:
  python3 scripts/build_manifest.py           # write reviews/manifest.json (needs full git history)
  python3 scripts/build_manifest.py --check   # verify hashes always; commits too when history is available
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys

import review_data as rd

OUT = rd.REVIEWS / "manifest.json"
EXCLUDE_DIRS = {"derived"}


def category(path: str) -> str:
    parts = path.split("/")
    if parts[0] == "docs":
        return "policy"
    sub = parts[1] if len(parts) > 2 else ""
    return {"comparison": "comparison", "adjudication": "adjudication", "prompts": "prompt", "human": "human verdicts"}.get(sub, "review")


def tracked_files() -> list[str]:
    files = [p for p in rd.REVIEWS.rglob("*") if p.is_file() and p.suffix in (".json", ".md")]
    out = []
    for p in files:
        r = rd.rel(p)
        if r == rd.rel(OUT) or any(part in EXCLUDE_DIRS for part in p.relative_to(rd.REVIEWS).parts[:-1]):
            continue
        out.append(r)
    out += ["docs/translation-policy.md", "docs/glossary.json"]
    return sorted(out, key=lambda r: (category(r), r))


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=rd.ROOT, capture_output=True, text=True, check=True).stdout.strip()


def history_available() -> bool:
    try:
        return git("rev-parse", "--is-shallow-repository") == "false"
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def commit_info(line: str) -> dict:
    h, adate, cdate, subject = line.split("\x1f", 3)
    return {"hash": h, "date": adate, "committer_date": cdate, "subject": subject}


def commits(path: str) -> tuple[dict | None, dict | None]:
    fmt = "--format=%H\x1f%aI\x1f%cI\x1f%s"
    added = git("log", "--diff-filter=A", fmt, "--", path).splitlines()
    last = git("log", "-1", fmt, "--", path).splitlines()
    return (commit_info(added[-1]) if added else None), (commit_info(last[0]) if last else None)


def build() -> dict:
    entries = []
    for path in tracked_files():
        first, last = commits(path)
        dirty = bool(git("status", "--porcelain", "--", path))
        entries.append({
            "path": path, "category": category(path), "first_commit": first, "last_commit": last,
            "sha256": rd.sha256(rd.ROOT / path), "bytes": (rd.ROOT / path).stat().st_size,
            "uncommitted_changes": dirty,
        })
    return {
        "generated_by": "scripts/build_manifest.py",
        "what_it_shows": "The order in which these files were committed to this repository, and a SHA-256 of each file's current contents.",
        "what_it_does_not_show": "Commit dates are written by whoever commits (author-controlled) and are not third-party timestamps. "
                                 "Commit order does not prove that a model was blind to other reviews; the models also share training data.",
        "dates": "ISO 8601 with UTC offset; 'date' is the author date, 'committer_date' the commit date",
        "files": entries,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.check:
        m = rd.load_json(OUT)
        listed = {f["path"]: f for f in m["files"]}
        errs = []
        for f in m["files"]:
            p = rd.ROOT / f["path"]
            if not p.exists():
                errs.append(f"{f['path']}: listed but missing")
            elif rd.sha256(p) != f["sha256"]:
                errs.append(f"{f['path']}: contents changed since the manifest was built")
        for path in tracked_files():
            if path not in listed:
                errs.append(f"{path}: not in the manifest")
        if history_available():
            fresh = {f["path"]: f for f in build()["files"]}
            for path, f in listed.items():
                g = fresh.get(path)
                if g and (g["first_commit"] != f["first_commit"] or g["last_commit"] != f["last_commit"]):
                    errs.append(f"{path}: commit history differs from the manifest")
        else:
            print("note: shallow clone or no git; checked hashes only")
        for e in errs:
            print(f"error: {e}", file=sys.stderr)
        if errs:
            print("run python3 scripts/build_manifest.py (after committing the files) and commit reviews/manifest.json", file=sys.stderr)
            return 1
        print(f"{rd.rel(OUT)}: {len(listed)} files, hashes match")
        return 0
    if not history_available():
        print("build_manifest.py needs the full git history (not a shallow clone)", file=sys.stderr)
        return 1
    m = build()
    rd.write_json(OUT, m)
    dirty = [f["path"] for f in m["files"] if f["uncommitted_changes"] or not f["first_commit"]]
    print(f"wrote {rd.rel(OUT)}: {len(m['files'])} files")
    if dirty:
        print("warning: uncommitted or untracked (commit them, then rebuild):\n  " + "\n  ".join(dirty), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
