"""Tests for the derived-data scripts: tracks, suggestion normalization, statistics, counts and exports."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import build_stats  # noqa: E402
import check_counts  # noqa: E402
import check_suggestions as cs  # noqa: E402
import export_english  # noqa: E402
import tracks  # noqa: E402


class TrackTests(unittest.TestCase):
    def test_policy_only(self):
        self.assertEqual(tracks.classify(["archaism"]), "policy")
        self.assertEqual(tracks.classify(["archaism", "consistency"]), "policy")
        self.assertEqual(tracks.classify(["gender language"]), "policy")

    def test_mixed_is_accuracy(self):
        self.assertEqual(tracks.classify(["accuracy", "archaism"]), "accuracy")
        self.assertEqual(tracks.classify(["omission", "consistency"]), "accuracy")

    def test_unknown_defaults_to_accuracy(self):
        self.assertEqual(tracks.classify([]), "accuracy")

    def test_every_flag_classified(self):
        data = tracks.build()
        for book in data["books"].values():
            for r in book.values():
                for f in r["flags"].values():
                    self.assertIn(f["track"], ("accuracy", "policy"))


class SuggestionTests(unittest.TestCase):
    WEB = "Naomi took the child, laid him in her bosom, and became nurse to it."

    def test_inline_alternative_moved_to_note(self):
        n = cs.normalize("Naomi took the child, placed him on her lap, and cared for him [or: became his caregiver].", self.WEB)
        self.assertEqual(n["text"], "Naomi took the child, placed him on her lap, and cared for him.")
        self.assertEqual(n["notes"], ["Or: became his caregiver"])
        self.assertFalse(n["incomplete"])

    def test_paren_alternative(self):
        n = cs.normalize("He appointed him a second time (or: second to himself). He was my nephew.", "He was appointed a second time, and he was my brother's son.")
        self.assertNotIn("(or", n["text"])
        self.assertEqual(n["notes"], ["Or: second to himself"])

    def test_ellipsis_marks_incomplete(self):
        n = cs.normalize("...but Ruth clung to her.", "They lifted up their voices and wept again; then Orpah kissed her mother-in-law, but Ruth stayed with her.")
        self.assertTrue(n["incomplete"])

    def test_fragment_marks_incomplete(self):
        n = cs.normalize("Boaz passed her roasted grain.", "At meal time Boaz said to her, “Come here, and eat some bread, and dip your morsel in the vinegar.” She sat beside the reapers, and they passed her parched grain. She ate, was satisfied, and left some of it.")
        self.assertTrue(n["incomplete"])

    def test_question_or_inside_quote_kept(self):
        web = "he said, “Is it possible that they are put to shame? Or perhaps Gabael is dead, and there is no one to give him the money?”"
        n = cs.normalize('he said, "Could they have been put to shame? Or could Gabael be dead, with no one to give him the money?"', web)
        self.assertEqual(n["notes"], [])
        self.assertIn("Or could Gabael", n["text"])

    def test_instruction(self):
        n = cs.normalize("Keep WEB's sense; add footnote: \"obscure\".", self.WEB)
        self.assertIsNone(n["text"])
        self.assertTrue(n["incomplete"])

    def test_keep_as_ordinary_word_is_text(self):
        n = cs.normalize("Keep your eyes on the field they are reaping, and follow behind the young women.", "Let your eyes be on the field that they reap, and go after them.")
        self.assertIsNotNone(n["text"])

    def test_normalized_data_passes(self):
        _, _, errors = cs.build()
        self.assertEqual(errors, [])


class StatsTests(unittest.TestCase):
    def test_cohen_perfect_and_chance(self):
        self.assertAlmostEqual(build_stats.cohen([("a", "a"), ("b", "b")], ("a", "b")), 1.0)
        self.assertAlmostEqual(build_stats.cohen([("a", "a"), ("a", "b"), ("b", "a"), ("b", "b")], ("a", "b")), 0.0)

    def test_fleiss_perfect(self):
        self.assertEqual(build_stats.fleiss([["ok", "ok", "ok"], ["minor", "minor", "minor"]], ("ok", "minor", "significant")), 1.0)

    def test_matches_comparison_files(self):
        # The three-way comparison files were computed independently by compare_reviews.py.
        s = build_stats.build()
        self.assertEqual(s["books"]["ruth"]["agreement"]["all"]["fleiss3"], 0.4895)
        self.assertEqual(s["books"]["tobit"]["agreement"]["all"]["fleiss_binary"], 0.4836)

    def test_initial_and_final_reconcile(self):
        s = build_stats.build()
        for b in s["books"].values():
            for m in b["models"].values():
                self.assertEqual(m["flagged_initial"] - len(m["withdrawn"]), m["flagged_final"])
                self.assertEqual(m["tracks"]["accuracy"] + m["tracks"]["policy"], m["flagged_final"])
                self.assertEqual(m["cross_checked"], sum(m["cross_check"].values()))

    def test_human_not_reviewed(self):
        s = build_stats.build()
        self.assertIsNone(s["books"]["ruth"]["human"]["fraction_upheld"])


class CountsTests(unittest.TestCase):
    def test_format_matches_site(self):
        self.assertEqual(check_counts.format_stat(0.7965, "pct"), "80%")
        self.assertEqual(check_counts.format_stat(0.4895, "k"), "0.49")
        self.assertEqual(check_counts.format_stat(None, "k"), "—")

    def test_lookup(self):
        s = {"a": {"b": [1, 2, {"c": 3}]}}
        self.assertEqual(check_counts.lookup(s, "a.b.2.c"), 3)
        self.assertEqual(check_counts.lookup(s, "a.b.length"), 3)
        with self.assertRaises(KeyError):
            check_counts.lookup(s, "a.x")


class ExportTests(unittest.TestCase):
    def test_no_source_language_script(self):
        text, _ = export_english.export(["ruth", "tobit"], footnotes=True)
        self.assertIsNone(export_english.SOURCE_SCRIPT.search(text))
        self.assertEqual(text.count("\n"), 85 + 244)


if __name__ == "__main__":
    unittest.main()
