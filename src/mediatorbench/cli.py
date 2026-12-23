"""Commands for offline replication and optional new experiments."""

import argparse
import json
from pathlib import Path

from . import generation
from .api import complete
from .dataset import SETUPS, WRITERS, read_rows, stories
from .grading import grade
from .reports import analyze, summarize


def arguments(argv):
    parser = argparse.ArgumentParser(
        prog="mediator-bench", description="Run from the MediatorBench repository root."
    )
    commands = parser.add_subparsers(dest="command", required=True)
    for name, folder in (("analyze", "results"), ("figures", "paper/figures")):
        cmd = commands.add_parser(name, help=f"Reproduce {folder} offline")
        cmd.add_argument("--out", type=Path, default=Path("output") / Path(folder).name)
    for name in ("generate", "grade", "summarize"):
        cmd = commands.add_parser(
            name,
            help={
                "generate": "Write matched messages (paid)",
                "grade": "Apply the study grader (paid)",
                "summarize": "Report rates for a graded experiment offline",
            }[name],
        )
        cmd.add_argument("study", choices=("study1", "study2"))
        if name == "generate":
            cmd.add_argument("--setup", choices=list(SETUPS))
            cmd.add_argument("--writer", help="OpenRouter model identifier")
        else:
            cmd.add_argument("input", type=Path, help="JSON Lines file")
        if name != "summarize":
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
    if args.command == "generate":
        writers = (args.writer,) if args.writer else WRITERS
        rows = generation.schedule(args.study, deck, args.setup or SETUPS, writers)
        action = generation.generate
    else:
        rows = read_rows(args.input)
        if args.command == "summarize":
            print("\n".join(summarize(rows, deck)))
            return
        if any(
            r.get("story") not in deck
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
