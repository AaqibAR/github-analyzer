"""
analytics.py
------------
Processes raw GitHub data into useful insights.
"""

import pandas as pd
from collections import Counter
from datetime import datetime, timezone


def get_repo_stats(repos: list[dict]) -> pd.DataFrame:
    """
    Build a DataFrame of repo stats sorted by stars.

    Args:
        repos: Raw repo list from client.get_repos()

    Returns:
        DataFrame with name, stars, forks, language, updated_at
    """
    data = []
    for r in repos:
        data.append({
            "name":       r["name"],
            "stars":      r["stargazers_count"],
            "forks":      r["forks_count"],
            "language":   r["language"] or "Unknown",
            "updated_at": r["updated_at"][:10],
        })
    df = pd.DataFrame(data)
    return df.sort_values("stars", ascending=False).reset_index(drop=True)


def get_language_breakdown(repos: list[dict]) -> pd.DataFrame:
    """
    Count how many repos use each language.

    Args:
        repos: Raw repo list from client.get_repos()

    Returns:
        DataFrame with Language and Count columns
    """
    languages = [r["language"] or "Unknown" for r in repos]
    counts    = Counter(languages)
    df = pd.DataFrame(counts.items(), columns=["Language", "Count"])
    return df.sort_values("Count", ascending=False).reset_index(drop=True)


def get_commit_activity(all_commits: list[dict]) -> pd.DataFrame:
    """
    Build a daily commit activity DataFrame.

    Args:
        all_commits: Flat list of commit dicts from client.get_commits()

    Returns:
        DataFrame with Date and Commits columns
    """
    dates = []
    for commit in all_commits:
        date_str = commit["commit"]["author"]["date"]
        date     = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        dates.append(date.strftime("%Y-%m-%d"))

    counts = Counter(dates)
    df = pd.DataFrame(counts.items(), columns=["Date", "Commits"])
    df["Date"] = pd.to_datetime(df["Date"])
    return df.sort_values("Date").reset_index(drop=True)


def get_most_active_days(activity_df: pd.DataFrame) -> pd.DataFrame:
    """
    Return commit counts grouped by day of week.

    Args:
        activity_df: Output of get_commit_activity()

    Returns:
        DataFrame with DayOfWeek and Commits columns
    """
    df = activity_df.copy()
    df["DayOfWeek"] = df["Date"].dt.day_name()
    grouped = df.groupby("DayOfWeek")["Commits"].sum().reset_index()

    day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    grouped["DayOfWeek"] = pd.Categorical(grouped["DayOfWeek"], categories=day_order, ordered=True)
    return grouped.sort_values("DayOfWeek").reset_index(drop=True)


def get_longest_streak(activity_df: pd.DataFrame) -> int:
    """
    Calculate the longest consecutive days with at least one commit.

    Args:
        activity_df: Output of get_commit_activity()

    Returns:
        Longest streak as an integer
    """
    if activity_df.empty:
        return 0

    dates      = sorted(activity_df["Date"].dt.date.unique())
    longest    = 1
    current    = 1

    for i in range(1, len(dates)):
        delta = (dates[i] - dates[i - 1]).days
        if delta == 1:
            current += 1
            longest  = max(longest, current)
        else:
            current = 1

    return longest