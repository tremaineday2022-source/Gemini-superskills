#!/usr/bin/env python3
"""
print_tolerance_and_cost_calc.py — Zero-dependency 3D Printing & Maker Electronics Calculator.

Deterministically computes:
  1. FDM / Resin print weight (g) & material cost from model volume (cm^3)
  2. Mechanical fit shaft/hole dimensions using proven FDM/Resin clearance offsets
  3. Safe LED current-limiting resistor (Ohms, nearest standard E12 value, and power dissipation)
"""

from __future__ import annotations

import argparse
from typing import Dict, Tuple

DENSITIES = {"pla": 1.24, "petg": 1.27, "abs": 1.04, "asa": 1.07, "tpu": 1.21, "resin": 1.15}
CLEARANCES = {
    "fdm_press": 0.12,
    "fdm_snug": 0.22,
    "fdm_moving": 0.35,
    "resin_snug": 0.15,
    "resin_moving": 0.25,
}
E12_BASE = [10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82]


def nearest_e12_up(ohms: float) -> int:
    for exp in range(0, 6):
        mult = 10 ** exp
        for b in E12_BASE:
            val = b * mult
            if val >= ohms:
                return val
    return int(round(ohms))


def calc_print_cost(volume_cm3: float, material: str, price_per_kg: float) -> Tuple[float, float]:
    density = DENSITIES[material.lower()]
    grams = volume_cm3 * density
    cost = (grams / 1000.0) * price_per_kg
    return round(grams, 1), round(cost, 2)


def calc_fit_hole(shaft_mm: float, fit_type: str) -> Tuple[float, float]:
    cl = CLEARANCES[fit_type]
    return round(shaft_mm + 2.0 * cl, 2), cl


def calc_led_resistor(v_supply: float, v_led: float, current_ma: float) -> Dict[str, float]:
    if v_supply <= v_led:
        raise ValueError("Supply voltage must exceed LED forward voltage!")
    amps = current_ma / 1000.0
    exact_r = (v_supply - v_led) / amps
    std_r = nearest_e12_up(exact_r)
    actual_ma = ((v_supply - v_led) / std_r) * 1000.0
    watts = ((v_supply - v_led) ** 2) / std_r
    return {
        "exact_ohms": round(exact_r, 1),
        "std_e12_ohms": std_r,
        "actual_ma": round(actual_ma, 1),
        "watts": round(watts, 3),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="3D Printing Tolerance/Cost & LED Resistor Calculator")
    parser.add_argument("--vol-cm3", type=float, default=65.0)
    parser.add_argument("--mat", choices=sorted(DENSITIES.keys()), default="pla")
    parser.add_argument("--price-kg", type=float, default=22.0)
    parser.add_argument("--shaft-mm", type=float, default=10.0)
    parser.add_argument("--fit", choices=sorted(CLEARANCES.keys()), default="fdm_snug")
    parser.add_argument("--v-sup", type=float, default=5.0)
    parser.add_argument("--v-led", type=float, default=2.0)
    parser.add_argument("--led-ma", type=float, default=15.0)
    args = parser.parse_args()

    grams, cost = calc_print_cost(args.vol_cm3, args.mat, args.price_kg)
    hole_mm, cl = calc_fit_hole(args.shaft_mm, args.fit)
    led = calc_led_resistor(args.v_sup, args.v_led, args.led_ma)

    print(f"[PRINT ESTIMATE | {args.vol_cm3} cm^3 {args.mat.upper()} @ ${args.price_kg}/kg] Weight: {grams}g | Cost: ${cost:.2f}")
    print(f"[FIT TOLERANCE  | {args.shaft_mm}mm shaft, {args.fit} (+/-{cl}mm/side)] Target Hole ID: {hole_mm} mm")
    print(f"[LED RESISTOR   | {args.v_sup}V supply, {args.v_led}V LED @ {args.led_ma}mA] Exact: {led['exact_ohms']} Ω -> Use E12 {led['std_e12_ohms']} Ω (actual {led['actual_ma']}mA, {led['watts']}W)")


if __name__ == "__main__":
    main()
