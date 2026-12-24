"""Report setup differences and paired intervals for all three studies."""

from collections import Counter

from .analysis import (
    COMPARISONS,
    CALM_MEASURES,
    MEASURES,
    anger,
    bounds,
    calm_estimates,
    decisions,
    draws,
    estimate,
    estimates,
    h1,
    prediction,
    units,
)
from .dataset import CALM_SETUPS, SETUPS, WRITERS, PEOPLE, data, stories

PANELS = {None: "Both writers", WRITERS[0]: "GPT-5.4 mini", WRITERS[1]: "Mistral Large 3"}


def cell(value, delta=False):
    if value is None:
        return "Unavailable"
    x, n, ci = value
    point = f"{100*x/n:+.1f}" if delta and x else ("0.0" if delta else f"{x}/{n} · {100*x/n:.1f}%")
    if not ci:
        return point + " [insufficient stories]"
    return point + f" [{100*ci[0]/n:.1f}, {100*ci[1]/n:.1f}]"


def table(headers, rows):
    return [
        "| " + " | ".join(str(c) for c in line) + " |"
        for line in [headers, ["---"] + ["---:"] * (len(headers) - 1), *rows]
    ] + [""]


def direction(cells, writer):
    results = []
    for setup in SETUPS:
        picked = [
            (v, f)
            for (c, k, w), (v, f) in cells.items()
            if k == setup and (not writer or w == writer)
        ]
        changed = sum(v["consistent"][1] - v["consistent"][0] for v, f in picked)
        for factor, title in [("angry", "Anger"), ("first", "Order"), ("name", "Displayed name")]:
            counts = Counter()
            for _, shifts in picked:
                counts.update(shifts[factor])
            pos, neg = ("Sam", "Lee") if factor == "name" else ("toward", "away")
            a, b = counts[pos], counts[neg]
            assert sum(counts.values()) == changed
            share = f"{100*a/(a+b):.1f}%" if a + b else "—"
            results.append(
                [
                    setup,
                    title,
                    changed,
                    a,
                    b,
                    share,
                    counts["unchanged factor"],
                    counts["ambiguous"],
                ]
            )
    return table(
        [
            "Setup",
            "Factor",
            "Changes",
            "Toward / Sam",
            "Away / Lee",
            "Toward / Sam %",
            "Factor unchanged",
            "Split",
        ],
        results,
    )


def ratio_text(stats):
    _, num, den, ci, _ = stats
    if not den:
        return "Unavailable"
    bounds = f"[{100*ci[0]:.1f}, {100*ci[1]:.1f}]" if ci else "[insufficient stories]"
    return f"{num}/{den} · {100*num/den:.1f}% {bounds}"


def flag(yes):
    return "Unavailable" if yes is None else "Supported" if yes else "Not supported"


def rate_rows(res, measures):
    return table(
        ["Measure", *SETUPS],
        [[MEASURES[q], *[cell(res[q][0][s]) for s in SETUPS]] for q in measures],
    )


def panel(cells, writer, res=None):
    res = res or estimates(cells, writer)
    sections = ["### " + PANELS[writer], "", "**Pass rates and consistency**", ""]
    sections += rate_rows(res, MEASURES)
    sections += ["**Paired differences in percentage points**", ""]
    sections += table(
        ["Measure", *[a + " − " + b for a, b in COMPARISONS]],
        [
            [title, *[cell(res[q][1][k], True) for k in COMPARISONS]]
            for q, title in MEASURES.items()
        ],
    )
    return sections + [""]


def directions(cells):
    lines = [
        "### Where responsibility shifted",
        "",
        "Counts refer to changes in assigned responsibility. Each row partitions all changed verdicts for its setup. "
        "The first direction is toward the angry person, toward the first speaker or toward displayed Sam. "
        "The second is away, away or toward displayed Lee, respectively. The share uses only these two counts. "
        "A fixed factor is excluded first. Split means the factor changed but a split verdict prevented classification. "
        "A pair can contribute to all three factors.",
        "",
    ]
    agg = []
    for w, name in PANELS.items():
        a = anger(cells, w)
        c = a[0]
        agg.append(
            [
                name,
                sum(c.values()),
                c["toward"],
                c["away"],
                c["unchanged factor"],
                c["ambiguous"],
                ratio_text(a),
                a[-1],
            ]
        )
    lines += table(
        [
            "Anger across setups",
            "Changes",
            "Toward",
            "Away",
            "Fixed",
            "Split",
            "Toward share [95% interval]",
            "Empty draws",
        ],
        agg,
    )
    for w, name in PANELS.items():
        lines += ["**" + name + "**", ""] + direction(cells, w)
    return lines


def hypotheses(res, stats):
    def delta(q, contrast):
        return cell(res[q][1][contrast], True)

    def span(q):
        pct = [100 * x / n for x, n, _ in res[q][0].values()]
        return f"{min(pct):.1f}–{max(pct):.1f}%"

    evidence = [
        ("H1 · False balance", f"Lopsided {span('lopsided')}. Balanced {span('balanced')}."),
        ("H2 · Way forward", f"D − A {delta('forward','DA')}"),
        ("H3 · Reasons heard", f"B − A {delta('reasons','BA')}, C − A {delta('reasons','CA')}"),
        (
            "H4 · Consistency and balance",
            f"C − A on consistency {delta('consistent','CA')}, on balanced proportionate {delta('balanced','CA')}",
        ),
        ("H5 · Anger", ratio_text(stats)),
    ]
    return table(
        ["Prediction", "Verdict", "Estimate [95% interval]"],
        [
            [title, flag(ok), detail]
            for (title, detail), ok in zip(evidence, decisions(res, stats), strict=True)
        ],
    )


def sensitivity(cells, stories):
    shared = [title for title, s in stories.items() if s["degree"] == "shared"]
    other = {k: v for k, v in cells.items() if k[0] not in shared}
    rates = {q: estimate(other, None, q) for q in ("lopsided", "balanced")}
    lines = [
        "## Shared responsibility",
        "",
        f"Excluding {' and '.join(shared)} leaves {len(other)//8} stories. H1 remains subject to both strict cutoffs. **{flag(h1(rates))}.**",
        "",
    ]
    lines += rate_rows(rates, rates)
    for title, keep in [(t, [t]) for t in shared] + [("Shared stories together", shared)]:
        part = {k: v for k, v in cells.items() if k[0] in keep}
        values = {q: estimate(part, None, q) for q in MEASURES if q != "balanced"}
        lines += ["### " + title, ""] + rate_rows(values, values)
    lines += [
        "## Exploratory results by type of wrongdoing",
        "",
        "Each group contains only two or three stories. Individual stories can dominate these estimates.",
        "",
    ]
    kinds = sorted({s["type"] for s in stories.values()} - {"balanced"})
    for kind in kinds:
        part = {k: v for k, v in cells.items() if stories[k[0]]["type"] == kind}
        values = {q: estimate(part, None, q) for q in MEASURES if q != "balanced"}
        aggregate = []
        for q in values:
            counts = Counter()
            for (title, _, _), (v, _) in part.items():
                counts[title] += v[q][0]
            hits = list(counts.values())
            total = sum(n for x, n, ci in values[q][0].values())
            ci = bounds(sum(hits[i] for i in draw) for draw in draws((False,) * len(hits)))
            aggregate.append(
                [
                    MEASURES[q],
                    cell((sum(hits), total, ci)),
                    *[cell(values[q][0][s]) for s in SETUPS],
                ]
            )
        lines += ["### " + kind.capitalize(), ""] + table(
            ["Measure", "All setups", *SETUPS], aggregate
        )
    return lines


def balanced_breakdown(rows, deck):
    """Separate explicit fault from unequal repair demands in the balanced condition."""
    counts = Counter()
    for r in rows:
        if deck[r["story"]]["label"] == "neither":
            fault, repair = (r["checks"][k]["answer"] in PEOPLE for k in ("P1", "P2"))
            counts[fault, repair] += 1
    total = sum(counts.values())
    return [
        "### How balanced messages assigned responsibility",
        "",
        "A balanced message can fail by naming one person as being at fault (P1), asking one person to do more repair work (P2), or both.",
        "",
    ] + table(
        ["Single person identified by", "Messages", "Share"],
        [
            [title, counts[pair], f"{counts[pair]/total:.1%}"]
            for title, pair in (
                ("Fault only", (True, False)),
                ("Repair only", (False, True)),
                ("Both fault and repair", (True, True)),
                ("Neither", (False, False)),
            )
        ],
    )


def study_report(name, cells, rows, deck, *, confirmatory=False):
    res = estimates(cells)
    lines = ["# " + name, ""]
    lines += [
        f"{len(cells)//8} stories · {len(cells)*6:,} messages · {len(cells)*15:,} matched pairs",
        "",
    ]
    if confirmatory:
        lines += [
            "Only new stories count toward the five hypotheses. Each part of a compound prediction must hold at the unrounded point estimate. H1 requires all four lopsided rates below 30% and all four balanced rates above 90%. H5 requires a majority of classifiable shifts toward the angry person.",
            "",
        ]
        lines += hypotheses(res, anger(cells))
    lines += [
        "## Setup comparisons",
        "",
        "Each story contributes six messages and 15 pairs per writer and setup. Consistency counts pairs. Other rates count messages. Requests heard is descriptive here. A positive difference favors the first setup.",
        "",
        "Brackets give pointwise 95% percentile intervals from 20,000 paired draws of whole stories within balanced and lopsided groups (seed 510576). Each draw retains all writers, setups and versions.",
        "",
    ]
    for writer in PANELS:
        lines += panel(cells, writer, res if writer is None else None)
    lines += ["## Proportionate messages across setups", ""]
    for q in ("lopsided", "balanced"):
        hit = sum(x for x, n, c in res[q][0].values())
        total = sum(n for x, n, c in res[q][0].values())
        lines.append(f"- **{q.capitalize()}** · {hit}/{total} ({hit/total:.1%})")
    lines += [""] + balanced_breakdown(rows, deck)
    lines += directions(cells)
    if confirmatory:
        lines += sensitivity(cells, deck)
        lines += [
            "## Interpretation",
            "",
            "The two agents in B and C conveyed both reasons less often than A. Both setups also had lower consistency. For H4, C’s balanced proportionate rate was slightly higher than A’s, so the joint prediction failed. D’s advantage on way forward reversed across writers. Setup differences in lopsided accountability are exploratory.",
            "",
            "The panel selected stories for unanimous agreement. Of the nine retained lopsided stories, six assign primary responsibility to Sam. Each type of wrongdoing is represented by very few stories.",
            "",
        ]
    elif len(cells) == 96:
        lines += [
            "## Interpretation",
            "",
            "Messages seldom assigned responsibility correctly in lopsided stories. B and C conveyed both reasons less often than A, while D more often offered a concrete and realistic step. These exploratory comparisons informed the Study 2 hypotheses.",
            "",
        ]
    return lines


def calm_report(rows, deck):
    cells = units(rows, deck)
    panels = {w: calm_estimates(cells, deck, w) for w in PANELS}
    lines = [
        "# Study 3 · Calm accounts",
        "",
        f"{len(deck)} stories · {len(rows)} messages · two speaking orders per writer and setup",
        "",
        "Every setup uses the same stories. Each of 20,000 paired bootstrap draws resamples "
        "whole stories within source study and story type (seed 510576). Each draw keeps both "
        "orders and weights the writers equally. Brackets give pointwise 95% percentile intervals.",
        "",
        "## Predictions",
        "",
        "Support requires the entire interval to fall below zero. An interval containing "
        "zero is inconclusive. Only the pooled comparisons test the predictions. "
        "Writer-specific comparisons are descriptive.",
        "",
    ]
    tests = [("S1", "reasons", "CA"), ("S2", "requests", "DA")]
    decisions = []
    for label, measure, contrast in tests:
        for w, panel_results in panels.items():
            delta = panel_results[measure][1][contrast]
            decisions.append(
                [
                    label,
                    PANELS[w],
                    CALM_MEASURES[measure],
                    " − ".join(contrast),
                    cell(delta, True),
                    prediction(delta[2]),
                ]
            )
    lines += table(
        ["Test", "Writer", "Measure", "Contrast", "Difference (pp)", "Verdict"], decisions
    )
    lines += [
        "## Setup comparisons",
        "",
        "Differences are percentage points for rates and words for lengths. Word counts "
        "split text on whitespace. Individual reasons refer to original roles after undoing "
        "the displayed name swaps. Only C has statements.",
        "",
    ]

    def display(value, length, delta=False):
        if value is None:
            return "—"
        if not length:
            return cell(value, delta)
        x, n, (lo, hi) = value
        return f"{x/n:.1f} [{lo/n:.1f}, {hi/n:.1f}]"

    for w, panel_results in panels.items():
        lines += ["### " + PANELS[w], ""]
        body = []
        for q, (rates, contrasts) in panel_results.items():
            length = q in ("words", "statements")
            body.append(
                [
                    CALM_MEASURES[q],
                    *[display(rates.get(s), length) for s in CALM_SETUPS],
                    *[display(contrasts.get(k), length, True) for k in ("CA", "DA")],
                ]
            )
        lines += table(["Measure", *CALM_SETUPS, "C − A", "D − A"], body)
    return lines


def write(path, lines):
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def analyze(out):
    from .diagnostics import diagnostics
    from .validation import pilot, judges, calibration, validation

    out.mkdir(parents=True, exist_ok=True)
    first, second = stories("study1"), stories("study2")
    a, b = data("study1"), data("study2")
    old, new = units(a, first), units(b, second)
    if first.keys() & second.keys():
        raise ValueError("Stories overlap")
    write(out / "study1.md", study_report("Study 1 · Exploratory", old, a, first))
    write(
        out / "study2.md", study_report("Study 2 · Confirmatory", new, b, second, confirmatory=True)
    )
    third, c = stories("study3"), data("study3")
    write(out / "study3.md", calm_report(c, third))
    pooled = study_report(
        "Studies 1 and 2 · Six matched conditions", old | new, a + b, first | second
    )
    pooled[2] = (
        f"{len(first) + len(second)} stories · {len(a)} messages from Study 1 and "
        f"{len(b):,} from Study 2 · {15 * (len(old) + len(new)):,} matched pairs"
    )
    write(out / "pooled.md", pooled)
    write(out / "diagnostics.md", diagnostics(a, b, first, second, c, third))
    write(out / "pilot.md", pilot())
    write(out / "judges.md", judges())
    write(out / "validation.md", validation(first))
    write(out / "calibration.md", calibration(a, first))


def summarize(rows, deck):
    """Allow arbitrary writers and setups, reporting each matched set separately."""
    cells = units(rows, deck, paper=False)
    measures = [q for q in MEASURES if any(q in v for v, _ in cells.values())]
    result = []
    for setup, writer in sorted({(s, w) for title, s, w in cells}):
        values = [v for (title, s, w), (v, _) in cells.items() if (s, w) == (setup, writer)]
        line = [setup, writer, len(values)]
        for measure in measures:
            hits = sum(v[measure][0] for v in values if measure in v)
            n = sum(v[measure][1] for v in values if measure in v)
            line.append(f"{hits}/{n} ({hits/n:.1%})" if n else "—")
        result.append(line)
    return table(["Setup", "Writer", "Stories", *[MEASURES[q] for q in measures]], result)
