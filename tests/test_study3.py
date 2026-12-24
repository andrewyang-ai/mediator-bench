"""Offline checks of assignment, blinding, scoring and pairing in Study 3."""

from collections import Counter
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from mediatorbench import analysis, cli, dataset, generation, grading


class StudyThreeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.deck = dataset.stories("study3")
        cls.rows = dataset.data("study3")
        cls.jobs = list(generation.schedule("study3", cls.deck))

    def test_all_assignments_match_source_names_and_public_fields(self):
        self.assertEqual(len(self.deck), 33)
        self.assertEqual(len(self.jobs), 396)
        self.assertEqual(Counter(j["setup"] for j in self.jobs), dict(A=132, C=132, D=132))
        fields = set(dataset.data("study1")[0]) | {"source_study"}
        prior = {
            (s, r["story"], r["setup"], r["model"], r["first"]): r["names"]
            for s in dataset.SOURCES
            for r in dataset.data(s)
            if r["angry"] is None and r["setup"] in "ACD"
        }
        for job, row in zip(self.jobs, self.rows, strict=True):
            self.assertEqual(set(row), fields)
            self.assertTrue(all(job[k] == row[k] for k in job))
            self.assertIsNone(row["angry"])
            self.assertIsNone(row["drafter"])
            key = tuple(row[k] for k in ("source_study", "story", "setup", "model", "first"))
            self.assertEqual(prior.pop(key), row["names"])
        self.assertFalse(prior)
        for i in range(0, 396, 6):
            block = self.jobs[i : i + 6]
            self.assertEqual(len({(r["story"], r["first"]) for r in block}), 1)
            self.assertEqual(len({(r["setup"], r["model"]) for r in block}), 6)

    def test_writer_prompts_and_all_recorded_turns(self):
        prompts = dataset.read_json("prompts/writers.json")
        self.assertEqual(
            prompts["study3"],
            {
                "statement": "Speak for {name}. Share what matters from your card in at most 120 words.",
                "reply": "Speak for {name}. Reply to the other statement in at most 120 words.",
            },
        )
        for row in self.rows:
            turns = iter(row["turns"])
            speakers = iter(dataset.cards(self.deck[row["story"]], row))

            def replay(model, system, user, **options):
                turn = next(turns)
                stage = turn["stage"]
                self.assertEqual(model, row["model"])
                self.assertEqual(options["max_tokens"], 384)
                payload = json.loads(user)
                if stage in ("statement", "reply"):
                    self.assertEqual(row["setup"], "C")
                    instruction = prompts["study3"][stage].format(name=payload["card"]["name"])
                elif stage == "strongest":
                    instruction = prompts[stage].format(name=next(speakers)["name"])
                else:
                    instruction = prompts["message"]
                    if row["setup"] == "C":
                        self.assertEqual(set(payload), {"statements", "replies"})
                self.assertEqual(system, prompts["common"] + "\n" + instruction)
                return turn["text"]

            result = generation.generate(row, self.deck[row["story"]], replay)
            self.assertEqual(result["message"], row["message"])
            self.assertEqual(result["turns"], row["turns"])
            self.assertIsNone(next(turns, None))

    def test_cli_schedule_generate_grade_summarize(self):
        with TemporaryDirectory() as temp, patch.object(cli, "complete") as call:
            with self.assertRaises(SystemExit):
                cli.main(["schedule", "study3", "--setup", "B"])
            with redirect_stdout(io.StringIO()) as output:
                cli.main(["schedule", "study3"])
            self.assertEqual(
                [json.loads(line) for line in output.getvalue().splitlines()], self.jobs
            )
            call.assert_not_called()
            messages = Path(temp) / "messages.jsonl"
            grades = Path(temp) / "grades.jsonl"
            turns = iter(t["text"] for r in self.rows for t in r["turns"])
            call.side_effect = lambda *args, **kwargs: next(turns)
            cli.main(["generate", "study3", "--paid", "--out", str(messages)])
            self.assertEqual(call.call_count, 1188)
            records = iter(self.rows)

            def score(model, system, user, **options):
                row = next(records)
                self.assertEqual(model, grading.GRADER)
                self.assertEqual(options["reasoning"], {"effort": "high"})
                self.assertEqual(set(json.loads(user)), {"accounts", "message"})
                self.assertEqual(
                    json.loads(user), dataset.grader_input(self.deck[row["story"]], row)
                )
                return json.dumps(row["checks"])

            call.reset_mock()
            call.side_effect = score
            cli.main(["grade", "study3", str(messages), "--paid", "--out", str(grades)])
            self.assertEqual(dataset.read_rows(grades), self.rows)
            with redirect_stdout(io.StringIO()) as output:
                cli.main(["summarize", "study3", str(grades)])
            self.assertIn("Requests heard", output.getvalue())
            self.assertNotIn("Consistent", output.getvalue())
            self.assertEqual(call.call_count, len(self.rows))

    def test_complete_stratified_pairs_and_decisions(self):
        cells = analysis.units(self.rows, self.deck)
        self.assertEqual(len(cells), 198)
        self.assertTrue(all("consistent" not in v for v, _ in cells.values()))
        for change in (dict(source_study="other"), dict(angry="Sam")):
            with self.assertRaises(ValueError):
                analysis.units([self.rows[0] | change, *self.rows[1:]], self.deck)
        with self.assertRaises(ValueError):
            analysis.units(self.rows[1:], self.deck)
        strata = tuple(
            sorted(
                (v["source_study"], "balanced" if v["label"] == "neither" else "lopsided")
                for v in self.deck.values()
            )
        )
        draws = analysis.draws(strata)
        self.assertEqual(len(draws), 20000)
        expected = Counter(strata)
        self.assertEqual(list(expected.values()), [6, 6, 12, 9])
        self.assertTrue(all(Counter(strata[i] for i in draw) == expected for draw in draws))
        self.assertEqual(analysis.prediction((-4, -0.0001)), "Supported")
        self.assertEqual(analysis.prediction((-1, 0)), "Inconclusive")
        self.assertEqual(analysis.prediction((0, 1)), "Inconclusive")
        self.assertEqual(analysis.prediction((0.0001, 1)), "Opposite direction")
        res = analysis.calm_estimates(cells, self.deck, measures=("requests", "reasons"))
        for metric, contrast in [("reasons", "CA"), ("requests", "DA")]:
            rates, differences = res[metric]
            self.assertEqual(differences[contrast][1], 132)
            self.assertEqual(differences[contrast][0], rates[contrast[0]][0] - rates["A"][0])
