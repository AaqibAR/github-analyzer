"""
tests/test_github_analyzer.py
-----------------------------
Unit tests for GitHub Activity Analyzer.
Run with: pytest tests/
"""

import pytest
import pandas as pd
from unittest.mock import patch, MagicMock
from datetime import datetime

from github_analyzer.analytics import (
    get_repo_stats,
    get_language_breakdown,
    get_commit_activity,
    get_most_active_days,
    get_longest_streak,
)


# ── Fixtures ──────────────────────────────────────────────────────────────────

@pytest.fixture
def sample_repos():
    return [
        {"name": "repo-a", "stargazers_count": 5, "forks_count": 2,
         "language": "Python", "updated_at": "2024-01-15T10:00:00Z"},
        {"name": "repo-b", "stargazers_count": 2, "forks_count": 0,
         "language": "JavaScript", "updated_at": "2024-02-10T10:00:00Z"},
        {"name": "repo-c", "stargazers_count": 0, "forks_count": 0,
         "language": None, "updated_at": "2024-03-01T10:00:00Z"},
    ]


@pytest.fixture
def sample_commits():
    return [
        {"commit": {"author": {"date": "2024-01-01T10:00:00Z"}}},
        {"commit": {"author": {"date": "2024-01-01T12:00:00Z"}}},
        {"commit": {"author": {"date": "2024-01-02T10:00:00Z"}}},
        {"commit": {"author": {"date": "2024-01-04T10:00:00Z"}}},
        {"commit": {"author": {"date": "2024-01-05T10:00:00Z"}}},
    ]


# ── Repo Stats ────────────────────────────────────────────────────────────────

class TestRepoStats:
    def test_returns_dataframe(self, sample_repos):
        df = get_repo_stats(sample_repos)
        assert isinstance(df, pd.DataFrame)

    def test_sorted_by_stars(self, sample_repos):
        df = get_repo_stats(sample_repos)
        assert df["stars"].is_monotonic_decreasing

    def test_none_language_replaced(self, sample_repos):
        df = get_repo_stats(sample_repos)
        assert "Unknown" in df["language"].values


# ── Language Breakdown ────────────────────────────────────────────────────────

class TestLanguageBreakdown:
    def test_returns_dataframe(self, sample_repos):
        df = get_language_breakdown(sample_repos)
        assert isinstance(df, pd.DataFrame)
        assert "Language" in df.columns
        assert "Count" in df.columns

    def test_none_language_counted_as_unknown(self, sample_repos):
        df = get_language_breakdown(sample_repos)
        assert "Unknown" in df["Language"].values

    def test_sorted_by_count(self, sample_repos):
        df = get_language_breakdown(sample_repos)
        assert df["Count"].is_monotonic_decreasing


# ── Commit Activity ───────────────────────────────────────────────────────────

class TestCommitActivity:
    def test_returns_dataframe(self, sample_commits):
        df = get_commit_activity(sample_commits)
        assert isinstance(df, pd.DataFrame)
        assert "Date" in df.columns
        assert "Commits" in df.columns

    def test_multiple_commits_same_day_grouped(self, sample_commits):
        df = get_commit_activity(sample_commits)
        jan_first = df[df["Date"] == "2024-01-01"]
        assert jan_first["Commits"].values[0] == 2

    def test_dates_are_sorted(self, sample_commits):
        df = get_commit_activity(sample_commits)
        assert df["Date"].is_monotonic_increasing


# ── Longest Streak ────────────────────────────────────────────────────────────

class TestLongestStreak:
    def test_consecutive_days(self, sample_commits):
        df = get_commit_activity(sample_commits)
        streak = get_longest_streak(df)
        assert streak == 2

    def test_empty_returns_zero(self):
        df = pd.DataFrame(columns=["Date", "Commits"])
        assert get_longest_streak(df) == 0


# ── Most Active Days ──────────────────────────────────────────────────────────

class TestMostActiveDays:
    def test_returns_all_days(self, sample_commits):
        activity = get_commit_activity(sample_commits)
