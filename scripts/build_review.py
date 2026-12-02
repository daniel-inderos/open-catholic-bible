#!/usr/bin/env python3
"""Merge aligned source data with hand/AI-authored review annotations and emit
(1) one JSON record per verse and (2) a readable Markdown report.

Usage:
    python3 scripts/build_review.py \
        --aligned data/ruth.aligned.json \
        --annotations reviews/ruth.annotations.json \
        --json-out reviews/ruth.review.json \
        --md-out reviews/ruth.review.md

The annotations file is the only hand-edited input. Source texts always come
from data/*.aligned.json so a review can never silently drift from the sources.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

VERDICTS = {"ok", "minor", "significant"}
ISSUES = {"accuracy", "omission", "ambiguity silently resolved", "archaism", "consistency"}
XREF = {"supported", "partially_supported", "not_supported", "not_addressed"}
CONF = {"high", "medium", "low"}
NET_URL = "https://netbible.org/bible/{book}+{chapter}"


def validate(key: str, a: dict, globals_: dict) -> list[str]:
    errs = []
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


def build(aligned: dict, ann: dict) -> list[dict]:
    globals_ = ann["global_issues"]
    errs: list[str] = []
    records = []
    for v in aligned["verses"]:
        key = f"{v['chapter']}:{v['verse']}"
        a = ann["verses"].get(key)
        if a is None:
            errs.append(f"{key}: no annotation")
            continue
        errs += validate(key, a, globals_)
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
        records.append(rec)
    extra = set(ann["verses"]) - {f"{v['chapter']}:{v['verse']}" for v in aligned["verses"]}
    errs += [f"{k}: annotation has no matching verse" for k in sorted(extra)]
    if errs:
        sys.exit("annotation errors:\n  " + "\n  ".join(errs))
    return records


def md_escape(s: str | None) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ")


def render_md(records: list[dict], ann: dict) -> str:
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
        w(f"*{g['issue_type']}* · verses: {', '.join(g['verses'])}\n")
        w(g["note"] + "\n")

    w("## Flagged verses\n")
    for r in flagged:
        tag = r["verdict"].upper()
        if r["final_verdict"] != r["verdict"]:
            tag += f" → {r['final_verdict'].upper()} after cross-check"
        w(f"### {r['ref']} — {tag}\n")
        w(f"*Issue:* {', '.join(r['issue_types'])} · *confidence:* {r['confidence']}"
          + (f" · *see also:* {', '.join(r['global_issues'])}" if r["global_issues"] else "") + "\n")
        w(f"- **WEB:** {r['web_text']}")
        w(f"- **Hebrew:** <span dir=\"rtl\" lang=\"he\">{r['hebrew_text']}</span>")
        for kq in r["ketiv_qere"]:
            w(f"  - ketiv/qere: {kq['type']} — ketiv `{kq['ketiv'] or '—'}` / qere `{kq['qere'] or '—'}`")
        w(f"- **Hebrew, literally:** {r['hebrew_literal']}")
        w(f"- **Suggested:** {r['suggested_revision']}")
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

    args.json_out.write_text(json.dumps({
        "book": aligned["book"],
        "reviewer": ann["reviewer"],
        "method": ann["method"],
        "sources": aligned["sources"],
        "global_issues": ann["global_issues"],
        "verses": records,
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    args.md_out.write_text(render_md(records, ann), encoding="utf-8")
    c = Counter(r["final_verdict"] for r in records)
    print(f"wrote {args.json_out} and {args.md_out}: {len(records)} verses, final verdicts {dict(c)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
