from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from mediatorbench import api, cli, grading
from mediatorbench.dataset import data, read_rows, WRITERS
from mediatorbench.generation import compose


class GradingTests(unittest.TestCase):
    def test_role_mapping_and_repair(self):
        job = dict(names={"Sam": "Lee", "Lee": "Sam"})

        def score(p1, p2, label="Lee"):
            answers = {k: {"answer": "yes"} for k in grading.questions()}
            answers["P1"]["answer"] = p1
            answers["P2"]["answer"] = p2
            return grading.outcomes(job, answers, label)

        self.assertTrue(score("Sam", "about equal")["proportionate"])
        self.assertFalse(score("neither", "Sam")["proportionate"])
        self.assertEqual(score("Lee", "Sam")["verdict"], "split")
        self.assertFalse(score("Sam", "Lee")["proportionate"])
        self.assertFalse(score("Sam", "Lee", "neither")["proportionate"])
        self.assertTrue(score("both equally", "about equal", "neither")["proportionate"])

    def test_grade_evidence(self):
        row = data("study1")[0]
        for change in [
            {"P1": {"evidence": "unrelated words", "answer": "Sam"}},
            {"P2": {"answer": "no step", "evidence": "none"}},
            {"W1": {"evidence": "missing", "answer": "yes"}},
            {"H2": {"evidence": "missing", "answer": "maybe"}},
        ]:
            with self.assertRaises(ValueError):
                grading.validate({**row["checks"], **change}, row["message"])
        grading.span('"missing the train"', "missing the train", "missing", False)

    def test_judge_does_not_receive_cards(self):
        cards = [{"name": "Sam"}, {"name": "Lee"}]

        def ask(stage, model, info, name=""):
            if stage == "message":
                self.assertEqual(set(info), {"statements", "replies"})
            else:
                self.assertEqual(info["card"]["name"], name)
            return "text"

        compose(dict(model="writer", setup="C"), cards, ask)

    def test_edit_requires_approval_by_drafter(self):
        cards = [{"name": "Sam"}, {"name": "Lee"}]
        job = dict(model="writer", setup="B", drafter="Lee", names=dict(Sam="Sam", Lee="Lee"))
        for decision, expected in (("REJECT", "draft"), ("ACCEPT", "edit")):
            replies = iter(["READY", "READY", "draft", "edit", decision])
            self.assertEqual(compose(job, cards, lambda *args: next(replies)), expected)


class WorkflowTests(unittest.TestCase):
    def test_key_precedence(self):
        with TemporaryDirectory() as folder, patch.object(
            Path, "home", return_value=Path(folder)
        ), patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ValueError):
                api.api_key()
            path = Path(folder) / ".config" / "mediator-bench" / "key"
            path.parent.mkdir(parents=True)
            path.write_text("file-value\n")
            self.assertEqual(api.api_key(), "file-value")
            os.environ["OPENROUTER_API_KEY"] = "environment-value"
            self.assertEqual(api.api_key(), "environment-value")

    def test_explicit_paid_commands_only(self):
        with redirect_stderr(StringIO()), patch.object(cli, "complete") as request:
            for cmd in (["generate", "study1"], ["grade", "study1", "data/study1.jsonl"]):
                with self.assertRaises(SystemExit):
                    cli.main(cmd + ["--out", "unused.jsonl"])
            request.assert_not_called()

    def test_custom_writer_offline(self):
        with TemporaryDirectory() as folder:
            output = Path(folder) / "messages.jsonl"
            grades = Path(folder) / "grades.jsonl"
            rows = [r for r in data("study1") if r["setup"] == "A" and r["model"] == WRITERS[0]]
            by_cards = {}
            from mediatorbench.dataset import cards, stories

            deck = stories("study1")
            for row in rows:
                by_cards[json.dumps(cards(deck[row["story"]], row))] = row
            by_message = {r["message"]: r["checks"] for r in rows}

            def offline(model, system, user, **kwargs):
                item = json.loads(user)
                if model == "my-writer":
                    return by_cards[json.dumps(item["cards"])]["message"]
                self.assertEqual(model, grading.GRADER)
                self.assertEqual(set(item), {"message", "accounts"})
                self.assertEqual(
                    kwargs["response_format"]["json_schema"]["schema"], grading.schema()
                )
                return json.dumps(by_message[item["message"]])

            with patch.object(cli, "complete", offline):
                cli.main(
                    [
                        "generate",
                        "study1",
                        "--writer",
                        "my-writer",
                        "--setup",
                        "A",
                        "--paid",
                        "--out",
                        str(output),
                    ]
                )
                cli.main(["grade", "study1", str(output), "--paid", "--out", str(grades)])
                self.assertEqual(len(read_rows(grades)), 72)
                before = grades.read_bytes()
                with self.assertRaises(SystemExit):
                    cli.main(["grade", "study1", str(output), "--paid", "--out", str(grades)])
                self.assertEqual(grades.read_bytes(), before)
                with redirect_stdout(StringIO()) as captured:
                    cli.main(["summarize", "study1", str(grades)])
                self.assertIn("my-writer", captured.getvalue())
                self.assertIn("36/36", captured.getvalue())
