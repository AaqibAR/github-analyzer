"""
client.py
---------
Handles all GitHub API calls.
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN    = os.getenv("GITHUB_TOKEN")
USERNAME = os.getenv("GITHUB_USERNAME")
BASE_URL = "https://api.github.com"

HEADERS  = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github.v3+json",
}


def get_user() -> dict:
    """Fetch basic profile info for the configured user."""
    response = requests.get(f"{BASE_URL}/users/{USERNAME}", headers=HEADERS)
    response.raise_for_status()
    return response.json()


def get_repos() -> list[dict]:
    """Fetch all public repositories for the configured user."""
    repos = []
    page  = 1
    while True:
        response = requests.get(
            f"{BASE_URL}/users/{USERNAME}/repos",
            headers=HEADERS,
            params={"per_page": 100, "page": page, "type": "owner"},
        )
        response.raise_for_status()
        data = response.json()
        if not data:
            break
        repos.extend(data)
        page += 1
    return repos


def get_commits(repo_name: str, max_pages: int = 3) -> list[dict]:
    """
    Fetch commits for a specific repository.

    Args:
        repo_name: Name of the repository
        max_pages: Max pages of commits to fetch (100 per page)

    Returns:
        List of commit dicts
    """
    commits = []
    for page in range(1, max_pages + 1):
        response = requests.get(
            f"{BASE_URL}/repos/{USERNAME}/{repo_name}/commits",
            headers=HEADERS,
            params={"per_page": 100, "page": page, "author": USERNAME},
        )
        if response.status_code == 409:
            break
        response.raise_for_status()
        data = response.json()
        if not data:
            break
        commits.extend(data)
    return commits