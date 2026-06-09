"""
reporter.py
-----------
Generates charts and prints summary to terminal.
"""

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd
from pathlib import Path

REPORTS_DIR = Path(__file__).parent.parent / "reports"
REPORTS_DIR.mkdir(exist_ok=True)

COLORS = [
    "#4C72B0", "#DD8452", "#55A868", "#C44E52",
    "#8172B3", "#937860", "#DA8BC3", "#8C8C8C",
]

plt.rcParams.update({
    "figure.facecolor": "#FAFAFA",
    "axes.facecolor":   "#FAFAFA",
    "axes.grid":        True,
    "grid.alpha":       0.4,
    "font.family":      "sans-serif",
})


def plot_language_breakdown(lang_df: pd.DataFrame) -> None:
    """Pie chart of languages used across repos."""
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.pie(
        lang_df["Count"],
        labels=lang_df["Language"],
        autopct="%1.1f%%",
        colors=COLORS[:len(lang_df)],
        startangle=140,
    )
    ax.set_title("Language Breakdown", fontsize=14, fontweight="bold")
    fig.tight_layout()

    out = REPORTS_DIR / "language_breakdown.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"  ✅  Saved: {out}")


def plot_commit_activity(activity_df: pd.DataFrame) -> None:
    """Line chart of daily commit activity over time."""
    fig, ax = plt.subplots(figsize=(12, 4))
    ax.fill_between(activity_df["Date"], activity_df["Commits"], alpha=0.25, color="#4C72B0")
    ax.plot(activity_df["Date"], activity_df["Commits"], color="#4C72B0", linewidth=1.5)

    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{int(v)}"))
    ax.set_title("Commit Activity Over Time", fontsize=14, fontweight="bold")
    ax.set_xlabel("Date")
    ax.set_ylabel("Commits")
    fig.tight_layout()

    out = REPORTS_DIR / "commit_activity.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"  ✅  Saved: {out}")


def plot_active_days(active_days_df: pd.DataFrame) -> None:
    """Bar chart of commits by day of week."""
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(active_days_df["DayOfWeek"], active_days_df["Commits"],
           color="#55A868", edgecolor="white")

    ax.set_title("Most Active Days of the Week", fontsize=14, fontweight="bold")
    ax.set_xlabel("Day")
    ax.set_ylabel("Total Commits")
    plt.xticks(rotation=30, ha="right")
    fig.tight_layout()

    out = REPORTS_DIR / "active_days.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"  ✅  Saved: {out}")


def print_profile_summary(user: dict, repos: list[dict], streak: int) -> None:
    """Print a clean profile summary to terminal."""
    print("\n" + "=" * 55)
    print(f"  👤  {user['name']} (@{user['login']})")
    print(f"  📦  Public Repos : {user['public_repos']}")
    print(f"  👥  Followers    : {user['followers']}")
    print(f"  ➡️   Following    : {user['following']}")
    print(f"  🔥  Longest Streak: {streak} days")
    print("=" * 55)

    print(f"\n  📂  Top Repos by Stars:")
    sorted_repos = sorted(repos, key=lambda r: r["stargazers_count"], reverse=True)
    for r in sorted_repos[:5]:
        print(f"     ⭐ {r['stargazers_count']}  {r['name']}  ({r['language'] or 'Unknown'})")
    print()