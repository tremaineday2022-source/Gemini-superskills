#!/usr/bin/env python3
"""
recipe_scaler_and_macros.py — Zero-dependency Recipe Scaler, Macro Estimator & Aisle-Sorted Grocery Builder.

Scales recipe ingredients cleanly to any serving count, estimates calories/protein/carbs/fat
per serving, and groups items by grocery aisle so nothing gets missed.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from typing import Dict, List


SAMPLE_RECIPE = {
    "name": "Garlic-Lemon Sheet-Pan Chicken & Rice Bowls",
    "base_servings": 2,
    "ingredients": [
        {"name": "Chicken thighs (boneless)", "qty": 340, "unit": "g", "aisle": "Meat & Protein", "kcal": 610, "p": 68, "c": 0, "f": 36},
        {"name": "Jasmine rice (dry)", "qty": 150, "unit": "g", "aisle": "Grains & Pantry", "kcal": 540, "p": 10, "c": 120, "f": 1},
        {"name": "Broccoli florets", "qty": 250, "unit": "g", "aisle": "Produce", "kcal": 85, "p": 7, "c": 16, "f": 1},
        {"name": "Olive oil", "qty": 1.5, "unit": "tbsp", "aisle": "Oils & Condiments", "kcal": 180, "p": 0, "c": 0, "f": 21},
        {"name": "Lemon", "qty": 1.0, "unit": "whole", "aisle": "Produce", "kcal": 20, "p": 0.5, "c": 6, "f": 0},
        {"name": "Plain Greek yogurt (sauce)", "qty": 100, "unit": "g", "aisle": "Dairy", "kcal": 60, "p": 10, "c": 4, "f": 0.5},
    ],
}


def scale_recipe(recipe: Dict, target_servings: int) -> Dict:
    factor = target_servings / float(recipe["base_servings"])
    scaled_items: List[Dict] = []
    totals = {"kcal": 0.0, "p": 0.0, "c": 0.0, "f": 0.0}
    for ing in recipe["ingredients"]:
        qty = round(ing["qty"] * factor, 2)
        scaled_items.append({**ing, "scaled_qty": qty})
        for k in totals:
            totals[k] += ing[k] * factor
    per_serving = {k: round(v / target_servings, 1) for k, v in totals.items()}
    return {
        "name": recipe["name"],
        "servings": target_servings,
        "factor": round(factor, 2),
        "ingredients": scaled_items,
        "per_serving": per_serving,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Recipe Scaler, Macro Estimator & Aisle-Sorted Grocery List")
    parser.add_argument("--servings", type=int, default=4, help="Target servings")
    args = parser.parse_args()

    res = scale_recipe(SAMPLE_RECIPE, args.servings)
    ps = res["per_serving"]
    print(f"=== {res['name']} (Scaled {res['factor']}x -> {res['servings']} servings) ===")
    print(f"Est. Per Serving: {ps['kcal']} kcal | Protein: {ps['p']}g | Carbs: {ps['c']}g | Fat: {ps['f']}g")
    print("\nAisle-Sorted Grocery List:")
    by_aisle = defaultdict(list)
    for item in res["ingredients"]:
        by_aisle[item["aisle"]].append(f"{item['scaled_qty']} {item['unit']} {item['name']}")
    for aisle in sorted(by_aisle):
        print(f"  [{aisle}]")
        for line in by_aisle[aisle]:
            print(f"    - {line}")


if __name__ == "__main__":
    main()
