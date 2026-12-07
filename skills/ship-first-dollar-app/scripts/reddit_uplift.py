#!/usr/bin/env python3
"""Measure what one Reddit post did to daily downloads.

Input: a CSV with a `date` column (YYYY-MM-DD) and a `downloads` column,
plus optional numeric columns such as `trials` or `paid`.
Output: per metric, the pre-launch daily baseline, the launch-day value and
multiple, and the excess over baseline for each of the following days.

Usage: reddit_uplift.py daily.csv --launch 2026-12-01 [--baseline-days 14] [--after-days 7]
"""
import argparse
import csv
import statistics
import sys
from datetime import date, timedelta


def load(path):
    rows = {}
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or "date" not in reader.fieldnames or "downloads" not in reader.fieldnames:
            sys.exit("CSV needs at least `date` and `downloads` columns")
        metrics = [c for c in reader.fieldnames if c != "date"]
        for r in reader:
            try:
                d = date.fromisoformat(r["date"].strip())
            except ValueError:
                sys.exit(f"bad date: {r['date']!r}")
            rows[d] = {m: float(r[m]) if r.get(m, "").strip() else 0.0 for m in metrics}
    if not rows:
        sys.exit("CSV has no rows")
    return rows, metrics


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--launch", required=True, help="post date, YYYY-MM-DD, in the store report's timezone")
    ap.add_argument("--baseline-days", type=int, default=14)
    ap.add_argument("--after-days", type=int, default=7)
    a = ap.parse_args()
    rows, metrics = load(a.csv)
    launch = date.fromisoformat(a.launch)
    base_days = [launch - timedelta(days=i) for i in range(1, a.baseline_days + 1)]
    missing = [d for d in base_days if d not in rows]
    if missing:
        print(f"warning: {len(missing)} baseline day(s) missing, treated as absent, not zero", file=sys.stderr)
    if launch not in rows:
        sys.exit(f"launch day {launch} not in CSV")
    for m in metrics:
        vals = [rows[d][m] for d in base_days if d in rows]
        base = statistics.mean(vals) if vals else 0.0
        sd = statistics.pstdev(vals) if len(vals) > 1 else 0.0
        print(f"## {m}")
        print(f"baseline: {base:.1f}/day over {len(vals)} day(s), sd {sd:.1f}")
        total_excess = 0.0
        for i in range(0, a.after_days + 1):
            d = launch + timedelta(days=i)
            if d not in rows:
                print(f"D+{i} {d}: missing")
                continue
            v = rows[d][m]
            excess = v - base
            total_excess += excess
            mult = f"{v / base:.1f}x" if base > 0 else "n/a (baseline 0)"
            print(f"D+{i} {d}: {v:.0f}  excess {excess:+.0f}  {mult}")
        print(f"cumulative excess D+0..D+{a.after_days}: {total_excess:+.0f}")
        print()


if __name__ == "__main__":
    main()
