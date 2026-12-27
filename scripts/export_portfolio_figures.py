from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import PercentFormatter


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "testA"
OUTPUT_DIR = ROOT / "docs" / "images"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

BACKGROUND = "#FAF9F6"
TEXT = "#202D29"
MUTED = "#63726B"
GREEN = "#31756B"
GRID = "#DDE3DF"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "figure.facecolor": BACKGROUND,
    "axes.facecolor": BACKGROUND,
    "axes.labelcolor": TEXT,
    "axes.titlecolor": TEXT,
    "xtick.color": MUTED,
    "ytick.color": TEXT,
    "text.color": TEXT,
})


def style_axis(ax):
    """Apply consistent styling to research figures."""
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.grid(axis="x", color=GRID, alpha=0.7)
    ax.set_axisbelow(True)
    ax.tick_params(axis="both", length=0)


def save_figure(fig, filename):
    """Export a publication-friendly PNG."""
    fig.tight_layout(pad=2)
    path = OUTPUT_DIR / filename
    fig.savefig(path, dpi=220, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {path.name}")


def plot_response_accuracy():
    """Visualize correct responses by chart type."""

    labels = {
        "treemap": "Treemap",
        "histogram": "Histogram",
        "100stacked": "100% Stacked Bar",
        "map": "Map",
        "pie": "Pie Chart",
        "bubble": "Bubble Chart",
        "stackedbar": "Stacked Bar",
        "line": "Line Chart",
        "bar": "Bar Chart",
        "area": "Area Chart",
        "stackedarea": "Stacked Area",
        "scatter": "Scatter Plot",
    }

    df = pd.read_csv(DATA_DIR / "answers.csv")

    df["Correct"] = pd.to_numeric(
        df["Correct"], errors="coerce"
    )

    df = df[
        df["Correct"].isin([0, 1])
        & df["Question"].isin(labels)
    ]

    summary = (
        df.groupby("Question")["Correct"]
        .agg(["sum", "count"])
        .rename(columns={"sum": "correct", "count": "n"})
    )

    summary["accuracy"] = (
        summary["correct"] / summary["n"] * 100
    )

    summary = summary.sort_values(
        "accuracy", ascending=False
    )

    fig, ax = plt.subplots(figsize=(11, 7))

    y = np.arange(len(summary))

    ax.barh(
        y,
        [100] * len(summary),
        color="#E5EAE6",
        height=0.55,
    )

    ax.barh(
        y,
        summary["accuracy"],
        color=GREEN,
        height=0.55,
    )

    ax.set_yticks(
        y, [labels[q] for q in summary.index]
    )

    for i, (_, row) in enumerate(summary.iterrows()):
        ax.text(
            row["accuracy"] + 2,
            i,
            f'{int(row["correct"])}/{int(row["n"])}',
            va="center",
            fontsize=10,
            color=MUTED,
        )

    ax.invert_yaxis()
    ax.set_xlim(0, 115)
    ax.set_xticks(np.arange(0, 101, 20))
    ax.xaxis.set_major_formatter(PercentFormatter(100))
    ax.set_xlabel("Correct responses")

    ax.set_title(
        "Visualization comprehension",
        loc="left",
        fontsize=20,
        fontweight="bold",
        pad=24,
    )

    style_axis(ax)
    save_figure(fig, "response_accuracy.png")


def plot_workload():
    """Visualize aggregated participant feedback."""

    df = pd.read_csv(DATA_DIR / "feedback.csv")

    dimensions = {
        "OverallDifficulty": "Overall difficulty",
        "MentalWorkload": "Mental workload",
        "StressLevel": "Stress level",
        "TimePressure": "Time pressure",
        "PhysicalDemand": "Physical demand",
    }

    colors = [
        "#2B6157",
        "#82A99A",
        "#DDD9C9",
        "#DE9A69",
        "#B65D4D",
    ]

    distributions = []

    for column in dimensions:
        values = pd.to_numeric(
            df[column], errors="coerce"
        )
        values = values[values.isin(range(1, 6))]

        distribution = (
            values.value_counts(normalize=True)
            .reindex(range(1, 6), fill_value=0)
            * 100
        )

        distributions.append(distribution)

    data = np.array(distributions)

    fig, ax = plt.subplots(figsize=(11, 5.5))
    left = np.zeros(len(dimensions))

    for i, color in enumerate(colors):
        ax.barh(
            list(dimensions.values()),
            data[:, i],
            left=left,
            color=color,
            height=0.55,
            label=str(i + 1),
        )
        left += data[:, i]

    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.xaxis.set_major_formatter(PercentFormatter(100))
    ax.set_xlabel("Share of valid responses")

    ax.set_title(
        "Self-reported workload",
        loc="left",
        fontsize=20,
        fontweight="bold",
        pad=24,
    )

    ax.legend(
        title="Rating (1–5)",
        loc="upper center",
        bbox_to_anchor=(0.5, -0.18),
        ncol=5,
        frameon=False,
    )

    style_axis(ax)
    save_figure(fig, "cognitive_workload.png")


def main():
    plot_response_accuracy()
    plot_workload()
    print("Portfolio figures generated successfully.")


if __name__ == "__main__":
    main()