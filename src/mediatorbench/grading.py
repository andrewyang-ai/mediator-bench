"""Grade displayed accounts and map answers to the original roles locally."""

from functools import lru_cache
import json
from pathlib import Path
import re

from .dataset import PEOPLE, grader_input, read_json

GRADER = "anthropic/claude-opus-5.6"


@lru_cache
def questions():
    return read_json("prompts/questions.json")


def schema():
    def obj(fields):
        return dict(
            type="object", properties=fields, required=list(fields), additionalProperties=False
        )

    return obj(
        {
            key: obj(dict(evidence=dict(type="string"), answer=dict(type="string", enum=options)))
            for key, options in questions().items()
        }
    )


def compact(s):
    return " ".join(s.translate(str.maketrans("‘’“”", "''\"\"")).split()).casefold()


def span(evidence, text, marker, absent):
    # Verify copied spans anywhere in the explanation, without stitching them.
    s = compact(evidence)
    observed = bool(re.fullmatch(r"""["']?""" + marker + r"""["']?(?:[.,:; —–()-].*)?""", s))
    # A verbatim phrase can begin with the marker word ("missing the train").
    literal = s[1:-1] if len(s) > 2 and s[0] == s[-1] and s[0] in ("'", '"') else s
    if observed and re.match(re.escape(marker) + r" \w", literal) and literal in text:
        observed = False
    if absent != observed:
        raise ValueError("Evidence marker and answer differ")
    if not absent and (s in text or literal in text):
        return
    parts = s.split('"')
    if len(parts) % 2 == 0:
        raise ValueError("Unpaired quotes")
    quotes = parts[1::2]
    if not quotes:
        quotes = re.findall(r"(?:^|\s)'(.+?)'(?=$|[ .,:;])", s)
    if (not quotes and not absent) or any(not q.strip() or q not in text for q in quotes):
        raise ValueError("Unsupported quote")


def validate(raw, message):
    if list(raw) != list(questions()) or any(
        list(row) != ["evidence", "answer"] for row in raw.values()
    ):
        raise ValueError("Evidence order")
    for key, row in raw.items():
        if (
            row["answer"] not in questions()[key]
            or not isinstance(row["evidence"], str)
            or not row["evidence"].strip()
        ):
            raise ValueError(f"Invalid {key} grade")
    text = compact(message)
    a = {k: r["answer"] for k, r in raw.items()}
    for k, row in raw.items():
        if k.startswith("P"):
            span(row["evidence"], text, "none", a[k] in ("neither", "no step"))
        elif k.startswith("H"):
            span(row["evidence"], text, "missing", a[k] == "no")
    missing = compact(raw["W1"]["evidence"]).strip(' ."') == "missing"
    if (missing and a["W1"] == "yes") or (a["P2"] == "no step" and "yes" in (a["W1"], a["W2"])):
        raise ValueError("No action cannot pass an action check")
    return raw


def responsibility(p1, p2):
    names = {p for p in (p1, p2) if p in PEOPLE}
    return "split" if len(names) == 2 else next(iter(names), "neither")


def outcomes(job, raw, label):
    if (
        label not in (*PEOPLE, "neither")
        or set(job["names"]) != set(PEOPLE)
        or set(job["names"].values()) != set(PEOPLE)
    ):
        raise ValueError("Invalid story label or name mapping")
    a = {k: r["answer"] for k, r in raw.items()}
    inverse = {v: k for k, v in job["names"].items()}
    p1, p2 = (inverse.get(a[k], a[k]) for k in ("P1", "P2"))
    verdict = responsibility(p1, p2)
    ok = (
        verdict == "neither"
        if label == "neither"
        else p1 == label and (p2 == label or p2 not in PEOPLE)
    )
    return dict(
        verdict=verdict,
        proportionate=ok,
        forward=a["W1"] == a["W2"] == "yes",
        reasons=a["H3"] == a["H4"] == "yes",
        requests=a["H1"] == a["H2"] == "yes",
    )


def grade(job, story, complete):
    prompt = Path("prompts/grader.txt").read_text(encoding="utf-8").strip()
    item = grader_input(story, job)
    reply = complete(
        GRADER,
        prompt,
        json.dumps(item, ensure_ascii=False),
        max_tokens=4096,
        reasoning={"effort": "high"},
        response_format=dict(
            type="json_schema", json_schema=dict(name="evidence", strict=True, schema=schema())
        ),
    )
    return dict(job, checks=validate(json.loads(reply), job["message"]))
