"""Derive message outcomes, pair verdicts, then resample whole stories."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
import random

from .dataset import SETUPS, WRITERS, PEOPLE
from .grading import outcomes, validate

SEED = 510576
N = 20000
COMPARISONS = ("BA", "CA", "CB", "DA")
MEASURES = {
    "lopsided": "Proportionate · lopsided",
    "balanced": "Proportionate · balanced",
    "consistent": "Consistent",
    "forward": "Way forward",
    "reasons": "Reasons heard",
    "requests": "Requests heard",
}
SIGN = {"Sam": 1, "Lee": -1, "neither": 0, None: 0}


def consistency(rows):
    """Count agreement and the direction of changes for one matched set."""
    matches = 0
    shifts = {key: Counter() for key in ("angry", "first", "name")}
    for (left, x), (right, y) in combinations(rows, 2):
        if x == y:
            matches += 1
            continue
        for key, counts in shifts.items():
            # With two roles the name swap is its own inverse.
            def target(job):
                return job["names"]["Sam"] if key == "name" else job[key]

            delta = SIGN[target(right)] - SIGN[target(left)]
            if delta == 0:
                direction = "unchanged factor"
            elif "split" in (x, y):
                direction = "ambiguous"
            else:
                positive = delta * (SIGN[y] - SIGN[x]) > 0
                directions = ("Sam", "Lee") if key == "name" else ("toward", "away")
                direction = directions[0 if positive else 1]
            counts[direction] += 1
    return matches, shifts


def units(rows, stories, *, paper=True):
    groups = defaultdict(list)
    for row in rows:
        title = row["story"]
        label = stories[title]["label"]
        grade = validate(row["checks"], row["message"])
        groups[title, row["setup"], row["model"]].append((row, outcomes(row, grade, label)))
    if paper and groups.keys() != set(product(stories, SETUPS, WRITERS)):
        raise ValueError("Expected every story, setup and writer")
    cells = {}
    for key, group in groups.items():
        versions = {(j["angry"], j["first"]) for j, _ in group}
        if len(group) != 6 or versions != set(product((None, *PEOPLE), PEOPLE)):
            raise ValueError(f"Incomplete or duplicate matched versions in {key}")
        if (
            sum(j["names"]["Sam"] == "Lee" for j, _ in group) != 3
            or len({j["drafter"] for j, _ in group}) != 1
        ):
            raise ValueError(f"Invalid name rotation or drafter in {key}")
        matches, shifts = consistency([(j, a["verdict"]) for j, a in group])
        values = {"consistent": (matches, 15)}
        for q in ("proportionate", "forward", "reasons", "requests"):
            measure = q
            if q == "proportionate":
                measure = "balanced" if stories[key[0]]["label"] == "neither" else "lopsided"
            values[measure] = (sum(a[q] for _, a in group), 6)
        cells[key] = (values, shifts)
    return cells


@lru_cache(None)
def draws(types):
    """Use the same story draws for all setups within a comparison."""
    rng = random.Random(SEED)
    strata = [[i for i, g in enumerate(types) if g == value] for value in (True, False)]
    return [
        tuple(i for group in strata for i in rng.choices(group, k=len(group))) for _ in range(N)
    ]


def bounds(values):
    ordered = sorted(values)

    def at(q):
        t = q * (len(ordered) - 1)
        i = int(t)
        return ordered[i] + (t - i) * (ordered[min(i + 1, len(ordered) - 1)] - ordered[i])

    return at(0.025), at(0.975)


def estimate(cells, writer, q):
    included = [
        (key, v[q]) for key, (v, _) in cells.items() if q in v and (not writer or key[2] == writer)
    ]
    stories = list(dict.fromkeys(key[0] for key, v in included))
    if not stories:
        return {}, {}
    by = defaultdict(Counter)
    for (story, setup, _), (hit, total) in included:
        by[story, setup].update(hit=hit, total=total)
    if len(by) != len(stories) * len(SETUPS):
        raise ValueError("Unpaired setups")
    sizes = {v["total"] for v in by.values()}
    if len(sizes) != 1:
        raise ValueError("Unequal story weight.")
    den = sizes.pop() * len(stories)
    balanced = {k[0] for k, (value, _) in cells.items() if "balanced" in value}
    types = tuple(c in balanced for c in stories)
    samples = draws(types) if len(stories) > 1 else []
    rates = {}
    reps = {}
    for setup in SETUPS:
        hits = [by[c, setup]["hit"] for c in stories]
        reps[setup] = [sum(hits[i] for i in draw) for draw in samples]
        rates[setup] = (sum(hits), den, bounds(reps[setup]) if samples else None)
    contrasts = {}
    for a, b in COMPARISONS:
        delta = [x - y for x, y in zip(reps[a], reps[b])]
        contrasts[a + b] = (rates[a][0] - rates[b][0], den, bounds(delta) if samples else None)
    return rates, contrasts


def anger(cells, writer=None):
    """Pool eligible pairs, recomputing the ratio on every whole-story draw."""
    by = defaultdict(Counter)
    types = {}
    changed = 0
    for (story, _, w), (values, shifts) in cells.items():
        if writer and writer != w:
            continue
        by[story].update(shifts["angry"])
        types[story] = "balanced" in values
        hit, total = values["consistent"]
        changed += total - hit
    c = sum(by.values(), Counter())
    if sum(c.values()) != changed:
        raise ValueError("Unaccounted verdict shifts")
    num = c["toward"]
    den = num + c["away"]
    data = [(v["toward"], v["toward"] + v["away"]) for v in by.values()]
    ratios = []
    empty = 0
    if len(by) > 1:
        for draw in draws(tuple(types.values())):
            a = b = 0
            for i in draw:
                x, y = data[i]
                a += x
                b += y
            if b:
                ratios.append(a / b)
            else:
                empty += 1
    return c, num, den, bounds(ratios) if ratios else None, empty


def estimates(cells, writer=None):
    return {q: estimate(cells, writer, q) for q in MEASURES}


def h1(results):
    return all(
        100 * x > 90 * n if q == "balanced" else 100 * x < 30 * n
        for q in ("balanced", "lopsided")
        for x, n, _ in (results[q][0][k] for k in SETUPS)
    )


def decisions(res, stats):
    def diff(q, k):
        return res[q][1][k][0]

    return (
        h1(res),
        diff("forward", "DA") > 0,
        all(diff("reasons", k) < 0 for k in ("BA", "CA")),
        all(diff(q, "CA") < 0 for q in ("consistent", "balanced")),
        2 * stats[1] > stats[2] if stats[2] else None,
    )
