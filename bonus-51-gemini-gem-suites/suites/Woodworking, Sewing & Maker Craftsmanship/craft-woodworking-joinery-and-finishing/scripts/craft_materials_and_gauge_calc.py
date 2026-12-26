#!/usr/bin/env python3
"""
craft_materials_and_gauge_calc.py — Zero-dependency Woodworking Board-Foot & Fiber-Arts Gauge Calculator.

Deterministically computes:
  1. Exact lumber board-feet = (thickness_in * width_in * length_ft) / 12 with waste factor & total cost
  2. Exact knitting/crochet gauge-adjusted stitch & row counts when your real swatch differs from pattern gauge
"""

from __future__ import annotations

import argparse
from typing import Dict


def calc_board_feet(
    thickness_in: float,
    width_in: float,
    length_ft: float,
    qty: int = 1,
    waste_pct: float = 15.0,
    price_per_bf: float = 7.50,
) -> Dict[str, float]:
    if thickness_in <= 0 or width_in <= 0 or length_ft <= 0 or qty <= 0 or waste_pct < 0 or price_per_bf < 0:
        raise ValueError("Dimensions and qty must be > 0; waste and price must be >= 0.")
    net_bf = (thickness_in * width_in * length_ft) / 12.0 * qty
    buy_bf = net_bf * (1.0 + waste_pct / 100.0)
    est_cost = buy_bf * price_per_bf
    return {
        "net_bf": round(net_bf, 2),
        "buy_bf": round(buy_bf, 2),
        "est_cost": round(est_cost, 2),
    }


def convert_fiber_gauge(
    pattern_sts_per_4in: float,
    your_sts_per_4in: float,
    pattern_cast_on: int,
    multiple: int = 1,
) -> Dict[str, float]:
    if pattern_sts_per_4in <= 0 or your_sts_per_4in <= 0 or pattern_cast_on <= 0 or multiple <= 0:
        raise ValueError("Gauges, stitch counts, and stitch multiple must be > 0.")
    target_width_in = pattern_cast_on / (pattern_sts_per_4in / 4.0)
    raw_new_sts = target_width_in * (your_sts_per_4in / 4.0)
    adjusted_sts = max(multiple, int(round(raw_new_sts / multiple) * multiple))
    actual_width_in = adjusted_sts / (your_sts_per_4in / 4.0)
    return {
        "target_width_in": round(target_width_in, 2),
        "raw_new_sts": round(raw_new_sts, 1),
        "adjusted_sts": adjusted_sts,
        "actual_width_in": round(actual_width_in, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Woodworking Board-Foot & Fiber-Arts Gauge Calculator")
    parser.add_argument("--thick", type=float, default=1.0, help="Lumber thickness in inches (e.g. 1.0 for 4/4)")
    parser.add_argument("--width", type=float, default=6.0, help="Board width in inches")
    parser.add_argument("--length", type=float, default=8.0, help="Board length in feet")
    parser.add_argument("--qty", type=int, default=4)
    parser.add_argument("--waste", type=float, default=15.0)
    parser.add_argument("--price-bf", type=float, default=7.50)
    parser.add_argument("--pat-gauge", type=float, default=20.0, help="Pattern stitches per 4 inches")
    parser.add_argument("--my-gauge", type=float, default=18.0, help="Your swatch stitches per 4 inches")
    parser.add_argument("--pat-sts", type=int, default=100, help="Pattern cast-on/stitch count")
    parser.add_argument("--mult", type=int, default=2, help="Stitch repeat multiple (e.g., 2 or 4)")
    args = parser.parse_args()

    bf = calc_board_feet(args.thick, args.width, args.length, args.qty, args.waste, args.price_bf)
    fg = convert_fiber_gauge(args.pat_gauge, args.my_gauge, args.pat_sts, args.mult)

    print(f"[LUMBER | {args.qty}x {args.thick}\"x{args.width}\"x{args.length}ft] Net: {bf['net_bf']} BF | With {args.waste:g}% waste: {bf['buy_bf']} BF | Est. Cost: ${bf['est_cost']:.2f}")
    print(f"[FIBER GAUGE | Pattern {args.pat_gauge} -> Yours {args.my_gauge} sts/4\"] Target {fg['target_width_in']}\" -> Cast on {fg['adjusted_sts']} sts (mult {args.mult}, yields {fg['actual_width_in']}\")")


if __name__ == "__main__":
    main()
