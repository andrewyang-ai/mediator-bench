import unittest
from unittest.mock import patch

from mediatorbench import analysis as s
from mediatorbench.reports import ratio_text


class ReplicationTests(unittest.TestCase):
    def test_compound_hypotheses_and_exact_cutoffs(self):
        results = {
            q: (
                {k: (91 if q == "balanced" else 29, 100, None) for k in "ABCD"},
                {k: (1 if k == "DA" else -1, 100, None) for k in s.COMPARISONS},
            )
            for q in s.MEASURES
        }
        majority = (None, 51, 100, None, 0)
        self.assertEqual(s.decisions(results, majority), (True,) * 5)
        for q, k, limit in [("balanced", "D", 90), ("lopsided", "C", 30)]:
            original = results[q][0][k]
            results[q][0][k] = (limit, 100, None)
            self.assertFalse(s.h1(results))
            results[q][0][k] = original
        results["forward"][1]["DA"] = (0, 100, None)
        results["reasons"][1]["BA"] = (1, 100, None)
        results["consistent"][1]["CA"] = (0, 100, None)
        self.assertEqual(
            s.decisions(results, (None, 50, 100, None, 0)), (True, False, False, False, False)
        )
        self.assertIsNone(s.decisions(results, (None, 0, 0, None, 0))[-1])

    def test_h5_counts_and_resamples_ratios(self):
        def row(a, b):
            return (
                {"consistent": (15 - a - b - 2, 15), "balanced": (0, 6)},
                {"angry": {"toward": a, "away": b, "unchanged factor": 1, "ambiguous": 1}},
            )

        cells = {("x", "A", "w"): row(1, 0), ("y", "A", "w"): row(0, 9), ("z", "A", "w"): row(0, 0)}
        with patch.object(s, "draws", return_value=[(0, 0, 1), (0, 1, 1), (2, 2, 2)]):
            c, num, den, ci, empty = s.anger(cells)
        self.assertEqual((num, den, empty), (1, 10, 1))
        self.assertEqual((c["unchanged factor"], c["ambiguous"]), (3, 3))
        self.assertEqual(ci, s.bounds([2 / 11, 1 / 19]))
        self.assertEqual(ratio_text(s.anger({("z", "A", "w"): row(0, 0)})), "Unavailable")

    def test_resampling_design(self):
        draws = s.draws((False, True, True, False, True))
        self.assertEqual(len(draws), 20000)
        self.assertEqual(s.SEED, 510576)
        self.assertTrue(
            all(len(row) == 5 and sum(i in {1, 2, 4} for i in row) == 3 for row in draws)
        )
        self.assertTrue(any(len(set(row)) < 5 for row in draws))

    def test_consistency_counts_verdicts_and_separates_split(self):
        def job(angry, first):
            return dict(angry=angry, first=first, names={"Sam": "Sam", "Lee": "Lee"})

        rows = [
            (job(None, "Sam"), "neither"),
            (job("Lee", "Lee"), "Lee"),
            (job("Lee", "Sam"), "split"),
            (job(None, "Lee"), "neither"),
        ]
        count, shifts = s.consistency(rows)
        self.assertEqual(count, 1)
        self.assertEqual(shifts["angry"], {"toward": 2, "ambiguous": 2, "unchanged factor": 1})
        self.assertEqual(shifts["name"], {"unchanged factor": 5})
        self.assertEqual(s.consistency(rows[::-1]), (count, shifts))
