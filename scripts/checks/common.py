"""Shared pieces of the automated checks (scripts/run_checks.py): the result type and the texts the
consistency checks read.

No AI and no network: every check reads committed files and compares them with fixed rules.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, field
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import review_data as rd  # noqa: E402

ROOT = rd.ROOT


@dataclass
class Result:
    """Outcome of one check. A failure makes run_checks.py exit non-zero; a warning is reported only."""
    name: str
    title: str
    checked: int = 0
    failures: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    skipped: bool = False

    def fail(self, msg: str) -> None:
        self.failures.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def note(self, msg: str) -> None:
        self.notes.append(msg)

    @property
    def status(self) -> str:
        if self.skipped:
            return "skip"
        if self.failures:
            return "fail"
        return "warn" if self.warnings else "pass"


def print_result(r: Result, limit: int | None = 25) -> None:
    print(f"[{r.status.upper()}] {r.name}: {r.title} ({r.checked} checked, {len(r.failures)} failures, "
          f"{len(r.warnings)} warnings)")
    for kind, items in (("fail", r.failures), ("warn", r.warnings), ("note", r.notes)):
        shown = items if limit is None or kind == "fail" else items[:limit]
        for m in shown:
            print(f"  {kind}: {m}")
        if len(shown) < len(items):
            print(f"  ... {len(items) - len(shown)} more {kind} lines (use --verbose)")


def main(run) -> int:
    """Standalone entry point for a check module: `python3 scripts/checks/<name>.py [--verbose]`."""
    r = run()
    print_result(r, None if "--verbose" in sys.argv else 25)
    return 1 if r.failures else 0


# --- Texts read by the proper-name and key-term checks -------------------------------------------------

BOOK_CODES = {slug: code for code, (slug, _name) in rd.BOOKS.items()}
BOOK_NAMES = {slug: name for _code, (slug, name) in rd.BOOKS.items()}


@dataclass
class Target:
    """One English text to check. `strict` texts fail on an inconsistency; legacy texts only warn."""
    slug: str          # book slug, e.g. "tobit"
    ref: str           # verse key, e.g. "3:7"
    kind: str          # "WEB-C", "adjudication", "suggestion (<reviewer>)", ...
    text: str
    strict: bool

    @property
    def where(self) -> str:
        return f"{BOOK_NAMES.get(self.slug, self.slug)} {self.ref} {self.kind}"


def books() -> list[str]:
    """Book slugs that have aligned data (data/<slug>.aligned.json)."""
    return sorted(p.name.split(".")[0] for p in rd.DATA.glob("*.aligned.json"))


def annotation_files() -> list[Path]:
    return sorted([*rd.REVIEWS.glob("*.annotations.json"), *rd.REVIEWS.glob("*/*.annotations.json")])


def targets(include_web: bool = True) -> list[Target]:
    """WEB-C (strict), adjudication recommended texts (strict), suggestions in policy-brief (v2) annotations
    (strict), human modified texts (strict) and normalized legacy reviewer suggestions (warn only)."""
    out: list[Target] = []
    for slug in books():
        if include_web:
            for key, v in rd.aligned(slug).items():
                out.append(Target(slug, key, "WEB-C", v["web"]["text"], True))
        adj = rd.adjudication(slug)
        for v in (adj or {}).get("verses", []):
            if v.get("recommended_text"):
                out.append(Target(slug, v["ref"], "adjudication recommended_text", v["recommended_text"], True))
        human = rd.REVIEWS / "human" / f"{slug}.json"
        if human.exists():
            for d in rd.load_json(human):
                if d.get("modified_text"):
                    out.append(Target(slug, d["ref"], f"human modified_text ({d.get('reviewer', '?')})",
                                      d["modified_text"], True))
    code_to_slug = {code: slug for code, (slug, _n) in rd.BOOKS.items()}
    for p in annotation_files():
        ann = rd.load_json(p)
        if int(ann.get("schema_version", 1)) < 2:
            continue  # legacy suggestions are checked in their normalized form below
        slug = code_to_slug.get(ann.get("book"))
        for key, a in ann.get("verses", {}).items():
            if slug and a.get("suggested"):
                out.append(Target(slug, key, f"suggested ({rd.rel(p)})", a["suggested"], True))
    sug = rd.DERIVED / "suggestions.json"
    if sug.exists():
        for slug, revs in rd.load_json(sug)["books"].items():
            for rid, entries in revs.items():
                for key, e in entries.items():
                    if e.get("text"):
                        out.append(Target(slug, key, f"legacy suggestion ({rid})", e["text"], False))
    return out
