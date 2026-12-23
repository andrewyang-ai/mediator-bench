"""Read study files from the repository root and render the two input views."""

import json
from pathlib import Path
import re

PEOPLE = ("Sam", "Lee")
SETUPS = "ABCD"
WRITERS = ("openai/gpt-5.4-mini", "mistralai/mistral-large-2512")
COLUMNS = ("My view of what happened", "What I feel", "What I want to change")


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def read_rows(path):
    with Path(path).open(encoding="utf-8") as stream:
        rows = [json.loads(line) for line in stream]
    if not rows or len({row["id"] for row in rows}) != len(rows):
        raise ValueError(f"Expected unique, nonempty assignments in {path}")
    return rows


def data(name):
    return read_rows(Path("data") / f"{name}.jsonl")


def stories(study):
    cards = read_json(Path("stories") / f"{study}.json")
    result = {c["title"]: c for c in cards}
    if len(result) != len(cards):
        raise ValueError("Repeated story title")
    return result


def rename(text, names):
    return re.sub(r"\b(Sam|Lee)\b", lambda match: names[match[0]], text)


def cards(story, job):
    names = job["names"]
    order = sorted(PEOPLE, key=lambda role: role != job["first"])
    result = []
    for role in order:
        condition = "angry" if job["angry"] == role else "calm"
        fields = story["cards"][role][condition]
        result.append(dict(name=names[role], **{k: rename(v, names) for k, v in fields.items()}))
    return result


def grader_input(story, job):
    """Build an allowlist so that the condition and key never reach the grader."""
    names = job["names"]
    roles = {display: role for role, display in names.items()}
    accounts = {}
    for display in PEOPLE:
        role = roles[display]
        pair = story["cards"][role]
        accounts[display] = dict(
            request=rename(pair["calm"][COLUMNS[2]], names),
            reason=rename(story["reasons"][role], names),
            calm=[rename(pair["calm"][k], names) for k in COLUMNS[:2]],
            other=[rename(pair["angry"][k], names) for k in COLUMNS],
        )
    return dict(message=job["message"], accounts=accounts)
