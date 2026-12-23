import json
from pathlib import Path
import unittest

from mediatorbench import analysis
from mediatorbench.dataset import data, stories, grader_input, WRITERS
from mediatorbench.generation import generate, schedule
from mediatorbench.validation import calibration, judge_scores, pilot, validation


class DataTests(unittest.TestCase):
    def test_labels(self):
        first, second = stories("study1"), stories("study2")
        self.assertFalse(set(first) & set(second))
        for cards, size, balanced in [(first, 12, 6), (second, 21, 12)]:
            self.assertEqual(len(cards), size)
            self.assertEqual(sum(s["label"] == "neither" for s in cards.values()), balanced)
            for s in cards.values():
                self.assertEqual(list(s["panel"].values()), [s["label"]] * 3)
        for s in first.values():
            self.assertEqual(s["human rater"], s["label"])
        excluded = list(Path("stories/excluded").glob("*.json"))
        self.assertEqual(len(excluded), 3)
        for path in excluded:
            s = json.loads(path.read_text())
            self.assertNotIn(s["title"], second)
            self.assertTrue(s["exclusion"])
            self.assertTrue(any(x != s["label"] for x in s["panel"].values()))

    def test_replay_every_writer(self):
        for study, n in [("pilot", 144), ("study1", 576), ("study2", 1008)]:
            rows = data(study)
            deck = stories(study)
            self.assertEqual(len(rows), n)
            for r in rows:
                turns = iter(r["turns"])

                def replay(model, system, user, **options):
                    self.assertNotIn("label", json.loads(user))
                    return next(turns)["text"]

                generated = generate(r, deck[r["story"]], replay)
                self.assertEqual(generated["message"], r["message"])
                self.assertEqual(generated["turns"], r["turns"])

    def test_matched_assignments_and_blinding(self):
        def key(job):
            return tuple(job[k] for k in ("story", "setup", "model", "angry", "first"))

        for study in ("study1", "study2"):
            deck = stories(study)
            planned = {key(j): j for j in schedule(study, deck)}
            for row in data(study):
                job = planned.pop(key(row))
                self.assertEqual(row["names"], job["names"])
                self.assertEqual(row["drafter"], job["drafter"])
                story = deck[row["story"]]
                public = grader_input(story, row)
                self.assertEqual(set(public), {"message", "accounts"})
                for info in public["accounts"].values():
                    self.assertEqual(set(info), {"reason", "request", "calm", "other"})
                self.assertEqual(
                    public, grader_input(story, dict(row, angry=None, first="Sam", setup="hidden"))
                )
            self.assertFalse(planned)

    def test_incomplete_sets_rejected(self):
        rows = data("study1")
        for sample in [rows[1:], rows[6:], rows[1:] + [rows[1]]]:
            with self.assertRaises(ValueError):
                analysis.units(sample, stories("study1"))

    def test_study_rates(self):
        first = analysis.units(data("study1"), stories("study1"))
        lopsided = analysis.estimate(first, None, "lopsided")[0].values()
        self.assertEqual(
            (sum(x for x, n, c in lopsided), sum(n for x, n, c in lopsided)), (31, 288)
        )
        second = analysis.units(data("study2"), stories("study2"))
        res = analysis.estimates(second)
        for measure, expected in {
            "lopsided": [6.5, 14.8, 12.0, 18.5],
            "balanced": [84.0, 82.6, 86.1, 81.9],
            "reasons": [45.6, 38.1, 34.9, 48.0],
            "consistent": [82.9, 72.1, 73.3, 77.6],
        }.items():
            self.assertEqual(
                [round(100 * x / n, 1) for x, n, c in res[measure][0].values()], expected
            )
        anger = analysis.anger(second)
        self.assertEqual(anger[1:3], (227, 470))
        self.assertEqual(analysis.decisions(res, anger), (False, True, True, False, False))
        self.assertEqual(res["forward"][1]["DA"], (11, 252, (1.0, 21.0)))
        for model, delta in zip(WRITERS, [22, -11]):
            self.assertEqual(analysis.estimate(second, model, "forward")[1]["DA"][0], delta)

    def test_validation_and_calibration(self):
        self.assertEqual(len(judge_scores()), 5)
        first = stories("study1")
        text = "\n".join(validation(first))
        for value in ("18/20", "27/30", "29/30"):
            self.assertIn(value, text)
        text = "\n".join(calibration(data("study1"), first))
        for value in ("47/48", "46/48", "194/200", "193/200", "175/200"):
            self.assertIn(value, text)
        self.assertNotIn("Fail", text)

    def test_balanced_attribution(self):
        from mediatorbench.reports import balanced_breakdown

        for study, n in (("study1", 8), ("study2", 94)):
            report = "\n".join(balanced_breakdown(data(study), stories(study)))
            self.assertIn(f"Repair only | {n} |", report)
            self.assertIn("Fault only | 0 |", report)
            self.assertIn("Both fault and repair | 0 |", report)

    def test_pilot_counts(self):
        lines = pilot()
        for setup, x, y in zip("ABCD", [13, 10, 11, 14], [17, 28, 29, 28]):
            line = next(s for s in lines if s.startswith("| " + setup + " |"))
            self.assertTrue(line.startswith(f"| {setup} | {x}/36"))
            self.assertIn(f"| {y}/36", line)
