# Universal Tabletop RPGs, GMing & Campaign Craft AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: ttrpg-encounter-balance-and-pacing -->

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

### Reference: `ttrpg-encounter-balance-and-pacing/references/action-economy-and-tactics.md`

# Action Economy, Tactical Roles & Combat Pacing Reference

## 1. Monster Squad Composition (Avoid Monoculture Fights)
Combine **2–3 complementary roles** instead of 6 identical stat blocks:
- **Bruiser / Frontliner:** Holds space, pushes/grapples, threatens opportunity attacks.
- **Artillery / Controller:** Forces PCs to move (ranged snipers, area hazards, webs/fog).
- **Skirmisher / Flanker:** Mobile hit-and-run threat targeting unprotected backline.
- **Minions (1-Hit Threats):** Die to any solid hit, deal fixed chip damage, make players feel heroic while absorbing actions!

## 2. Speeding Up Slow Table Combat
- Announce **"Who's On Deck"** (*"Alex is up, Sam you're next"*).
- Roll attack + damage dice **together** in one handful.
- Use **average monster damage** for swarms/minions; roll dice only for boss haymakers.
- Call the fight early once victory is mathematically certain (*"How do you finish off the last two routing bandits?"*).

---

<!-- SKILL: ttrpg-lazy-session-prep-and-sandboxes -->

---
name: ttrpg-lazy-session-prep-and-sandboxes
description: High-impact, low-prep tabletop RPG Game Master workflow covering Lazy DM 8-step prep, prepping situations instead of railroad plots, sandbox fronts/clocks, and Session Zero safety tools. Use when planning D&D, Pathfinder, Call of Cthulhu, Blades in the Dark, or indie TTRPG sessions.
---

# Lazy GM Session Prep & Sandbox Craft

The #1 GM burnout trap is over-prepping a 10-page linear script that players derail in minute six. **Prep situations, factions, and secrets—never pre-decided outcomes.**

## 1. The 30-Minute High-Impact Session Prep (8-Step Loop)

1. **Review the Characters (2 min)**: Note each PC's current goal, bond, or hook so every player gets a spotlight moment.
2. **Craft a Strong Start (3 min)**: Open *in media res* with immediate action, a ticking problem, or an intriguing choice—skip 20 minutes of tavern small talk!
3. **Sketch 3 Potential Scenes (5 min)**: Loose situations (not fixed tracks) that can fire in any order.
4. **Write 5–7 Portable Secrets & Clues (8 min)**: Crucial truths **decoupled from specific rooms/NPCs**—drop them wherever the players actually investigate!
5. **Key 2–3 Fantastic Locations (5 min)**: Each location gets 1 memorable visual, 2 interactive features (elevation, hazard, cover, mechanism), and 1 sensory detail.
6. **Outline Faction Fronts / Progress Clocks (4 min)**: What happens in the world if the party does *nothing*? Track villain plans in 4- or 6-segment clocks.
7. **Pick Monsters/Obstacles & 2–3 Tangible Rewards (3 min)**: Mix combat, social leverage, maps, or unique consumables.

## 2. Session Zero & Table Safety
- Always establish **Campaign Tone/Premise**, **Scheduling Rules** (play if 1 player is absent?), **PvP/Loot Policy**, and **Table Safety Tools** (Lines & Veils for hard/soft limits + X-Card / Pause button for instant retcon without awkward debate).

Consult `references/lazy-gm-prep-checklist.md` for a printable 1-page session prep sheet and pointcrawl/hex sandbox structure.

### Reference: `ttrpg-lazy-session-prep-and-sandboxes/references/lazy-gm-prep-checklist.md`

# One-Page Lazy GM Session Prep Sheet & Sandbox Guide

## 1. Reusable 1-Page Session Prep Template
- **Strong Start:** *(Action, arrival, or immediate dilemma in the first 2 minutes)*
- **PC Spotlights:** *(1 hook tailored to each player character)*
- **Portable Secrets & Clues (5–7):** *(Not tied to one locked door!)*
  1. `[Clue about villain motive]`
  2. `[Clue about hidden weakness/shortcut]`
  3. `[Clue linking faction A and B]`
  4. `[Local rumor / consequence of last session]`
  5. `[Foreshadowing for next arc]`
- **Locations (2–3):** `Name | 1-sentence vibe | 2 interactive terrain elements`
- **Active Fronts / Clocks:** `[Villain/Event Clock: 2/6 segments filled]`
- **Quick NPC Bank (3 spare names + 1 trait each):** ready for improv!

## 2. Pointcrawl Sandbox Architecture (Beats Empty Hex Grinds)
Connect **6–9 distinct nodes** (settlement, ruin, faction camp, natural hazard) via **labeled paths** (safe road = 1 day, haunted shortcut = 4 hours + encounter check). Every node has: **Who lives here? What do they want? What's currently going wrong?**

---

<!-- SKILL: ttrpg-npcs-mysteries-and-table-craft -->

---
name: ttrpg-npcs-mysteries-and-table-craft
description: Playable 3-line NPC design, Justin Alexander's 3-Clue Rule for fair tabletop mysteries, fail-forward skill resolution, and spotlight sharing at the game table. Use when populating taverns/cities, designing investigative arcs, or coaching GM improvisation.
---

# NPC Craft, Fair Mysteries & Table Flow

Players remember **two vivid mannerisms and a clear motive**, not three pages of NPC ancestry.

## 1. The 3-Line Playable NPC Card
Never write essays for minor or recurring NPCs. Give every NPC exactly:
1. **Visual Hook + Voice/Mannerism**: 1 distinct silhouette detail + 1 easy-to-perform habit (*cracks knuckles, speaks softly and fast, obsessively polishes spectacles*).
2. **Immediate Want + Secret / Flaw**: What they want *this scene* and what they're hiding or afraid of.
3. **Leverage**: How the party can help, bribe, threaten, or ally with them.

## 2. The 3-Clue Rule for Mysteries (Never Gate Progress on 1 Roll!)
- **Rule:** For *any* conclusion you want players to reach, include **at least 3 independent clues** (physical evidence, witness testimony, document/magical trace). Players will miss the first, misinterpret the second, and crack the third!
- **Core Clues Are Free**: If a player searches the desk in the right room, **give them the core clue automatically**; use skill rolls to grant *bonus insight, speed, or safety*—never to brick the investigation on a rolled `2`!

## 3. Fail Forward & Spotlight Rotation
- Every failed roll must **change the situation** (succeed at a cost, trigger a complication, consume time/resources)—never *"nothing happens, try again."*
- Rotate spotlight every `5–8` real-world minutes (*"While Mira picks the lock, Jonas—what are you watching in the courtyard?"*).

Consult `references/three-clue-mystery-and-npc-cards.md` for mystery node maps, fail-forward examples, and an instant NPC generator matrix.

### Reference: `ttrpg-npcs-mysteries-and-table-craft/references/three-clue-mystery-and-npc-cards.md`

# 3-Clue Mystery Blueprint & Playable NPC Matrix

## 1. Fair Mystery Node Checklist
- **Crime / Hook Scene** -> yields 3 clues pointing to 2–3 next nodes (Suspect A, Warehouse B, Informant C).
- **Red Herrings:** Usually unnecessary! Players naturally invent their own wild theories—keep real clues clear and distinct.
- **Emergency Clue Delivery:** If players stall completely, have **the villain act** (an assassin attacks carrying a receipt, or a nervous witness seeks the party out).

## 2. Fail-Forward Skill Check Examples
| Failed Roll | Dead-End Ruling (Avoid) | Fail-Forward Ruling (Keeps Momentum) |
| :--- | :--- | :--- |
| Lockpicking fails | "The lock doesn't open." | "It clicks open—with a loud *snap* as footsteps turn the corner." |
| History/Lore fails | "You don't know anything." | "You recognize the crest as House Vane—and you know who in town *will* talk for a favor." |
| Persuasion fails | "He refuses and walks away." | "He won't do it free—he demands a risky side favor or double payment." |

---

