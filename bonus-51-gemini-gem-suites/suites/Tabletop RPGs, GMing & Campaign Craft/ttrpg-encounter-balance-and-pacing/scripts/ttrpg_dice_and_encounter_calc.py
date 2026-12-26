#!/usr/bin/env python3
"""
ttrpg_dice_and_encounter_calc.py — Zero-dependency TTRPG Dice Probability & Action-Economy Calculator.

Deterministically computes:
  1. Exact mean, min, max, and standard deviation for any XdY+Z dice expression
  2. Exact probability of rolling >= target DC on 1d20+mod (Normal, Advantage, Disadvantage)
  3. Party vs. Enemy action-economy ratio and encounter pacing diagnosis
"""

from __future__ import annotations

import argparse
import math
import re
from typing import Dict

DICE_RE = re.compile(r"^\s*(\d+)d(\d+)([+-]\d+)?\s*$", re.IGNORECASE)


def dice_stats(expr: str) -> Dict[str, float]:
    m = DICE_RE.match(expr)
    if not m:
        raise ValueError(f"Invalid dice expression: {expr!r} (expected e.g. '3d6+4' or '1d20')")
    count = int(m.group(1))
    sides = int(m.group(2))
    mod = int(m.group(3) or 0)
    if count <= 0 or sides <= 1:
        raise ValueError("Dice count must be >= 1 and sides must be >= 2.")
    mean = count * (sides + 1) / 2.0 + mod
    var = count * ((sides ** 2 - 1) / 12.0)
    return {
        "count": count,
        "sides": sides,
        "mod": mod,
        "min": count + mod,
        "max": count * sides + mod,
        "mean": round(mean, 2),
        "std_dev": round(math.sqrt(var), 2),
    }


def d20_dc_odds(dc: int, modifier: int = 0) -> Dict[str, float]:
    # Exact probability on a fair 20-sided die (not counting auto-fail/auto-crit house rules)
    needed = dc - modifier
    if needed <= 1:
        p_norm = 1.0
    elif needed > 20:
        p_norm = 0.0
    else:
        p_norm = (21 - needed) / 20.0
    p_fail = 1.0 - p_norm
    p_adv = 1.0 - (p_fail ** 2)
    p_dis = p_norm ** 2
    return {
        "normal": round(p_norm, 4),
        "advantage": round(p_adv, 4),
        "disadvantage": round(p_dis, 4),
    }


def action_economy_check(pc_actions: int, enemy_actions: int) -> Dict[str, object]:
    if pc_actions <= 0 or enemy_actions <= 0:
        raise ValueError("Action counts must be > 0.")
    ratio = round(enemy_actions / pc_actions, 2)
    if ratio < 0.6:
        verdict = "PARTY STEAMROLL RISK — add minions, lair actions, or a terrain clock"
    elif ratio <= 1.35:
        verdict = "BALANCED TACTICAL SWEET SPOT"
    else:
        verdict = "SWARM / LETHAL RISK — stagger reinforcements in waves or use 1-HP minions"
    return {"ratio": ratio, "verdict": verdict}


def main() -> None:
    parser = argparse.ArgumentParser(description="TTRPG Dice Probability & Encounter Action-Economy Calculator")
    parser.add_argument("--dice", default="2d8+4", help="Dice expression e.g. 8d6, 2d8+4")
    parser.add_argument("--dc", type=int, default=15, help="Target DC for 1d20 check")
    parser.add_argument("--mod", type=int, default=4, help="Check modifier for 1d20")
    parser.add_argument("--pc-actions", type=int, default=4, help="Total party actions per round")
    parser.add_argument("--enemy-actions", type=int, default=5, help="Total enemy actions per round")
    args = parser.parse_args()

    ds = dice_stats(args.dice)
    odds = d20_dc_odds(args.dc, args.mod)
    ae = action_economy_check(args.pc_actions, args.enemy_actions)

    print(f"[DICE STATS | {args.dice}] Mean: {ds['mean']} | Range: {ds['min']}–{ds['max']} | StdDev: {ds['std_dev']}")
    print(f"[1d20{args.mod:+d} vs DC {args.dc}] Normal: {odds['normal']*100:.1f}% | Advantage: {odds['advantage']*100:.1f}% | Disadvantage: {odds['disadvantage']*100:.1f}%")
    print(f"[ACTION ECONOMY | {args.enemy_actions} enemy / {args.pc_actions} PC = {ae['ratio']}x] {ae['verdict']}")


if __name__ == "__main__":
    main()
