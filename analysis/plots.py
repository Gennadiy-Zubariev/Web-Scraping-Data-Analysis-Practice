from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def save_bar_chart(counts: pd.Series, title: str, path: Path) -> None:
    counts = counts[counts > 0].sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(14, 6))
    ax.bar(counts.index, counts.values)
    ax.set_title(title)
    ax.set_ylabel("Vacancies")
    ax.tick_params(axis="x", rotation=90)
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)

    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def save_history_chart(
    history: pd.DataFrame, path: Path, top: int = 8
) -> None:
    latest = history.iloc[-1].sort_values(ascending=False)
    top_technologies = latest.index[:top]

    fig, ax = plt.subplots(figsize=(12, 6))
    for technology in top_technologies:
        ax.plot(
            history.index,
            history[technology],
            marker="o",
            label=technology,
        )

    ax.set_title(f"Top {top} technologies over time")
    ax.set_ylabel("% of vacancies")
    ax.legend(loc="center left", bbox_to_anchor=(1, 0.5))
    ax.grid(alpha=0.3)

    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
