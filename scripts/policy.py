#!/usr/bin/env python3
"""Read the translation policy (docs/translation-policy.md) and the key-term glossary
(docs/glossary.json) so that review tooling can cite, check and quote them.

Used by make_brief.py (to put the relevant policy sections and glossary entries into a
review brief) and by build_review.py (to check that every section a review cites exists).

Section identifiers are the numbers in the policy: headings ("## 7. Register ...",
"### 8.1 Luke 1:28 ...") and numbered paragraphs ("6.6 **adelphoi in address.** ...").
A citation is written "§8.1"; a lettered sub-point ("§4.2.1(b)") resolves to its paragraph.

Standard library only.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POLICY_PATH = ROOT / "docs" / "translation-policy.md"
GLOSSARY_PATH = ROOT / "docs" / "glossary.json"

# Book groups used by `<!-- books: ... -->` markers and glossary scopes.
GREEK_OT = {"TOB", "JDT", "ESG", "WIS", "SIR", "BAR", "1MA", "2MA", "DAG"}
NT = {"MAT", "MRK", "LUK", "JHN", "ACT", "ROM", "1CO", "2CO", "GAL", "EPH", "PHP", "COL", "1TH", "2TH",
      "1TI", "2TI", "TIT", "PHM", "HEB", "JAS", "1PE", "2PE", "1JN", "2JN", "3JN", "JUD", "REV"}
# Books with Greek-only parts are reviewed against the Hebrew as well (policy §4.3.4-4.3.5).
ALIASES = {"EST": "ESG", "DAN": "DAG"}

HEADING = re.compile(r"^(#{2,3})\s+(\d+(?:\.\d+)*)\.?\s+(.*)$")
PARAGRAPH = re.compile(r"^(\d+\.\d+(?:\.\d+)?)\s")
BOOKS_MARK = re.compile(r"<!--\s*books:\s*([^>]*?)\s*-->")
CITATION = re.compile(r"^§?\s*(\d+(?:\.\d+)*)((?:\([a-z]\))*)$")


def book_groups(code: str) -> set[str]:
    """Scope labels that apply to a USFM book code."""
    code = ALIASES.get(code, code)
    groups = {"all", code}
    if code in NT:
        groups.add("NT")
    elif code in GREEK_OT:
        groups.add("OT-greek")
        if code in {"ESG", "DAG"}:
            groups.add("OT-hebrew")
    else:
        groups.add("OT-hebrew")
    return groups


@dataclass
class Section:
    number: str            # "8.1"
    title: str             # "Luke 1:28: *kecharitōmenē*"
    level: int             # 2 for "##", 3 for "###"
    lines: list[str] = field(default_factory=list)
    books: set[str] | None = None   # from a <!-- books: --> marker; None = no restriction

    @property
    def text(self) -> str:
        return "\n".join(self.lines).strip()


@dataclass
class Policy:
    version: str
    date: str
    status: str
    sections: list[Section]
    ids: set[str]          # every citable number: headings and numbered paragraphs

    def section(self, number: str) -> Section | None:
        return next((s for s in self.sections if s.number == number), None)

    def resolve(self, citation: str) -> str | None:
        """'§4.2.1(b)' -> '4.2.1' if that id exists, else None."""
        m = CITATION.match(citation.strip())
        if not m:
            return None
        return m.group(1) if m.group(1) in self.ids else None


def load_policy(path: Path = POLICY_PATH) -> Policy:
    raw = path.read_text(encoding="utf-8")
    front: dict[str, str] = {}
    body = raw
    if raw.startswith("---\n"):
        end = raw.index("\n---", 4)
        for line in raw[4:end].splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                front[k.strip()] = v.strip().strip('"')
        body = raw[end + 4:]
    sections: list[Section] = []
    ids: set[str] = set()
    cur: Section | None = None
    for line in body.splitlines():
        m = HEADING.match(line)
        if m:
            cur = Section(number=m.group(2), title=m.group(3).strip(), level=len(m.group(1)))
            sections.append(cur)
            ids.add(cur.number)
            continue
        if cur is None:
            continue
        b = BOOKS_MARK.search(line)
        if b:
            cur.books = {x.strip() for x in b.group(1).split(",") if x.strip()}
            continue
        p = PARAGRAPH.match(line)
        if p:
            ids.add(p.group(1))
        cur.lines.append(line)
    return Policy(version=front.get("version", "?"), date=front.get("date", "?"),
                  status=front.get("status", "?"), sections=sections, ids=ids)


def load_glossary(path: Path = GLOSSARY_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def glossary_for(glossary: dict, code: str) -> list[dict]:
    groups = book_groups(code)
    return [e for e in glossary["entries"] if groups & set(e.get("scope", []))]


def check_citations(cites, policy: Policy, where: str) -> list[str]:
    """Validation errors for a list of policy citations (empty list = fine)."""
    if cites is None:
        return []
    if not isinstance(cites, list) or not all(isinstance(c, str) for c in cites):
        return [f"{where}: policy must be a list of section citations like \"§8.1\""]
    return [f"{where}: policy section {c!r} not found in {POLICY_PATH.relative_to(ROOT)}"
            for c in cites if policy.resolve(c) is None]


if __name__ == "__main__":
    pol = load_policy()
    print(f"policy v{pol.version} ({pol.status}, {pol.date}): {len(pol.sections)} headed sections, {len(pol.ids)} citable ids")
    gl = load_glossary()
    errs = []
    for e in gl["entries"]:
        errs += check_citations(e.get("policy"), pol, f"glossary {e['id']}")
    print(f"glossary: {len(gl['entries'])} entries; " + ("all policy citations resolve" if not errs else "\n  " + "\n  ".join(errs)))
    raise SystemExit(1 if errs else 0)
