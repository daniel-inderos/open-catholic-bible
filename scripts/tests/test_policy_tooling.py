"""Tests for the policy tooling: policy.py, make_brief.py and build_review.py's policy checks.

Run from the repository root:
    python3 -m unittest discover -s scripts/tests
Standard library only.
"""
from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import build_review  # noqa: E402
import make_brief  # noqa: E402
import policy  # noqa: E402


def load(rel: str) -> dict:
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.pol = policy.load_policy()

    def test_front_matter(self):
        self.assertEqual(self.pol.status, "draft")
        self.assertEqual(self.pol.version, "0.1")

    def test_citations_resolve(self):
        for c in ("§8.1", "8.1", "§4.2.1(b)", "§11.2", "§6.6", "§4.6.4"):
            self.assertIsNotNone(self.pol.resolve(c), c)
        for c in ("§99", "§8.99", "eight", "§8.1 (b)"):
            self.assertIsNone(self.pol.resolve(c), c)

    def test_glossary_citations_and_ids(self):
        gl = policy.load_glossary()
        ids = [e["id"] for e in gl["entries"]]
        self.assertEqual(len(ids), len(set(ids)))
        for e in gl["entries"]:
            self.assertEqual(policy.check_citations(e.get("policy"), self.pol, e["id"]), [])
            for f in ("preferred", "disallowed", "flagged", "scope"):
                self.assertIsInstance(e[f], list, f"{e['id']}.{f}")
            self.assertTrue(e["preferred"], e["id"])

    def test_glossary_names_match_web_c(self):
        """Every Ruth/Tobit proper name's preferred spelling occurs in WEB-C's text."""
        texts = {"RUT": " ".join(v["web"]["text"] for v in load("data/ruth.aligned.json")["verses"]),
                 "TOB": " ".join(v["web"]["text"] for v in load("data/tobit.aligned.json")["verses"])}
        for e in policy.load_glossary()["entries"]:
            if e["kind"] == "proper-name":
                book = e["scope"][0]
                self.assertIn(e["preferred"][0], texts[book], e["id"])

    def test_scoped_sections(self):
        s81 = self.pol.section("8.1")
        self.assertEqual(s81.books, {"LUK"})


class BriefTests(unittest.TestCase):
    def test_tobit_brief(self):
        text = make_brief.render("TOB", "x")
        self.assertIn("Target text: GI", text)
        self.assertIn("No cross-recension suggestions", text)
        self.assertIn("Tobit 3:16", text)
        self.assertIn("§4.3 Deuterocanonical", text)
        self.assertIn("Asmodaeus", text)
        self.assertNotIn("§8.1 Luke", text.split("Other §8 passages")[0])

    def test_ruth_brief(self):
        text = make_brief.render("RUT", "x")
        self.assertIn("§4.1 Protocanonical", text)
        self.assertNotIn("#### §4.3", text)
        self.assertIn("kinsman-redeemer", text)
        self.assertIn('"schema_version": 2', text)


class BuildReviewTests(unittest.TestCase):
    """Existing (schema 1) reviews still validate; schema 2 rules are enforced."""

    def test_existing_reviews_still_build(self):
        pairs = [("data/ruth.aligned.json", "reviews/ruth.annotations.json")]
        for m in ("gemini-4-neon", "gpt-6-2-astra"):
            pairs.append(("data/ruth.aligned.json", f"reviews/{m}/ruth.annotations.json"))
        for m in ("claude-opus-5-5", "gemini-4-neon", "gpt-6-2-astra"):
            pairs.append(("data/tobit.aligned.json", f"reviews/{m}/tobit.annotations.json"))
        for al, an in pairs:
            with self.subTest(an):
                recs = build_review.build(load(al), load(an))
                self.assertTrue(recs)
                self.assertNotIn("track", recs[0])

    def _tobit_v2(self):
        aligned = load("data/tobit.aligned.json")
        ann = copy.deepcopy(load("reviews/claude-opus-5-5/tobit.annotations.json"))
        ann["schema_version"] = 2
        for g in ann["global_issues"].values():
            g["track"] = "policy"
            g["policy"] = ["§7.5"]
        for a in ann["verses"].values():
            if a["verdict"] != "ok":
                acc = set(a["issues"]) & build_review.ACCURACY_ISSUES
                a["track"] = "accuracy" if acc else "policy"
                a["policy"] = ["§7.2"]
                a["recension"]["suggestion_follows"] = "GI"
        return aligned, ann

    def _errors(self, aligned, ann):
        try:
            build_review.build(aligned, ann)
        except SystemExit as e:
            return str(e)
        return ""

    def test_v2_valid(self):
        aligned, ann = self._tobit_v2()
        self.assertEqual(self._errors(aligned, ann), "")

    def test_v2_rejects_cross_recension(self):
        aligned, ann = self._tobit_v2()
        ann["verses"]["3:16"]["recension"]["suggestion_follows"] = "GII"
        self.assertIn("3:16: recension.suggestion_follows", self._errors(aligned, ann))

    def test_v2_rejects_inline_alternatives_and_ellipsis(self):
        aligned, ann = self._tobit_v2()
        ann["verses"]["3:16"]["suggested"] = "The prayer of both was heard (or: was answered) before ..."
        err = self._errors(aligned, ann)
        self.assertIn("inline alternative", err)
        self.assertIn("ellipsis", err)

    def test_v2_requires_track_and_consistency(self):
        aligned, ann = self._tobit_v2()
        del ann["verses"]["3:16"]["track"]
        self.assertIn("3:16: flagged verse needs track", self._errors(aligned, ann))
        aligned, ann = self._tobit_v2()
        ann["verses"]["3:16"]["track"] = "policy"
        self.assertIn("track 'policy' but accuracy issue types", self._errors(aligned, ann))

    def test_unknown_policy_section(self):
        aligned, ann = self._tobit_v2()
        ann["verses"]["3:16"]["policy"] = ["§42"]
        self.assertIn("policy section '§42' not found", self._errors(aligned, ann))
        # also enforced for older (schema 1) files that choose to cite sections
        ann1 = copy.deepcopy(load("reviews/ruth.annotations.json"))
        ann1["verses"]["1:1"]["policy"] = ["§42"]
        self.assertIn("not found", self._errors(load("data/ruth.aligned.json"), ann1))


if __name__ == "__main__":
    unittest.main()
