# Reflection

This portfolio revision taught me that a portfolio is an argument about evidence, not just a collection of files. Restructuring the repository around Assignment 03 forced me to distinguish the main six-person group project from the two earlier two-person group assignments and to remove older work that no longer represented my best evidence.

The Assignment 03 project deepened my understanding of mean-variance optimization, Monte Carlo simulation, risk-adjusted performance metrics, and the difference between an in-sample result and an investable claim. I also learned that reproducibility depends on explicit conventions: date parsing, annualization, risk-free rate treatment, and benchmark alignment all changed the interpretation of the results.

The main risk in the showcase is overclaiming. Maximum Sharpe performed best within the sample, but the same data were used to estimate and evaluate the weights. The portfolio therefore presents the result as an upper bound rather than proof of out-of-sample superiority. My next improvement is to add a proper train/test split and a corrected Nifty 50 benchmark.
