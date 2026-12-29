# Benford's Law Audit Analytics

**First-digit Benford analysis with chi-square conformity test as an audit screening tool.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: Audit & Internal Controls · Tools: Python, pandas, statistics

> **Dashboard first** — the story in one view, detail below.

![Benford's Law Audit Analytics — dashboard summary from sample data](outputs/dashboard.png)
*The dashboard above is computed from this project's synthetic sample data — not real company results.*

![Benford's Law Audit Analytics — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Sample-run outcomes

| Metric | Sample value |
|---|---:|
| Transactions analysed | 140 |
| Chi-square statistic | 9.83 |
| Chi-square critical value (df=8, 5%) | 15.51 |
| Distribution conforms at 5%? | Yes |
| Digit with largest deviation | 4 |
| Largest deviation (pp) | -4.69 |

> **Insight:** Benford's Law: naturally occurring amounts start with 1 about 30% of the time and 9 under 5%. Large deviations can indicate invented or manipulated numbers.

## Context
Fabricated or manipulated amounts rarely follow the digit patterns of natural financial data.

## How the analysis runs
1. Extract first digits of all amounts.
2. Compare with Benford expected frequencies.
3. Chi-square test for conformity.

## What you can hire me to build
This project demonstrates control pass-rate reporting by process — and deficiency logs with owners and risk ratings. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

If your close, forecast or reporting needs this treatment, talk to me via **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python benford_law_audit_analytics.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (140 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `benford_law_audit_analytics.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
Internal controls, Audit analytics, Risk management · Python, pandas, statistics

## Limitations
Built to show method, not to run a live ledger: connect real ERP extracts, add approvals and access control before operational use.

---
Related projects: [internal-controls-testing-toolkit](https://github.com/kabilanramachandran/internal-controls-testing-toolkit)
