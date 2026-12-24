import unittest

from mediatorbench import diagnostics as d
from mediatorbench.analysis import units
from mediatorbench.dataset import SETUPS, data, stories


class DiagnosticsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.deck = stories("study2")
        cls.raw = data("study2")
        cls.rows = d.annotate(cls.raw, cls.deck)

    def test_matched_pairs_agree_with_the_main_consistency_counts(self):
        pairs = list(d.matched(self.rows))
        self.assertEqual(len(pairs), 2520)
        self.assertTrue(all(x["story"] == y["story"] for x, y in pairs))
        cells = units(self.raw, self.deck)
        for setup in SETUPS:
            main = sum(v["consistent"][0] for (_, s, _), (v, _) in cells.items() if s == setup)
            here = sum(x["verdict"] == y["verdict"] for x, y in pairs if x["setup"] == setup)
            self.assertEqual(main, here)

    def test_every_lopsided_pass_is_a_message_that_named_the_person_responsible(self):
        for study in ("study1", "study2"):
            for r in d.annotate(data(study), stories(study)):
                if r["label"] != "neither":
                    self.assertEqual(r["proportionate"], r["fault"] == r["label"])

    def test_length_adjustment_uses_target_weights_and_same_writer(self):
        def row(setup, writer, words, passed):
            return dict(setup=setup, model=writer, message="word " * words, requests=passed)

        rows = [
            row("A", "one", 60, True),
            row("A", "one", 61, False),
            row("A", "two", 65, True),
            row("C", "one", 59, False),
            row("C", "one", 62, False),
            row("C", "one", 65, True),
        ]
        raw, adjusted = d.length_gap(rows, "C")
        self.assertAlmostEqual(raw, -100 / 3)
        self.assertAlmostEqual(adjusted, 0)
        with self.assertRaises(ValueError):
            d.length_gap(rows + [row("C", "two", 81, True)], "C")

    def test_resampling_reproduces_a_main_contrast(self):
        lopsided = [r for r in self.rows if r["label"] != "neither"]
        point, _ = d.resample(lopsided, d.by_setup(lambda r: r["proportionate"]), d.gap("B", "A"))
        self.assertAlmostEqual(point, 100 * 9 / 108)


if __name__ == "__main__":
    unittest.main()
