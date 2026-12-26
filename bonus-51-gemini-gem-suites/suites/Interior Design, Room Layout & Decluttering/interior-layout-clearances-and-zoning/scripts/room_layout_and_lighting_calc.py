#!/usr/bin/env python3
"""
room_layout_and_lighting_calc.py — Zero-dependency Room Layout, Paint & Lighting Calculator.

Deterministically computes:
  1. Floor area (sq ft) & paintable wall area (minus doors/windows) -> exact paint gallons for N coats
  2. Recommended target lumens (ambient + task) & equivalent LED bulb count by room function
  3. Ideal area rug bounds and ergonomic 4K TV viewing distance
"""

from __future__ import annotations

import argparse
import math
from typing import Dict

LUMENS_PER_SQFT = {
    "bedroom": 15.0,
    "living": 20.0,
    "dining": 30.0,
    "office": 40.0,
    "kitchen": 45.0,
    "bathroom": 50.0,
}


def calc_room_metrics(
    length_ft: float,
    width_ft: float,
    height_ft: float = 8.5,
    room_type: str = "living",
    doors: int = 1,
    windows: int = 2,
    coats: int = 2,
    tv_inches: float = 55.0,
) -> Dict[str, float]:
    if length_ft <= 0 or width_ft <= 0 or height_ft <= 0 or coats <= 0:
        raise ValueError("Room dimensions and paint coats must be > 0.")
    if doors < 0 or windows < 0:
        raise ValueError("Door and window counts must be >= 0.")
    if room_type.lower() not in LUMENS_PER_SQFT:
        raise ValueError(f"Unsupported room type: {room_type}")

    floor_sqft = round(length_ft * width_ft, 1)
    gross_wall_sqft = 2.0 * (length_ft + width_ft) * height_ft
    deductions = doors * 20.0 + windows * 15.0
    net_wall_sqft = max(0.0, round(gross_wall_sqft - deductions, 1))
    # Standard 350 sq ft coverage per gallon per coat
    paint_gallons = math.ceil((net_wall_sqft * coats) / 350.0) if net_wall_sqft > 0 else 0

    target_lumens = int(round(floor_sqft * LUMENS_PER_SQFT[room_type.lower()]))
    bulbs_800lm = max(1, math.ceil(target_lumens / 800.0))

    # Rug: leave 1.5 ft border on each side where possible
    rug_l = max(3.0, round(length_ft - 3.0, 1))
    rug_w = max(2.0, round(width_ft - 3.0, 1))

    # Ergonomic 4K TV viewing range: 1.2x - 1.6x screen diagonal (in feet)
    tv_min_ft = round((tv_inches * 1.2) / 12.0, 1)
    tv_max_ft = round((tv_inches * 1.6) / 12.0, 1)

    return {
        "floor_sqft": floor_sqft,
        "net_wall_sqft": net_wall_sqft,
        "paint_gallons": paint_gallons,
        "target_lumens": target_lumens,
        "bulbs_800lm": bulbs_800lm,
        "rug_max_l_ft": rug_l,
        "rug_max_w_ft": rug_w,
        "tv_min_ft": tv_min_ft,
        "tv_max_ft": tv_max_ft,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Interior Room Layout, Paint & Lighting Calculator")
    parser.add_argument("--length", type=float, default=14.0, help="Room length in feet")
    parser.add_argument("--width", type=float, default=12.0, help="Room width in feet")
    parser.add_argument("--height", type=float, default=8.5, help="Ceiling height in feet")
    parser.add_argument("--type", dest="room_type", choices=sorted(LUMENS_PER_SQFT.keys()), default="living")
    parser.add_argument("--doors", type=int, default=1)
    parser.add_argument("--windows", type=int, default=2)
    parser.add_argument("--coats", type=int, default=2)
    parser.add_argument("--tv", type=float, default=55.0, help="TV diagonal in inches")
    args = parser.parse_args()

    res = calc_room_metrics(args.length, args.width, args.height, args.room_type, args.doors, args.windows, args.coats, args.tv)
    print(f"=== ROOM PLAN ({args.length}x{args.width} ft {args.room_type.title()} | {res['floor_sqft']} sq ft) ===")
    print(f"  Paintable Walls:   {res['net_wall_sqft']} sq ft -> {res['paint_gallons']} gal ({args.coats} coats @ 350 sq ft/gal)")
    print(f"  Lighting Target:   {res['target_lumens']:,d} lumens (~{res['bulbs_800lm']} x 800lm LED bulbs across 3 layers)")
    print(f"  Max Rug Footprint: up to {res['rug_max_w_ft']} x {res['rug_max_l_ft']} ft (keeps 18 in wall border)")
    print(f"  {args.tv:g}\" 4K TV Sweet Spot: {res['tv_min_ft']}–{res['tv_max_ft']} ft seating distance (center ~42\" high)")


if __name__ == "__main__":
    main()
