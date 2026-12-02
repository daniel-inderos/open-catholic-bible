#!/usr/bin/env python3
"""Compare two independent AI reviews of the same book (built by build_review.py)
and emit (1) machine-readable comparison JSON and (2) a readable Markdown report.

Usage:
    python3 scripts/compare_reviews.py \
        --review-a reviews/ruth.review.json \
        --review-b reviews/gemini-4-neon/ruth.review.json \
        --label-a "Claude Opus 5.5" \
        --label-b "Gemini 4 Neon" \
        --judgments reviews/comparison/ruth.judgments.json \
        --json-out reviews/comparison/ruth.claude-vs-gemini.json \
        --md-out reviews/comparison/ruth.claude-vs-gemini.md
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

VERDICTS = ("ok", "minor", "significant")


def vkey(r: dict) -> str:
    return f"{r['chapter']}:{r['verse']}"


def cohen_kappa(pairs: list[tuple[str, str]], labels: tuple[str, ...]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    po = sum(1 for a, b in pairs if a == b) / n
    ca = Counter(a for a, _ in pairs)
    cb = Counter(b for _, b in pairs)
    pe = sum((ca[l] / n) * (cb[l] / n) for l in labels)
    if pe >= 1.0:
        return 1.0
    return (po - pe) / (1.0 - pe)


def confusion_matrix(pairs: list[tuple[str, str]], labels: tuple[str, ...]) -> dict[str, dict[str, int]]:
    mat = {la: {lb: 0 for lb in labels} for la in labels}
    for a, b in pairs:
        mat[a][b] += 1
    return mat


def analyze_stage(va: dict[str, dict], vb: dict[str, dict], keys: list[str], field: str) -> dict:
    pairs = [(va[k][field], vb[k][field]) for k in keys]
    bin_pairs = [("flagged" if a != "ok" else "ok", "flagged" if b != "ok" else "ok") for a, b in pairs]
    n = len(keys)
    exact = sum(1 for a, b in pairs if a == b)
    binary = sum(1 for a, b in bin_pairs if a == b)

    both_ok = [k for k in keys if va[k][field] == "ok" and vb[k][field] == "ok"]
    both_flagged = [k for k in keys if va[k][field] != "ok" and vb[k][field] != "ok"]
    both_flagged_exact = [k for k in both_flagged if va[k][field] == vb[k][field]]
    both_flagged_severity_diff = [k for k in both_flagged if va[k][field] != vb[k][field]]
    only_a = [k for k in keys if va[k][field] != "ok" and vb[k][field] == "ok"]
    only_b = [k for k in keys if va[k][field] == "ok" and vb[k][field] != "ok"]
    union_flagged = len(both_flagged) + len(only_a) + len(only_b)
    jaccard = len(both_flagged) / union_flagged if union_flagged else 1.0

    return {
        "counts_a": {v: sum(1 for a, _ in pairs if a == v) for v in VERDICTS},
        "counts_b": {v: sum(1 for _, b in pairs if b == v) for v in VERDICTS},
        "flagged_a": sum(1 for a, _ in pairs if a != "ok"),
        "flagged_b": sum(1 for _, b in pairs if b != "ok"),
        "exact_agreement": exact,
        "exact_agreement_rate": round(exact / n, 4),
        "cohen_kappa_3class": round(cohen_kappa(pairs, VERDICTS), 4),
        "binary_agreement": binary,
        "binary_agreement_rate": round(binary / n, 4),
        "cohen_kappa_binary": round(cohen_kappa(bin_pairs, ("ok", "flagged")), 4),
        "flagged_jaccard": round(jaccard, 4),
        "confusion_matrix": confusion_matrix(pairs, VERDICTS),
        "both_ok": both_ok,
        "both_flagged": both_flagged,
        "both_flagged_exact": both_flagged_exact,
        "both_flagged_severity_diff": both_flagged_severity_diff,
        "only_a": only_a,
        "only_b": only_b,
    }


def compute(rev_a: dict, rev_b: dict, label_a: str, label_b: str) -> dict:
    va = {vkey(r): r for r in rev_a["verses"]}
    vb = {vkey(r): r for r in rev_b["verses"]}
    if set(va) != set(vb):
        raise SystemExit("Verse sets do not match between the two reviews.")
    keys = [vkey(r) for r in rev_a["verses"]]

    downgraded_a = [k for k in keys if va[k]["verdict"] != va[k]["final_verdict"]]
    downgraded_b = [k for k in keys if vb[k]["verdict"] != vb[k]["final_verdict"]]

    issues_a = Counter(i for k in keys if va[k]["final_verdict"] != "ok" for i in va[k]["issue_types"])
    issues_b = Counter(i for k in keys if vb[k]["final_verdict"] != "ok" for i in vb[k]["issue_types"])
    xref_a = Counter(va[k]["cross_check"]["result"] for k in keys if va[k]["verdict"] != "ok" and va[k]["cross_check"])
    xref_b = Counter(vb[k]["cross_check"]["result"] for k in keys if vb[k]["verdict"] != "ok" and vb[k]["cross_check"])

    verse_details = {}
    for k in keys:
        ra, rb = va[k], vb[k]
        verse_details[k] = {
            "ref": ra["ref"],
            "a_verdict": ra["verdict"],
            "a_final": ra["final_verdict"],
            "a_issues": ra["issue_types"],
            "a_confidence": ra["confidence"],
            "a_rationale": ra["rationale"],
            "a_xref": ra["cross_check"]["result"] if ra["cross_check"] else None,
            "b_verdict": rb["verdict"],
            "b_final": rb["final_verdict"],
            "b_issues": rb["issue_types"],
            "b_confidence": rb["confidence"],
            "b_rationale": rb["rationale"],
            "b_xref": rb["cross_check"]["result"] if rb["cross_check"] else None,
        }

    return {
        "book": rev_a["book"],
        "verse_count": len(keys),
        "model_a": {"label": label_a, "reviewer": rev_a["reviewer"], "downgraded_after_xref": downgraded_a},
        "model_b": {"label": label_b, "reviewer": rev_b["reviewer"], "downgraded_after_xref": downgraded_b},
        "initial": analyze_stage(va, vb, keys, "verdict"),
        "final": analyze_stage(va, vb, keys, "final_verdict"),
        "issue_types_final": {"a": dict(issues_a), "b": dict(issues_b)},
        "cross_check_results": {"a": dict(xref_a), "b": dict(xref_b)},
        "verses": verse_details,
    }


def md_escape(s: str | None) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ")


def render_confusion_md(mat: dict[str, dict[str, int]], label_a: str, label_b: str) -> list[str]:
    lines = [
        f"| {label_a} \\ {label_b} | ok | minor | significant | **Total** |",
        "|---|---:|---:|---:|---:|",
    ]
    col_totals = {v: 0 for v in VERDICTS}
    grand = 0
    for la in VERDICTS:
        row_total = sum(mat[la][lb] for lb in VERDICTS)
        grand += row_total
        for lb in VERDICTS:
            col_totals[lb] += mat[la][lb]
        lines.append(
            f"| **{la}** | {mat[la]['ok']} | {mat[la]['minor']} | {mat[la]['significant']} | **{row_total}** |"
        )
    lines.append(
        f"| **Total** | **{col_totals['ok']}** | **{col_totals['minor']}** | **{col_totals['significant']}** | **{grand}** |"
    )
    return lines


def render_md(comp: dict, judgments: dict | None) -> str:
    la = comp["model_a"]["label"]
    lb = comp["model_b"]["label"]
    fin = comp["final"]
    ini = comp["initial"]
    n = comp["verse_count"]
    vd = comp["verses"]

    out: list[str] = []
    w = out.append

    w(f"# Ruth — Inter-Model Review Comparison ({la} vs. {lb})\n")
    w(f"Comparison of two independent verse-by-verse reviews of WEB Catholic Edition (`eng-web-c`) against OSHB/WLC Hebrew across all {n} verses of Ruth.\n")
    w(f"- **Model A ({la}):** [`reviews/ruth.review.json`](../ruth.review.json) ({comp['model_a']['reviewer']})")
    w(f"- **Model B ({lb}):** [`reviews/gemini-4-neon/ruth.review.json`](../gemini-4-neon/ruth.review.json) ({comp['model_b']['reviewer']})")
    w("- **Machine-readable stats:** [`ruth.claude-vs-gemini.json`](ruth.claude-vs-gemini.json) (generated by [`scripts/compare_reviews.py`](../../scripts/compare_reviews.py))\n")

    w("## 1. Verdict counts & agreement summary\n")
    w(f"| Verdict | {la} (initial) | {la} (final) | {lb} (initial) | {lb} (final) |")
    w("|---|---:|---:|---:|---:|")
    for v in VERDICTS:
        w(f"| {v} | {ini['counts_a'][v]} | {fin['counts_a'][v]} | {ini['counts_b'][v]} | {fin['counts_b'][v]} |")
    w(f"| **total flagged** | **{ini['flagged_a']}** | **{fin['flagged_a']}** | **{ini['flagged_b']}** | **{fin['flagged_b']}** |")
    w(f"| **total verses** | **{n}** | **{n}** | **{n}** | **{n}** |\n")

    w("| Agreement metric | Initial pass | After NET cross-check (final) |")
    w("|---|---:|---:|")
    w(f"| Exact 3-class agreement (`ok` / `minor` / `significant`) | {ini['exact_agreement']}/{n} ({ini['exact_agreement_rate']:.1%}) | {fin['exact_agreement']}/{n} ({fin['exact_agreement_rate']:.1%}) |")
    w(f"| Cohen's κ (3-class) | {ini['cohen_kappa_3class']:.3f} | {fin['cohen_kappa_3class']:.3f} |")
    w(f"| Binary agreement (`ok` vs. `flagged`) | {ini['binary_agreement']}/{n} ({ini['binary_agreement_rate']:.1%}) | {fin['binary_agreement']}/{n} ({fin['binary_agreement_rate']:.1%}) |")
    w(f"| Cohen's κ (binary) | {ini['cohen_kappa_binary']:.3f} | {fin['cohen_kappa_binary']:.3f} |")
    w(f"| Flagged-set Jaccard overlap | {ini['flagged_jaccard']:.1%} ({len(ini['both_flagged'])}/{len(ini['both_flagged'])+len(ini['only_a'])+len(ini['only_b'])}) | {fin['flagged_jaccard']:.1%} ({len(fin['both_flagged'])}/{len(fin['both_flagged'])+len(fin['only_a'])+len(fin['only_b'])}) |\n")

    w("## 2. Confusion tables\n")
    w("### Final verdicts (after NET cross-check)\n")
    out.extend(render_confusion_md(fin["confusion_matrix"], la, lb))
    w("")
    w("### Initial verdicts (before cross-check)\n")
    out.extend(render_confusion_md(ini["confusion_matrix"], la, lb))
    w("")

    if judgments and judgments.get("spotlights"):
        w("## 3. Spotlight checks: known earlier miss (2:20) & false positive (1:18)\n")
        for item in judgments["spotlights"]:
            w(f"### {item['title']}\n")
            w(item["analysis"] + "\n")

    w(f"## 4. Verses both models flagged ({len(fin['both_flagged'])} verses)\n")
    w(f"Both models independently flagged **{len(fin['both_flagged'])}** verses after cross-check: "
      f"**{len(fin['both_flagged_exact'])}** exact verdict matches (including both headline `significant` errors at **4:5** and **4:11**) "
      f"and **{len(fin['both_flagged_severity_diff'])}** severity disagreement (**{', '.join(fin['both_flagged_severity_diff'])}**).\n")
    w(f"| Verse | {la} | {lb} | Notes / overlap |")
    w("|---|---|---|---|")
    both_notes = (judgments or {}).get("both_flagged_notes", {})
    for k in fin["both_flagged"]:
        d = vd[k]
        note = both_notes.get(k) or f"A: {', '.join(d['a_issues'])}; B: {', '.join(d['b_issues'])}"
        w(f"| **{k}** | {d['a_final']} ({md_escape(', '.join(d['a_issues']))}) | {d['b_final']} ({md_escape(', '.join(d['b_issues']))}) | {md_escape(note)} |")
    w("")

    w(f"## 5. Verses flagged only by {la} ({len(fin['only_a'])} final; {len(ini['only_a'])} initial)\n")
    if comp["model_a"]["downgraded_after_xref"]:
        w(f"*Note: {la} also initially flagged {', '.join(comp['model_a']['downgraded_after_xref'])} as `minor` and downgraded them to `ok` after NET cross-checking; {lb} rated them `ok` from the start.*\n")
    only_a_j = (judgments or {}).get("only_a", {})
    for k in ini["only_a"]:
        d = vd[k]
        j = only_a_j.get(k, {})
        status = f"{d['a_verdict']} → {d['a_final']}" if d["a_verdict"] != d["a_final"] else d["a_final"]
        w(f"### Ruth {k} — {la}: `{status}` vs. {lb}: `{d['b_final']}`\n")
        w(f"- **{la}:** {d['a_rationale']}")
        w(f"- **{lb}:** {d['b_rationale']}")
        if j:
            w(f"- **Adjudication ({j['winner']}):** {j['reason']}\n")
        else:
            w("")

    w(f"## 6. Verses flagged only by {lb} ({len(fin['only_b'])} verses)\n")
    only_b_j = (judgments or {}).get("only_b", {})
    for k in fin["only_b"]:
        d = vd[k]
        j = only_b_j.get(k, {})
        w(f"### Ruth {k} — {la}: `{d['a_final']}` vs. {lb}: `{d['b_final']}`\n")
        w(f"- **{la}:** {d['a_rationale']}")
        w(f"- **{lb}:** {d['b_rationale']}")
        if j:
            w(f"- **Adjudication ({j['winner']}):** {j['reason']}\n")
        else:
            w("")

    if judgments and judgments.get("takeaways"):
        w("## 7. Takeaways: value of a two-model review\n")
        for line in judgments["takeaways"]:
            w(f"- {line}")
        w("")

    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--review-a", type=Path, default=Path("reviews/ruth.review.json"))
    ap.add_argument("--review-b", type=Path, default=Path("reviews/gemini-4-neon/ruth.review.json"))
    ap.add_argument("--label-a", default="Claude Opus 5.5")
    ap.add_argument("--label-b", default="Gemini 4 Neon")
    ap.add_argument("--judgments", type=Path, default=Path("reviews/comparison/ruth.judgments.json"))
    ap.add_argument("--json-out", type=Path, default=Path("reviews/comparison/ruth.claude-vs-gemini.json"))
    ap.add_argument("--md-out", type=Path, default=Path("reviews/comparison/ruth.claude-vs-gemini.md"))
    args = ap.parse_args(argv)

    rev_a = json.loads(args.review_a.read_text(encoding="utf-8"))
    rev_b = json.loads(args.review_b.read_text(encoding="utf-8"))
    judgments = json.loads(args.judgments.read_text(encoding="utf-8")) if args.judgments and args.judgments.exists() else None

    comp = compute(rev_a, rev_b, args.label_a, args.label_b)
    if judgments:
        comp["adjudications"] = judgments

    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.md_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(comp, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    args.md_out.write_text(render_md(comp, judgments), encoding="utf-8")

    fin = comp["final"]
    print(
        f"wrote {args.json_out} and {args.md_out}: "
        f"exact={fin['exact_agreement']}/{comp['verse_count']} ({fin['exact_agreement_rate']:.1%}), "
        f"binary={fin['binary_agreement']}/{comp['verse_count']} ({fin['binary_agreement_rate']:.1%}), "
        f"kappa3={fin['cohen_kappa_3class']:.3f}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
