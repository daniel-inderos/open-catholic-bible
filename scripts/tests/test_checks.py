"""Tests for the automated checks in scripts/checks/ (run by scripts/run_checks.py)."""
from __future__ import annotations

import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import build_review  # noqa: E402
from checks import completeness, key_terms, names, verse_counts  # noqa: E402
from checks.common import Target  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
HAS_JSONSCHEMA = importlib.util.find_spec("jsonschema") is not None


def load(rel: str):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


class VerseCountTests(unittest.TestCase):
    def test_repository_passes(self):
        r = verse_counts.run()
        self.assertEqual(r.failures, [])

    def test_expected_counts(self):
        self.assertEqual(sum(verse_counts.EXPECTED["ruth"]), 85)
        self.assertEqual(sum(verse_counts.EXPECTED["tobit"]), 244)
        self.assertEqual(verse_counts.usfm_keys(ROOT / verse_counts.USFM["ruth"]), verse_counts.expected_keys("ruth"))

    def test_compare_reports_gaps_and_duplicates(self):
        r = verse_counts.Result("t", "t")
        verse_counts.compare(r, "x", ["1:1", "1:1", "1:3"], ["1:1", "1:2", "1:3"], "want")
        self.assertEqual(len(r.failures), 1)
        self.assertIn("missing 1:2", r.failures[0])
        self.assertIn("duplicated 1:1", r.failures[0])


class CompletenessTests(unittest.TestCase):
    def test_repository_passes(self):
        self.assertEqual(completeness.run().failures, [])

    def test_pattern(self):
        self.assertEqual(completeness.pattern(["ok", "ok", "ok"]), "unanimous")
        self.assertEqual(completeness.pattern(["ok", "minor", "ok"]), "two_vs_one")
        self.assertEqual(completeness.pattern(["ok", "minor", "significant"]), "three_distinct")

    def test_legacy_ruth_annotations_attributed_to_claude(self):
        self.assertEqual(completeness.annotations_path("claude-opus-5-5", "ruth"), ROOT / "reviews/ruth.annotations.json")
        self.assertEqual(completeness.annotations_path("gemini-4-neon", "ruth"), ROOT / "reviews/gemini-4-neon/ruth.annotations.json")


@unittest.skipUnless(HAS_JSONSCHEMA, "jsonschema not installed (pip install -r requirements-ci.txt)")
class SchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from checks import schemas
        cls.s = schemas
        cls.docs, cls.v = schemas.load_validators()

    def errors(self, schema: str, doc) -> list[str]:
        return self.s.validate(self.v[schema], doc)

    def test_repository_passes(self):
        self.assertEqual(self.s.run().failures, [])

    def test_every_json_file_has_a_rule(self):
        for f in self.s.project_json_files():
            self.assertIsNotNone(self.s.rule_for(f), f)

    def test_rejects_bad_values(self):
        a = load("reviews/adjudication/tobit.adjudication.json")
        a["verses"][0]["verdict"] = "fine"
        self.assertTrue(self.errors("adjudication.schema.json", a))
        al = load("data/tobit.aligned.json")
        del al["verses"][3]["greek"]["refs"]
        self.assertIn("'refs' is a required property", self.errors("aligned.schema.json", al)[0])
        ann = load("reviews/gemini-4-neon/tobit.annotations.json")
        ann["verses"]["1:5"].pop("recension")
        self.assertIn("'recension' is a required property", self.errors("annotations-v1.schema.json", ann)[0])

    def _v2(self):
        """The Claude Tobit review rewritten to the policy brief, as in test_policy_tooling."""
        ann = copy.deepcopy(load("reviews/claude-opus-5-5/tobit.annotations.json"))
        ann["schema_version"] = 2
        for g in ann["global_issues"].values():
            g["track"], g["policy"] = "policy", ["§7.5"]
        for a in ann["verses"].values():
            if a["verdict"] != "ok":
                a["track"] = "accuracy" if set(a["issues"]) & build_review.ACCURACY_ISSUES else "policy"
                a["policy"] = ["§7.2"]
                a["recension"]["suggestion_follows"] = "GI"
        return ann

    def test_v2_valid_and_strict(self):
        ann = self._v2()
        self.assertEqual(self.s.annotations_schema(ann), "annotations-v2.schema.json")
        self.assertEqual(self.errors("annotations-v2.schema.json", ann), [])
        bad = copy.deepcopy(ann)
        bad["verses"]["3:16"]["recension"]["suggestion_follows"] = "GII"
        self.assertTrue(any("suggestion_follows" in e for e in self.errors("annotations-v2.schema.json", bad)))
        bad = copy.deepcopy(ann)
        bad["verses"]["3:16"]["suggested"] = "The prayer of both was heard (or: was answered) before ..."
        self.assertTrue(self.errors("annotations-v2.schema.json", bad))
        bad = copy.deepcopy(ann)
        del bad["verses"]["3:16"]["track"]
        self.assertTrue(any("'track' is a required property" in e for e in self.errors("annotations-v2.schema.json", bad)))
        bad = copy.deepcopy(ann)
        bad["global_issues"]["G1"]["issue_type"] = "accuracy (nuance)"
        self.assertTrue(self.errors("annotations-v2.schema.json", bad))


class NameTests(unittest.TestCase):
    def test_repository_has_no_failures(self):
        self.assertEqual(names.run().failures, [])

    def test_whole_word_case_sensitive(self):
        rx = names.word_re("Sara")
        self.assertIsNone(rx.search("Sarah, daughter of Raguel"))
        self.assertIsNotNone(rx.search("and Sara wept"))
        self.assertIsNone(names.word_re("Tobiah").search("tobiah"))

    def test_known_variants_in_scope(self):
        tob = {(v, p) for v, p, _ in names.variants_for("TOB")}
        for pair in [("Tobiah", "Tobias"), ("Reuel", "Raguel"), ("Ecbatane", "Ecbatana"), ("Gabelus", "Gabael"),
                     ("Ahikar", "Achiacharus"), ("Asmodeus", "Asmodaeus"), ("Ninive", "Nineveh")]:
            self.assertIn(pair, tob)
        rut = {(v, p) for v, p, _ in names.variants_for("RUT")}
        self.assertIn(("Kilion", "Chilion"), rut)
        self.assertIn(("Mahalon", "Mahlon"), rut)
        self.assertNotIn("Tobiah", {v for v, _ in rut})


def with_targets(module, fake):
    """Run a check with its text targets replaced."""
    real = module.targets
    module.targets = lambda include_web=True: fake
    try:
        return module.run()
    finally:
        module.targets = real


class StrictVersusLegacyTests(unittest.TestCase):
    def test_name_variant_fails_in_recommended_text_and_warns_in_legacy(self):
        fake = [Target("tobit", "6:1", "adjudication recommended_text", "Tobiah went with the angel.", True),
                Target("tobit", "6:2", "legacy suggestion (x)", "Tobiah went down to wash.", False)]
        r = with_targets(names, fake)
        self.assertEqual(len(r.failures), 1)
        self.assertIn("\"Tobiah\" (glossary spelling: Tobias)", r.failures[0])
        self.assertEqual(len(r.warnings), 1)

    def test_disallowed_key_term_fails_only_where_the_source_word_occurs(self):
        fake = [Target("ruth", "1:6", "adjudication recommended_text", "for she had heard that Yahweh had visited his people", True),
                Target("ruth", "1:1", "adjudication recommended_text", "In the days when Yahweh's judges ruled", True),
                Target("ruth", "1:6", "legacy suggestion (x)", "that Yahweh had visited his people", False)]
        r = with_targets(key_terms, fake)
        self.assertEqual(len(r.failures), 1)          # 1:1 has no יהוה in the Hebrew
        self.assertIn("Ruth 1:6", r.failures[0])
        self.assertTrue(any("disallowed rendering \"Yahweh\"" in w for w in r.warnings))


class KeyTermTests(unittest.TestCase):
    def test_repository_has_no_failures(self):
        self.assertEqual(key_terms.run().failures, [])

    def test_rendering_patterns(self):
        lord = key_terms.rendering_re("LORD")
        self.assertIsNotNone(lord.search("the LORD said"))
        self.assertIsNone(lord.search("the Lord said"))
        fathers = key_terms.rendering_re("father(s)", stem=True)
        self.assertIsNotNone(fathers.search("our fathers"))
        self.assertIsNotNone(fathers.search("my father"))
        kin = key_terms.rendering_re("kinsman")
        self.assertIsNone(kin.search("a kinsman-redeemer"))
        self.assertIsNotNone(kin.search("a near kinsman"))
        self.assertIsNone(key_terms.rendering_re("(untranslated)"))
        self.assertIsNotNone(key_terms.rendering_re("stone (for petra in Matt 16:18)").search("this stone"))

    def test_hebrew_detectors(self):
        ruth = {f"{v['chapter']}:{v['verse']}": v for v in load("data/ruth.aligned.json")["verses"]}
        goel = key_terms.detector({"id": "go-el", "language": "hebrew"})
        gaal = key_terms.detector({"id": "ga-al", "language": "hebrew"})
        yhwh = key_terms.detector({"id": "yhwh", "language": "hebrew"})
        self.assertTrue(goel(ruth["3:9"]))      # "you are a go'el"
        self.assertTrue(gaal(ruth["3:13"]))     # "if he will redeem you"
        self.assertFalse(goel(ruth["1:1"]))
        self.assertTrue(yhwh(ruth["1:6"]))
        self.assertFalse(yhwh(ruth["1:1"]))

    def test_greek_detector(self):
        idou = key_terms.detector({"id": "idou", "language": "greek"})
        self.assertTrue(idou({"greek": {"text": "καὶ ἰδοὺ ἐγένετο"}}))
        self.assertFalse(idou({"greek": {"text": "καὶ εἶδον"}}))
        kyrios = key_terms.detector({"id": "kyrios", "language": "greek"})
        self.assertTrue(kyrios({"greek": {"text": "Εὐλογητὸς εἶ, κύριε,"}}))


if __name__ == "__main__":
    unittest.main()
