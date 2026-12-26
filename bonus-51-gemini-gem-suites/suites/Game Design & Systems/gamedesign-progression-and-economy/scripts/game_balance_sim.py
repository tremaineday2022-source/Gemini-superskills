#!/usr/bin/env python3
"""
game_balance_sim.py — Zero-dependency Deterministic Game Balance & Economy Simulator.

Eliminates guesswork in RPG / action-game tuning:
  1. Hyperbolic armor & Monte Carlo combat Time-to-Kill (TTK) & win-rate simulator
  2. Polynomial XP leveling curve table generator
  3. Loot drop-rate & soft-pity percentile analyzer (p50, p90, p99 runs required)
"""

from __future__ import annotations

import argparse
import random
import statistics
from typing import List, Tuple


def effective_damage(raw_dmg: float, armor: float, armor_k: float = 100.0) -> float:
    mitigation = armor_k / (armor_k + max(armor, 0.0))
    return raw_dmg * mitigation


def simulate_combat(
    player_hp: float = 220.0,
    player_dps_hit: float = 28.0,
    player_aps: float = 1.4,
    player_crit: float = 0.20,
    player_crit_mult: float = 1.75,
    player_armor: float = 40.0,
    enemy_hp: float = 380.0,
    enemy_dps_hit: float = 24.0,
    enemy_aps: float = 0.85,
    enemy_armor: float = 55.0,
    trials: int = 1000,
    seed: int = 42,
) -> Tuple[float, float, float]:
    rng = random.Random(seed)
    wins = 0
    win_ttks: List[float] = []
    hp_left_pcts: List[float] = []

    p_cd = 1.0 / player_aps
    e_cd = 1.0 / enemy_aps

    for _ in range(trials):
        p_hp, e_hp = player_hp, enemy_hp
        t, next_p, next_e = 0.0, p_cd, e_cd
        while p_hp > 0 and e_hp > 0 and t < 600.0:
            if next_p <= next_e:
                t = next_p
                dmg = player_dps_hit * rng.uniform(0.9, 1.1)
                if rng.random() < player_crit:
                    dmg *= player_crit_mult
                e_hp -= effective_damage(dmg, enemy_armor)
                next_p += p_cd
            else:
                t = next_e
                dmg = enemy_dps_hit * rng.uniform(0.9, 1.1)
                p_hp -= effective_damage(dmg, player_armor)
                next_e += e_cd
        if e_hp <= 0:
            wins += 1
            win_ttks.append(t)
            hp_left_pcts.append(max(0.0, p_hp) / player_hp * 100.0)

    win_rate = wins / trials * 100.0
    avg_ttk = statistics.mean(win_ttks) if win_ttks else 0.0
    avg_hp_left = statistics.mean(hp_left_pcts) if hp_left_pcts else 0.0
    return win_rate, avg_ttk, avg_hp_left


def xp_curve(max_level: int = 10, base: float = 100.0, exponent: float = 1.6) -> List[Tuple[int, int, int]]:
    rows = []
    cum = 0
    for lvl in range(1, max_level + 1):
        req = int(round(base * (lvl ** exponent)))
        cum += req
        rows.append((lvl, req, cum))
    return rows


def simulate_loot(drop_rate: float = 0.05, pity_start: int = 20, pity_step: float = 0.04, trials: int = 5000, seed: int = 42) -> Tuple[int, int, int]:
    rng = random.Random(seed)
    counts: List[int] = []
    for _ in range(trials):
        runs = 0
        while True:
            runs += 1
            p = drop_rate + (max(0, runs - pity_start) * pity_step if pity_start > 0 else 0.0)
            if rng.random() < min(1.0, p):
                counts.append(runs)
                break
    counts.sort()
    p50 = counts[int(0.50 * len(counts))]
    p90 = counts[int(0.90 * len(counts))]
    p99 = counts[int(0.99 * len(counts))]
    return p50, p90, p99


def main() -> None:
    parser = argparse.ArgumentParser(description="Deterministic Game Balance, XP Curve & Loot Pity Simulator")
    parser.add_argument("--mode", choices=["all", "combat", "xp", "loot"], default="all")
    parser.add_argument("--drop-rate", type=float, default=0.05)
    parser.add_argument("--pity-start", type=int, default=20)
    args = parser.parse_args()

    if args.mode in ("all", "combat"):
        wr, ttk, hpl = simulate_combat()
        print(f"[COMBAT SIM | 1,000 trials] Win Rate: {wr:.1f}% | Avg TTK: {ttk:.2f}s | Avg Player HP Left: {hpl:.1f}%")

    if args.mode in ("all", "xp"):
        print("[XP CURVE | base=100, exp=1.6]")
        for lvl, req, cum in xp_curve(10):
            print(f"  Lv {lvl:2d} -> {lvl+1:2d}: {req:6,d} XP (Cumulative: {cum:7,d})")

    if args.mode in ("all", "loot"):
        raw50, raw90, raw99 = simulate_loot(args.drop_rate, pity_start=0)
        pit50, pit90, pit99 = simulate_loot(args.drop_rate, pity_start=args.pity_start)
        print(f"[LOOT SIM | base p={args.drop_rate:.1%}]")
        print(f"  No Pity:   p50={raw50} runs | p90={raw90} runs | p99={raw99} runs")
        print(f"  Soft Pity: p50={pit50} runs | p90={pit90} runs | p99={pit99} runs (pity starts at run {args.pity_start})")


if __name__ == "__main__":
    main()
