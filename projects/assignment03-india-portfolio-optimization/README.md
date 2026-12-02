# Portfolio Optimization and Risk-Adjusted Performance in the Indian Equity Market

**Project type:** CISC7204 Final Group Project — **six-person group work**  
**Showcase level:** **Main portfolio showcase**  
**Class / team:** Class M, Team 04  
**Status:** Completed

## Six-person team

| Member | Student ID | Role |
|---|---:|---|
| ZHOU ZHUO | MC636087 | Coordinator |
| WANG YU MENG | MC636011 | Liaison and data lead |
| WU CHI KEI | MC635696 | Modelling lead |
| WANG YATONG | MC631363 | Progress tracker |
| JIANG CHENG SI | MC641612 | Visualisation lead |
| CHEN YI XUAN | MC641839 | Scribe |

This is a **六人小组作品**: all six members contributed to the final project, report, presentation, and reproducible archive.

## Research question

> Do mean-variance optimised portfolios achieve better **out-of-sample** risk-adjusted performance than an equal-weighted portfolio when applied to Indian large-cap equities?

The submitted pipeline answers the **in-sample ordering** of three long-only rules: Equal Weight, Maximum Sharpe, and Minimum Variance. The planned chronological train/test split was deferred, so the repository explicitly reports the out-of-sample question as unanswered rather than overstating the result.

## Dataset source and permissions

- Ten monthly historical-price CSV files for nine NSE large-cap equities and the Nifty 50 index.
- Observation window: February 2019 to March 2026 prices, producing 85 monthly returns from March 2019 to March 2026.
- The supplied archive credits [Investing.com](https://www.investing.com/) historical exports and the upstream [portfolio-data-analysis repository](https://github.com/aam-007/portfolio-data-analysis).
- This repository documents the original archive inventory in `DELIVERABLES.md` and includes a self-contained script that regenerates the web-readable figures. Use the original source data under their stated terms. No personal data, credentials, or restricted datasets are committed.
- `analysis/portfolio_simulations.csv` is intentionally not committed because it is a 2.4 MB Monte Carlo by-product of the original notebook run.

## Methods and tools

- Modern Portfolio Theory framework: mean-variance optimization, efficient frontier, Sharpe ratio, and concentration analysis.
- Equal Weight benchmark; Maximum Sharpe and Minimum Variance portfolios solved with SciPy SLSQP.
- Shared constraints: long-only weights, no leverage, and weights summing to one.
- Assumed annual risk-free rate: **6.5%**, converted to a monthly rate for monthly Sharpe calculations.
- 20,000 random long-only portfolio simulations and an 80-point target-return efficient frontier.
- Risk-adjusted metrics: annualized Sharpe, Sortino, maximum drawdown, Calmar, beta proxy, Jensen's alpha, and Treynor.
- The original eight-notebook pipeline progressed from data aggregation through return generation, portfolio construction, simulation, metrics, visualization, and final percentage-weight export.

## Key findings

| Portfolio | Annualized mean return | Annualized volatility | Annualized Sharpe | Maximum drawdown |
|---|---:|---:|---:|---:|
| Equal Weight | 21.81% | 16.88% | 0.793 | −23.66% |
| Maximum Sharpe | 30.60% | 17.93% | 1.143 | −17.39% |
| Minimum Variance | 15.85% | 13.90% | 0.597 | −15.32% |

1. Maximum Sharpe led on every reported risk-adjusted measure, with an annualized Sharpe of **1.143** versus **0.793** for Equal Weight and **0.597** for Minimum Variance.
2. The Maximum Sharpe solution concentrated **55.97%** in Bharti Airtel and held five securities; its Herfindahl concentration index was **0.369**, more than three times the equal-weight value of **0.111**.
3. Minimum Variance achieved the lowest volatility and shallowest drawdown, but its Sharpe was about **25% below** the equal-weight benchmark.
4. Within the sample, the answer to the in-sample ordering is yes for Maximum Sharpe and no for Minimum Variance. The reported **0.350** Sharpe advantage is an upper bound, not an out-of-sample estimate.

## Visual evidence

The repository includes three regenerated, web-readable SVG figures. The original 13-chart PNG handoff belongs to the submitted archive; the compact SVG set below is the version optimized for GitHub Pages.

- `images/efficient_frontier.svg`
- `images/portfolio_weights.svg`
- `images/sharpe_comparison.svg`

## Limitations and responsible interpretation

- Weights were estimated and evaluated on the same 85 months, so the optimization result is in-sample by design.
- Annualized mean return compounds the arithmetic monthly mean and is higher than realized compound growth because of volatility drag.
- Transaction costs, taxes, turnover, and market impact are omitted.
- The Nifty 50 diagnostic used default date parsing on day-first dates, leaving seven misaligned matches; its beta, alpha, and Treynor output is retained only as a documented defect.
- Benchmark-relative metrics use the equal-weight portfolio of the same nine stocks as a proxy because the Nifty benchmark was invalid.
- No confidence intervals or formal Sharpe-difference tests were computed.

## Reproduction

From the repository root:

```bash
pip install -r requirements.txt
python projects/assignment03-india-portfolio-optimization/analysis.py
```

For the original eight-notebook pipeline, use the submitted project archive. This repository version is the lightweight GitHub Pages showcase: it keeps the calculation notes and a self-contained figure-generation script needed to audit the reported metrics and regenerate the main visual evidence.
