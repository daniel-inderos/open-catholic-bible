#!/usr/bin/env python3
"""Shared loader for the committed reviews, used by the derived-data scripts
(tracks.py, check_suggestions.py, build_stats.py, check_counts.py, make_review_packet.py).

Reviewers are discovered the same way the website's ingest does it (web/scripts/ingest.ts):
every folder under reviews/ that holds <book>.review.json is a reviewer, and the legacy
top-level reviews/<book>.review.json is attributed from its `reviewer` field
(Claude Opus 5.5 for reviews/ruth.review.json). The generated *.review.json files are read,
never written.

Standard library only.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REVIEWS = ROOT / "reviews"
DERIVED = REVIEWS / "derived"
DATA = ROOT / "data"
SKIP_DIRS = {"comparison", "adjudication", "derived", "human", "prompts"}

VERDICTS = ("ok", "minor", "significant")
BOOKS = {"RUT": ("ruth", "Ruth"), "TOB": ("tobit", "Tobit")}
RETAIN = re.compile(r"^(retain|keep) (the )?(web-c|text)( text)?\.?$", re.I)


def label_from_slug(slug: str) -> str:
    """'claude-opus-5-5' -> 'Claude Opus 5.5'; 'gpt-6-2-astra' -> 'GPT 6.2 Astra' (as ingest.ts does)."""
    out: list[str] = []
    for p in [x for x in re.split(r"[-_]+", slug) if x]:
        if p.isdigit() and out and re.fullmatch(r"\d+(\.\d+)*", out[-1]):
            out[-1] = f"{out[-1]}.{p}"
        elif p.lower() == "gpt":
            out.append("GPT")
        else:
            out.append(p[:1].upper() + p[1:])
    return " ".join(out)


def rel(p: Path) -> str:
    return p.resolve().relative_to(ROOT).as_posix()


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def write_json(p: Path, obj) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def ref_key(chapter: int, verse: int) -> str:
    return f"{chapter}:{verse}"


def key_sort(k: str):
    c, v = k.split(":")
    return int(c), int(re.match(r"\d+", v).group(0))


def discover() -> dict[str, dict[str, dict]]:
    """{book_slug: {reviewer_id: {"path": Path, "label": str, "json": dict}}}, reviewers sorted by id."""
    folders = sorted(p for p in REVIEWS.iterdir() if p.is_dir() and p.name not in SKIP_DIRS)
    folder_ids = [p.name for p in folders]
    found: dict[str, dict[str, dict]] = {}

    def add(rid: str, path: Path, folder: bool):
        j = load_json(path)
        code = j.get("book")
        if code not in BOOKS:
            return
        slug = BOOKS[code][0]
        cur = found.setdefault(slug, {}).get(rid)
        if cur and cur["folder"] and not folder:
            return  # a folder file wins over a legacy top-level one
        found[slug][rid] = {"path": path, "label": label_from_slug(rid), "json": j, "folder": folder}

    for top in sorted(REVIEWS.glob("*.review.json")):
        text = load_json(top).get("reviewer", "").lower()
        rid = next((f for f in folder_ids if label_from_slug(f).lower() in text), None)
        if rid:
            add(rid, top, False)
    for f in folders:
        for p in sorted(f.glob("*.review.json")):
            add(f.name, p, True)
    return {b: dict(sorted(r.items())) for b, r in sorted(found.items(), key=lambda kv: kv[0])}


def suggestion_of(v: dict) -> str | None:
    s = v.get("suggested_revision")
    if not isinstance(s, str) or not s.strip() or RETAIN.match(s.strip()):
        return None
    return s


def verses(review_json: dict) -> dict[str, dict]:
    """ref key -> the verse record of a built review (generated *.review.json)."""
    out = {}
    for v in review_json["verses"]:
        out[ref_key(v["chapter"], v["verse"])] = v
    return out


def final(v: dict) -> str:
    return v.get("final_verdict") or v["verdict"]


def aligned(slug: str) -> dict[str, dict]:
    j = load_json(DATA / f"{slug}.aligned.json")
    return {ref_key(v["chapter"], v["verse"]): v for v in j["verses"]}


def adjudication(slug: str) -> dict | None:
    p = REVIEWS / "adjudication" / f"{slug}.adjudication.json"
    return load_json(p) if p.exists() else None
