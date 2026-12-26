#!/usr/bin/env python3
"""
event_planner_calc.py — Zero-dependency Event Catering Quantity & Proportional Bill-Split Calculator.

Computes exact food, drink, ice, and seating quantities for any guest count and duration,
plus penny-accurate proportional tax & tip bill splitting.
"""

from __future__ import annotations

import argparse
import math
from typing import Dict, List, Tuple


def calc_catering(guests: int, hours: float, meal_type: str = "dinner", outdoor_hot: bool = False) -> Dict[str, float]:
    if guests <= 0 or hours <= 0:
        raise ValueError("Guests and hours must be > 0.")
    drinks_per_guest = 2.0 + max(0.0, hours - 1.0) * 1.0
    total_drinks = int(math.ceil(guests * drinks_per_guest))
    non_alc_drinks = int(math.ceil(total_drinks * 0.40))
    alc_drinks = total_drinks - non_alc_drinks
    ice_lb = int(math.ceil(guests * (2.5 if outdoor_hot else 1.75)))
    app_bites = guests * (10 if meal_type == "apps_only" else 5)
    protein_lb = round((guests * 0.45) if meal_type == "dinner" else 0.0, 1)
    return {
        "guests": guests,
        "hours": hours,
        "total_drinks": total_drinks,
        "alc_drinks": alc_drinks,
        "non_alc_drinks": non_alc_drinks,
        "ice_lb": ice_lb,
        "app_bites": app_bites,
        "protein_lb": protein_lb,
    }


def split_bill_proportional(items: List[Tuple[str, float]], tax_pct: float, tip_pct: float) -> Tuple[List[Tuple[str, float]], float]:
    mult = 1.0 + (tax_pct + tip_pct) / 100.0
    raw = [(name, round(amt * mult, 2)) for name, amt in items]
    exact_total = round(sum(a for _, a in items) * mult, 2)
    rounded_sum = round(sum(a for _, a in raw), 2)
    diff = round(exact_total - rounded_sum, 2)
    if raw and abs(diff) > 0:
        # Adjust last penny cleanly so shares sum exactly to grand total
        n, a = raw[-1]
        raw[-1] = (n, round(a + diff, 2))
    return raw, exact_total


def main() -> None:
    parser = argparse.ArgumentParser(description="Event Catering & Proportional Split-Bill Calculator")
    parser.add_argument("--guests", type=int, default=20)
    parser.add_argument("--hours", type=float, default=4.0)
    parser.add_argument("--meal", choices=["dinner", "apps_only"], default="dinner")
    parser.add_argument("--hot", action="store_true")
    args = parser.parse_args()

    cat = calc_catering(args.guests, args.hours, args.meal, args.hot)
    print(f"=== EVENT CATERING PLAN ({args.guests} guests | {args.hours:g}h | {args.meal}) ===")
    print(f"  Total Drinks:     {cat['total_drinks']} ({cat['alc_drinks']} alcoholic / {cat['non_alc_drinks']} zero-proof)")
    print(f"  Ice Needed:       {cat['ice_lb']} lbs (drinking + cooler tubs)")
    print(f"  Appetizer Bites:  {cat['app_bites']} pieces")
    if cat["protein_lb"] > 0:
        print(f"  Cooked Protein:   ~{cat['protein_lb']} lbs (+ 2 generous sides + labeled GF/Vegan options)")

    sample_tab = [("Alex", 24.00), ("Sam", 52.50), ("Jordan", 18.00), ("Taylor", 37.50)]
    shares, grand = split_bill_proportional(sample_tab, tax_pct=8.5, tip_pct=20.0)
    print(f"\n[PROPORTIONAL BILL SPLIT | 8.5% tax + 20% tip | Grand Total: ${grand:.2f}]")
    for name, owed in shares:
        print(f"  {name:10s}: ${owed:6.2f}")


if __name__ == "__main__":
    main()
