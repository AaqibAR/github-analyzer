"""
main.py
-------
CLI entry point for GitHub Activity Analyzer.

Usage:
    python3 main.py
    python3 main.py --repos 10
    python3 main.py --no-charts
"""

import argparse
import sys

from github_analyzer.client import get_user, get_repos, get_commits
from github_analyzer.analytics import (
    get_repo_stats,
    get_language_breakdown,
    get_commit_activity,
    get_most_active_days,
    get_longest_streak,
)
from github_analyzer.reporter import (
    plot_language_breakdown,
    plot_commit_activity,
    plot_active_days,
    print_profile_summary,
)


def parse_args():
    parser = argparse.ArgumentParser(
        description="📊 GitHub Activity Analyzer — insights from your GitHub profile.",
    )
    parser.add_argument("--repos", "-r", type=int, default=5,
                        help="Number of repos to fetch commits from (default: 5).")
    parser.add_argument("--no-charts", action="store_true",
                        help="Skip chart generation.")
    return parser.parse_args()


def main():
    args = parse_args()

    print("\n🔍 Fetching GitHub profile...")
    try:
        user  = get_user()
        repos = get_repos()
    except Exception as e:
        print(f"❌ Error fetching profile: {e}")
        sys.exit(1)

    print(f"✅ Found {len(repos)} repos\n")

    print(f"📥 Fetching commits from top {args.repos} repos...")
    all_commits = []
    for r in repos[:args.repos]:
        print(f"   → {r['name']}")
        try:
            all_commits.extend(get_commits(r["name"]))
        except Exception as e:
            print(f"   ⚠️  Skipped {r['name']}: {e}")

    print(f"\n✅ Total commits fetched: {len(all_commits)}\n")

    activity    = get_commit_activity(all_commits)
    active_days = get_most_active_days(activity)
    streak      = get_longest_streak(activity)
    lang_df     = get_language_breakdown(repos)
    repo_df     = get_repo_stats(repos)

    print_profile_summary(user, repos, streak)

    print("📊 Repo Stats:")
    print(repo_df[["name", "stars", "forks", "language"]].head(10).to_string(index=False))
    print()

    print("🗣️  Language Breakdown:")
    print(lang_df.to_string(index=False))
    print()

    print("📅 Most Active Days:")
    print(active_days.to_string(index=False))
    print()

    if not args.no_charts:
        print("📈 Generating charts → reports/")
        plot_language_breakdown(lang_df)
        plot_commit_activity(activity)
        plot_active_days(active_days)
        print("\n🎉 Done! Open reports/ to view your charts.\n")
    else:
        print("ℹ️  Charts skipped.\n")


if __name__ == "__main__":
    main()