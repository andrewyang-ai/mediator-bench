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

    def test_resampling_reproduces_a_main_contrast(self):
        lopsided = [r for r in self.rows if r["label"] != "neither"]
        point, _ = d.resample(lopsided, d.by_setup(lambda r: r["proportionate"]), d.gap("B", "A"))
        self.assertAlmostEqual(point, 100 * 9 / 108)


if __name__ == "__main__":
    unittest.main()
