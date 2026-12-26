---
name: gamedesign-progression-and-economy
description: Mathematical RPG progression, XP/leveling curves, loot tables, drop-rate pity systems, crafting faucets and sinks, build synergies, and deterministic combat balance simulation. Use when tuning game economies, stats, XP curves, or drop tables without broken power creep.
---

# Game Progression, Economy Math & Balance Simulation

Never tune RPG numbers, DPS, XP curves, or drop rates by gut feeling! Pair clear mathematical structures with deterministic simulation.

## 1. Healthy Progression Curves

- **Early Hook, Steady Climb**: Fast initial level-ups (`1–5`) teach new systems immediately; mid-game settles into steady polynomial scaling (`XP(L) = base * L^1.5` to `L^1.8`)—avoid steep exponential walls (`2^L`) that force miserable grinding.
- **Horizontal > Pure Vertical Power**: Pure `+5% damage` upgrades feel invisible; prioritize **horizontal unlocks** (new combos, elemental interactions, traversal tools, build-defining relics) that change *how* you play!
- **Diminishing Returns on Defense/Armor**: Use hyperbolic mitigation (`Reduction = Armor / (Armor + K)`) so stacking armor never reaches broken `100%` invulnerability!

## 2. Faucets, Sinks & Anti-Frustration Loot Design

- **Faucets vs. Sinks**: Every currency entering the economy (monster drops, quests, selling) needs meaningful sinks (consumables, crafting catalysts, cosmetic housing, respecs, repairs) so late-game gold doesn't become worthless inflation.
- **Bad-Luck Protection (Pity / Pseudo-Random Distribution)**: A flat `1%` drop leaves `~13%` of players empty-handed after 200 tries! Add soft pity escalation or token exchange currencies so dedication is always respected.

## 3. Deterministic Balance Simulator

Run `scripts/game_balance_sim.py` (pure Python 3) to run Monte Carlo DPS/Time-to-Kill (TTK) combat simulations, generate XP curve tables, and verify real loot drop-rate percentiles (`p50 / p90 / p99`)!

Consult `references/economy-and-balance-formulas.md` for proven RPG scaling equations.
