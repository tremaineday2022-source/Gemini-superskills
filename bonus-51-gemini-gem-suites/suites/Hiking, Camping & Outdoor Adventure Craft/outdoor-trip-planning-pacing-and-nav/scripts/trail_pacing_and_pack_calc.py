#!/usr/bin/env python3
"""
trail_pacing_and_pack_calc.py — Zero-dependency Trail Pacing (Naismith) & Pack Weight Calculator.

Deterministically computes:
  1. Elevation-adjusted round-trip hiking time (Naismith's rule + pack-weight & break buffers)
  2. Latest safe turnaround hour given start time and sunset hour (with 1h daylight buffer)
  3. Total pack weight breakdown (base weight + water @ 2.2 lb/L + food @ ~1.75 lb/day / 3000 kcal)
"""

from __future__ import annotations

import argparse
from typing import Dict


def calc_hike_time(
    distance_mi: float,
    elev_gain_ft: float,
    base_mph: float = 2.5,
    pack_lb: float = 15.0,
    break_min: float = 45.0,
) -> Dict[str, float]:
    if distance_mi <= 0 or elev_gain_ft < 0 or base_mph <= 0 or pack_lb < 0 or break_min < 0:
        raise ValueError("Distance and pace must be > 0; elevation, pack weight, and breaks must be >= 0.")
    # Apply modest slowdown for heavy backpacking loads (>20 lb)
    pack_mult = 1.0 + max(0.0, (pack_lb - 20.0) * 0.008)
    flat_hrs = (distance_mi / base_mph) * pack_mult
    climb_hrs = (elev_gain_ft / 1000.0) * 0.5 * pack_mult
    moving_hrs = flat_hrs + climb_hrs
    total_hrs = moving_hrs + (break_min / 60.0)
    return {
        "moving_hrs": round(moving_hrs, 2),
        "total_hrs": round(total_hrs, 2),
        "pack_mult": round(pack_mult, 3),
    }


def calc_turnaround_clock(start_hour_24: float, sunset_hour_24: float, safety_buffer_hrs: float = 1.0) -> Dict[str, float]:
    if not (0.0 <= start_hour_24 < 24.0) or not (0.0 < sunset_hour_24 <= 24.0):
        raise ValueError("Hours must be within valid 24-hour clock bounds.")
    safe_return = sunset_hour_24 - safety_buffer_hrs
    if safe_return <= start_hour_24:
        raise ValueError("Safe return deadline must be after start hour.")
    available_hrs = safe_return - start_hour_24
    # Outbound climb usually takes ~55% of total time; turn back no later than 55% of safe daylight window
    turnaround_hr = start_hour_24 + available_hrs * 0.55
    return {
        "available_hrs": round(available_hrs, 2),
        "turnaround_hr_24": round(turnaround_hr, 2),
        "safe_return_hr_24": round(safe_return, 2),
    }


def calc_pack_weight(base_lb: float, water_liters: float, days: float, food_lb_per_day: float = 1.75) -> Dict[str, float]:
    if base_lb < 0 or water_liters < 0 or days <= 0 or food_lb_per_day < 0:
        raise ValueError("Days must be > 0 and weights must be >= 0.")
    water_lb = water_liters * 2.205
    food_lb = days * food_lb_per_day
    total_lb = base_lb + water_lb + food_lb
    return {
        "base_lb": round(base_lb, 1),
        "water_lb": round(water_lb, 1),
        "food_lb": round(food_lb, 1),
        "total_lb": round(total_lb, 1),
    }


def fmt_hr(hr_float: float) -> str:
    h = int(hr_float)
    m = int(round((hr_float - h) * 60))
    if m == 60:
        h += 1
        m = 0
    return f"{h:02d}:{m:02d}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Trail Pacing (Naismith) & Pack Weight Calculator")
    parser.add_argument("--miles", type=float, default=7.0)
    parser.add_argument("--gain-ft", type=float, default=2000.0)
    parser.add_argument("--pace", type=float, default=2.5)
    parser.add_argument("--base-lb", type=float, default=12.0)
    parser.add_argument("--water-l", type=float, default=2.5)
    parser.add_argument("--days", type=float, default=1.0)
    parser.add_argument("--start-hr", type=float, default=8.0)
    parser.add_argument("--sunset-hr", type=float, default=18.5)
    args = parser.parse_args()

    pw = calc_pack_weight(args.base_lb, args.water_l, args.days)
    ht = calc_hike_time(args.miles, args.gain_ft, args.pace, pw["total_lb"])
    ta = calc_turnaround_clock(args.start_hr, args.sunset_hr)

    print(f"[HIKE PACING | {args.miles} mi + {args.gain_ft:g} ft gain @ {args.pace} mph] Moving: {ht['moving_hrs']}h | With breaks: {ht['total_hrs']}h")
    print(f"[DAYLIGHT SAFETY | Start {fmt_hr(args.start_hr)} | Sunset {fmt_hr(args.sunset_hr)}] Safe Return: {fmt_hr(ta['safe_return_hr_24'])} | Hard Turnaround: {fmt_hr(ta['turnaround_hr_24'])}")
    print(f"[PACK WEIGHT] Base: {pw['base_lb']} lb + Water ({args.water_l}L): {pw['water_lb']} lb + Food: {pw['food_lb']} lb = TOTAL {pw['total_lb']} lb")


if __name__ == "__main__":
    main()
