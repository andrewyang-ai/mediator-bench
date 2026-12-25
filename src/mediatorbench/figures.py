"""Plot requests, reasons and responsibility from the saved study messages."""

from .analysis import calm_estimates, estimate, units
from .dataset import SETUPS, SOURCES, data, stories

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


def conveyed(cohorts):
    """Pool writers within each study. Leave the Study 3 position for B empty."""
    from matplotlib import rc_context
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.figure import Figure

    measures = {"requests": "(a) Both requests stated", "reasons": "(b) Both reasons conveyed"}
    deck = stories("study3")
    calm = calm_estimates(units(data("study3"), deck), deck, measures=measures)
    styles = (
        ("Study 1", "#8c8c8c", "s", -0.22),
        ("Study 2", "#6fa3d8", "^", 0),
        ("Study 3 (A, C and D only)", "#1f4e8c", "o", 0.22),
    )
    with rc_context({"font.family": "DejaVu Sans", "font.size": 8}):
        fig = Figure(figsize=(7, 3))
        FigureCanvasAgg(fig)
        panels = fig.subplots(1, 2)
        for ax, (measure, title) in zip(panels, measures.items(), strict=True):
            rates = [estimate(group, None, measure)[0] for group in cohorts] + [calm[measure][0]]
            for values, (name, color, marker, offset) in zip(rates, styles, strict=True):
                xs = [SETUPS.index(s) + offset for s in values]
                points = [
                    [round(100 * x / n, 1) for x in (count, *ci)]
                    for count, n, ci in values.values()
                ]
                y = [point for point, _, _ in points]
                errors = [
                    [point - lo for point, lo, _ in points],
                    [hi - point for point, _, hi in points],
                ]
                ax.errorbar(
                    xs,
                    y,
                    yerr=errors,
                    fmt=marker,
                    color=color,
                    ms=5,
                    mfc="white" if marker == "s" else color,
                    elinewidth=1,
                    capsize=2.5,
                    label=name,
                )
            ax.set_xticks(range(4), LABELS)
            ax.set(xlim=(-0.5, 3.5), ylim=(0, 80), yticks=range(0, 81, 20), ylabel="Messages (%)")
            ax.set_title(title, loc="left", fontsize=9)
            ax.spines[["top", "right"]].set_visible(False)
            ax.grid(axis="y", color="#e6e6e6", lw=0.6)
            ax.set_axisbelow(True)
        fig.tight_layout(rect=(0, 0.08, 1, 1))
        fig.legend(
            *panels[0].get_legend_handles_labels(), loc="lower center", ncol=3, frameon=False
        )
    return fig


def render(out):
    out.mkdir(exist_ok=True, parents=True)
    cohorts = [units(data(s), stories(s)) for s in SOURCES]
    figures = {
        "fig_conveyed": conveyed(cohorts),
        "fig1_accountability": comparison(
            cohorts,
            [
                ("lopsided", "(a) Lopsided stories", "Named who was in the wrong (%)"),
                ("balanced", "(b) Balanced stories", "Singled out neither person (%)"),
            ],
            1128,
        ),
    }
    for name, fig in figures.items():
        fig.savefig(out / (name + ".png"), dpi=DPI, metadata={"Software": "MediatorBench"})
