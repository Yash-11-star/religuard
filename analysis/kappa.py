#!/usr/bin/env python3
"""Inter-rater agreement for the root-cause labels (#27).

    python3 analysis/kappa.py [results/root_causes.csv]

root_causes.csv has one row per introduced regression with two independent labels, label_a and
label_b (codes from analysis/codebook.md), and a final label after discussion. Prints Cohen's kappa
over the rows where both labels are filled, the disagreements, and the final-label counts.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "results" / "root_causes.csv")
rows = list(csv.DictReader(open(path)))
both = [r for r in rows if r["label_a"].strip() and r["label_b"].strip()]
if both:
    n = len(both)
    po = sum(r["label_a"] == r["label_b"] for r in both) / n
    ca, cb = Counter(r["label_a"] for r in both), Counter(r["label_b"] for r in both)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n ** 2
    kappa = (po - pe) / (1 - pe) if pe < 1 else 1.0
    print(f"rows labelled by both: {n}/{len(rows)}  observed agreement {po:.2f}  Cohen's kappa {kappa:.2f}")
    for r in both:
        if r["label_a"] != r["label_b"]:
            print(f"  disagree: {r['agent']} r{r['run']} c{r['change']} {r['property']}: {r['label_a']} vs {r['label_b']}")
else:
    print(f"no rows have both label_a and label_b yet ({len(rows)} rows)")
final = Counter((r.get("final") or r["label_a"]).strip() for r in rows if (r.get("final") or r["label_a"]).strip())
print("final labels:", dict(final.most_common()))
