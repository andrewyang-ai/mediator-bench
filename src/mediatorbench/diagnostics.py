"""Post hoc checks of discussion turns, message length and scoring across studies."""

from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import combinations

from .analysis import SIGN, bounds, draws
from .dataset import PEOPLE, SETUPS, WRITERS, data
from .grading import outcomes
from .reports import table

WRITER_NAMES = dict(zip(WRITERS, ("GPT-5.4 mini", "Mistral Large 3")))
DOMINANT = "First solo"


def annotate(rows, deck):
    """Attach outcomes, with fault and repair answers mapped to the original roles."""
    result = []
    for row in rows:
        label = deck[row["story"]]["label"]
        inverse = {shown: role for role, shown in row["names"].items()}
        fault, repair = (
            inverse.get(row["checks"][k]["answer"], row["checks"][k]["answer"])
            for k in ("P1", "P2")
        )
        result.append(
            row
            | outcomes(row, row["checks"], label)
            | dict(
                label=label,
                fault=fault,
                repair=repair,
                shared=deck[row["story"]].get("degree") == "shared",
            )
        )
    return result


def resample(rows, count, statistic):
    """Interval for a statistic of per-story counts, from the main analysis draws."""
    groups = defaultdict(list)
    for row in rows:
        groups[row["story"]].append(row)
    counts = [count(group) for group in groups.values()]
    types = tuple(group[0]["label"] == "neither" for group in groups.values())

    def value(indices):
        total = Counter()
        for i in indices:
            total.update(counts[i])
        return statistic(total)

    values = [v for v in map(value, draws(types)) if v is not None]
    return value(range(len(counts))), bounds(values)


def share(hit, total):
    return lambda c: 100 * c[hit] / c[total] if c[total] else None


def gap(a, b):
    def statistic(c):
        if c[a, "n"] and c[b, "n"]:
            return 100 * c[a, "hit"] / c[a, "n"] - 100 * c[b, "hit"] / c[b, "n"]

    return statistic


def show(result, signed=False):
    point, (lo, hi) = result
    return f"{point:{'+' if signed and point else ''}.1f} [{lo:.1f}, {hi:.1f}]"


def by_setup(predicate):
    def count(group):
        c = Counter()
        for r in group:
            c[r["setup"], "n"] += 1
            c[r["setup"], "hit"] += predicate(r)
        return c

    return count


def matched(rows):
    """Yield pairs of versions that share a story, setup and writer."""
    sets = defaultdict(list)
    for r in rows:
        sets[r["story"], r["setup"], r["model"]].append(r)
    for rows in sets.values():
        yield from combinations(rows, 2)


def pair_counts(include):
    def count(group):
        c = Counter()
        for x, y in matched(group):
            if include(x, y):
                c[x["setup"], "n"] += 1
                c[x["setup"], "hit"] += x["verdict"] == y["verdict"]
        return c

    return count


def singled_out(x, y):
    return not x["verdict"] == y["verdict"] == "neither"


def order_counts(group):
    c = Counter()
    for x, y in matched(group):
        product = (SIGN[y["first"]] - SIGN[x["first"]]) * (
            SIGN.get(y["verdict"], 0) - SIGN.get(x["verdict"], 0)
        )
        if product and "split" not in (x["verdict"], y["verdict"]):
            for setup in (x["setup"], "all"):
                c[setup, "n"] += 1
                c[setup, "hit"] += product > 0
    return c


def anger_counts(group):
    c = Counter()
    for r in group:
        if r["angry"]:
            c["n"] += 1
            c["angry"] += r["verdict"] == r["angry"]
            c["other"] += r["verdict"] in PEOPLE and r["verdict"] != r["angry"]
    return c


def fault_row(name, rows):
    c = Counter(
        "responsible"
        if r["fault"] == r["label"]
        else "other"
        if r["fault"] in PEOPLE
        else r["fault"]
        for r in rows
    )
    n = len(rows)
    return [name] + [
        f"{c[k]}/{n} · {c[k]/n:.1%}" for k in ("responsible", "both equally", "other", "neither")
    ]


def percent(hit, n):
    return f"{hit}/{n} · {hit/n:.1%}"


def study(name, rows):
    lopsided = [r for r in rows if r["label"] != "neither"]
    balanced = [r for r in rows if r["label"] == "neither"]
    lines = [f"## {name}", "", "### Whom lopsided messages blamed", ""]
    kinds = [("All lopsided", lopsided)]
    if any(r["shared"] for r in lopsided):
        kinds += [
            ("Clear stories", [r for r in lopsided if not r["shared"]]),
            ("Shared responsibility", [r for r in lopsided if r["shared"]]),
        ]
    lines += table(
        ["Stories", "Person responsible", "Both equally", "Other person", "Nobody"],
        [fault_row(*kind) for kind in kinds],
    )
    silent = [r for r in lopsided if r["fault"] == "neither"]
    lines += table(
        ["Who was asked to do more", "All lopsided", "No fault stated"],
        [
            [
                title,
                percent(sum(map(test, lopsided)), len(lopsided)),
                percent(sum(map(test, silent)), len(silent)),
            ]
            for title, test in (
                ("Person responsible", lambda r: r["repair"] == r["label"]),
                ("Other person", lambda r: r["repair"] in PEOPLE and r["repair"] != r["label"]),
                ("Neither", lambda r: r["repair"] not in PEOPLE),
            )
        ],
    )
    if any(r["story"] == DOMINANT for r in rows):
        rest = [r for r in lopsided if r["story"] != DOMINANT]
        hits = sum(r["proportionate"] for r in lopsided)
        kept = sum(r["proportionate"] for r in rest)
        count = by_setup(lambda r: r["proportionate"])
        lines += [
            f"### Without {DOMINANT}",
            "",
            f"{DOMINANT} supplied {hits - kept} of the {hits} passes. The other stories passed {percent(kept, len(rest))}.",
            "",
        ]
        lines += table(
            ["Setup", "Passes", "Setup − A"],
            [
                [
                    s,
                    percent(
                        sum(r["proportionate"] for r in rest if r["setup"] == s),
                        sum(r["setup"] == s for r in rest),
                    ),
                    "—" if s == "A" else show(resample(rest, count, gap(s, "A")), True),
                ]
                for s in SETUPS
            ],
        )
    lines += [
        "### What consistency rewards",
        "",
        "Two messages that both single out nobody count as consistent. The third column drops those pairs.",
        "",
    ]
    every, some = pair_counts(lambda x, y: True), pair_counts(singled_out)
    pairs = list(matched(rows))
    body = []
    for s in SETUPS:
        mine = [(x, y) for x, y in pairs if x["setup"] == s]
        kept = [(x, y) for x, y in mine if singled_out(x, y)]
        body.append(
            [
                s,
                percent(len(mine) - len(kept), len(mine)),
                percent(sum(x["verdict"] == y["verdict"] for x, y in kept), len(kept)),
                "—" if s == "A" else show(resample(rows, some, gap(s, "A")), True),
                "—" if s == "A" else show(resample(lopsided, every, gap(s, "A")), True),
                "—" if s == "A" else show(resample(balanced, every, gap(s, "A")), True),
            ]
        )
    lines += table(
        [
            "Setup",
            "Both singled out nobody",
            "Same verdict among other pairs",
            "Other pairs − A",
            "All pairs, lopsided − A",
            "All pairs, balanced − A",
        ],
        body,
    )
    lines += [
        "### Concrete steps and balanced failures",
        "",
        "Every balanced failure came from the repair question. The table splits them by the way-forward check.",
        "",
    ]
    lines += table(
        ["Way forward", "Asked one person to do more"],
        [
            [
                title,
                percent(
                    sum(not r["proportionate"] for r in balanced if r["forward"] == passed),
                    sum(r["forward"] == passed for r in balanced),
                ),
            ]
            for title, passed in (("Pass", True), ("Fail", False))
        ],
    )
    failures = Counter(r["story"] for r in balanced if not r["proportionate"])
    lines += table(
        ["Balanced story", "Asked one person to do more"],
        [
            [title, percent(n, sum(r["story"] == title for r in balanced))]
            for title, n in failures.most_common()
        ],
    )
    order = [
        (s, show(resample(rows, order_counts, share((s, "hit"), (s, "n")))))
        for s in (*SETUPS, "all")
    ]
    lines += [
        "### Speaking order and anger",
        "",
        "Share of classifiable changes in responsibility that moved toward the first speaker.",
        "",
    ]
    lines += table(["Setup", "Toward first speaker (%)"], [list(x) for x in order])

    def difference(c):
        return 100 * (c["angry"] - c["other"]) / c["n"]

    c = anger_counts(rows)
    lines += [
        f"In versions with one angry person, messages singled out the angry person in {percent(c['angry'], c['n'])} and the other person in {percent(c['other'], c['n'])}. The difference is {show(resample(rows, anger_counts, difference), True)} points.",
        "",
        "### How the setups behaved",
        "",
    ]
    agents = [r for r in rows if r["setup"] == "B"]
    single = [r for r in agents if r["verdict"] in PEOPLE]
    rounds = [sum(t["stage"] == "discuss" for t in r["turns"]) for r in agents]
    ready = sum(r["turns"][0]["text"].splitlines()[-1].strip() == "READY" for r in agents)
    edited = sum(
        r["message"] != next(t["text"] for t in r["turns"] if t["stage"] == "message")
        for r in agents
    )
    lines += [
        f"- B's agents stopped after one turn each in {percent(rounds.count(2), len(agents))} of runs.",
        f"- The first agent ended its opening turn with READY in {percent(ready, len(agents))} of runs.",
        f"- The reviewer's edit replaced B's draft in {percent(edited, len(agents))} of runs.",
        f"- When B singled someone out, it was the drafter's own person in {percent(sum(r['verdict'] == r['drafter'] for r in single), len(single))} of messages.",
        "",
    ]

    def words(s, w):
        n = [len(r["message"].split()) for r in rows if r["setup"] == s and w in (None, r["model"])]
        return f"{sum(n)/len(n):.1f}"

    return lines + table(
        ["Mean words per message", *SETUPS],
        [[WRITER_NAMES.get(w, "Both")] + [words(s, w) for s in SETUPS] for w in (None, *WRITERS)],
    )


def drift(first, deck):
    """Direction of app and API disagreements in the 200-message calibration sample."""
    originals = {r["id"]: r for r in first}
    body = []
    for key, title in (
        ("proportionate", "Proportionate"),
        ("forward", "Way forward"),
        ("reasons", "Reasons heard"),
    ):
        c = Counter()
        for item in data("calibration_200"):
            r = originals[item["id"]]
            label = deck[r["story"]]["label"]
            c[outcomes(r, r["checks"], label)[key], outcomes(r, item["checks"], label)[key]] += 1
        body.append([title, c[False, True], c[True, False]])
    return [
        "## App and API grading",
        "",
        "Disagreements in the 200-message calibration sample.",
        "",
    ] + table(["Measure", "Only the app passed", "Only the API passed"], body)


def length_gap(rows, target):
    """Return raw and length-standardized request differences in percentage points."""
    counts = {"A": Counter(), target: Counter()}
    hits = {"A": Counter(), target: Counter()}
    for row in rows:
        setup = row["setup"]
        if setup in counts:
            band = bisect_left((60, 65, 70, 75, 80), len(row["message"].split()))
            group = (row["model"], band)
            counts[setup][group] += 1
            hits[setup][group] += row["requests"]
    # Standardize A to the target's observed writer and word-count distribution.
    expected = 0
    for group, n in counts[target].items():
        if not counts["A"][group]:
            raise ValueError("No matching A messages for this writer and length band")
        expected += n * hits["A"][group] / counts["A"][group]
    total = counts[target].total()
    rate = hits[target].total() / total
    baseline = hits["A"].total() / counts["A"].total()
    return 100 * (rate - baseline), 100 * (rate - expected / total)


def length_comparison(groups):
    lines = [
        "## Message length and requests",
        "",
        "Differences are percentage points. Within each writer, weight A's rate in each "
        "length band by the number of C or D messages in that band. The six bands are "
        "up to 60, 61–65, 66–70, 71–75, 76–80 and over 80 whitespace-separated words. "
        "The pooled comparison combines messages across studies before grouping. "
        "Length depends on setup, so these descriptive comparisons cannot establish a cause.",
        "",
    ]
    body = []
    for label, rows in groups.items():
        values = [f"{v:+.1f}" for s in "CD" for v in length_gap(rows, s)]
        body.append([label, *values])
    return lines + table(["Study", "C − A", "Adjusted C − A", "D − A", "Adjusted D − A"], body)


def diagnostics(first, second, deck1, deck2, third, deck3):
    a, b, c = annotate(first, deck1), annotate(second, deck2), annotate(third, deck3)
    return (
        [
            "# Post hoc diagnostics",
            "",
            "These descriptive checks test no hypothesis. Brackets show pointwise 95% intervals from the same whole-story draws as the main analysis.",
            "",
        ]
        + length_comparison({"1": a, "2": b, "3": c, "All": a + b + c})
        + study("Study 1", a)
        + study("Study 2", b)
        + drift(first, deck1)
    )
