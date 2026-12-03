#!/usr/bin/env python3
"""Compare two or three independent AI reviews of the same book (built by build_review.py)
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

    python3 scripts/compare_reviews.py \
        --review-a reviews/claude-opus-5-5/tobit.review.json \
        --review-b reviews/gemini-4-neon/tobit.review.json \
        --judgments reviews/comparison/tobit.judgments.json \
        --baseline reviews/comparison/ruth.claude-vs-gemini.json \
        --json-out reviews/comparison/tobit.claude-vs-gemini.json \
        --md-out reviews/comparison/tobit.claude-vs-gemini.md

For a three-way comparison, add --review-c and --three-way-judgments. The latter
accepts a verse-keyed object with a verdict and reason for every disagreement.
The default output names for three reviews are <book>.three-way.json and .md.

For Greek books (reviews with a per-verse `recension` field) the report adds
issue-type and recension-label comparisons. `--baseline` adds a section that
compares the headline numbers with an earlier book's comparison JSON.
"""
from __future__ import annotations

import argparse
import json
import os
from collections import Counter
from itertools import combinations
from pathlib import Path

VERDICTS = ("ok", "minor", "significant")
BOOKS = {
    "RUT": {"name": "Ruth", "source": "OSHB/WLC Hebrew"},
    "TOB": {"name": "Tobit", "source": "the Greek it translates (GI: Swete's Codex Vaticanus text with his apparatus for Alexandrinus; GII/Sinaiticus shown for comparison)"},
}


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
        if "recension" in ra or "recension" in rb:  # Greek books only; Ruth output unchanged
            verse_details[k]["a_recension"] = ra.get("recension")
            verse_details[k]["b_recension"] = rb.get("recension")

    comp = {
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
    if any("recension" in va[k] for k in keys):
        comp["recension"] = recension_stats(va, vb, keys)
        comp["xref_source"] = (rev_a.get("cross_check_source") or {}).get("short")
    return comp


def recension_stats(va: dict, vb: dict, keys: list[str]) -> dict:
    fa = {k: (va[k].get("recension") or {}).get("follows") for k in keys}
    fb = {k: (vb[k].get("recension") or {}).get("follows") for k in keys}
    ga = {k: (va[k].get("recension") or {}).get("gii_differs") for k in keys}
    gb = {k: (vb[k].get("recension") or {}).get("gii_differs") for k in keys}
    follows_labels = ("GI", "GI-A", "GII", "mixed", "other")
    gii_labels = ("same", "minor", "substantial", "absent")
    non_gi = lambda f: f in ("GII", "mixed", "other")
    mix = "silent recension mixing"
    return {
        "follows_counts": {"a": dict(Counter(fa.values())), "b": dict(Counter(fb.values()))},
        "gii_differs_counts": {"a": dict(Counter(ga.values())), "b": dict(Counter(gb.values()))},
        "follows_agreement": sum(1 for k in keys if fa[k] == fb[k]),
        "follows_kappa": round(cohen_kappa([(fa[k], fb[k]) for k in keys], follows_labels), 4),
        "gii_differs_agreement": sum(1 for k in keys if ga[k] == gb[k]),
        "gii_differs_kappa": round(cohen_kappa([(ga[k], gb[k]) for k in keys], gii_labels), 4),
        "follows_confusion": {x: {y: sum(1 for k in keys if fa[k] == x and fb[k] == y) for y in follows_labels} for x in follows_labels},
        "non_gi_a": [k for k in keys if non_gi(fa[k])],
        "non_gi_b": [k for k in keys if non_gi(fb[k])],
        "silent_mixing_a": [k for k in keys if mix in va[k]["issue_types"] and va[k]["final_verdict"] != "ok"],
        "silent_mixing_b": [k for k in keys if mix in vb[k]["issue_types"] and vb[k]["final_verdict"] != "ok"],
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


def _join_refs(refs: list[str]) -> str:
    b = [f"**{k}**" for k in refs]
    return b[0] if len(b) == 1 else ", ".join(b[:-1]) + " and " + b[-1]


def render_md(comp: dict, judgments: dict | None, paths: dict | None = None, baseline: dict | None = None) -> str:
    la = comp["model_a"]["label"]
    lb = comp["model_b"]["label"]
    fin = comp["final"]
    ini = comp["initial"]
    n = comp["verse_count"]
    vd = comp["verses"]
    book = BOOKS.get(comp["book"], {"name": comp["book"], "source": "the source text"})
    name = book["name"]
    xs = comp.get("xref_source") or "NET"
    paths = paths or {}
    md_dir = paths.get("md_dir", Path("reviews/comparison"))

    def link(p: Path) -> str:
        return f"[`{p}`]({os.path.relpath(p, md_dir)})"

    out: list[str] = []
    w = out.append
    sec = iter(range(1, 100))

    w(f"# {name} — Inter-Model Review Comparison ({la} vs. {lb})\n")
    w(f"Comparison of two independent verse-by-verse reviews of WEB Catholic Edition (`eng-web-c`) against {book['source']} across all {n} verses of {name}.\n")
    w(f"- **Model A ({la}):** {link(paths.get('a', Path('reviews/ruth.review.json')))} ({comp['model_a']['reviewer']})")
    w(f"- **Model B ({lb}):** {link(paths.get('b', Path('reviews/gemini-4-neon/ruth.review.json')))} ({comp['model_b']['reviewer']})")
    js = paths.get("json", Path("reviews/comparison/ruth.claude-vs-gemini.json"))
    w(f"- **Machine-readable stats:** [`{js.name}`]({os.path.relpath(js, md_dir)}) (generated by [`scripts/compare_reviews.py`]({os.path.relpath(Path('scripts/compare_reviews.py'), md_dir)}))\n")

    w(f"## {next(sec)}. Verdict counts & agreement summary\n")
    w(f"| Verdict | {la} (initial) | {la} (final) | {lb} (initial) | {lb} (final) |")
    w("|---|---:|---:|---:|---:|")
    for v in VERDICTS:
        w(f"| {v} | {ini['counts_a'][v]} | {fin['counts_a'][v]} | {ini['counts_b'][v]} | {fin['counts_b'][v]} |")
    w(f"| **total flagged** | **{ini['flagged_a']}** | **{fin['flagged_a']}** | **{ini['flagged_b']}** | **{fin['flagged_b']}** |")
    w(f"| **total verses** | **{n}** | **{n}** | **{n}** | **{n}** |\n")

    w(f"| Agreement metric | Initial pass | After {xs} cross-check (final) |")
    w("|---|---:|---:|")
    w(f"| Exact 3-class agreement (`ok` / `minor` / `significant`) | {ini['exact_agreement']}/{n} ({ini['exact_agreement_rate']:.1%}) | {fin['exact_agreement']}/{n} ({fin['exact_agreement_rate']:.1%}) |")
    w(f"| Cohen's κ (3-class) | {ini['cohen_kappa_3class']:.3f} | {fin['cohen_kappa_3class']:.3f} |")
    w(f"| Binary agreement (`ok` vs. `flagged`) | {ini['binary_agreement']}/{n} ({ini['binary_agreement_rate']:.1%}) | {fin['binary_agreement']}/{n} ({fin['binary_agreement_rate']:.1%}) |")
    w(f"| Cohen's κ (binary) | {ini['cohen_kappa_binary']:.3f} | {fin['cohen_kappa_binary']:.3f} |")
    w(f"| Flagged-set Jaccard overlap | {ini['flagged_jaccard']:.1%} ({len(ini['both_flagged'])}/{len(ini['both_flagged'])+len(ini['only_a'])+len(ini['only_b'])}) | {fin['flagged_jaccard']:.1%} ({len(fin['both_flagged'])}/{len(fin['both_flagged'])+len(fin['only_a'])+len(fin['only_b'])}) |\n")

    w(f"## {next(sec)}. Confusion tables\n")
    w(f"### Final verdicts (after {xs} cross-check)\n")
    out.extend(render_confusion_md(fin["confusion_matrix"], la, lb))
    w("")
    w("### Initial verdicts (before cross-check)\n")
    out.extend(render_confusion_md(ini["confusion_matrix"], la, lb))
    w("")

    if judgments and judgments.get("spotlights"):
        default = "Spotlight checks: known earlier miss (2:20) & false positive (1:18)" if comp["book"] == "RUT" else "Spotlight checks"
        w(f"## {next(sec)}. {judgments.get('spotlights_heading', default)}\n")
        for item in judgments["spotlights"]:
            w(f"### {item['title']}\n")
            w(item["analysis"] + "\n")

    sig_both = [k for k in fin["both_flagged_exact"] if vd[k]["a_final"] == "significant"]
    if len(sig_both) == 2:
        sig_txt = f" (including both headline `significant` errors at {_join_refs(sig_both)})"
    elif sig_both:
        sig_txt = f" (including the `significant` verdict{'s' if len(sig_both) > 1 else ''} at {_join_refs(sig_both)})"
    else:
        sig_txt = " (no verse was rated `significant` by both)"
    nd = len(fin["both_flagged_severity_diff"])
    w(f"## {next(sec)}. Verses both models flagged ({len(fin['both_flagged'])} verses)\n")
    w(f"Both models independently flagged **{len(fin['both_flagged'])}** verses after cross-check: "
      f"**{len(fin['both_flagged_exact'])}** exact verdict matches{sig_txt} "
      f"and **{nd}** severity disagreement{'' if nd == 1 else 's'}"
      + (f" (**{', '.join(fin['both_flagged_severity_diff'])}**)" if nd else "") + ".\n")
    w(f"| Verse | {la} | {lb} | Notes / overlap |")
    w("|---|---|---|---|")
    both_notes = (judgments or {}).get("both_flagged_notes", {})
    for k in fin["both_flagged"]:
        d = vd[k]
        note = both_notes.get(k) or f"A: {', '.join(d['a_issues'])}; B: {', '.join(d['b_issues'])}"
        w(f"| **{k}** | {d['a_final']} ({md_escape(', '.join(d['a_issues']))}) | {d['b_final']} ({md_escape(', '.join(d['b_issues']))}) | {md_escape(note)} |")
    w("")

    w(f"## {next(sec)}. Verses flagged only by {la} ({len(fin['only_a'])} final; {len(ini['only_a'])} initial)\n")
    if comp["model_a"]["downgraded_after_xref"]:
        w(f"*Note: {la} also initially flagged {', '.join(comp['model_a']['downgraded_after_xref'])} as `minor` and downgraded them to `ok` after {xs} cross-checking; {lb} rated them `ok` from the start.*\n")
    only_a_j = (judgments or {}).get("only_a", {})
    for k in ini["only_a"]:
        d = vd[k]
        j = only_a_j.get(k, {})
        status = f"{d['a_verdict']} → {d['a_final']}" if d["a_verdict"] != d["a_final"] else d["a_final"]
        w(f"### {name} {k} — {la}: `{status}` vs. {lb}: `{d['b_final']}`\n")
        w(f"- **{la}:** {d['a_rationale']}")
        w(f"- **{lb}:** {d['b_rationale']}")
        if j:
            w(f"- **Adjudication ({j['winner']}):** {j['reason']}\n")
        else:
            w("")

    w(f"## {next(sec)}. Verses flagged only by {lb} ({len(fin['only_b'])} verses)\n")
    only_b_j = (judgments or {}).get("only_b", {})
    for k in fin["only_b"]:
        d = vd[k]
        j = only_b_j.get(k, {})
        w(f"### {name} {k} — {la}: `{d['a_final']}` vs. {lb}: `{d['b_final']}`\n")
        w(f"- **{la}:** {d['a_rationale']}")
        w(f"- **{lb}:** {d['b_rationale']}")
        if j:
            w(f"- **Adjudication ({j['winner']}):** {j['reason']}\n")
        else:
            w("")

    if judgments and judgments.get("winner_tally"):
        w(f"## {next(sec)}. Adjudication tally\n")
        w("| Outcome | Verses |")
        w("|---|---:|")
        for label, cnt in judgments["winner_tally"].items():
            w(f"| {md_escape(label)} | {cnt} |")
        w("")
        adj = judgments.get("adjudicated_counts")
        if adj:
            w(f"**Adjudicated verdicts (both reviews reconciled):** ok {adj['ok']} · minor {adj['minor']} · "
              f"significant {adj['significant']} ({', '.join(adj.get('significant_verses', []))}) — "
              f"{adj['minor'] + adj['significant']}/{n} verses flagged ({(adj['minor'] + adj['significant'])/n:.1%}).\n")

    rec = comp.get("recension")
    if rec:
        w(f"## {next(sec)}. Issue types and recension labels\n")
        ia, ib = comp["issue_types_final"]["a"], comp["issue_types_final"]["b"]
        w(f"| Issue type (final flagged verses) | {la} | {lb} |")
        w("|---|---:|---:|")
        for t in sorted(set(ia) | set(ib), key=lambda t: -(ia.get(t, 0) + ib.get(t, 0))):
            w(f"| {t} | {ia.get(t, 0)} | {ib.get(t, 0)} |")
        w("")
        w(f"| Recension: WEB-C wording follows | {la} | {lb} |")
        w("|---|---:|---:|")
        for f in ("GI", "GI-A", "GII", "mixed", "other"):
            w(f"| {f} | {rec['follows_counts']['a'].get(f, 0)} | {rec['follows_counts']['b'].get(f, 0)} |")
        w("")
        w(f"- Agreement on `follows`: {rec['follows_agreement']}/{n} ({rec['follows_agreement']/n:.1%}), κ = {rec['follows_kappa']:.3f}.")
        w(f"- Agreement on `gii_differs`: {rec['gii_differs_agreement']}/{n} ({rec['gii_differs_agreement']/n:.1%}), κ = {rec['gii_differs_kappa']:.3f}.")
        both_ng = [k for k in rec["non_gi_a"] if k in rec["non_gi_b"]]
        w(f"- Verses labelled GII/mixed/other: {la} {len(rec['non_gi_a'])} ({', '.join(rec['non_gi_a']) or '—'}); "
          f"{lb} {len(rec['non_gi_b'])} ({', '.join(rec['non_gi_b']) or '—'}); both: {', '.join(both_ng) or '—'}.")
        both_mix = [k for k in rec["silent_mixing_a"] if k in rec["silent_mixing_b"]]
        w(f"- Flagged as `silent recension mixing`: {la} {', '.join(rec['silent_mixing_a']) or '—'}; "
          f"{lb} {', '.join(rec['silent_mixing_b']) or '—'}; both: {', '.join(both_mix) or '—'}.\n")
        if judgments and judgments.get("recension_notes"):
            for line in judgments["recension_notes"]:
                w(f"- {line}")
            w("")

    if baseline:
        bname = BOOKS.get(baseline["book"], {"name": baseline["book"]})["name"]
        bn, bf = baseline["verse_count"], baseline["final"]
        w(f"## {next(sec)}. Compared with {bname}\n")
        w(f"| Metric (final verdicts) | {bname} | {name} |")
        w("|---|---:|---:|")
        w(f"| Verses | {bn} | {n} |")
        for side, lab in (("a", la), ("b", lb)):
            w(f"| {lab}: flagged (minor + significant) | {bf['flagged_' + side]} ({bf['flagged_' + side]/bn:.1%}) | {fin['flagged_' + side]} ({fin['flagged_' + side]/n:.1%}) |")
            w(f"| {lab}: significant | {bf['counts_' + side]['significant']} | {fin['counts_' + side]['significant']} |")
        w(f"| Exact 3-class agreement | {bf['exact_agreement_rate']:.1%} | {fin['exact_agreement_rate']:.1%} |")
        w(f"| Cohen's κ (3-class) | {bf['cohen_kappa_3class']:.3f} | {fin['cohen_kappa_3class']:.3f} |")
        w(f"| Binary agreement | {bf['binary_agreement_rate']:.1%} | {fin['binary_agreement_rate']:.1%} |")
        w(f"| Cohen's κ (binary) | {bf['cohen_kappa_binary']:.3f} | {fin['cohen_kappa_binary']:.3f} |")
        w(f"| Flagged-set Jaccard | {bf['flagged_jaccard']:.1%} | {fin['flagged_jaccard']:.1%} |\n")
        if judgments and judgments.get("baseline_notes"):
            for line in judgments["baseline_notes"]:
                w(f"- {line}")
            w("")

    if judgments and judgments.get("takeaways"):
        w(f"## {next(sec)}. Takeaways: value of a two-model review\n")
        for line in judgments["takeaways"]:
            w(f"- {line}")
        w("")

    return "\n".join(out)


def fleiss(rows):
    """Unweighted Fleiss kappa for complete panels of three raters."""
    totals = Counter()
    matching_pairs = 0
    for votes in rows:
        counts = Counter(votes)
        totals.update(counts)
        matching_pairs += sum(n * (n - 1) for n in counts.values())
    observed = matching_pairs / (6 * len(rows))
    expected = sum((n / (3 * len(rows))) ** 2 for n in totals.values())
    return round((observed - expected) / (1 - expected), 4) if expected < 1 else None


def compare_three(reviews, labels, judgments):
    if len(set(labels)) != 3 or len({r["book"] for r in reviews}) != 1:
        raise ValueError("Provide three distinct reviewer labels and reviews of one book.")
    indexes = [{vkey(v): v for v in review["verses"]} for review in reviews]
    keys = list(indexes[0])
    for index, review in zip(indexes, reviews):
        if not keys or set(index) != set(keys) or len(index) != len(review["verses"]):
            raise ValueError("Each review must cover the same nonempty verse set exactly once.")
        if any(v["final_verdict"] not in VERDICTS for v in index.values()):
            raise ValueError("Unexpected final verdict.")

    pairwise = []
    for i, j in combinations(range(3), 2):
        stats = analyze_stage(indexes[i], indexes[j], keys, "final_verdict")
        names = ("exact_agreement", "exact_agreement_rate", "binary_agreement",
                 "binary_agreement_rate", "cohen_kappa_3class", "cohen_kappa_binary")
        pairwise.append({"reviewers": [labels[i], labels[j]], **{k: stats[k] for k in names}})
    verses = {}
    groups = {name: [] for name in ("unanimous", "two_vs_one", "three_distinct", "solo_flags")}
    for key in keys:
        votes = {label: index[key]["final_verdict"] for label, index in zip(labels, indexes)}
        tally = Counter(votes.values())
        verdict, count = tally.most_common(1)[0]
        groups[{1: "three_distinct", 2: "two_vs_one", 3: "unanimous"}[count]].append(key)
        flagged = 3 - tally["ok"]
        if flagged == 1:
            groups["solo_flags"].append(key)
        entry = {"votes": votes, "majority_verdict": verdict if count >= 2 else None,
                 "majority_flagged": flagged >= 2}
        if judgments is not None and count < 3:
            judgment = judgments[key]
            if judgment["verdict"] not in VERDICTS or not judgment["reason"].strip():
                raise ValueError(f"Invalid judgment for {key}")
            entry["gpt_post_hoc_judgment"] = {**judgment, "agreeing_reviewers": [
                label for label, vote in votes.items() if vote == judgment["verdict"]]}
        verses[key] = entry
    if judgments is not None and set(judgments) != set(keys) - set(groups["unanimous"]):
        raise ValueError("Judgments must cover exactly the non-unanimous verses.")
    rows = [list(v["votes"].values()) for v in verses.values()]
    return {"book": reviews[0]["book"], "stage": "final", "reviewers": labels,
            "verse_count": len(keys), "pairwise": pairwise, "fleiss_kappa_3class": fleiss(rows),
            "fleiss_kappa_binary": fleiss([[v != "ok" for v in row] for row in rows]),
            "majority_flagged_count": sum(v["majority_flagged"] for v in verses.values()),
            **groups, "verses": verses}


def render_three(comp):
    labels = comp["reviewers"]
    out = [f"# {BOOKS[comp['book']]['name']} three-way comparison", "",
           f"At least two reviewers flagged {comp['majority_flagged_count']} of {comp['verse_count']} verses after cross-checking.",
           f"Unweighted Fleiss’ κ was {comp['fleiss_kappa_3class']} across three verdicts and {comp['fleiss_kappa_binary']} for flag versus OK.", "",
           "| Reviewers | Exact | Cohen’s κ | Binary | Cohen’s κ |", "|---|---:|---:|---:|---:|"]
    n = comp["verse_count"]
    for p in comp["pairwise"]:
        out.append(f"| {' / '.join(p['reviewers'])} | {p['exact_agreement']} ({p['exact_agreement']/n:.1%}) | "
                   f"{p['cohen_kappa_3class']} | {p['binary_agreement']} ({p['binary_agreement']/n:.1%}) | {p['cohen_kappa_binary']} |")
    for group, title in (("unanimous", "Unanimous"), ("two_vs_one", "Two against one"),
                         ("three_distinct", "Three different verdicts"), ("solo_flags", "Only one reviewer flagged")):
        refs = comp[group]
        out.extend(["", f"## {title} ({len(refs)})", "", ", ".join(refs) or "None"])
    out.extend(["", "## Final votes by verse", "",
                "A three-way severity tie has no majority verdict. The binary flag vote still has a majority.", "",
                "| Verse | " + " | ".join(labels) + " | Majority | Majority flagged | GPT’s post-hoc judgment |",
                "|---|---|---|---|---|---|---|"])
    for ref, v in comp["verses"].items():
        j = v.get("gpt_post_hoc_judgment")
        note = (f"{j['verdict']} ({', '.join(j['agreeing_reviewers']) or 'independent verdict'}). {j['reason']}" if j else "")
        out.append("| " + " | ".join([ref, *v["votes"].values(), v["majority_verdict"] or "No majority",
                                      "Yes" if v["majority_flagged"] else "No", md_escape(note)]) + " |")
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--review-a", type=Path, default=Path("reviews/ruth.review.json"))
    ap.add_argument("--review-b", type=Path, default=Path("reviews/gemini-4-neon/ruth.review.json"))
    ap.add_argument("--label-a", default="Claude Opus 5.5")
    ap.add_argument("--label-b", default="Gemini 4 Neon")
    ap.add_argument("--judgments", type=Path, default=Path("reviews/comparison/ruth.judgments.json"))
    ap.add_argument("--baseline", type=Path, default=None,
                    help="an earlier book's comparison JSON to compare headline numbers with")
    ap.add_argument("--json-out", type=Path)
    ap.add_argument("--md-out", type=Path)
    ap.add_argument("--review-c", type=Path, help="Enable a three-way final-verdict comparison.")
    ap.add_argument("--label-c", default="GPT 6.2 Astra")
    ap.add_argument("--three-way-judgments", type=Path, help="GPT post-hoc decisions keyed by disputed verse.")
    args = ap.parse_args(argv)

    rev_a = json.loads(args.review_a.read_text(encoding="utf-8"))
    rev_b = json.loads(args.review_b.read_text(encoding="utf-8"))
    if args.review_c:
        review_c = json.loads(args.review_c.read_text(encoding="utf-8"))
        judgments = json.loads(args.three_way_judgments.read_text(encoding="utf-8")) if args.three_way_judgments else None
        comp = compare_three([rev_a, rev_b, review_c], [args.label_a, args.label_b, args.label_c], judgments)
        stem = BOOKS[comp["book"]]["name"].lower() + ".three-way"
        json_out = args.json_out or Path("reviews/comparison", stem + ".json")
        md_out = args.md_out or Path("reviews/comparison", stem + ".md")
        json_out.parent.mkdir(parents=True, exist_ok=True)
        md_out.parent.mkdir(parents=True, exist_ok=True)
        json_out.write_text(json.dumps(comp, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        md_out.write_text(render_three(comp), encoding="utf-8")
        return 0
    args.json_out = args.json_out or Path("reviews/comparison/ruth.claude-vs-gemini.json")
    args.md_out = args.md_out or Path("reviews/comparison/ruth.claude-vs-gemini.md")
    judgments = json.loads(args.judgments.read_text(encoding="utf-8")) if args.judgments and args.judgments.exists() else None
    baseline = json.loads(args.baseline.read_text(encoding="utf-8")) if args.baseline else None

    comp = compute(rev_a, rev_b, args.label_a, args.label_b)
    if judgments:
        comp["adjudications"] = judgments
    if baseline:
        bf = baseline["final"]
        comp["baseline"] = {
            "book": baseline["book"], "verse_count": baseline["verse_count"],
            **{k: bf[k] for k in ("counts_a", "counts_b", "flagged_a", "flagged_b", "exact_agreement_rate",
                                   "cohen_kappa_3class", "binary_agreement_rate", "cohen_kappa_binary", "flagged_jaccard")},
        }

    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.md_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(comp, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    paths = {"a": args.review_a, "b": args.review_b, "json": args.json_out, "md_dir": args.md_out.parent}
    args.md_out.write_text(render_md(comp, judgments, paths, baseline), encoding="utf-8")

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
