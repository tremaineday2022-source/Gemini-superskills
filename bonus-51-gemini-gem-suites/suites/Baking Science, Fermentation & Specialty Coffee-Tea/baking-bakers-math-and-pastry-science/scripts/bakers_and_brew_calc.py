#!/usr/bin/env python3
"""
bakers_and_brew_calc.py — Zero-dependency Baker's Percentage, Pan Scaling & Coffee/Tea Brew Calculator.

Deterministically computes:
  1. Exact gram weights for bread/sourdough doughs AND true total hydration accounting for starter hydration
  2. Exact pan-area scaling multiplier between round/rectangular baking pans
  3. Exact coffee/tea gram-to-water brew weights by method
"""

from __future__ import annotations

import argparse
import math
from typing import Dict

BREW_RATIOS = {
    "espresso": 2.0,
    "aeropress": 14.0,
    "pourover": 16.0,
    "french_press": 15.0,
    "cold_brew_concentrate": 8.0,
}


def calc_dough(
    flour_g: float,
    hydration_pct: float,
    salt_pct: float = 2.0,
    starter_pct: float = 20.0,
    starter_hydration_pct: float = 100.0,
) -> Dict[str, float]:
    if flour_g <= 0 or hydration_pct <= 0 or salt_pct < 0 or starter_pct < 0 or starter_hydration_pct <= 0:
        raise ValueError("Flour, hydration, and starter hydration must be > 0; salt and starter >= 0.")
    water_g = flour_g * (hydration_pct / 100.0)
    salt_g = flour_g * (salt_pct / 100.0)
    starter_g = flour_g * (starter_pct / 100.0)

    # Split starter into its flour & water parts for exact true hydration!
    st_flour = starter_g / (1.0 + starter_hydration_pct / 100.0)
    st_water = starter_g - st_flour

    total_flour = flour_g + st_flour
    total_water = water_g + st_water
    true_hydration = (total_water / total_flour) * 100.0
    total_weight = flour_g + water_g + salt_g + starter_g

    return {
        "flour_g": round(flour_g, 1),
        "water_g": round(water_g, 1),
        "salt_g": round(salt_g, 1),
        "starter_g": round(starter_g, 1),
        "total_dough_g": round(total_weight, 1),
        "true_hydration_pct": round(true_hydration, 1),
    }


def pan_area(shape: str, dim1: float, dim2: float = 0.0) -> float:
    if dim1 <= 0:
        raise ValueError("Pan dimension must be > 0.")
    if shape == "round":
        return math.pi * ((dim1 / 2.0) ** 2)
    if shape == "rect":
        if dim2 <= 0:
            raise ValueError("Rectangular pan requires both length and width > 0.")
        return dim1 * dim2
    raise ValueError(f"Unknown shape: {shape}")


def pan_scale_factor(from_shape: str, from_d1: float, to_shape: str, to_d1: float, from_d2: float = 0.0, to_d2: float = 0.0) -> float:
    a1 = pan_area(from_shape, from_d1, from_d2)
    a2 = pan_area(to_shape, to_d1, to_d2)
    return round(a2 / a1, 3)


def calc_coffee(coffee_g: float, method: str = "pourover") -> Dict[str, float]:
    if coffee_g <= 0:
        raise ValueError("Coffee dose must be > 0.")
    m = method.lower()
    if m not in BREW_RATIOS:
        raise ValueError(f"Unknown brew method: {method}")
    ratio = BREW_RATIOS[m]
    water_ml = round(coffee_g * ratio, 1)
    # Coffee grounds absorb roughly ~2x their dry weight in water (filter methods)
    yield_ml = round(water_ml if m == "espresso" else max(0.0, water_ml - coffee_g * 2.0), 1)
    return {"coffee_g": coffee_g, "ratio": ratio, "water_ml": water_ml, "approx_yield_ml": yield_ml}


def main() -> None:
    parser = argparse.ArgumentParser(description="Baker's Percentage, Pan Scaling & Coffee Brew Calculator")
    parser.add_argument("--flour", type=float, default=500.0)
    parser.add_argument("--hydration", type=float, default=70.0)
    parser.add_argument("--salt", type=float, default=2.0)
    parser.add_argument("--starter", type=float, default=20.0)
    parser.add_argument("--starter-hyd", type=float, default=100.0)
    parser.add_argument("--from-round", type=float, default=8.0)
    parser.add_argument("--to-round", type=float, default=9.0)
    parser.add_argument("--coffee-g", type=float, default=20.0)
    parser.add_argument("--method", choices=sorted(BREW_RATIOS.keys()), default="pourover")
    args = parser.parse_args()

    d = calc_dough(args.flour, args.hydration, args.salt, args.starter, args.starter_hyd)
    sf = pan_scale_factor("round", args.from_round, "round", args.to_round)
    c = calc_coffee(args.coffee_g, args.method)

    print(f"[DOUGH | {d['total_dough_g']}g total | True Hydration: {d['true_hydration_pct']}%]")
    print(f"  Flour: {d['flour_g']}g | Water: {d['water_g']}g | Salt: {d['salt_g']}g | Starter ({args.starter_hyd:g}%): {d['starter_g']}g")
    print(f"[PAN SCALE | {args.from_round:g}\" round -> {args.to_round:g}\" round] Multiply recipe by {sf}x")
    print(f"[COFFEE | {args.method} 1:{c['ratio']:g}] {c['coffee_g']}g coffee -> {c['water_ml']} ml water (est. cup yield ~{c['approx_yield_ml']} ml)")


if __name__ == "__main__":
    main()
