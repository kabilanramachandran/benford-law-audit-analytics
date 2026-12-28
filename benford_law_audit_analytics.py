#!/usr/bin/env python3
"""Benford's Law Audit Analytics

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python benford_law_audit_analytics.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Benford's Law Audit Analytics", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_benford_law_audit_analytics():
    df = load_data()

    amounts = df["amount_aed"][df["amount_aed"] > 0]
    first = amounts.apply(lambda v: int(str(v).lstrip("0.")[0]))
    counts = first.value_counts().reindex(range(1, 10), fill_value=0)
    expected_pct = [math.log10(1 + 1 / d) * 100 for d in range(1, 10)]
    summary = pd.DataFrame({"first_digit": range(1, 10), "observed_count": counts.values,
                            "observed_pct": (counts.values / len(amounts) * 100).round(2),
                            "benford_expected_pct": [round(e, 2) for e in expected_pct]})
    summary["difference_pp"] = (summary["observed_pct"] - summary["benford_expected_pct"]).round(2)
    chi2 = float(((counts.values - len(amounts) * pd.Series(expected_pct).values / 100) ** 2 /
                  (len(amounts) * pd.Series(expected_pct).values / 100)).sum())
    worst = summary.reindex(summary["difference_pp"].abs().sort_values(ascending=False).index).iloc[0]
    metrics = {"Transactions analysed": int(len(amounts)),
               "Chi-square statistic": round(chi2, 2),
               "Chi-square critical value (df=8, 5%)": 15.51,
               "Distribution conforms at 5%?": "Yes" if chi2 < 15.51 else "No - investigate",
               "Digit with largest deviation": int(worst["first_digit"]),
               "Largest deviation (pp)": float(worst["difference_pp"]),
               "Total value analysed (AED)": round(float(amounts.sum()), 2)}
    notes = ["Benford's Law: naturally occurring amounts start with 1 about 30% of the time and 9 under 5%. Large deviations can indicate invented or manipulated numbers.",
             "This is a screening test, not proof of fraud — assigned numbers, price points and thresholds legitimately break Benford patterns."]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_benford_law_audit_analytics()
    write_outputs(_metrics, _summary, _notes)
