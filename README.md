# WANG YU MENG — Data Science Portfolio

This repository is organized around the **CISC7204 Semester Project final group project as the main showcase**. That project is explicitly marked as **six-person group work**. The two earlier two-person group assignments are retained as bonus secondary portfolio projects. The previous personal Wine Quality project has been removed from this version of the portfolio.

## Repository layout

```text
data-science-project/
├── README.md
├── index.md
├── index.html
├── requirements.txt
├── .gitignore
├── docs/
│   ├── reflection.md
│   ├── peer_feedback.md
│   ├── submission.md
│   └── rubric_checklist.md
└── projects/
    ├── semester-project/
    ├── assignment01-flight-delay/
    └── assignment02-income-inequality/
```

## Portfolio contents

| Project | Type | Folder | Showcase level | Status |
|---|---|---|---|---|
| Semester Project: Portfolio Optimization and Risk-Adjusted Performance in the Indian Equity Market | CISC7204 Semester Project — six-person group | `projects/semester-project/` | **Main** | Completed |
| U.S. Domestic Flight Delay Pattern Analysis | Group Assignment 01 — two-person group | `projects/assignment01-flight-delay/` | Bonus secondary | Completed |
| Income Inequality Across UK Local Authorities | Group Assignment 02 — two-person group | `projects/assignment02-income-inequality/` | Bonus secondary | Completed |

## Main showcase: Semester Project

The Semester Project compares Equal Weight, Maximum Sharpe, and Minimum Variance portfolios for nine Indian large-cap equities using 85 monthly returns from March 2019 to March 2026. It is a **六人小组作品** by Class M Team 04: ZHOU ZHUO (MC636087), WANG YU MENG (MC636011), WU CHI KEI (MC635696), WANG YATONG (MC631363), JIANG CHENG SI (MC641612), and CHEN YI XUAN (MC641839).

Key in-sample result: Maximum Sharpe achieved the highest annualized Sharpe ratio at **1.143**, compared with **0.793** for Equal Weight and **0.597** for Minimum Variance. The README in the project folder states the in-sample limitation clearly.

## Quick reproduction guide

1. Clone the repository:
   ```bash
   git clone https://github.com/mc636011/data-science-project.git
   cd data-science-project
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the main Semester Project visualization summary:
   ```bash
   python projects/semester-project/analysis.py
   ```
5. Optional bonus projects:
   ```bash
   python projects/assignment01-flight-delay/analysis.py
   python projects/assignment02-income-inequality/analysis.py
   ```

## Portfolio website

- Markdown source: `index.md`
- Static HTML source: `index.html`
- Live URL: https://mc636011.github.io/data-science-project/

If the live URL returns 404, enable GitHub Pages from **Settings → Pages → main → /(root)**.

## Responsible sharing

- Raw CSV and Excel files are not committed when they are large or subject to source terms.
- Semester Project source and archive notes are documented in the project README files.
- No passwords, API keys, personal data, or restricted datasets are intentionally exposed.
- Dataset attribution and usage notes appear in the project README files.
