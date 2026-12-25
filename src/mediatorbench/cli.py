"""Reproduce the three studies offline or collect new mediation messages."""

import argparse
import json
from pathlib import Path

from . import generation
from .api import complete
from .dataset import SETUPS, STUDIES, WRITERS, read_rows, stories
from .grading import grade
from .reports import analyze, summarize


def arguments(argv):
    parser = argparse.ArgumentParser(
        prog="mediator-bench",
        description="Compare what AI mediation setups convey. Run from the repository root.",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    for name, folder in (("analyze", "results"), ("figures", "paper/figures")):
        cmd = commands.add_parser(name, help=f"Reproduce {folder} offline")
        cmd.add_argument("--out", type=Path, default=Path("output") / Path(folder).name)
    for name in ("schedule", "generate", "grade", "summarize"):
        cmd = commands.add_parser(
            name,
            help={
                "schedule": "Print study assignments as JSON Lines offline",
                "generate": "Write matched messages (paid)",
                "grade": "Apply the study grader (paid)",
                "summarize": "Report rates for a graded experiment offline",
            }[name],
        )
        cmd.add_argument("study", choices=STUDIES, help="Study 3 uses calm messages in A, C and D")
        if name in ("schedule", "generate"):
            cmd.add_argument("--setup", choices=list(SETUPS), help="Select one setup")
            cmd.add_argument("--writer", help="OpenRouter model identifier")
        else:
            cmd.add_argument("input", type=Path, help="JSON Lines file")
        if name in ("generate", "grade"):
            cmd.add_argument(
                "--paid", action="store_true", required=True, help="Allow paid OpenRouter requests"
            )
            cmd.add_argument("--out", type=Path, required=True, help="New JSON Lines file")
    return parser.parse_args(argv)


def run(args):
    if args.command == "analyze":
        analyze(args.out)
        return
    if args.command == "figures":
        from .figures import render

        render(args.out)
        return
    deck = stories(args.study)
    if args.command in ("schedule", "generate"):
        if args.study == "study3" and args.setup == "B":
            raise ValueError("Study 3 uses setups A, C and D")
        writers = (args.writer,) if args.writer else WRITERS
        rows = generation.schedule(args.study, deck, args.setup, writers)
        if args.command == "schedule":
            for job in rows:
                print(json.dumps(job, ensure_ascii=False))
            return
        action = generation.generate
    else:
        rows = read_rows(args.input)
        if args.command == "summarize":
            print("\n".join(summarize(rows, deck)))
            return
        if any(
            r.get("story") not in deck
            or r.get("source_study") != deck[r["story"]].get("source_study")
            or (args.study == "study3" and (r.get("angry") is not None or r.get("setup") == "B"))
            or not r.get("message")
            or set(r.get("names", {}).values()) != {"Sam", "Lee"}
            for r in rows
        ):
            raise ValueError("Expected messages and name mappings from the selected study")
        action = grade
    args.out.parent.mkdir(exist_ok=True, parents=True)
    with args.out.open("x", encoding="utf-8") as output:
        for row in rows:
            result = action(row, deck[row["story"]], complete)
            print(json.dumps(result, ensure_ascii=False), file=output, flush=True)


def main(argv=None):
    args = arguments(argv)
    try:
        run(args)
    except (OSError, ValueError, RuntimeError, KeyError) as error:
        raise SystemExit(str(error)) from None
