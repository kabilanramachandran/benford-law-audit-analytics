# Benford's Law Audit Analytics

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** Audit & Internal Controls · **Tools:** Python, pandas, statistics

## Problem
Fabricated or manipulated amounts rarely follow the digit patterns of natural financial data.

## What this project does
First-digit Benford analysis with chi-square conformity test as an audit screening tool.

## Method
1. Extract first digits of all amounts.
2. Compare with Benford expected frequencies.
3. Chi-square test for conformity.

## How to run
```bash
pip install -r requirements.txt
python benford_law_audit_analytics.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (140 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `benford_law_audit_analytics.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
Internal controls, Audit analytics, Risk management · Python, pandas, statistics

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Transactions analysed: 140
- Chi-square statistic: 9.83
- Chi-square critical value (df=8, 5%): 15.51
- Distribution conforms at 5%?: Yes
- Digit with largest deviation: 4
- Largest deviation (pp): -4.69

Full results: `outputs/results.md`.
