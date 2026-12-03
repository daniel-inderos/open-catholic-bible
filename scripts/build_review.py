#!/usr/bin/env python3
"""Merge aligned source data with hand/AI-authored review annotations and emit
(1) one JSON record per verse and (2) a readable Markdown report.

Usage:
    python3 scripts/build_review.py \
        --aligned data/ruth.aligned.json \
        --annotations reviews/ruth.annotations.json \
        --json-out reviews/ruth.review.json \
        --md-out reviews/ruth.review.md

Greek books (Tobit) use the same command with the Tobit paths, e.g.
    python3 scripts/build_review.py \
        --aligned data/tobit.aligned.json \
        --annotations reviews/claude-opus-5-5/tobit.annotations.json \
        --json-out reviews/claude-opus-5-5/tobit.review.json \
        --md-out reviews/claude-opus-5-5/tobit.review.md
The language is detected from the aligned file (records with "greek" vs
"hebrew"). Greek reviews must also give a `recension` object per verse.

The annotations file is the only hand-edited input. Source texts always come
from data/*.aligned.json so a review can never silently drift from the sources.

Translation policy (docs/translation-policy.md): a verse or global issue may cite
policy sections in a `policy` list (e.g. ["§8.1"]); every citation must exist.
Reviews written to the current brief (scripts/make_brief.py) declare
"schema_version": 2, which also requires, for every flag, a `track`
(accuracy | policy) consistent with its issue types, a single complete
`suggested` text (alternatives in `alternatives`, footnotes in `footnote`) and,
for Greek books, `recension.suggestion_follows` within the target text form.
Older annotation files (no schema_version) are validated as before.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import policy as policy_mod  # noqa: E402

VERDICTS = {"ok", "minor", "significant"}
# Flag tracks (policy §11.2): accuracy = meaning and textual base; policy = style and wording choices.
ACCURACY_ISSUES = {"accuracy", "omission", "addition", "ambiguity silently resolved", "silent recension mixing",
                   "textual choice"}
POLICY_ISSUES = {"archaism", "register", "gender language", "consistency", "key term"}
ISSUES = ACCURACY_ISSUES | POLICY_ISSUES
TRACKS = {"accuracy", "policy"}
# A suggestion must be one complete replacement text (policy §11.4).
BAD_SUGGESTION = [
    (re.compile(r"\(\s*or\b|\bor:\s", re.I), "inline alternative \"(or ...)\""),
    (re.compile(r"\b(alternate|alternative) reading\b|\balternatively\b", re.I), "inline alternative reading"),
    (re.compile(r"\.\.\.|…"), "ellipsis / truncated text"),
    (re.compile(r"\[\s*(foot)?note\b", re.I), "bracketed note"),
]
# Greek books with two text forms (Tobit): which form WEB-C's wording follows, and how far GII differs
REC_FOLLOWS = {"GI", "GI-A", "GII", "mixed", "other"}
REC_GII = {"same", "minor", "substantial", "absent"}
XREF = {"supported", "partially_supported", "not_supported", "not_addressed"}
CONF = {"high", "medium", "low"}
NET_URL = "https://netbible.org/bible/{book}+{chapter}"


def target_forms(aligned: dict) -> set[str]:
    """Recension labels a suggestion may follow (policy §4.3.2): the target text form and its witnesses."""
    form = (aligned.get("greek_form_followed") or {}).get("form", "")
    if form.startswith("GII"):
        return {"GII"}
    if form.startswith("GI"):
        return {"GI", "GI-A"}
    return set()


def validate_v2(key: str, a: dict, greek: bool, targets: set[str], pol) -> list[str]:
    """Extra checks for annotations written to the schema_version 2 brief."""
    errs = []
    errs += policy_mod.check_citations(a.get("policy"), pol, key)
    if a.get("alternatives") is not None and not (
            isinstance(a["alternatives"], list) and all(isinstance(x, str) and x.strip() for x in a["alternatives"])):
        errs.append(f"{key}: alternatives must be a list of complete texts")
    if a.get("footnote") is not None and not isinstance(a["footnote"], str):
        errs.append(f"{key}: footnote must be a string")
    if a.get("verdict") == "ok":
        return errs
    track = a.get("track")
    issues = set(a.get("issues", []))
    if track not in TRACKS:
        errs.append(f"{key}: flagged verse needs track 'accuracy' or 'policy' (policy §11.2), got {track!r}")
    elif track == "policy":
        if issues - POLICY_ISSUES:
            errs.append(f"{key}: track 'policy' but accuracy issue types {sorted(issues - POLICY_ISSUES)}; use track 'accuracy'")
        if not a.get("policy"):
            errs.append(f"{key}: a policy-track flag must cite at least one policy section")
    elif track == "accuracy" and not issues & ACCURACY_ISSUES:
        errs.append(f"{key}: track 'accuracy' needs an accuracy issue type ({', '.join(sorted(ACCURACY_ISSUES))})")
    sug = a.get("suggested") or ""
    for rx, what in BAD_SUGGESTION:
        if rx.search(sug):
            errs.append(f"{key}: suggested text contains {what}; give one complete replacement and put alternatives "
                        "in `alternatives`, notes in `footnote` (policy §11.4)")
    if greek and sug and targets:
        follows = (a.get("recension") or {}).get("suggestion_follows")
        if follows not in targets:
            errs.append(f"{key}: recension.suggestion_follows must be one of {sorted(targets)} (target text, policy "
                        f"§4.3.2); got {follows!r}. Suggestions may not cross recensions.")
    return errs


def validate(key: str, a: dict, globals_: dict, greek: bool = False) -> list[str]:
    errs = []
    if greek:
        rec = a.get("recension")
        if not isinstance(rec, dict):
            errs.append(f"{key}: Greek review needs a recension object")
        else:
            if rec.get("follows") not in REC_FOLLOWS:
                errs.append(f"{key}: bad recension.follows {rec.get('follows')!r}")
            if rec.get("gii_differs") not in REC_GII:
                errs.append(f"{key}: bad recension.gii_differs {rec.get('gii_differs')!r}")
            if (rec.get("follows") != "GI" or rec.get("gii_differs") == "substantial") and not rec.get("note"):
                errs.append(f"{key}: recension note required when follows != GI or GII differs substantially")
    if a.get("verdict") not in VERDICTS:
        errs.append(f"{key}: bad verdict {a.get('verdict')!r}")
    if a.get("final_verdict", a.get("verdict")) not in VERDICTS:
        errs.append(f"{key}: bad final_verdict")
    if a.get("confidence") not in CONF:
        errs.append(f"{key}: bad confidence")
    for i in a.get("issues", []):
        if i not in ISSUES:
            errs.append(f"{key}: unknown issue type {i!r}")
    for g in a.get("global", []):
        if g not in globals_:
            errs.append(f"{key}: unknown global issue {g}")
    if a.get("verdict") != "ok":
        for field in ("issues", "literal", "suggested", "rationale", "xref"):
            if not a.get(field):
                errs.append(f"{key}: flagged verse missing {field}")
        if a.get("xref", {}).get("result") not in XREF:
            errs.append(f"{key}: bad xref result")
    return errs


def is_greek(aligned: dict) -> bool:
    return bool(aligned["verses"]) and "greek" in aligned["verses"][0]


BOOK_NAMES = {"RUT": "Ruth", "TOB": "Tobit"}


def xref_source(ann: dict, book: str) -> dict:
    """Cross-check source: annotations may name one; Ruth's default is the NET Bible."""
    if ann.get("cross_check_source"):
        return ann["cross_check_source"]
    return {"name": "NET Bible translators' and text-critical notes", "short": "NET", "url": NET_URL}


OPTIONAL_FIELDS = ("track", "policy", "alternatives", "footnote")


def with_optional(rec: dict, a: dict) -> dict:
    """Copy the optional schema-2 fields into a record only when the annotation has them,
    so that older reviews rebuild byte-for-byte."""
    for f in OPTIONAL_FIELDS:
        if f in a:
            rec[f] = a[f]
    return rec


def policy_checks(ann: dict, aligned: dict) -> tuple:
    """Return (per-verse check function, errors for global issues)."""
    pol = policy_mod.load_policy()
    v2 = int(ann.get("schema_version", 1)) >= 2
    greek = is_greek(aligned)
    targets = target_forms(aligned)
    errs = []
    for gid, g in ann.get("global_issues", {}).items():
        errs += policy_mod.check_citations(g.get("policy"), pol, f"global {gid}")
        if v2 and g.get("track") not in TRACKS:
            errs.append(f"global {gid}: needs track 'accuracy' or 'policy' (policy §11.2)")

    def check(key: str, a: dict) -> list[str]:
        if v2:
            return validate_v2(key, a, greek, targets, pol)
        return policy_mod.check_citations(a.get("policy"), pol, key)
    return check, errs


def build(aligned: dict, ann: dict) -> list[dict]:
    if is_greek(aligned):
        return build_greek(aligned, ann)
    globals_ = ann["global_issues"]
    check, errs = policy_checks(ann, aligned)
    records = []
    for v in aligned["verses"]:
        key = f"{v['chapter']}:{v['verse']}"
        a = ann["verses"].get(key)
        if a is None:
            errs.append(f"{key}: no annotation")
            continue
        errs += validate(key, a, globals_)
        errs += check(key, a)
        heb = v["hebrew"]
        xref = a.get("xref")
        rec = {
            "ref": v["ref"],
            "chapter": v["chapter"],
            "verse": v["verse"],
            "web_text": v["web"]["text"],
            "hebrew_text": heb["text"],
            "hebrew_ketiv_text": heb["text_ketiv"] if heb["text_ketiv"] != heb["text"] else None,
            "ketiv_qere": heb["variants"],
            "verdict": a["verdict"],
            "final_verdict": a.get("final_verdict", a["verdict"]),
            "issue_types": a.get("issues", []),
            "confidence": a["confidence"],
            "hebrew_literal": a.get("literal"),
            "suggested_revision": a.get("suggested"),
            "rationale": a["rationale"],
            "global_issues": a.get("global", []),
            "cross_check": None if not xref else {
                "source": "NET Bible translators' and text-critical notes",
                "url": NET_URL.format(book="Ruth", chapter=v["chapter"]),
                "result": xref["result"],
                "note": xref["note"],
            },
        }
        records.append(with_optional(rec, a))
    extra = set(ann["verses"]) - {f"{v['chapter']}:{v['verse']}" for v in aligned["verses"]}
    errs += [f"{k}: annotation has no matching verse" for k in sorted(extra)]
    if errs:
        sys.exit("annotation errors:\n  " + "\n  ".join(errs))
    return records


def build_greek(aligned: dict, ann: dict) -> list[dict]:
    globals_ = ann["global_issues"]
    src = xref_source(ann, aligned["book"])
    check, errs = policy_checks(ann, aligned)
    records = []
    for v in aligned["verses"]:
        key = f"{v['chapter']}:{v['verse']}"
        a = ann["verses"].get(key)
        if a is None:
            errs.append(f"{key}: no annotation")
            continue
        errs += validate(key, a, globals_, greek=True)
        errs += check(key, a)
        g, o = v["greek"], v["greek_other"]
        xref = a.get("xref")
        records.append(with_optional({
            "ref": v["ref"],
            "chapter": v["chapter"],
            "verse": v["verse"],
            "web_text": v["web"]["text"],
            "rv1895_text": v["rv1895"]["text"],
            "greek_form": g["form"],
            "greek_refs": g["refs"],
            "greek_text": g["text"],
            "greek_apparatus": g["apparatus"],
            "greek_other_form": o["form"],
            "greek_other_refs": o["refs"],
            "greek_other_status": o["status"],
            "greek_other_text": o["text"],
            "versification_note": v["versification_note"],
            "verdict": a["verdict"],
            "final_verdict": a.get("final_verdict", a["verdict"]),
            "issue_types": a.get("issues", []),
            "confidence": a["confidence"],
            "greek_literal": a.get("literal"),
            "suggested_revision": a.get("suggested"),
            "rationale": a["rationale"],
            "recension": a.get("recension"),
            "global_issues": a.get("global", []),
            "cross_check": None if not xref else {
                "source": src["name"],
                "url": src["url"],
                "result": xref["result"],
                "note": xref["note"],
            },
        }, a))
    extra = set(ann["verses"]) - {f"{v['chapter']}:{v['verse']}" for v in aligned["verses"]}
    errs += [f"{k}: annotation has no matching verse" for k in sorted(extra)]
    if errs:
        sys.exit("annotation errors:\n  " + "\n  ".join(errs))
    return records


def md_escape(s: str | None) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ")


def render_md(records: list[dict], ann: dict, aligned: dict | None = None) -> str:
    if aligned is not None and is_greek(aligned):
        return render_md_greek(records, ann, aligned)
    init = Counter(r["verdict"] for r in records)
    final = Counter(r["final_verdict"] for r in records)
    flagged = [r for r in records if r["verdict"] != "ok"]
    xr = Counter(r["cross_check"]["result"] for r in flagged)
    issues = Counter(i for r in flagged for i in r["issue_types"])
    out: list[str] = []
    w = out.append
    w("# Ruth — verse-by-verse review of the WEB Catholic Edition against the Hebrew\n")
    w(f"*{ann['reviewer']}*\n")
    w("> **Status: draft.** This is an AI-assisted first pass intended to be checked by human reviewers. "
      "Every flag cites the Hebrew and records whether an independent scholarly source (NET Bible notes) supports it. "
      "Nothing here has been applied to the text.\n")
    w("## Method\n")
    w(ann["method"] + "\n")
    w("- **English:** World English Bible, Catholic Edition (`eng-web-c`, public domain).")
    w("- **Hebrew:** Open Scriptures Hebrew Bible — Westminster Leningrad Codex with lemmas and morphology (CC BY 4.0). Reading text uses the *qere* where the Masoretes mark one.")
    w("- **Cross-check:** NET Bible notes (netbible.org, © Biblical Studies Press). Notes are paraphrased/cited, not reproduced.")
    w("- **Machine-readable output:** [`ruth.review.json`](ruth.review.json) (one record per verse). Source of judgments: [`ruth.annotations.json`](ruth.annotations.json).\n")

    w("## Summary\n")
    w("| Verdict | Initial (AI pass) | After cross-check |")
    w("|---|---:|---:|")
    for v in ("ok", "minor", "significant"):
        w(f"| {v} | {init[v]} | {final[v]} |")
    w(f"| **total** | **{len(records)}** | **{len(records)}** |\n")
    w("| Cross-check result (flagged verses) | Count |")
    w("|---|---:|")
    for k in ("supported", "partially_supported", "not_supported", "not_addressed"):
        w(f"| {k.replace('_', ' ')} | {xr[k]} |")
    w("")
    w("| Issue type (flagged verses; a verse can have several) | Count |")
    w("|---|---:|")
    for k, n in issues.most_common():
        w(f"| {k} | {n} |")
    w("")

    w("## Book-wide issues\n")
    w("These recur across many verses and are better decided once, as a translation-policy question, than verse by verse. "
      "Verses affected only by these are marked *ok*.\n")
    for gid, g in ann["global_issues"].items():
        w(f"### {gid}. {g['title']}  ")
        w(f"*{g['issue_type']}* · verses: {', '.join(g['verses'])}"
          + (f" · track: {g['track']}" if g.get("track") else "")
          + (f" · policy: {', '.join(g['policy'])}" if g.get("policy") else "") + "\n")
        w(g["note"] + "\n")

    w("## Flagged verses\n")
    for r in flagged:
        tag = r["verdict"].upper()
        if r["final_verdict"] != r["verdict"]:
            tag += f" → {r['final_verdict'].upper()} after cross-check"
        w(f"### {r['ref']} — {tag}\n")
        w(f"*Issue:* {', '.join(r['issue_types'])} · *confidence:* {r['confidence']}"
          + (f" · *see also:* {', '.join(r['global_issues'])}" if r["global_issues"] else "")
          + (f" · *track:* {r['track']}" if r.get("track") else "")
          + (f" · *policy:* {', '.join(r['policy'])}" if r.get("policy") else "") + "\n")
        w(f"- **WEB:** {r['web_text']}")
        w(f"- **Hebrew:** <span dir=\"rtl\" lang=\"he\">{r['hebrew_text']}</span>")
        for kq in r["ketiv_qere"]:
            w(f"  - ketiv/qere: {kq['type']} — ketiv `{kq['ketiv'] or '—'}` / qere `{kq['qere'] or '—'}`")
        w(f"- **Hebrew, literally:** {r['hebrew_literal']}")
        w(f"- **Suggested:** {r['suggested_revision']}")
        for alt in r.get("alternatives") or []:
            w(f"  - *Alternative:* {alt}")
        if r.get("footnote"):
            w(f"  - *Proposed footnote:* {r['footnote']}")
        w(f"- **Why:** {r['rationale']}")
        cc = r["cross_check"]
        w(f"- **Cross-check ([NET]({cc['url']})): {cc['result'].replace('_', ' ')}.** {cc['note']}\n")

    w("## All verses\n")
    w("| Ref | Verdict | Final | Issue | Rationale |")
    w("|---|---|---|---|---|")
    for r in records:
        w(f"| {r['chapter']}:{r['verse']} | {r['verdict']} | {r['final_verdict']} | "
          f"{md_escape(', '.join(r['issue_types']) or ('(' + ', '.join(r['global_issues']) + ')' if r['global_issues'] else ''))} | "
          f"{md_escape(r['rationale'])} |")
    w("")
    return "\n".join(out)


def render_md_greek(records: list[dict], ann: dict, aligned: dict) -> str:
    book = BOOK_NAMES.get(aligned["book"], aligned["book"])
    src = xref_source(ann, aligned["book"])
    short = src.get("short", "cross-check")
    init = Counter(r["verdict"] for r in records)
    final = Counter(r["final_verdict"] for r in records)
    flagged = [r for r in records if r["verdict"] != "ok"]
    xr = Counter(r["cross_check"]["result"] for r in flagged)
    issues = Counter(i for r in flagged for i in r["issue_types"])
    follows = Counter(r["recension"]["follows"] for r in records)
    gii = Counter(r["recension"]["gii_differs"] for r in records)
    stem = Path(ann.get("_json_name", f"{book.lower()}.review.json")).name
    out: list[str] = []
    w = out.append
    w(f"# {book} — verse-by-verse review of the WEB Catholic Edition against the Greek\n")
    w(f"*{ann['reviewer']}*\n")
    w(f"> **Status: draft.** This is an AI-assisted first pass intended to be checked by human reviewers. "
      f"Every flag cites the Greek and records whether an independent scholarly source ({short}) supports it. "
      "Nothing here has been applied to the text.\n")
    w("## Method\n")
    w(ann["method"] + "\n")
    w("- **English:** World English Bible, Catholic Edition (`eng-web-c`, public domain), a modernization of the Revised Version 1895 Apocrypha (also shown per verse).")
    w(f"- **Greek judged against:** {aligned['greek_form_followed']['form']} — Swete's Codex Vaticanus text, with Swete's apparatus (Alexandrinus etc.). "
      "The long text (GII, Codex Sinaiticus) is shown for comparison.")
    w(f"- **Cross-check:** {src['name']} ({src['url']}). Cited/paraphrased, not reproduced.")
    w(f"- **Machine-readable output:** [`{stem}`]({stem}) (one record per verse). Source of judgments: "
      f"[`{stem.replace('.review.json', '.annotations.json')}`]({stem.replace('.review.json', '.annotations.json')}).\n")

    w("## Summary\n")
    w("| Verdict | Initial (AI pass) | After cross-check |")
    w("|---|---:|---:|")
    for v in ("ok", "minor", "significant"):
        w(f"| {v} | {init[v]} | {final[v]} |")
    w(f"| **total** | **{len(records)}** | **{len(records)}** |\n")
    w("| Cross-check result (flagged verses) | Count |")
    w("|---|---:|")
    for k in ("supported", "partially_supported", "not_supported", "not_addressed"):
        w(f"| {k.replace('_', ' ')} | {xr[k]} |")
    w("")
    w("| Issue type (flagged verses; a verse can have several) | Count |")
    w("|---|---:|")
    for k, n in issues.most_common():
        w(f"| {k} | {n} |")
    w("")
    w("| Recension: WEB-C wording follows | Verses |   | GII (Sinaiticus) differs | Verses |")
    w("|---|---:|---|---|---:|")
    fk = ["GI", "GI-A", "GII", "mixed", "other"]
    gk = ["same", "minor", "substantial", "absent"]
    for i in range(max(len(fk), len(gk))):
        a = f"{fk[i]} | {follows[fk[i]]}" if i < len(fk) else " | "
        b = f"{gk[i]} | {gii[gk[i]]}" if i < len(gk) else " | "
        w(f"| {a} |   | {b} |")
    w("")
    not_gi = [r for r in records if r["recension"]["follows"] != "GI"]
    if not_gi:
        w("### Where WEB-C does not simply follow Vaticanus (GI)\n")
        for r in not_gi:
            w(f"- **{r['chapter']}:{r['verse']}** ({r['recension']['follows']}): {r['recension']['note']}")
        w("")

    w("## Book-wide issues\n")
    w("These recur across many verses and are better decided once, as a translation-policy question, than verse by verse. "
      "Verses affected only by these are marked *ok*.\n")
    for gid, g in ann["global_issues"].items():
        w(f"### {gid}. {g['title']}  ")
        w(f"*{g['issue_type']}* · verses: {', '.join(g['verses'])}"
          + (f" · track: {g['track']}" if g.get("track") else "")
          + (f" · policy: {', '.join(g['policy'])}" if g.get("policy") else "") + "\n")
        w(g["note"] + "\n")

    w("## Flagged verses\n")
    for r in flagged:
        tag = r["verdict"].upper()
        if r["final_verdict"] != r["verdict"]:
            tag += f" → {r['final_verdict'].upper()} after cross-check"
        w(f"### {r['ref']} — {tag}\n")
        w(f"*Issue:* {', '.join(r['issue_types'])} · *confidence:* {r['confidence']}"
          + (f" · *see also:* {', '.join(r['global_issues'])}" if r["global_issues"] else "")
          + (f" · *track:* {r['track']}" if r.get("track") else "")
          + (f" · *policy:* {', '.join(r['policy'])}" if r.get("policy") else "") + "\n")
        w(f"- **WEB-C:** {r['web_text']}")
        if r["versification_note"]:
            w(f"  - *Versification:* {r['versification_note']}")
        w(f"- **Greek (GI {', '.join(r['greek_refs'])}):** {r['greek_text']}")
        for ap in r["greek_apparatus"]:
            w(f"  - Swete apparatus {ap['ref']}: `{ap['text']}`")
        if r["greek_other_text"]:
            w(f"- **GII (Sinaiticus {', '.join(r['greek_other_refs'])}):** {r['greek_other_text']}")
        else:
            w("- **GII (Sinaiticus):** not extant")
        w(f"- **Greek, literally:** {r['greek_literal']}")
        w(f"- **Suggested:** {r['suggested_revision']}")
        for alt in r.get("alternatives") or []:
            w(f"  - *Alternative:* {alt}")
        if r.get("footnote"):
            w(f"  - *Proposed footnote:* {r['footnote']}")
        w(f"- **Why:** {r['rationale']}")
        rec = r["recension"]
        w(f"- **Recension:** WEB-C follows {rec['follows']}; GII differs: {rec['gii_differs']}." + (f" {rec['note']}" if rec.get("note") else ""))
        cc = r["cross_check"]
        w(f"- **Cross-check ([{short}]({cc['url']})): {cc['result'].replace('_', ' ')}.** {cc['note']}\n")

    w("## All verses\n")
    w("| Ref | Verdict | Final | Issue | Recension | Rationale |")
    w("|---|---|---|---|---|---|")
    for r in records:
        rec = r["recension"]
        w(f"| {r['chapter']}:{r['verse']} | {r['verdict']} | {r['final_verdict']} | "
          f"{md_escape(', '.join(r['issue_types']) or ('(' + ', '.join(r['global_issues']) + ')' if r['global_issues'] else ''))} | "
          f"{rec['follows']} / GII {rec['gii_differs']} | {md_escape(r['rationale'])} |")
    w("")
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--aligned", type=Path, default=Path("data/ruth.aligned.json"))
    ap.add_argument("--annotations", type=Path, default=Path("reviews/ruth.annotations.json"))
    ap.add_argument("--json-out", type=Path, default=Path("reviews/ruth.review.json"))
    ap.add_argument("--md-out", type=Path, default=Path("reviews/ruth.review.md"))
    args = ap.parse_args(argv)

    aligned = json.loads(args.aligned.read_text(encoding="utf-8"))
    ann = json.loads(args.annotations.read_text(encoding="utf-8"))
    records = build(aligned, ann)

    out = {
        "book": aligned["book"],
        "reviewer": ann["reviewer"],
        "method": ann["method"],
        "sources": aligned["sources"],
        "global_issues": ann["global_issues"],
        "verses": records,
    }
    if is_greek(aligned):
        out["greek_form_followed"] = aligned["greek_form_followed"]
        out["cross_check_source"] = xref_source(ann, aligned["book"])
        ann = {**ann, "_json_name": str(args.json_out)}
    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    args.md_out.write_text(render_md(records, ann, aligned), encoding="utf-8")
    c = Counter(r["final_verdict"] for r in records)
    print(f"wrote {args.json_out} and {args.md_out}: {len(records)} verses, final verdicts {dict(c)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
