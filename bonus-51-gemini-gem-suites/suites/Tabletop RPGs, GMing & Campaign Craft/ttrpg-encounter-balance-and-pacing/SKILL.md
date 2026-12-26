---
name: ttrpg-encounter-balance-and-pacing
description: Tabletop RPG combat and encounter engineering covering action-economy balance, dynamic objectives beyond HP attrition, monster tactics/morale, spotlight pacing, and deterministic dice probability math. Use when designing thrilling, fair TTRPG fights or tuning difficulty across systems.
---

# TTRPG Encounter Design, Action Economy & Pacing

Most boring tabletop fights happen because two sides stand in an empty white room trading basic attacks until HP hits zero. **Action economy + dynamic objectives + interactive terrain** fix 90% of sluggish combat.

## 1. The 4 Pillars of Unforgettable Encounters

1. **Respect Action Economy Above Raw CR**: A single solo boss taking 1 turn against 4–5 PCs gets stun-locked and melted in 2 rounds! Always give bosses **minions, lair/environmental triggers, legendary/multi-phase actions, or hazard timers** so enemy-to-PC effective actions stay near `0.75x–1.25x`.
2. **Give Every Fight a Secondary Objective**: Make HP secondary—*stop the ritual in 3 rounds, rescue the hanging hostage, hold the bridge, steal the ledger before guards arrive, escape the collapsing tunnel*.
3. **Interactive Terrain & Verticality**: Include at least 2 usable features: high ground, destructible cover, choke points, slick ice/lava, chandeliers, or shifting lighting.
4. **Monster Morale & Clean Fight Endings**: Intelligent foes rarely fight to the death! Once their leader drops or `50%` fall, have survivors **surrender, bargain, flee, or sound an alarm**—trimming tedious mop-up rounds!

## 2. Deterministic Dice & Encounter Calculator
Run `scripts/ttrpg_dice_and_encounter_calc.py` (pure Python 3) to compute exact `XdY+Z` damage averages, exact success odds against any DC (normal, advantage, disadvantage), and party-vs-enemy action-economy ratios!

Consult `references/action-economy-and-tactics.md` for combat speed-up tricks, boss phase patterns, and monster tactical roles.
