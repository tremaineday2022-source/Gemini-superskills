#!/usr/bin/env python3
"""
workout_progression_calc.py — Zero-dependency 1RM Estimator, Warm-Up Ramp & Progressive Overload Planner.

Computes Epley & Brzycki estimated 1-Rep Max (1RM), generates safe warm-up ramp sets
rounded to standard plate increments, and proposes next-session double-progression targets.
"""

from __future__ import annotations

import argparse
from typing import List, Tuple


def round_plate(weight: float, increment: float = 2.5) -> float:
    return round(weight / increment) * increment


def estimate_1rm(weight: float, reps: int) -> Tuple[float, float, float]:
    if reps <= 1:
        return weight, weight, weight
    epley = weight * (1.0 + reps / 30.0)
    brzycki = weight * (36.0 / max(1.0, 37.0 - reps))
    avg = (epley + brzycki) / 2.0
    return round(epley, 1), round(brzycki, 1), round(avg, 1)


def warmup_ramp(working_weight: float, bar_weight: float = 45.0, inc: float = 5.0) -> List[Tuple[float, int]]:
    if working_weight <= bar_weight:
        return [(working_weight, 8)]
    steps = [
        (bar_weight, 10),
        (max(bar_weight, round_plate(working_weight * 0.50, inc)), 6),
        (max(bar_weight, round_plate(working_weight * 0.70, inc)), 4),
        (max(bar_weight, round_plate(working_weight * 0.85, inc)), 2),
    ]
    # Deduplicate non-increasing steps cleanly
    cleaned: List[Tuple[float, int]] = []
    for w, r in steps:
        if w < working_weight and (not cleaned or w > cleaned[-1][0]):
            cleaned.append((w, r))
    return cleaned


def next_progression(weight: float, reps_hit: int, rep_min: int, rep_max: int, inc: float = 5.0) -> str:
    if reps_hit >= rep_max:
        return f"LEVEL UP: Increase load to {weight + inc:.1f} and rebuild from {rep_min} reps (RIR 1-2)."
    return f"HOLD LOAD at {weight:.1f}: Aim for {reps_hit + 1} clean reps next session (target ceiling: {rep_max})."


def main() -> None:
    parser = argparse.ArgumentParser(description="1RM, Warm-Up Ramp & Double-Progression Calculator")
    parser.add_argument("--weight", type=float, default=185.0, help="Working set weight (lb or kg)")
    parser.add_argument("--reps", type=int, default=8, help="Clean reps completed")
    parser.add_argument("--unit", default="lb")
    parser.add_argument("--inc", type=float, default=5.0, help="Smallest load jump")
    args = parser.parse_args()

    ep, br, avg = estimate_1rm(args.weight, args.reps)
    print(f"[1RM ESTIMATE | {args.weight:.1f} {args.unit} x {args.reps}] Epley: {ep} | Brzycki: {br} | Avg: {avg} {args.unit}")
    print("[WARM-UP RAMP]:")
    for idx, (w, r) in enumerate(warmup_ramp(args.weight, bar_weight=45.0 if args.unit == "lb" else 20.0, inc=args.inc), 1):
        print(f"  Set {idx}: {w:.1f} {args.unit} x {r} reps")
    print(f"  Working: {args.weight:.1f} {args.unit} x {args.reps} reps")
    print("[NEXT SESSION]:", next_progression(args.weight, args.reps, 8, 12, args.inc))


if __name__ == "__main__":
    main()
