#!/usr/bin/env python3
"""Validate suggested texts against translation policy §11.4 and §11.5, and write a normalized copy.

Policy §11.4: a suggestion is one complete replacement text for the verse, with no inline
alternatives ("(or: ...)", "[or: ...]", " / "), no ellipses or truncation, no bracketed notes
and no footnote text. §11.5: a Tobit suggestion may not cross recensions (it must translate GI).

The existing reviews were written before the policy and break these rules. They are history
and are not rewritten. Instead this script writes reviews/derived/suggestions.json, in which
each reviewer suggestion is normalized:

  - inline alternatives and bracketed notes are moved out of `text` into `notes`;
  - a suggestion that is not a complete verse (ellipsis, a fragment, an instruction instead of
    text) keeps its wording but is marked `incomplete: true`, with the reasons;
  - a Tobit suggestion that the independent adjudication marked invalid for crossing
    recensions is marked `cross_recension: true`;
  - the adjudication's own judgment of the suggestion (valid / adoptable / reason) is attached.

The site shows the normalized version. The legacy violations are reported as warnings.

Errors (exit status 1 with --check):
  - a normalized text that still contains an alternative, a bracket, or an ellipsis it does not
    declare as incomplete;
  - an adjudication `recommended_text` that breaks §11.4 in any way (alternatives, brackets,
    ellipsis, or not a complete verse);
  - reviews/derived/suggestions.json is stale.

Usage:
  python3 scripts/check_suggestions.py            # write reviews/derived/suggestions.json, print report
  python3 scripts/check_suggestions.py --check    # also fail if stale or on any error
"""
from __future__ import annotations

import argparse
import json
import re
import sys

import review_data as rd

OUT = rd.DERIVED / "suggestions.json"

BRACKET = re.compile(r"\s*\[\s*(?:(or|fn|footnote|note)\b\s*[:,]?\s*)?([^\]]*)\]", re.I)
PAREN_OR = re.compile(r"\s*\(\s*or\b\s*[:,]?\s*([^)]*)\)", re.I)
# "...!" or "..."  /  "..." — or keep WEB ...  (lower-case "or" only, so "? Or could ..." inside a quote is kept)
TRAILING_OR = re.compile(r"(?:(?<=[”\"\]])\s*(?:—\s*)?|\s+—\s+)or\s+(.+)$")
PAREN_NOTE = re.compile(r"\s*\(\s*((?:following|cf\.|i\.e\.|lit\.|see|note)\b[^)]*)\)", re.I)
NOTE_SENTENCE = re.compile(r"(?:^|(?<=[.!?”\"]))\s*((?:Add a note|Note (?:the|that|its))\b[^.]*\.)")
SLASH = re.compile(r"([\w’'-]+) / ([\w’'-]+)")
# An editing instruction rather than text: "Keep WEB's sense; add footnote: ...", "Add Amen after ...".
INSTRUCTION = re.compile(r"^(keep|retain|add|use|delete|omit|replace)\b(?=.*\b(footnote|note|WEB|the text|direct address|Amen)\b)", re.I)
ELLIPSIS = re.compile(r"\.\.\.|…")
END_PUNCT = re.compile(r"[.!?;:,”\"’')\]—]$")

# Patterns that must not survive normalization (and must never appear in a recommended text).
FORBIDDEN = [
    (re.compile(r"\(\s*or\b|\[\s*or\b|\bor:\s", re.I), "inline alternative"),
    (re.compile(r"\[[^\]]*\]"), "bracketed note"),
    (re.compile(r"\s/\s"), "slash alternative"),
    (re.compile(r"\b(fn|footnote)\s*:", re.I), "footnote text"),
]


def words(s: str) -> list[str]:
    return re.findall(r"[\w’']+", s)


def completeness(text: str, web: str) -> list[str]:
    """Reasons a text is not a complete replacement for the WEB-C verse (empty list = complete)."""
    reasons = []
    t = text.strip()
    if ELLIPSIS.search(t):
        reasons.append("ellipsis (truncated text)")
    lead_t = re.sub(r"^[\"“‘'(\s]+", "", t)
    lead_w = re.sub(r"^[\"“‘'(\s]+", "", web.strip())
    if lead_t[:1].islower() and lead_w[:1].isupper():
        reasons.append("starts mid-sentence where the verse does not")
    if END_PUNCT.search(web.strip()) and not END_PUNCT.search(t):
        reasons.append("does not end where the verse ends")
    wt, ww = len(words(t)), len(words(web))
    if ww and wt < 0.6 * ww:
        reasons.append(f"covers only part of the verse ({wt} of {ww} words)")
    return reasons


def normalize(original: str, web: str) -> dict:
    notes: list[str] = []
    violations: list[str] = []
    text = original

    if INSTRUCTION.match(text.strip()):
        return {"text": None, "notes": [text.strip()], "incomplete": True,
                "incomplete_reasons": ["an instruction, not replacement text"],
                "violations": ["instruction instead of a replacement text"]}

    def bracket(m: re.Match) -> str:
        kind, body = (m.group(1) or "").lower(), m.group(2).strip()
        if kind == "or":
            notes.append(f"Or: {body}")
            violations.append("inline alternative [or: ...]")
        elif kind in ("fn", "footnote", "note"):
            notes.append(f"Footnote: {body}" if body else "Footnote (no text given)")
            violations.append("bracketed footnote")
        else:
            notes.append(f"Note: {body}")
            violations.append("bracketed note")
        return ""

    text = BRACKET.sub(bracket, text)

    def paren(m: re.Match) -> str:
        notes.append(f"Or: {m.group(1).strip()}")
        violations.append("inline alternative (or: ...)")
        return ""

    text = PAREN_OR.sub(paren, text)

    def paren_note(m: re.Match) -> str:
        notes.append(f"Note: {m.group(1).strip()}")
        violations.append("parenthetical note")
        return ""

    text = PAREN_NOTE.sub(paren_note, text)

    def note_sentence(m: re.Match) -> str:
        notes.append(m.group(1).strip())
        violations.append("note or instruction inside the text")
        return ""

    text = NOTE_SENTENCE.sub(note_sentence, text)
    m = TRAILING_OR.search(text)
    if m:
        notes.append(f"Or: {m.group(1).strip()}")
        violations.append("trailing alternative (\"... or ...\")")
        text = text[: m.start()]

    def slash(m: re.Match) -> str:
        notes.append(f"Or: {m.group(2)}")
        violations.append("slash alternative")
        return m.group(1)

    text = SLASH.sub(slash, text)
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\s+([,.;:!?”’])", r"\1", text)
    reasons = completeness(text, web)
    if ELLIPSIS.search(original):
        violations.append("ellipsis / truncated text")
    if reasons and not ELLIPSIS.search(original):
        violations.append("not a complete verse")
    return {"text": text, "notes": notes, "incomplete": bool(reasons), "incomplete_reasons": reasons,
            "violations": violations}


def strict_errors(text: str, web: str) -> list[str]:
    errs = [what for rx, what in FORBIDDEN if rx.search(text)]
    errs += completeness(text, web)
    return errs


def cross_recension_reason(reason: str) -> bool:
    return bool(re.search(r"§4\.3\.2|§11\.5|recension|\bGII\b", reason))


def build() -> tuple[dict, list[str], list[str]]:
    warnings: list[str] = []
    errors: list[str] = []
    out = {"generated_by": "scripts/check_suggestions.py", "policy": "docs/translation-policy.md §11.4, §11.5",
           "books": {}, "recommended": {}, "summary": {}}
    for slug, revs in rd.discover().items():
        al = rd.aligned(slug)
        adj = rd.adjudication(slug)
        judged = {}
        label_to_id = {r["label"]: rid for rid, r in revs.items()}
        if adj:
            for v in adj["verses"]:
                for s in v.get("suggestions", []):
                    rid = label_to_id.get(s.get("reviewer"))
                    if rid:
                        judged[(rid, v["ref"])] = s
        book: dict = {}
        counts = {"suggestions": 0, "legacy_violations": 0, "with_notes": 0, "incomplete": 0, "cross_recension": 0,
                  "adjudicator_invalid": 0}
        for rid, r in revs.items():
            entries = {}
            for key, v in rd.verses(r["json"]).items():
                s = rd.suggestion_of(v)
                if not s:
                    continue
                web = al[key]["web"]["text"]
                n = normalize(s, web)
                entry = {"original": s, **n, "cross_recension": False, "adjudicator": None}
                j = judged.get((rid, key))
                if j:
                    entry["adjudicator"] = {"valid": bool(j.get("valid")), "adoptable": bool(j.get("adoptable")),
                                            "reason": j.get("reason", "")}
                    if not j.get("valid"):
                        counts["adjudicator_invalid"] += 1
                        if slug == "tobit" and cross_recension_reason(j.get("reason", "")):
                            entry["cross_recension"] = True
                for rx, what in FORBIDDEN:
                    if n["text"] and rx.search(n["text"]):
                        errors.append(f"{slug} {key} {rid}: normalized text still has {what}")
                if n["text"] and ELLIPSIS.search(n["text"]) and not n["incomplete"]:
                    errors.append(f"{slug} {key} {rid}: normalized text has an ellipsis but is not marked incomplete")
                counts["suggestions"] += 1
                counts["legacy_violations"] += bool(n["violations"])
                counts["with_notes"] += bool(n["notes"])
                counts["incomplete"] += n["incomplete"]
                counts["cross_recension"] += entry["cross_recension"]
                for what in n["violations"]:
                    warnings.append(f"legacy {slug} {key} {rid}: {what}")
                if entry["cross_recension"]:
                    warnings.append(f"legacy {slug} {key} {rid}: crosses recensions (adjudication: {j.get('reason', '')})")
                entries[key] = entry
            book[rid] = dict(sorted(entries.items(), key=lambda kv: rd.key_sort(kv[0])))
        out["books"][slug] = book
        rec = {}
        if adj:
            for v in adj["verses"]:
                t = v.get("recommended_text")
                if not t:
                    continue
                errs = strict_errors(t, al[v["ref"]]["web"]["text"])
                rec[v["ref"]] = {"text": t, "errors": errs}
                errors += [f"{slug} {v['ref']} adjudication recommended_text: {e}" for e in errs]
        out["recommended"][slug] = rec
        counts["recommended_texts"] = len(rec)
        out["summary"][slug] = counts
    return out, warnings, errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="fail if the derived file is stale or on any error")
    ap.add_argument("--quiet", action="store_true", help="print only the summary, not each legacy warning")
    args = ap.parse_args()
    data, warnings, errors = build()
    if not args.quiet:
        for w in warnings:
            print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    for slug, c in data["summary"].items():
        print(f"{slug}: {c['suggestions']} reviewer suggestions, {c['legacy_violations']} with legacy §11.4 violations "
              f"({c['with_notes']} with alternatives/notes moved out, {c['incomplete']} incomplete), "
              f"{c['cross_recension']} cross-recension; {c['recommended_texts']} adjudication recommended texts checked")
    if args.check:
        stale = not OUT.exists() or rd.load_json(OUT) != json.loads(json.dumps(data))
        if stale:
            print(f"{rd.rel(OUT)} is stale: run python3 scripts/check_suggestions.py", file=sys.stderr)
        return 1 if (stale or errors) else 0
    rd.write_json(OUT, data)
    print(f"wrote {rd.rel(OUT)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
