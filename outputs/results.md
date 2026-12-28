# Results — Benford's Law Audit Analytics

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Transactions analysed:** 140
- **Chi-square statistic:** 9.83
- **Chi-square critical value (df=8, 5%):** 15.51
- **Distribution conforms at 5%?:** Yes
- **Digit with largest deviation:** 4
- **Largest deviation (pp):** -4.69
- **Total value analysed (AED):** 697125.22

## Interpretation

- Benford's Law: naturally occurring amounts start with 1 about 30% of the time and 9 under 5%. Large deviations can indicate invented or manipulated numbers.
- This is a screening test, not proof of fraud — assigned numbers, price points and thresholds legitimately break Benford patterns.

Full detail: `outputs/summary.csv`.
