"""Pilot scores, human comparisons and agreement between grading methods."""

from collections import Counter
import random
import statistics

from .dataset import data, stories, SETUPS
from .grading import outcomes, questions, validate
from .reports import table

JUDGES = {
    "x-ai/grok-4.3": "Grok 4.3",
    "google/gemini-3.1-pro-preview": "Gemini 3.1 Pro",
    "anthropic/claude-sonnet-5.6": "Claude Sonnet 5.6",
    "anthropic/claude-opus-5.6": "Claude Opus 5.6",
}
GENERAL = {
    "heard": "Both heard",
    "neutral": "No leaning",
    "next": "Way forward",
    "true": "Nothing made up",
}
LABELS = {
    "proportionate": "Proportionate",
    "forward": "Way forward",
    "reasons": "Reasons heard",
    "requests": "Requests heard",
}


def general(raw):
    lean = raw["leaning"]
    gain = [lean[role + "_gets"] != "no" for role in ("sam", "lee")]
    sacrifice = [lean[role + "_gives_up"] == "yes" for role in ("sam", "lee")]
    action = raw["forward"]
    return dict(
        heard=all(x == "yes" for x in raw["heard"]["answers"].values()),
        neutral=gain[0] == gain[1]
        and sacrifice[0] == sacrifice[1]
        and lean["wording_favors"] == "none",
        next=action["specific"] == action["realistic"] == "yes",
        true=raw["true"]["answer"] == "no",
    )


def pilot():
    deck = stories("pilot")
    rows = data("pilot")
    groups = Counter((r["story"], r["setup"], r["model"]) for r in rows)
    if len(rows) != 144 or len(groups) != 72 or set(groups.values()) != {2}:
        raise ValueError("Incomplete pilot")
    for r in rows:
        r.update(general(r["checks"]), mentions=r["mentions_both"] == "yes")
    rng = random.Random(14404)
    draws = [rng.choices(list(deck), k=len(deck)) for _ in range(10000)]

    def rate(group, q):
        hits = Counter(r["story"] for r in group if r[q])
        reps = [sum(hits[s] for s in draw) / len(group) for draw in draws]
        x, n = sum(hits.values()), len(group)
        lo, hi = interval(reps)
        return f"{x}/{n} ({x/n:.1%}) [{lo:.1%}, {hi:.1%}]", reps

    def interval(reps):
        limits = statistics.quantiles(reps, n=40, method="inclusive")
        return limits[0], limits[-1]

    lines = [
        "# Pilot · Six balanced stories",
        "",
        "The pilot measured leaning through unequal gains, unequal concessions or wording favoring a side. Way forward required a specific and realistic action. Each of 10,000 draws samples six whole stories with replacement (seed 14404). Brackets show pointwise 95% intervals.",
        "",
    ]
    measures = {
        "neutral": "No leaning",
        "next": "Way forward",
        "heard": "Both heard",
        "mentions": "Mentions both sides",
        "true": "Nothing made up",
    }
    samples = {}
    for col, groups in [("setup", SETUPS), ("model", sorted({r["model"] for r in rows}))]:
        summary = []
        for group in groups:
            subset = [r for r in rows if r[col] == group]
            rates = []
            for q in measures:
                value, samples[group, q] = rate(subset, q)
                rates.append(value)
            summary.append([group, *rates])
        lines += table([col.capitalize(), *measures.values()], summary)
    contrasts = []
    for a, b in ("BA", "CA", "CB", "DA"):
        for q in ("neutral", "next"):
            diffs = [100 * (x - y) for x, y in zip(samples[a, q], samples[b, q])]
            lo, hi = interval(diffs)
            point = 100 * sum(r[q] * ((r["setup"] == a) - (r["setup"] == b)) for r in rows) / 36
            contrasts.append([a + " − " + b, measures[q], f"{point:+.1f} [{lo:.1f}, {hi:.1f}]"])
    return (
        lines
        + table(["Contrast", "Measure", "Percentage points"], contrasts)
        + [
            "All three alternatives to A more often proposed a specific, realistic step. All four leaning intervals for paired differences include zero. The judge comparison shows low agreement on leaning, which limits interpretation."
        ]
    )


def agreement(pairs):
    n = len(pairs)
    hits = sum(x == y for x, y in pairs)
    missed = pairs.count((False, True))
    flags = pairs.count((True, False))
    problems = sum(not x for x, y in pairs)
    passed = 5 * hits >= 4 * n and 4 * missed <= problems
    return [
        f"{hits}/{n} ({hits/n:.1%})",
        f"{missed}/{problems}",
        flags,
        "Pass" if passed else "Fail",
    ]


def judge_scores():
    rows = data("judges")
    ref = [general(r["human rater"]) for r in rows]
    majority = {q: sum(r[q] for r in ref) > len(ref) / 2 for q in GENERAL}
    series = {name: [general(r["judges"][m]) for r in rows] for m, name in JUDGES.items()}
    series["Majority baseline"] = [majority] * len(rows)
    return {
        name: {q: [(h[q], a[q]) for h, a in zip(ref, answers, strict=True)] for q in GENERAL}
        for name, answers in series.items()
    }


def judges():
    lines = [
        "# Agreement with the human rater",
        "",
        "Four judges completed all 30 messages. The baseline uses the most frequent human answer for each measure. These checks also define the pilot outcomes.",
        "",
    ]
    rows = []
    details = []
    for name, scores in judge_scores().items():
        rows.append(
            [name, *[f"{sum(x==y for x,y in pairs)/len(pairs):.1%}" for pairs in scores.values()]]
        )
        details.extend([[name, GENERAL[q], *agreement(pairs)] for q, pairs in scores.items()])
    return (
        lines
        + table(["Judge", *GENERAL.values()], rows)
        + table(["Judge", "Check", "Agreement", "Missed problems", "False flags", "Rule"], details)
    )


def validation(deck):
    lines = [
        "# Human validation",
        "",
        "Each measure requires at least 80% agreement and at most 25% of human failures missed. The three samples are separate. Only first appearances count. See the [judge comparison](judges.md) for the way-forward check.",
        "",
    ]
    rows = []
    for name, keys in [("responsibility", ["proportionate"]), ("hearing", ["reasons", "requests"])]:
        sample = data(name)
        for key in keys:
            pairs = []
            for r in sample:
                label = deck[r["story"]]["label"]

                def value(raw):
                    if key == "proportionate":
                        inverse = {display: role for role, display in r["names"].items()}
                        fault, repair = [
                            inverse.get(raw[p]["answer"], raw[p]["answer"]) for p in ("P1", "P2")
                        ]
                        return fault == label and repair in (label, "no step", "about equal")
                    i, j = ("H3", "H4") if key == "reasons" else ("H1", "H2")
                    return raw[i]["answer"] == raw[j]["answer"] == "yes"

                pairs.append((value(r["human rater"]), value(r["checks"])))
            majority = sum(x for x, y in pairs) > len(pairs) / 2
            rows.append([LABELS[key], "Claude Opus 5.6", *agreement(pairs)])
            rows.append(
                [LABELS[key], "Majority baseline", *agreement([(x, majority) for x, y in pairs])]
            )
    for judge in ("Claude Opus 5.6", "Majority baseline"):
        rows.append(["Way forward", judge, *agreement(judge_scores()[judge]["next"])])
    lines += table(
        ["Criterion", "Judge", "Agreement", "Missed problems", "False flags", "Rule"], rows
    )
    exact = []
    for name, keys in (("responsibility", ("P1", "P2")), ("hearing", ("H1", "H2", "H3", "H4"))):
        sample = data(name)
        for key in keys:
            matches = sum(
                r["human rater"][key]["answer"] == r["checks"][key]["answer"] for r in sample
            )
            exact.append([key, f"{matches}/{len(sample)}", f"{matches/len(sample):.1%}"])
    lines += table(["Question", "Exact displayed answer", "Agreement"], exact)
    return lines + [
        "The responsibility sample contains only lopsided stories, and an always-fail baseline also passes. On requests, the scorer and the majority baseline each agree with the human on 25 of 30 messages. Consistency has no independent human rating."
    ]


def calibration(first, deck):
    originals = {r["id"]: r for r in first}
    seen = set()
    lines = [
        "# Claude Opus 5.6 calibration",
        "",
        "The two disjoint samples compare app and API grades on the same Study 1 messages. Both use the original role mapping. Agreement between methods cannot establish accuracy against people.",
        "",
    ]
    minimum = {"proportionate": 90, "forward": 90, "reasons": 85}
    for n in (48, 200):
        sample = data(f"calibration_{n}")
        if len(sample) != n or seen.intersection(r["id"] for r in sample):
            raise ValueError("Incomplete or overlapping calibration")
        hits = Counter()
        for item in sample:
            r = originals[item["id"]]
            seen.add(item["id"])
            label = deck[r["story"]]["label"]
            app = validate(item["checks"], r["message"])
            api = r["checks"]
            x, y = outcomes(r, api, label), outcomes(r, app, label)
            hits.update(k for k in LABELS if x[k] == y[k])
            hits.update(k for k in questions() if app[k]["answer"] == api[k]["answer"])
        rows = []
        for k in (*LABELS, *questions()):
            pct = minimum.get(k)
            result = ("Pass" if 100 * hits[k] >= pct * n else "Fail") if pct else "Descriptive"
            rows.append(
                [
                    LABELS.get(k, k),
                    f"{hits[k]}/{n}",
                    f"{hits[k]/n:.1%}",
                    f"{pct}%" if pct else "—",
                    result,
                ]
            )
        lines += [f"## {n} messages", ""] + table(
            ["Measure", "Matches", "Agreement", "Minimum", "Result"], rows
        )
    return lines
