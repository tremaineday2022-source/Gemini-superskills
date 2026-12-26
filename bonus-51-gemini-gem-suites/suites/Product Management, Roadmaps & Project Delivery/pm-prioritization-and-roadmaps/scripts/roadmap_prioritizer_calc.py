#!/usr/bin/env python3
"""
roadmap_prioritizer_calc.py — Zero-dependency RICE, WSJF & PERT Schedule Estimator.

Deterministically computes:
  1. RICE score = (Reach * Impact * Confidence) / Effort
  2. WSJF score = (UserValue + TimeCriticality + RiskReduction) / JobSize
  3. PERT 3-point realistic schedule forecast: Expected = (O + 4M + P)/6, StdDev = (P - O)/6,
     plus 84% (+1 sigma) and 95% (+2 sigma) delivery confidence bounds.
"""

from __future__ import annotations

import argparse
from typing import Dict, List


def calc_rice(reach: float, impact: float, confidence: float, effort_weeks: float) -> float:
    if reach < 0 or impact < 0 or not (0.0 <= confidence <= 1.0) or effort_weeks <= 0:
        raise ValueError("Reach/impact >= 0, confidence in [0, 1], effort_weeks > 0.")
    return round((reach * impact * confidence) / effort_weeks, 2)


def calc_wsjf(user_value: float, time_crit: float, risk_reduction: float, job_size: float) -> float:
    if user_value < 0 or time_crit < 0 or risk_reduction < 0 or job_size <= 0:
        raise ValueError("Value components must be >= 0 and job_size > 0.")
    return round((user_value + time_crit + risk_reduction) / job_size, 2)


def calc_pert(optimistic: float, most_likely: float, pessimistic: float) -> Dict[str, float]:
    if optimistic <= 0 or most_likely < optimistic or pessimistic < most_likely:
        raise ValueError("PERT requires 0 < optimistic <= most_likely <= pessimistic.")
    expected = (optimistic + 4.0 * most_likely + pessimistic) / 6.0
    std_dev = (pessimistic - optimistic) / 6.0
    return {
        "expected": round(expected, 2),
        "std_dev": round(std_dev, 2),
        "p84_bound": round(expected + std_dev, 2),
        "p95_bound": round(expected + 2.0 * std_dev, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="RICE/WSJF Backlog Prioritizer & PERT Schedule Estimator")
    parser.add_argument("--opt", type=float, default=4.0, help="PERT optimistic duration (days/weeks)")
    parser.add_argument("--likely", type=float, default=7.0, help="PERT most likely duration")
    parser.add_argument("--pess", type=float, default=16.0, help="PERT pessimistic duration")
    args = parser.parse_args()

    sample_backlog: List[Dict[str, object]] = [
        {"name": "Self-Serve Onboarding Fix", "reach": 4000, "impact": 2.0, "conf": 0.9, "effort": 3.0},
        {"name": "Enterprise SSO Integration", "reach": 300, "impact": 3.0, "conf": 0.8, "effort": 4.0},
        {"name": "CSV Export Thin Slice", "reach": 1500, "impact": 1.0, "conf": 1.0, "effort": 1.5},
    ]
    ranked = sorted(
        [(item["name"], calc_rice(item["reach"], item["impact"], item["conf"], item["effort"])) for item in sample_backlog],
        key=lambda x: x[1],
        reverse=True,
    )
    print("=== RICE BACKLOG RANKING (SAMPLE) ===")
    for i, (name, score) in enumerate(ranked, 1):
        print(f"  {i}. {name:30s} -> RICE: {score:7.2f}")

    wsjf = calc_wsjf(user_value=8, time_crit=5, risk_reduction=5, job_size=3)
    print(f"[WSJF EXAMPLE | CoD=18, Size=3] WSJF Score: {wsjf}")

    pert = calc_pert(args.opt, args.likely, args.pess)
    print(f"[PERT SCHEDULE | O={args.opt:g}, M={args.likely:g}, P={args.pess:g}] Expected: {pert['expected']} (+/-{pert['std_dev']}) | 84% Conf: {pert['p84_bound']} | 95% Conf: {pert['p95_bound']}")


if __name__ == "__main__":
    main()
