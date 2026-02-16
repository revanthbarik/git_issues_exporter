# GitHub Issues Exporter

A simple command-line tool to fetch issues from a public GitHub repository and export them to a JSON file.

## Features
- Fetch issues using GitHub API
- Filter by issue state (open / closed / all)
- Limit number of issues
- Export cleaned data to JSON

## Project Structure

git_issues_exporter/
│
├── src/
│   ├── main.py
│   ├── github_api.py
│   └── export.py
│
├── requirements.txt
└── README.md

## Installation

Install dependencies:

pip install -r requirements.txt

## Usage

Run the script from the project root:

python src/main.py --repo owner/repo --limit 5 --state open --out issues.json

### Example

python src/main.py --repo python/cpython --limit 3 --state open --out issues.json

## Requirements
- Python 3.x
- requests
