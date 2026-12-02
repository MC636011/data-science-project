---
title: WANG YU MENG | Data Science Portfolio
---

# WANG YU MENG (MC636011) — Data Science Portfolio

## About me
I am developing practical skills in Python data analysis, reproducible research, financial data visualization, and technical communication. This portfolio now presents the CISC7204 final group project as the main showcase and keeps the two earlier two-person group assignments as secondary examples of my work.

## Technical skills
- Python, pandas, NumPy, SciPy, and Jupyter Notebook workflows
- Mean-variance portfolio optimization, Monte Carlo simulation, and risk-adjusted performance metrics
- Data cleaning, aggregation, exploratory analysis, and statistical summaries
- Matplotlib and Seaborn visualization
- Git, GitHub, GitHub Pages, and reproducible documentation

## Main showcase — six-person group work

### Portfolio Optimization and Risk-Adjusted Performance in the Indian Equity Market
**Folder:** [projects/assignment03-india-portfolio-optimization](projects/assignment03-india-portfolio-optimization)  
**Project type:** CISC7204 Final Group Project — **six-person group work**  
**Team:** ZHOU ZHUO (MC636087); WANG YU MENG (MC636011); WU CHI KEI (MC635696); WANG YATONG (MC631363); JIANG CHENG SI (MC641612); CHEN YI XUAN (MC641839)  
**Research question:** Do mean-variance optimised portfolios achieve better out-of-sample risk-adjusted performance than an equal-weighted portfolio when applied to Indian large-cap equities?

![Efficient frontier](projects/assignment03-india-portfolio-optimization/images/efficient_frontier.svg)

**Key findings:** Maximum Sharpe achieved an annualized Sharpe of **1.143**, ahead of Equal Weight at **0.793** and Minimum Variance at **0.597**. It produced an annualized mean return of **30.60%**, but concentrated **55.97%** in Bharti Airtel. Minimum Variance had the lowest volatility at **13.90%** and shallowest drawdown at **−15.32%**.

**Limitation:** Weights were fitted and evaluated on the same 85 months, so the result is in-sample. The planned out-of-sample split was deferred and the Nifty 50 benchmark diagnostic was affected by a date-parsing defect.

**Status:** Completed

## Secondary group work

### U.S. Domestic Flight Delay Pattern Analysis
**Folder:** [projects/assignment01-flight-delay](projects/assignment01-flight-delay)  
**Team:** MC636087 ZHOU ZHUO; MC636011 WANG YU MENG  
**Research question:** What drives U.S. domestic flight delays — carriers, airports, time of year, or causal factors?

![Monthly flight delay trend](projects/assignment01-flight-delay/images/monthly_trend.svg)

**Key findings:** The overall delay rate is about **19.2%**. Aloha Airlines has the lowest delay rate at about **7.1%**, while June is the worst month at **23.1%** and September is best at **14.9%**.

**Limitation:** The data is aggregated by carrier, airport, and month, so it cannot prove passenger-level causality.

**Status:** Completed

### Income Inequality Across UK Local Authorities
**Folder:** [projects/assignment02-income-inequality](projects/assignment02-income-inequality)  
**Team:** MC636087 ZHOU ZHUO; MC636011 WANG YU MENG  
**Research question:** Is GDHI per head across UK local authorities converging or diverging between 1997 and 2024, and which components drive regional differences in 2024?

![Theil decomposition](projects/assignment02-income-inequality/images/theil_decomposition.svg)

**Key findings:** Equal-weighted CV declines from **0.4497 in 1997** to **0.3551 in 2024**, but population-weighted Theil rises from **0.0278** to **0.0388**. London has the largest within-region dispersion, with CV about **0.551** in 2024.

**Limitation:** The analysis uses aggregate local-authority GDHI rather than individual household income, and population weighting changes the convergence conclusion.

**Status:** Completed

## Project repository
[View the full repository](https://github.com/mc636011/data-science-project)
