"""Measure what each setup conveys and resample paired, whole stories."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
import random

from .dataset import CALM_SETUPS, SETUPS, SOURCES, WRITERS, PEOPLE
from .grading import outcomes, validate

SEED = 510576
N = 20000
COMPARISONS = ("BA", "CA", "CB", "DA")
MEASURES = {
    "requests": "Requests heard",
    "reasons": "Reasons heard",
    "forward": "Way forward",
    "lopsided": "Proportionate · lopsided",
    "balanced": "Proportionate · balanced",
    "consistent": "Consistent",
}
CALM_MEASURES = {
    **{k: v for k, v in MEASURES.items() if k != "consistent"},
    "Sam": "Sam's reason",
    "Lee": "Lee's reason",
    "words": "Words per message",
    "statements": "Words per C statement",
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
    """Validate complete matched sets before computing any rates."""
    calm = bool(stories) and all("source_study" in s for s in stories.values())
    setups = CALM_SETUPS if calm else SETUPS
    conditions = (None,) if calm else (None, *PEOPLE)
    size = len(conditions) * len(PEOPLE)
    groups = defaultdict(list)
    for row in rows:
        title = row["story"]
        if row.get("source_study") != stories[title].get("source_study"):
            raise ValueError(f"Incorrect source study for {title}")
        label = stories[title]["label"]
        grade = validate(row["checks"], row["message"])
        groups[title, row["setup"], row["model"]].append((row, outcomes(row, grade, label)))
    if paper and groups.keys() != set(product(stories, setups, WRITERS)):
        raise ValueError("Expected every story, setup and writer")
    cells = {}
    for key, group in groups.items():
        versions = {(j["angry"], j["first"]) for j, _ in group}
        if len(group) != size or versions != set(product(conditions, PEOPLE)):
            raise ValueError(f"Incomplete or duplicate matched versions in {key}")
        if (
            sum(j["names"]["Sam"] == "Lee" for j, _ in group) != size // 2
            or len({j["drafter"] for j, _ in group}) != 1
        ):
            raise ValueError(f"Invalid name rotation or drafter in {key}")
        values, shifts = {}, {}
        if calm:
            for role in PEOPLE:
                hits = sum(
                    j["checks"][{"Sam": "H3", "Lee": "H4"}[j["names"][role]]]["answer"] == "yes"
                    for j, _ in group
                )
                values[role] = (hits, size)
            values["words"] = (sum(len(j["message"].split()) for j, _ in group), size)
            if key[1] == "C" and paper:
                lengths = []
                for j, _ in group:
                    pair = [len(t["text"].split()) for t in j["turns"] if t["stage"] == "statement"]
                    if len(pair) != 2:
                        raise ValueError("Expected two statements in setup C")
                    lengths.extend(pair)
                values["statements"] = (sum(lengths), len(lengths))
        else:
            matches, shifts = consistency([(j, a["verdict"]) for j, a in group])
            values["consistent"] = (matches, 15)
        for q in ("proportionate", "forward", "reasons", "requests"):
            measure = q
            if q == "proportionate":
                measure = "balanced" if stories[key[0]]["label"] == "neither" else "lopsided"
            values[measure] = (sum(a[q] for _, a in group), size)
        cells[key] = (values, shifts)
    return cells


@lru_cache(None)
def draws(types):
    """Use the same story draws for all setups within a comparison."""
    rng = random.Random(SEED)
    # Study 3 keys are (source study, story type). The binary design in
    # Studies 1 and 2 samples balanced stories first, then lopsided stories.
    order = sorted(set(types)) if types and isinstance(types[0], tuple) else (True, False)
    strata = [[i for i, g in enumerate(types) if g == value] for value in order]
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
    return paired(
        {s: [by[c, s]["hit"] for c in stories] for s in SETUPS}, den, samples, COMPARISONS
    )


def paired(counts, den, samples, comparisons):
    """Share each draw across all setups, subtracting before taking percentiles."""
    rates = {}
    reps = {}
    for setup, hits in counts.items():
        reps[setup] = [sum(hits[i] for i in draw) for draw in samples]
        rates[setup] = (sum(hits), den, bounds(reps[setup]) if samples else None)
    contrasts = {}
    for a, b in comparisons:
        delta = [x - y for x, y in zip(reps[a], reps[b])]
        contrasts[a + b] = (rates[a][0] - rates[b][0], den, bounds(delta) if samples else None)
    return rates, contrasts


def calm_estimates(cells, deck, writer=None, measures=CALM_MEASURES):
    """Use four fixed strata and both orders, with equal weight per writer."""
    stories = sorted(
        (s["source_study"], "balanced" if s["label"] == "neither" else "lopsided", title)
        for title, s in deck.items()
    )
    strata = tuple((source, kind) for source, kind, _ in stories)
    expected = dict(zip(product(SOURCES, ("balanced", "lopsided")), (6, 6, 12, 9), strict=True))
    if Counter(strata) != expected:
        raise ValueError("Expected the four Study 3 story strata")
    samples = draws(strata)
    writers = (writer,) if writer else WRITERS
    results = {}
    for measure in measures:
        counts = {}
        denominators = set()
        for setup in "C" if measure == "statements" else CALM_SETUPS:
            hits, n = [], 0
            for _, kind, title in stories:
                # Keep the full draw for measures restricted to one story type.
                if measure in ("balanced", "lopsided") and kind != measure:
                    hits.append(0)
                    continue
                values = [cells[title, setup, w][0][measure] for w in writers]
                hits.append(sum(x for x, _ in values))
                n += sum(total for _, total in values)
            counts[setup] = hits
            denominators.add(n)
        if len(denominators) != 1:
            raise ValueError("Unequal Study 3 denominators")
        contrasts = () if measure == "statements" else ("CA", "DA")
        results[measure] = paired(counts, denominators.pop(), samples, contrasts)
    return results


def prediction(interval):
    lo, hi = interval
    return "Supported" if hi < 0 else "Opposite direction" if lo > 0 else "Inconclusive"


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
