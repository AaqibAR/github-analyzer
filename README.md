# 📊 GitHub Activity Analyzer

A Python CLI tool that pulls your GitHub stats and generates
insights — commit streaks, language breakdown, most active days
— with clean visual charts.

---

## Features

- 👤 Fetch your GitHub profile summary
- 📦 Analyze all your public repositories
- 🗣️ Language breakdown across repos
- 📅 Commit activity over time
- 🔥 Longest commit streak calculator
- 📈 Most active days of the week
- ✅ Unit tested with pytest

---

## Project Structure
github-analyzer/
├── github_analyzer/
│   ├── init.py
│   ├── client.py        # GitHub API calls
│   ├── analytics.py     # Compute insights from data
│   └── reporter.py      # Charts and terminal output
├── reports/             # Saved charts go here
├── tests/
│   └── test_github_analyzer.py
├── main.py
├── requirements.txt
└── README.md

---

## Getting Started

### 1. Clone and install dependencies

```bash
git clone https://github.com/AaqibAR/github-analyzer.git
cd github-analyzer
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Set up your GitHub token

Create a `.env` file in the root:
GITHUB_TOKEN=your_github_token_here
GITHUB_USERNAME=your_github_username

Get your token from:
- github.com → Settings → Developer settings → Personal access tokens

### 3. Run the analyzer

```bash
# Full analysis with charts
python3 main.py

# Fetch commits from more repos
python3 main.py --repos 10

# Terminal only, no charts
python3 main.py --no-charts
```

---

## Running Tests

```bash
pytest tests/ -v
```

---

## Tech Stack

- `requests` — GitHub API calls
- `pandas` — data processing
- `matplotlib` — chart generation
- `python-dotenv` — manage tokens safely
- `pytest` — unit testing

---

## License

MIT