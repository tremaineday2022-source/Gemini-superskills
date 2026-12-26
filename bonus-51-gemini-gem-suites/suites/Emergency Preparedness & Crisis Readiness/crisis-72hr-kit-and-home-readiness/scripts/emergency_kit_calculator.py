#!/usr/bin/env python3
"""
emergency_kit_calculator.py — Zero-dependency Household Emergency Supply & Power Calculator.

Computes exact minimum water (gallons & liters), shelf-stable calories, portable battery
backup capacity (Wh), and pet supply reserves for any household size and target days.
"""

from __future__ import annotations

import argparse
from typing import Dict


def calc_supplies(adults: int, kids: int, pets: int, days: int, hot_climate: bool = False) -> Dict[str, float]:
    if adults < 0 or kids < 0 or pets < 0 or days <= 0:
        raise ValueError("Counts must be non-negative and days must be > 0.")
    water_mult = 1.35 if hot_climate else 1.0
    people = adults + kids
    human_gal = people * 1.0 * days * water_mult
    pet_gal = pets * 0.5 * days * water_mult
    total_gal = round(human_gal + pet_gal, 1)
    total_liters = round(total_gal * 3.785, 1)

    total_kcal = int(round((adults * 2000 + kids * 1400) * days))
    # ~20 Wh/person/day for phone recharges + 30 Wh/day shared LED lights/radio
    battery_wh = int(round((people * 20 + 30) * days))
    pet_cups_food = round(pets * 2.5 * days, 1)

    return {
        "people": people,
        "days": days,
        "water_gal": total_gal,
        "water_liters": total_liters,
        "total_kcal": total_kcal,
        "battery_wh": battery_wh,
        "pet_cups_food": pet_cups_food,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Household Emergency Kit Supply Calculator")
    parser.add_argument("--adults", type=int, default=2)
    parser.add_argument("--kids", type=int, default=1)
    parser.add_argument("--pets", type=int, default=1)
    parser.add_argument("--days", type=int, default=3)
    parser.add_argument("--hot", action="store_true", help="Apply +35% hot-climate water buffer")
    args = parser.parse_args()

    res = calc_supplies(args.adults, args.kids, args.pets, args.days, args.hot)
    print(f"=== {args.days}-DAY EMERGENCY SUPPLY PLAN ({args.adults} adults, {args.kids} kids, {args.pets} pets) ===")
    print(f"  Drinking/Hygiene Water: {res['water_gal']} gallons ({res['water_liters']} L)")
    print(f"  Shelf-Stable Food:      {res['total_kcal']:,d} kcal total (~{res['total_kcal']//args.days:,d} kcal/day)")
    print(f"  Min Power Bank Reserve: {res['battery_wh']:,d} Wh (phones + LED light + NOAA radio)")
    if args.pets > 0:
        print(f"  Pet Food Reserve:       ~{res['pet_cups_food']} cups dry food + leash/carrier/meds")


if __name__ == "__main__":
    main()
