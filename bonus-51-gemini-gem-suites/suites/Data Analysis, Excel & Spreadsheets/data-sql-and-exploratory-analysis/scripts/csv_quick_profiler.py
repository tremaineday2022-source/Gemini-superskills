#!/usr/bin/env python3
"""
csv_quick_profiler.py — Zero-dependency CSV Exploratory Data Analysis (EDA) Profiler.

Audits any CSV file in milliseconds:
  - Row/column counts & exact duplicate row count
  - Per-column missingness %, unique cardinality, inferred type (numeric vs categorical)
  - Numeric stats: min, median (p50), mean, p95, max, and IQR outlier counts
  - Outputs a crisp Markdown EDA table ready to paste into any AI or executive brief.
"""

from __future__ import annotations

import argparse
import csv
import math
import os
import statistics
from typing import Dict, List, Tuple


def percentile(sorted_vals: List[float], p: float) -> float:
    if not sorted_vals:
        return 0.0
    k = (len(sorted_vals) - 1) * p
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return sorted_vals[int(k)]
    return sorted_vals[f] * (c - k) + sorted_vals[c] * (k - f)


def profile_csv(path: str) -> str:
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        rows = list(reader)
    if not rows:
        return "# CSV PROFILE — Empty file\n"

    headers = rows[0]
    data_rows = rows[1:]
    n_rows = len(data_rows)
    n_cols = len(headers)
    seen = set()
    dup_count = 0
    for r in data_rows:
        t = tuple(r)
        if t in seen:
            dup_count += 1
        else:
            seen.add(t)

    lines = [
        f"# CSV QUICK PROFILE — `{os.path.basename(path)}`",
        "",
        f"- **Rows:** {n_rows:,} | **Columns:** {n_cols} | **Exact Duplicate Rows:** {dup_count:,}",
        "",
        "| Column | Type | Missing | Unique | Summary (Min / Median / Mean / p95 / Max or Top Values) | Outliers (IQR) |",
        "| :--- | :---: | :---: | :---: | :--- | :---: |",
    ]

    for ci, col_name in enumerate(headers):
        raw_vals = [r[ci].strip() if ci < len(r) else "" for r in data_rows]
        non_empty = [v for v in raw_vals if v != "" and v.lower() not in ("null", "none", "na", "n/a")]
        missing = n_rows - len(non_empty)
        miss_pct = (missing / n_rows * 100.0) if n_rows else 0.0
        uniq = len(set(non_empty))

        nums: List[float] = []
        is_num = len(non_empty) > 0
        for v in non_empty:
            cleaned = v.replace(",", "").replace("$", "")
            try:
                nums.append(float(cleaned))
            except ValueError:
                is_num = False
                break

        if is_num and nums:
            nums.sort()
            med = statistics.median(nums)
            avg = statistics.mean(nums)
            p25 = percentile(nums, 0.25)
            p75 = percentile(nums, 0.75)
            p95 = percentile(nums, 0.95)
            iqr = p75 - p25
            lo_f, hi_f = p25 - 1.5 * iqr, p75 + 1.5 * iqr
            outliers = sum(1 for x in nums if x < lo_f or x > hi_f)
            summary = f"{nums[0]:g} / {med:g} / {avg:.2f} / {p95:g} / {nums[-1]:g}"
            lines.append(f"| `{col_name}` | Numeric | {missing} ({miss_pct:.1f}%) | {uniq} | {summary} | {outliers} |")
        else:
            counts: Dict[str, int] = {}
            for v in non_empty:
                counts[v] = counts.get(v, 0) + 1
            top = sorted(counts.items(), key=lambda x: -x[1])[:3]
            top_str = ", ".join(f"{k} ({c})" for k, c in top) or "Empty"
            lines.append(f"| `{col_name}` | Text | {missing} ({miss_pct:.1f}%) | {uniq} | Top: {top_str} | — |")

    return "\n".join(lines) + "\n"


def create_sample_csv(path: str) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    sample = [
        ["order_id", "region", "amount", "status"],
        ["1001", "North", "42.50", "paid"],
        ["1002", "South", "55.00", "paid"],
        ["1003", "North", "48.00", "paid"],
        ["1004", "West", "", "pending"],
        ["1005", "East", "51.25", "paid"],
        ["1006", "North", "999.00", "paid"],
        ["1002", "South", "55.00", "paid"],
    ]
    with open(path, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(sample)


def main() -> None:
    parser = argparse.ArgumentParser(description="Zero-dependency CSV EDA Profiler")
    parser.add_argument("csv_path", nargs="?", default="", help="Path to CSV file")
    parser.add_argument("--init-sample", default="", help="Create a sample CSV and profile it")
    parser.add_argument("--out", default="", help="Optional Markdown report output path")
    args = parser.parse_args()

    target = args.csv_path
    if args.init_sample:
        create_sample_csv(args.init_sample)
        print(f"Created sample CSV: {args.init_sample}")
        if not target:
            target = args.init_sample

    if not target:
        parser.error("Provide a csv_path or --init-sample PATH")

    report = profile_csv(target)
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"Wrote CSV profile: {args.out}")
    else:
        print(report)


if __name__ == "__main__":
    main()
