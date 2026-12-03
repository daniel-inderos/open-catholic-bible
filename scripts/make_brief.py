#!/usr/bin/env python3
"""Generate the brief given to a reviewer (an AI model or a person) for one book.

The brief states the task, the annotation schema (schema_version 2), the rules for
verdicts, flag tracks, suggestions and recensions, and then quotes the sections of the
translation policy (docs/translation-policy.md) and the glossary entries
(docs/glossary.json) that apply to the book. Reviewers cite policy sections by number
in each flag's `policy` field; build_review.py checks the citations.

Usage:
    python3 scripts/make_brief.py --book RUT --reviewer-slug claude-opus-5-5 > brief.md
    python3 scripts/make_brief.py --book TOB --reviewer-slug gemini-4-neon --out /tmp/tobit.brief.md

The brief is generated, not hand-edited: change the policy, the glossary or this script.
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import policy as pol  # noqa: E402

ROOT = pol.ROOT

# Books the pipeline can review today: aligned data and how to describe the original.
BOOKS = {
    "RUT": {
        "name": "Ruth", "slug": "ruth", "language": "Hebrew",
        "target": "the Masoretic Text (Westminster Leningrad Codex via OSHB); the reading text uses the qere where "
                  "the Masoretes mark one (policy §4.1)",
        "literal_field": "literal",
        "cross_check": "NET Bible translators' and text-critical notes (netbible.org). Cite by verse and paraphrase; "
                       "never copy note text into the repository.",
    },
    "TOB": {
        "name": "Tobit", "slug": "tobit", "language": "Greek",
        "target": "GI, the short Greek text: Swete's Codex Vaticanus, read together with the GI witnesses in Swete's "
                  "apparatus (chiefly Alexandrinus, A). WEB-C translates GI and the data align WEB-C to GI, so GI is "
                  "the target text (policy §4.3.2)",
        "literal_field": "literal",
        "cross_check": "NETS, Tobit, tr. A. A. Di Lella (it translates GI and GII in parallel). Cite by verse and "
                       "paraphrase; never copy NETS text into the repository.",
        "recension": {"target": "GI", "allowed": ["GI", "GI-A"], "other": "GII"},
    },
}

ACCURACY_ISSUES = ["accuracy", "omission", "addition", "ambiguity silently resolved", "silent recension mixing",
                   "textual choice"]
POLICY_ISSUES = ["archaism", "register", "gender language", "consistency", "key term"]


def wanted_sections(policy: pol.Policy, code: str) -> list[pol.Section]:
    """Policy sections that apply to this book, in document order."""
    groups = pol.book_groups(code)
    nt = "NT" in groups
    greek = "OT-greek" in groups
    hebrew = "OT-hebrew" in groups
    out = []
    for s in policy.sections:
        top = s.number.split(".")[0]
        if top in {"2", "10", "12", "13", "14"}:      # corrections, glossary table, sources, verify, change log
            continue
        if top == "4" and s.level == 3:
            if s.number == "4.1" and not hebrew:
                continue
            if s.number == "4.2" and nt:
                continue
            if s.number == "4.3" and not greek:
                continue
            if s.number == "4.4" and not nt:
                continue
        if top == "8" and s.level == 3 and (s.books is None or not (groups & s.books)):
            continue                                   # 8.x without a books marker (e.g. 8.13) is not quoted
        out.append(s)
    return out


def glossary_table(entries: list[dict]) -> str:
    def cell(xs) -> str:
        return "; ".join(xs).replace("|", "\\|") if xs else ""
    rows = ["| Term | Preferred | Disallowed | Flagged | WEB-C now | Policy | Note |", "|---|---|---|---|---|---|---|"]
    for e in entries:
        term = e["term"] + (f" ({e['transliteration']})" if e.get("transliteration") else "")
        if e["kind"] == "proper-name":
            term = f"{e['term']} ({e['original']})"
        rows.append("| " + " | ".join([
            term.replace("|", "\\|"), cell(e["preferred"]), cell(e["disallowed"]), cell(e["flagged"]),
            (e.get("web_c") or "").replace("|", "\\|"), cell(e.get("policy", [])),
            (e.get("note") or "").replace("|", "\\|").replace("\n", " "),
        ]) + " |")
    return "\n".join(rows)


def example_annotation(code: str, b: dict) -> str:
    verse = {
        "verdict": "minor",
        "track": "accuracy",
        "issues": ["accuracy"],
        "confidence": "medium",
        "literal": f"<the {b['language']} of this verse, as literally as is readable>",
        "suggested": "<one complete replacement text for the verse, ready to adopt>",
        "alternatives": ["<optional: other acceptable renderings, each complete>"],
        "footnote": "<optional: proposed footnote text>",
        "rationale": "<one or two sentences; cite the original>",
        "policy": ["§7.4"],
        "global": ["G1"],
        "xref": {"result": "supported", "note": "<what the cross-check source says, paraphrased>"},
    }
    if "recension" in b:
        r = b["recension"]
        verse["recension"] = {"follows": r["target"], "gii_differs": "minor", "suggestion_follows": r["target"],
                              "note": "<required when follows != GI or GII differs substantially>"}
    doc = {
        "book": code,
        "schema_version": 2,
        "policy_version": "<version from docs/translation-policy.md>",
        "reviewer": "<model or person>, <date> — requires human review",
        "method": "<how you reviewed, what you read, and a statement that the review is blind>",
        "global_issues": {
            "G1": {"title": "<book-wide question>", "issue_type": "consistency", "track": "policy",
                   "policy": ["§7.4"], "note": "<the question and a proposed rule>", "verses": ["1:1"]},
        },
        "verses": {"1:1": verse, "1:2": {"verdict": "ok", "confidence": "high", "rationale": "<why it is faithful>"}},
    }
    if "recension" in b:
        doc["verses"]["1:2"]["recension"] = {"follows": "GI", "gii_differs": "same"}
        doc["cross_check_source"] = {"name": "<source>", "short": "<abbrev>", "url": "<url>"}
    return json.dumps(doc, ensure_ascii=False, indent=1)


def render(code: str, slug: str) -> str:
    b = BOOKS[code]
    policy = pol.load_policy()
    gloss = pol.glossary_for(pol.load_glossary(), code)
    secs = wanted_sections(policy, code)
    rec = b.get("recension")
    out: list[str] = []
    w = out.append
    ann_path = f"reviews/{slug}/{b['slug']}.annotations.json"

    w(f"# Review brief: {b['name']} ({code})\n")
    w(f"Generated by `scripts/make_brief.py` from translation policy v{policy.version} ({policy.status}, "
      f"{policy.date}) and `docs/glossary.json`. Do not edit by hand.\n")

    w("## 1. Task\n")
    w(f"Review every verse of the World English Bible, Catholic Edition (WEB-C) {b['name']} against its target "
      f"text: {b['target']}. Record one annotation per verse in `{ann_path}`.\n")
    w(f"- **Input:** `data/{b['slug']}.aligned.json` (one record per WEB-C verse with the original-language text"
      + (", Swete's apparatus, the GII text where extant, the RV 1895 text WEB-C modernizes and a versification note"
         if rec else ", lemmas, morphology and ketiv/qere") + ").")
    w("- **Blind:** do not open any other review of this book (`reviews/*/` for this book, `reviews/comparison/`) "
      "before your annotations are committed. Say in `method` what you read.")
    w(f"- **Cross-check:** check every flag against {b['cross_check']}")
    w("- **Advisory only:** your review is a draft for qualified people to decide on (policy §3). Do not describe "
      "any wording as approved.")
    w("- **Do not edit** `data/`, other reviewers' files, the policy or the glossary. Disagreement with the policy "
      "goes in the rationale (policy §11.6).\n")

    w("## 2. Verdicts\n")
    w("- `ok`: faithful to the target text; no change needed. A verse affected only by a book-wide (global) issue "
      "is `ok` with the global issue referenced.")
    w("- `minor`: defensible but improvable (nuance, archaism, consistency, an undisclosed choice).")
    w("- `significant`: the English conveys a different meaning from the target text.")
    w("- Conservative by default: WEB-C is a good base. Stylistic preference alone is not a flag; a style flag must "
      "rest on a rule in the policy and cite it.\n")

    w("## 3. Two flag tracks (policy §11.2)\n")
    w("Every flagged verse (verdict not `ok`) has `track`:\n")
    w(f"- `accuracy`: meaning, omission, addition, mistranslation, ambiguity silently resolved, textual base. "
      f"Issue types: {', '.join(f'`{i}`' for i in ACCURACY_ISSUES)}.")
    w(f"- `policy`: faithful, but not following the policy's choices of style and wording (archaism such as "
      f"\"Behold\" for *hinneh*/*idou*, register, gender language, consistency of key terms and names, §8 "
      f"renderings). Issue types: {', '.join(f'`{i}`' for i in POLICY_ISSUES)}. Must cite at least one policy "
      f"section. Normally `minor`.")
    w("- A flag with issues from both lists is `accuracy`. Global issues also carry a `track`.\n")

    w("## 4. Suggested revisions (policy §11.4)\n")
    w("- `suggested` is **one** complete replacement text, ready to adopt as is.")
    w("- **No inline alternatives:** no \"(or: ...)\", no \"A / B\", no \"alternate reading\" remarks. Put other "
      "acceptable renderings in the `alternatives` list, each complete.")
    w("- **No truncation:** no ellipses (\"...\", \"…\"), no partial verses unless the rationale says which part "
      "of the verse the suggestion replaces.")
    w("- **No notes inside the text:** no bracketed notes or footnote text in `suggested`; a proposed footnote goes "
      "in `footnote`.")
    w("- Follow the glossary below: use its preferred renderings, never its disallowed ones; a flagged rendering "
      "needs a reason.\n")

    n = 5
    if rec:
        w(f"## {n}. Target text and recensions (policy §4.3.2, §11.5)\n")
        n += 1
        w(f"- **Target text: {rec['target']}.** Accuracy is judged against {rec['target']}; readings of GI witnesses "
          f"in Swete's apparatus (e.g. Alexandrinus) count as {rec['target']} (`GI-A`). A difference from Vaticanus "
          "alone is not a reason to change WEB-C.")
        w(f"- **No cross-recension suggestions.** Your `suggested` text must translate {rec['target']}. Do not import "
          f"{rec['other']} wording into a {rec['target']}-based verse. {rec['other']} readings go in `rationale`, "
          "`alternatives` (labelled) or `footnote`, never in `suggested`. Record "
          f"`recension.suggestion_follows` (`{'` or `'.join(rec['allowed'])}`) for every flag with a suggestion; "
          "build_review.py rejects any other value.")
        w(f"- If {rec['target']} looks corrupt, either translate it as transmitted and say so, or propose an emendation "
          "of " + rec["target"] + " as a `textual choice` (policy §9) with the evidence in the rationale. A human decides.")
        w(f"- **Known example: Tobit 3:16.** GI reads \"before the glory of the great Raphael\", GII \"before the "
          "glory of God\". WEB-C's \"the great God\" mixes the two (a `silent recension mixing` flag on WEB-C), and a "
          "pilot review's suggestion kept GII's \"God\": that suggestion crossed recensions and is invalid.")
        w("- **When comparing or adjudicating reviews:** mark any suggestion that crosses recensions as invalid; it is "
          "not a candidate for adoption, whatever its merits.")
        w("- Also record for every verse `recension.follows` (GI, GI-A, GII, mixed, other) and `recension.gii_differs` "
          "(same, minor, substantial, absent); a note is required when follows is not GI or GII differs substantially.\n")

    w(f"## {n}. Citing the policy (policy §11.3)\n")
    n += 1
    w("- When a flag relies on a policy rule, list the section numbers in `policy`, e.g. `\"policy\": [\"§7.2\"]`, "
      "and you may mention them in the rationale (\"per §7.2\"). Cite the most specific number (a numbered paragraph "
      "such as §6.6 or a subsection such as §8.1).")
    w("- Every `policy`-track flag cites at least one section. An `accuracy` flag rests on the original text; a policy "
      "citation never replaces evidence.")
    w("- Recurring questions go in `global_issues` (G1, G2, ...) with their own `policy` citations, and are referenced "
      "from each verse's `global` list.\n")

    w(f"## {n}. Annotation format (schema_version 2)\n")
    n += 1
    w("```json")
    w(example_annotation(code, b))
    w("```\n")
    w("Required for every verse: `verdict`, `confidence`, `rationale`" + (", `recension`" if rec else "") + ". "
      "Required when flagged: `track`, `issues`, `literal`, `suggested`, `xref` (result: supported, "
      "partially_supported, not_supported, not_addressed). Optional: `final_verdict` (after the cross-check; a flag "
      "that did not hold up is downgraded but kept), `alternatives`, `footnote`, `policy`, `global`.\n")
    w("Validate before committing:\n")
    w("```sh")
    w(f"python3 scripts/build_review.py --aligned data/{b['slug']}.aligned.json \\\n"
      f"  --annotations {ann_path} \\\n"
      f"  --json-out reviews/{slug}/{b['slug']}.review.json --md-out reviews/{slug}/{b['slug']}.review.md")
    w("```\n")

    w(f"## {n}. Translation policy: sections that apply to {b['name']}\n")
    n += 1
    w(f"Quoted from `docs/translation-policy.md` (v{policy.version}, {policy.status}). The policy is provisional; "
      "where you think a rule is wrong for a verse, say so in the rationale.\n")
    skipped8 = [s for s in policy.sections if s.number.startswith("8.") and s not in secs]
    any8 = any(s.number.startswith("8.") for s in secs)
    for s in secs:
        hashes = "###" if s.level == 2 else "####"
        w(f"{hashes} §{s.number} {s.title}\n")
        if s.number == "8" and not any8:
            w("No passage in §8 concerns this book.\n")
        elif s.text:
            w(s.text + "\n")
        if s.number == "8" and skipped8:
            w("*Other §8 passages (not quoted here):* " + "; ".join(f"§{x.number} {x.title}" for x in skipped8) + ".\n")

    w(f"## {n}. Glossary entries for {b['name']}\n")
    w("From `docs/glossary.json`. Proper names are provisional: WEB-C's spelling is the baseline (policy §7.5). "
      "A rendering in *Disallowed* must not appear in the main text; *Flagged* needs a reason.\n")
    w(glossary_table(gloss) + "\n")
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--book", required=True, choices=sorted(BOOKS), help="USFM code of the book to review")
    ap.add_argument("--reviewer-slug", default="<model-slug>", help="folder under reviews/ for this reviewer")
    ap.add_argument("--out", type=Path, help="write here instead of stdout")
    args = ap.parse_args(argv)
    text = render(args.book, args.reviewer_slug)
    if args.out:
        args.out.write_text(text, encoding="utf-8")
        print(f"wrote {args.out}", file=sys.stderr)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
