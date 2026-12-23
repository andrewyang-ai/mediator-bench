"""Render the four paper plots directly from message and validation records."""

from .analysis import estimate, units
from .dataset import WRITERS, data, stories
from .validation import GENERAL, judge_scores

DPI = 400
BLUE = "#1f5fa8"
LABELS = ["A\nOne AI", "B\nTwo agents", "C\nTwo agents\n+ judge", "D\nOne AI,\nboth sides"]
STYLES = [("Study 1 (12 stories)", "#8c8c8c", "s"), ("Study 2 (21 new stories)", BLUE, "o")]


def canvas(width, height):
    from matplotlib.figure import Figure
    from matplotlib.backends.backend_agg import FigureCanvasAgg

    fig = Figure(figsize=(width / DPI, height / DPI), dpi=DPI)
    FigureCanvasAgg(fig)
    return fig


def axes(fig, left, top, width, height, grid="y"):
    w, h = fig.get_size_inches() * DPI
    ax = fig.add_axes([left / w, 1 - (top + height) / h, width / w, height / h])
    ax.spines[["top", "right"]].set_visible(False)
    for side in ("bottom", "left"):
        ax.spines[side].set_linewidth(0.6)
    ax.tick_params(labelsize=7, width=0.6, length=3, pad=3.5)
    ax.set_axisbelow(True)
    ax.grid(axis=grid, color="#e6e6e6", linewidth=0.6)
    return ax


def series(ax, rates, styles, ylabel, limits):
    ax.set_xticks(range(4), LABELS, linespacing=1.28)
    ax.tick_params(axis="x", pad=4.2)
    ax.set_ylim(*limits)
    ax.set_yticks(range(max(0, limits[0]), 101, 25))
    ax.set_ylabel(ylabel, fontsize=9)
    for shift, points, (label, color, marker) in zip((-0.12, 0.12), rates, styles, strict=True):
        # The paper plots the same one-decimal percentages as the tables.
        y, lo, hi = zip(
            *[
                (round(100 * x / n, 1), round(100 * ci[0] / n, 1), round(100 * ci[1] / n, 1))
                for x, n, ci in points.values()
            ]
        )
        ax.errorbar(
            [x + shift for x in range(4)],
            y,
            yerr=[[a - b for a, b in zip(y, lo)], [a - b for a, b in zip(hi, y)]],
            fmt=marker,
            ms=5,
            markerfacecolor=color if marker == "o" else "white",
            color=color,
            markeredgewidth=1,
            elinewidth=1,
            capsize=2.5,
            label=label,
        )
    ax.set_xlim(-0.282, 3.282)


def legend(fig, ax, y):
    handles, labels = ax.get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="center",
        bbox_to_anchor=(0.5, y),
        ncol=2,
        frameon=False,
        fontsize=8,
        handletextpad=0.8,
        columnspacing=2,
    )


def comparison(cohorts, panels, height):
    fig = canvas(2446, height)
    for index, (metric, title, ylabel) in enumerate(panels):
        ax = axes(fig, 222.6 + 1200 * index, height - 1010, 958.8, 686.2)
        ax.set_title(title, loc="left", fontsize=9, pad=6)
        rates = [estimate(cells, None, metric)[0] for cells in cohorts]
        series(ax, rates, STYLES, ylabel, (50, 100) if metric == "consistent" else (-3, 105))
    legend(fig, ax, 63 / height)
    return fig


def writers(cells):
    fig = canvas(1726, 1102)
    ax = axes(fig, 222.7, 75.9, 1464, 701.9)
    rates = [estimate(cells, w, "forward")[0] for w in WRITERS]
    series(
        ax,
        rates,
        [("GPT-5.4 mini", "#b5651d", "o"), ("Mistral Large 3", "#5b3a8e", "D")],
        "Specific, realistic next step (%)",
        (0, 100),
    )
    legend(fig, ax, 63 / 1102)
    return fig


def judges():
    fig = canvas(2441, 1086)
    ax = axes(fig, 413, 39, 904.5, 860, grid="x")
    ax.set_xlim(50, 100)
    ax.set_xticks(range(50, 101, 10))
    ax.set_ylim(3.6, -0.7)
    ax.set_yticks(range(4), GENERAL.values())
    ax.set_xlabel("Agreement with the human rater, 30 fresh messages (%)", fontsize=9)
    ax.axvline(80, ls="--", color="#ccc", lw=0.8)
    ax.text(80.7, -0.4, "pass line (80%)", color="#666666", fontsize=7)
    colors = ["#7a7a7a", "#2e8b57", "#c47a2c", BLUE, "black"]
    for (name, scores), color, marker, offset in zip(
        judge_scores().items(), colors, "vs^o|", [-0.24, -0.12, 0, 0.12, 0.28], strict=True
    ):
        points = [
            round(100 * sum(x == y for x, y in pairs) / len(pairs), 1) for pairs in scores.values()
        ]
        baseline = marker == "|"
        ax.plot(
            points,
            [y + offset for y in range(4)],
            ls="none",
            marker=marker,
            color=color,
            ms=8 if baseline else 5,
            mew=1.5 if baseline else 1,
            label="Always give the most common answer" if baseline else name,
        )
    ax.legend(
        loc="center left",
        bbox_to_anchor=(1.067, 0.415),
        frameon=False,
        fontsize=8,
        labelspacing=0.54,
    )
    return fig


def render(out):
    out.mkdir(exist_ok=True, parents=True)
    cohorts = [units(data(s), stories(s)) for s in ("study1", "study2")]
    figures = {
        "fig1_accountability": comparison(
            cohorts,
            [
                ("lopsided", "(a) Lopsided stories", "Named who was in the wrong (%)"),
                ("balanced", "(b) Balanced stories", "Singled out neither person (%)"),
            ],
            1128,
        ),
        "fig2_agents": comparison(
            cohorts,
            [
                ("reasons", "(a) Both people's reasons", "Conveyed both reasons (%)"),
                ("consistent", "(b) Consistency", "Same verdict across versions (%)"),
            ],
            1123,
        ),
        "fig3_writers": writers(cohorts[1]),
        "fig4_judges": judges(),
    }
    for name, fig in figures.items():
        fig.savefig(out / (name + ".png"), dpi=DPI, metadata={"Software": "MediatorBench"})
