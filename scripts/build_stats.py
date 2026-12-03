#!/usr/bin/env python3
"""Build reviews/derived/stats.json: the one source of every count the website and README show.

Inputs (read only): the built reviews (reviews/**/<book>.review.json), the comparison files
(reviews/comparison/*.json), the independent adjudication (reviews/adjudication/*.adjudication.json),
the retro-classified flag tracks (scripts/tracks.py), the normalized suggestions
(scripts/check_suggestions.py) and the human verdicts (reviews/human/<book>.json).

Definitions used everywhere (so that numbers reconcile):
  - a model's "flags" are its verses with a FINAL verdict other than ok (after the cross-check);
    "initial flags" are verses with an initial verdict other than ok. A flag that failed the
    cross-check is downgraded ("withdrawn") but kept on record, so initial >= final.
  - the cross-check table counts initial flags (every initial flag was cross-checked).
  - agreement (exact, binary, Cohen's kappa per pair, Fleiss' kappa for 3+ models) uses final verdicts.
    "accuracy" agreement treats every policy-track flag as ok (policy §11.2).

It also rewrites the block between <!-- stats:begin --> and <!-- stats:end --> in README.md.

Usage:
  python3 scripts/build_stats.py           # write stats.json and the README block
  python3 scripts/build_stats.py --check   # exit 1 if either is stale
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter

import check_suggestions
import review_data as rd
import tracks as tr

OUT = rd.DERIVED / "stats.json"
README = rd.ROOT / "README.md"
HUMAN = rd.REVIEWS / "human"
CANON_BOOKS = 73
BEGIN, END = "<!-- stats:begin -->", "<!-- stats:end -->"


def r4(x: float) -> float:
    return round(x, 4)


def cohen(pairs: list[tuple[str, str]], labels) -> float:
    n = len(pairs)
    if not n:
        return 0.0
    po = sum(a == b for a, b in pairs) / n
    pe = sum((sum(a == l for a, _ in pairs) / n) * (sum(b == l for _, b in pairs) / n) for l in labels)
    return 1.0 if pe >= 1 else (po - pe) / (1 - pe)


def fleiss(rows: list[list[str]], labels) -> float | None:
    if not rows or len(rows[0]) < 3:
        return None
    n_items, m = len(rows), len(rows[0])
    pj = Counter()
    pbar = 0.0
    for r in rows:
        c = Counter(r)
        pj.update(r)
        pbar += (sum(c[l] ** 2 for l in labels) - m) / (m * (m - 1))
    pbar /= n_items
    pe = sum((pj[l] / (n_items * m)) ** 2 for l in labels)
    return 1.0 if pe >= 1 else r4((pbar - pe) / (1 - pe))


def binary(v: str) -> str:
    return "ok" if v == "ok" else "flag"


def agreement(ids: list[str], votes: dict[str, dict[str, str]]) -> dict:
    """votes: ref -> {reviewer: verdict}. Every reviewer is assumed to have reviewed every verse."""
    refs = [k for k in votes if all(i in votes[k] for i in ids)]
    pairs = []
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            a, b = ids[i], ids[j]
            p3 = [(votes[k][a], votes[k][b]) for k in refs]
            p2 = [(binary(x), binary(y)) for x, y in p3]
            exact = sum(x == y for x, y in p3)
            bin_ = sum(x == y for x, y in p2)
            both = sum(x != "ok" and y != "ok" for x, y in p3)
            only_a = sum(x != "ok" and y == "ok" for x, y in p3)
            only_b = sum(x == "ok" and y != "ok" for x, y in p3)
            pairs.append({
                "a": a, "b": b, "n": len(refs), "exact": exact, "exact_rate": r4(exact / len(refs)),
                "kappa3": r4(cohen(p3, rd.VERDICTS)), "binary": bin_, "binary_rate": r4(bin_ / len(refs)),
                "kappa_binary": r4(cohen(p2, ("ok", "flag"))), "both_flagged": both, "only_a": only_a, "only_b": only_b,
            })
    rows3 = [[votes[k][i] for i in ids] for k in refs]
    mean = lambda xs: r4(sum(xs) / len(xs)) if xs else None  # noqa: E731
    return {
        "n": len(refs),
        "pairs": pairs,
        "fleiss3": fleiss(rows3, rd.VERDICTS),
        "fleiss_binary": fleiss([[binary(x) for x in r] for r in rows3], ("ok", "flag")),
        "mean_pair_exact": mean([p["exact_rate"] for p in pairs]),
        "mean_pair_kappa3": mean([p["kappa3"] for p in pairs]),
        "mean_pair_binary": mean([p["binary_rate"] for p in pairs]),
        "mean_pair_kappa_binary": mean([p["kappa_binary"] for p in pairs]),
    }


def union(ids: list[str], votes: dict[str, dict[str, str]]) -> dict:
    n = len(ids)
    flagged = {k: sum(v[i] != "ok" for i in ids) for k, v in votes.items()}
    sig = {k: sum(v[i] == "significant" for i in ids) for k, v in votes.items()}
    return {
        "flagged_any": sum(1 for k in votes if flagged[k] > 0),
        "flagged_all": sum(1 for k in votes if n > 1 and flagged[k] == n),
        "flagged_majority": sum(1 for k in votes if flagged[k] > n / 2),
        "significant_any": sum(1 for k in votes if sig[k] > 0),
        "significant_all": sum(1 for k in votes if n > 1 and sig[k] == n),
        "all_ok": sum(1 for k in votes if flagged[k] == 0),
        "flagged_all_refs": [k for k in votes if n > 1 and flagged[k] == n],
    }


def short_by(s: str | None) -> str:
    return (s or "unattributed").split(" (")[0].strip()


def reviewer_judgments(slug: str, verse_count: int) -> list[dict]:
    """Book-level verdict counts of the written comparisons (reviewer-model judgments, not independent)."""
    out = []
    for p in sorted((rd.REVIEWS / "comparison").glob(f"{slug}.*.json")):
        if "judgments" in p.name:
            continue
        j = rd.load_json(p)
        adj = j.get("adjudications") or {}
        ac = adj.get("adjudicated_counts")
        name = p.name.split(".")[1]
        if ac and all(isinstance(ac.get(x), int) for x in rd.VERDICTS):
            counts = {x: ac[x] for x in rd.VERDICTS}
            out.append({"by": short_by(adj.get("adjudicator")), "comparison": name, "file": rd.rel(p), "counts": counts,
                        "needs_change": counts["minor"] + counts["significant"],
                        "significant": sorted(ac.get("significant_verses", []), key=rd.key_sort),
                        "complete": sum(counts.values()) == verse_count, "judged": 0})
            continue
        resolved, judged, by = {}, 0, None
        for k, v in (j.get("verses") or {}).items():
            if not isinstance(v, dict):
                continue
            jk = next((x for x in v if re.search(r"judge?ment$", x, re.I) and isinstance(v[x], dict)), None)
            if jk and v[jk].get("verdict") in rd.VERDICTS:
                resolved[k] = v[jk]["verdict"]
                judged += 1
                prefix = re.sub(r"_?(post_hoc_)?judge?ment$", "", jk, flags=re.I)
                by = by or next((rd.label_from_slug(r) for r in ("gpt-6-2-astra", "claude-opus-5-5", "gemini-4-neon")
                                 if r.startswith(prefix.replace("_", "-"))), prefix)
                continue
            votes = list((v.get("votes") or {}).values())
            if votes and all(x == votes[0] for x in votes) and votes[0] in rd.VERDICTS:
                resolved[k] = votes[0]
            elif v.get("majority_verdict") in rd.VERDICTS:
                resolved[k] = v["majority_verdict"]
        if not resolved or not judged:
            continue
        counts = Counter(resolved.values())
        counts = {x: counts.get(x, 0) for x in rd.VERDICTS}
        out.append({"by": by, "comparison": name, "file": rd.rel(p), "counts": counts,
                    "needs_change": counts["minor"] + counts["significant"],
                    "significant": sorted([k for k, x in resolved.items() if x == "significant"], key=rd.key_sort),
                    "complete": len(resolved) == verse_count, "judged": judged})
    return out


def independent(slug: str, adj: dict | None) -> dict | None:
    if not adj:
        return None
    vs = adj["verses"]
    by_verdict = Counter(v["verdict"] for v in vs)
    by_track = Counter(v.get("track") or "none" for v in vs)
    invalid = sum(1 for v in vs for s in v.get("suggestions", []) if not s.get("valid"))
    pha = adj.get("post_hoc_agreement") or {}
    return {
        "file": f"reviews/adjudication/{slug}.adjudication.json",
        "by": (adj.get("adjudicator") or {}).get("label", "Grok 4.7 (xAI)"),
        "judged": len(vs),
        "by_verdict": {x: by_verdict.get(x, 0) for x in rd.VERDICTS},
        "by_track": {"accuracy": by_track.get("accuracy", 0), "policy": by_track.get("policy", 0),
                     "none": by_track.get("none", 0)},
        "three_way_ties": sum(1 for v in vs if v.get("pattern") == "three_distinct"),
        "invalid_suggestions": invalid,
        "needs_human_decision": sorted([v["ref"] for v in vs if v.get("needs_human_decision")], key=rd.key_sort),
        "recommended_texts": sum(1 for v in vs if v.get("recommended_text")),
        "post_hoc_compared": pha.get("verses_compared"),
        "post_hoc_agreed": pha.get("agreed"),
    }


def human(slug: str, unanimous_refs: list[str]) -> dict:
    p = HUMAN / f"{slug}.json"
    entries = rd.load_json(p) if p.exists() else []
    if isinstance(entries, dict):
        entries = entries.get("verdicts", [])
    want = set(unanimous_refs)
    latest = {}
    for e in entries:
        if e.get("ref") in want and e.get("decision") in ("uphold", "reject", "modify"):
            latest[e["ref"]] = e["decision"]
    c = Counter(latest.values())
    reviewed = len(latest)
    upheld = c.get("uphold", 0) + c.get("modify", 0)
    return {
        "file": rd.rel(p) if p.exists() else None,
        "unanimous_flags": len(unanimous_refs),
        "reviewed": reviewed,
        "uphold": c.get("uphold", 0), "modify": c.get("modify", 0), "reject": c.get("reject", 0),
        "upheld": upheld,
        "fraction_upheld": r4(upheld / reviewed) if reviewed else None,
    }


def build() -> dict:
    revs_by_book = rd.discover()
    track_data = tr.build()
    sugg, _, _ = check_suggestions.build()
    books = {}
    reviewers = {}
    for slug, revs in revs_by_book.items():
        code, name = next((c, n) for c, (s, n) in rd.BOOKS.items() if s == slug)
        ids = list(revs)
        for rid, r in revs.items():
            reviewers[rid] = r["label"]
        vmaps = {rid: rd.verses(r["json"]) for rid, r in revs.items()}
        refs = sorted(set().union(*[set(m) for m in vmaps.values()]), key=rd.key_sort)
        votes = {k: {rid: rd.final(vmaps[rid][k]) for rid in ids if k in vmaps[rid]} for k in refs}
        flags = {rid: track_data["books"][slug][rid]["flags"] for rid in ids}

        def acc(rid: str, k: str) -> str:
            f = flags[rid].get(k)
            v = votes[k][rid]
            return v if v != "ok" and f and f["track"] == "accuracy" else "ok"

        acc_votes = {k: {rid: acc(rid, k) for rid in ids} for k in refs}
        models = {}
        for rid in ids:
            vm = vmaps[rid]
            init = Counter(v["verdict"] for v in vm.values())
            fin = Counter(rd.final(v) for v in vm.values())
            final_flags = [v for v in vm.values() if rd.final(v) != "ok"]
            initial_flags = [v for v in vm.values() if v["verdict"] != "ok"]
            fl = flags[rid]
            models[rid] = {
                "label": revs[rid]["label"],
                "source": rd.rel(revs[rid]["path"]),
                "initial": {x: init.get(x, 0) for x in rd.VERDICTS},
                "final": {x: fin.get(x, 0) for x in rd.VERDICTS},
                "flagged_initial": len(initial_flags),
                "flagged_final": len(final_flags),
                "withdrawn": sorted([k for k, v in vm.items() if v["verdict"] != "ok" and rd.final(v) == "ok"], key=rd.key_sort),
                "changed_after_cross_check": sorted([k for k, v in vm.items() if v["verdict"] != rd.final(v)], key=rd.key_sort),
                "issue_types": dict(Counter(t for v in final_flags for t in v.get("issue_types") or []).most_common()),
                "cross_check": dict(Counter((v.get("cross_check") or {}).get("result") for v in initial_flags
                                            if (v.get("cross_check") or {}).get("result")).most_common()),
                "cross_checked": sum(1 for v in initial_flags if (v.get("cross_check") or {}).get("result")),
                "tracks": {t: sum(1 for k, f in fl.items() if f["final_verdict"] != "ok" and f["track"] == t)
                           for t in ("accuracy", "policy")},
                "accuracy_final": {x: sum(1 for k in refs if acc_votes[k][rid] == x) for x in rd.VERDICTS},
                "recension_follows": dict(Counter((v.get("recension") or {}).get("follows") for v in vm.values()
                                                  if (v.get("recension") or {}).get("follows")).most_common()) or None,
                "global_issues": len(revs[rid]["json"].get("global_issues") or {}),
                "with_revision": sum(1 for v in vm.values() if rd.suggestion_of(v)),
            }
        u = union(ids, votes)
        ua = union(ids, acc_votes)
        policy_only = [k for k in refs if any(votes[k][i] != "ok" for i in ids) and all(acc_votes[k][i] == "ok" for i in ids)]
        chapters = []
        for c in sorted({rd.key_sort(k)[0] for k in refs}):
            ks = [k for k in refs if rd.key_sort(k)[0] == c]
            chapters.append({"n": c, "verses": len(ks), "flagged": sum(1 for k in ks if any(votes[k][i] != "ok" for i in ids))})
        ind = independent(slug, rd.adjudication(slug))
        books[slug] = {
            "name": name, "code": code, "verse_count": len(refs), "chapter_count": len(chapters), "reviewers": ids,
            "models": models,
            "union": {k: v for k, v in u.items() if k != "flagged_all_refs"},
            "unanimous_flag_refs": u["flagged_all_refs"],
            "tracks": {
                "accuracy": {k: v for k, v in ua.items() if k != "flagged_all_refs"},
                "policy_only_verses": len(policy_only),
                "policy_only_refs": policy_only,
                "flags": {t: sum(models[i]["tracks"][t] for i in ids) for t in ("accuracy", "policy")},
            },
            "agreement": {"all": agreement(ids, votes), "accuracy": agreement(ids, acc_votes)},
            "chapters": chapters,
            "independent": ind,
            "reviewer_judgments": reviewer_judgments(slug, len(refs)),
            "suggestions": sugg["summary"][slug],
            "human": human(slug, u["flagged_all_refs"]),
        }
    b = books.values()
    return {
        "generated_by": "scripts/build_stats.py",
        "note": "The one source of every count on the website and in the README block. Do not edit by hand.",
        "definitions": {
            "flag": "a verse whose FINAL verdict (after the cross-check) is not ok",
            "initial flag": "a verse whose initial verdict is not ok; the cross-check table counts these",
            "withdrawn": "an initial flag downgraded to ok after the cross-check, kept on record",
            "accuracy agreement": "agreement after treating every policy-track flag as ok (policy §11.2)",
            "unanimous flag": "a verse flagged (minor or significant) by every reviewer of the book",
        },
        "reviewers": [{"id": k, "label": v} for k, v in sorted(reviewers.items())],
        "totals": {
            "canon_books": CANON_BOOKS,
            "books_reviewed": len(books),
            "books_remaining": CANON_BOOKS - len(books),
            "verses_reviewed": sum(x["verse_count"] for x in b),
            "verse_reviews": sum(x["verse_count"] * len(x["reviewers"]) for x in b),
            "reviewers": len(reviewers),
            "flagged_any": sum(x["union"]["flagged_any"] for x in b),
            "flagged_all": sum(x["union"]["flagged_all"] for x in b),
            "significant_any": sum(x["union"]["significant_any"] for x in b),
            "adjudicated": sum((x["independent"] or {}).get("judged", 0) for x in b),
            "post_hoc_compared": sum((x["independent"] or {}).get("post_hoc_compared") or 0 for x in b),
            "post_hoc_agreed": sum((x["independent"] or {}).get("post_hoc_agreed") or 0 for x in b),
        },
        "books": books,
    }


def fmt_k(x) -> str:
    return "n/a" if x is None else f"{x:.2f}"


def readme_block(s: dict) -> str:
    lines = [BEGIN,
             "<!-- Generated by scripts/build_stats.py from reviews/derived/stats.json; do not edit by hand. -->",
             "",
             "| Book | Verses | Reviewer | Initial flags | Flags after cross-check | of which significant | accuracy / policy track |",
             "|---|---:|---|---:|---:|---:|---|"]
    for b in s["books"].values():
        for rid, m in b["models"].items():
            lines.append(f"| {b['name']} | {b['verse_count']} | {m['label']} | {m['flagged_initial']} | {m['flagged_final']} | "
                         f"{m['final']['significant']} | {m['tracks']['accuracy']} / {m['tracks']['policy']} |")
    lines += ["", "| Book | Fleiss' κ, all flags (3 verdicts / flagged or not) | Fleiss' κ, accuracy flags only | "
                  "Flagged by all reviewers | Adjudicated (Grok 4.7) |",
              "|---|---|---|---:|---:|"]
    for b in s["books"].values():
        a, c = b["agreement"]["all"], b["agreement"]["accuracy"]
        ind = b["independent"] or {}
        lines.append(f"| {b['name']} | {fmt_k(a['fleiss3'])} / {fmt_k(a['fleiss_binary'])} | "
                     f"{fmt_k(c['fleiss3'])} / {fmt_k(c['fleiss_binary'])} | {b['union']['flagged_all']} | {ind.get('judged', 0)} |")
    t = s["totals"]
    lines += ["", f"The independent rulings match GPT 6.2 Astra's earlier post-hoc judgments on {t['post_hoc_agreed']} of "
                  f"{t['post_hoc_compared']} adjudicated verses ("
              + ", ".join(f"{b['independent']['post_hoc_agreed']} of {b['independent']['post_hoc_compared']} in {b['name']}"
                          for b in s["books"].values() if b["independent"]) + ").",
              "Initial flags include those withdrawn after the cross-check; every other count uses final verdicts.",
              END]
    return "\n".join(lines)


def with_readme(text: str, block: str) -> str:
    if BEGIN not in text:
        raise SystemExit(f"README.md has no {BEGIN} marker")
    return re.sub(re.escape(BEGIN) + r"[\s\S]*?" + re.escape(END), lambda _: block, text)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    s = build()
    readme = README.read_text(encoding="utf-8")
    new_readme = with_readme(readme, readme_block(s))
    if args.check:
        ok = True
        if not OUT.exists() or rd.load_json(OUT) != json.loads(json.dumps(s)):
            print(f"{rd.rel(OUT)} is stale: run python3 scripts/build_stats.py", file=sys.stderr)
            ok = False
        if new_readme != readme:
            print("README.md stats block is stale: run python3 scripts/build_stats.py", file=sys.stderr)
            ok = False
        if ok:
            print(f"{rd.rel(OUT)} and the README stats block are up to date")
        return 0 if ok else 1
    rd.write_json(OUT, s)
    README.write_text(new_readme, encoding="utf-8")
    print(f"wrote {rd.rel(OUT)} and the README stats block")
    for slug, b in s["books"].items():
        a, c = b["agreement"]["all"], b["agreement"]["accuracy"]
        print(f"  {b['name']}: Fleiss 3-class {a['fleiss3']} (accuracy only {c['fleiss3']}), binary {a['fleiss_binary']} "
              f"(accuracy only {c['fleiss_binary']}); unanimous flags {b['union']['flagged_all']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
