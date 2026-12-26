# Universal Game Design & Systems Mastery Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: gamedesign-combat-and-bosses -->

---
name: gamedesign-combat-and-bosses
description: Action, RPG, and turn-based combat design covering readable enemy telegraphs, spacing/resource tension, status synergy, enemy role ecosystems, and unforgettable multi-phase boss encounters. Use when designing combat systems, weapons, enemy rosters, or boss fights.
---

# Combat Systems, Enemy Ecosystems & Boss Design

Great combat is a **readable conversation**—every hit feels fair when the player loses and triumphant when they master the rhythm.

## 1. Fair Readability & Telegraphing Rules

- **Distinct Silhouette + Audio Cue**: Every dangerous attack telegraphs through an unmistakable pose windup (`300–650 ms`), color-coded flash (e.g., gold = parryable, crimson = unblockable dodge-only), and rising audio cue.
- **No Cheap Off-Screen Snipes**: Off-screen enemies telegraph audibly or wait for attack tokens before lunging; never punish players for camera blind spots.
- **Risk-Reward Resource Tension**: Force meaningful trade-offs—shared Stamina between attacking and dodging, Risk-to-Heal windows, or aggressive meter-building that rewards stepping into danger.

## 2. The Enemy Chessboard (4 Complementary Roles)

Never fight 10 identical HP sponges—combine **2–3 contrasting enemy archetypes** per arena:
1. **Rusher / Pressure**: Forces movement and breaks camping.
2. **Anchor / Tank**: Holds space, shields allies, punishes greedy button-mashing.
3. **Artillery / Zone Control**: Paints hazards or ranged fire, forcing cover and repositioning.
4. **Disruptor / Support**: Buffs/heals allies—creates an immediate high-priority target!

## 3. Memorable Multi-Phase Boss Architecture

- **Phase 1 (Teach the Grammar)**: Clear, honest signature combos at readable cadence; reward learning punish windows.
- **Phase 2 (`~50–60% HP` — Twist & Escalation)**: Dramatic arena/aura shift; combine Phase 1 moves into trickier follow-ups or introduce 1 signature arena mechanic—never just double HP and spam AoEs!
- **Final Climax Beat**: High-intensity desperation exchange where mastering every lesson from Phases 1–2 delivers a cathartic finish.

Consult `references/combat-archetypes-and-boss-sheet.md` for combat design worksheets.

### Reference: `gamedesign-combat-and-bosses/references/combat-archetypes-and-boss-sheet.md`

# Combat Archetypes & Boss Design Worksheet

## 1. Weapon / Class Differentiation Axes
Differentiate every weapon or class across **4 orthogonal levers** (not just "+5% damage"):
1. **Range & Arc** (thrust spear vs. sweeping greatsword vs. twin daggers)
2. **Commitment Window** (fast cancelable jabs vs. slow hyper-armor swings)
3. **Resource Signature** (builds gauge, consumes ammo/heat, drains HP)
4. **Unique Mechanic** (deflect counter, elemental detonation, grapple pull)

## 2. Boss Encounter Audit Checklist
- [ ] Does every attack have a visually + audibly distinct telegraph?
- [ ] Are there clear punish windows after heavy combos?
- [ ] Does Phase 2 change the *rhythm or arena* meaningfully rather than just inflating damage?
- [ ] Does the boss arena match the fight's mobility (pillars for ranged cover, wide sightlines for dashes)?

---

<!-- SKILL: gamedesign-core-loops-and-feel -->

---
name: gamedesign-core-loops-and-feel
description: Core gameplay loop architecture and tactile game feel ("juice") covering micro/macro loops, anticipation-impact-follow-through, hit-stop, input buffering, coyote time, camera shake, and audio-visual feedback. Use when designing games, fixing floaty or unresponsive gameplay, or structuring engaging player loops.
---

# Core Gameplay Loops & Tactile Game Feel ("Juice")

A great game feels magical in the **first 30 seconds of moving, jumping, or swinging**—even with untextured grey boxes. Master both macro engagement loops and millisecond-level game feel.

## 1. The 3-Layer Gameplay Loop Architecture

- **Micro Loop (`5–30 seconds` — The Moment-to-Moment Toy)**: Observe → Decide → Act → Visceral Feedback (e.g., spot enemy telegraph → parry → spark + hit-stop + stagger counter). *If the 30-second loop isn't fun, no amount of story or graphics saves the game!*
- **Meso Loop (`5–25 minutes` — Run / Dungeon / Encounter)**: Explore → Spend resources under tension → Clear climax/boss → Extract/Upgrade.
- **Macro Loop (`Hours / Campaign`)**: Unlock new abilities/build synergies → Master deeper mechanics → Transform world or endgame progression.

## 2. The 6 Pillars of Responsive Game Feel ("Juice")

1. **Zero-Latency Controls + Forgiveness Timers**:
   - **Coyote Time (`80–120 ms`)**: Allow jumping briefly *after* stepping off a ledge.
   - **Input Buffering (`100–150 ms`)**: Queue a jump/dodge/attack pressed slightly before landing or recovery ends so inputs never feel "eaten."
2. **Anticipation → Impact → Follow-Through**: Brief windup silhouette → crisp impact flash + **Hit-Stop (`40–90 ms` freeze-frame)** + directional knockback + micro camera punch → smooth recovery cancel window.
3. **Layered Multi-Sensory Feedback**: Pair every major hit or pickup with synchronized animation snap, particle burst, pitch-varied SFX (randomize pitch `±6%` so sounds never feel robotic!), and subtle controller rumble.

Consult `references/game-feel-timing-sheet.md` for concrete millisecond tuning targets across action, platformer, and shooter genres.

### Reference: `gamedesign-core-loops-and-feel/references/game-feel-timing-sheet.md`

# Game Feel & Millisecond Tuning Sheet Reference

| Mechanic | Sweet-Spot Range | Feel Impact |
| :--- | :--- | :--- |
| **Coyote Time** | `80 – 120 ms` | Eliminates frustrating edge-jump misses |
| **Input Buffer** | `100 – 150 ms` | Makes combos and jumps feel buttery responsive |
| **Light Hit-Stop** | `30 – 50 ms` | Snappy sword/projectile confirmation |
| **Heavy / Crit Hit-Stop** | `70 – 110 ms` | Bone-crunching anime/Souls-style weight |
| **Camera Punch Decay** | `100 – 180 ms` (exponential ease-out) | Impact weight without motion sickness |
| **SFX Pitch Randomization** | `0.94x – 1.06x` | Eliminates repetitive "machine-gun" audio fatigue |

---

<!-- SKILL: gamedesign-gdd-and-playtesting -->

---
name: gamedesign-gdd-and-playtesting
description: Lean one-page Game Design Documents (GDDs), vertical-slice production scoping, anti-scope-creep discipline, structured playtesting protocols, and telemetry-driven iteration. Use when planning a new indie or studio game, writing a GDD, scoping an MVP, or fixing playtest friction.
---

# Lean GDDs, Vertical-Slice Scoping & Playtesting Mastery

Most ambitious games die in scope creep before reaching playable fun. Ship real games by writing **living, one-page design pillars**, proving fun in a tiny vertical slice first, and watching real playtesters closely.

## 1. The One-Page Core GDD (Before Writing 10,000 Words!)

Lock these 6 crisp blocks before building anything:
1. **High-Concept Hook (`1 sentence`)**: Genre + unique twist + emotional aura.
2. **3 Design Pillars**: Non-negotiable experiential truths (e.g., *1. Readability over visual noise; 2. Every descent costs resources; 3. Companions remember*). Use pillars to say **NO** to off-brand feature creep!
3. **Core 30-Second Loop**: Exact player actions and immediate feedback.
4. **Target Scope & Vertical Slice**: What fits in ONE playable 5-minute room proving movement, combat/interaction, art/shader target, and UI?
5. **Visual & Audio Anchor**: Reference style tier (pairs with `3D Skills`).
6. **Top 3 Risks**: Hardest technical or fun-factor unknowns to prototype in Week 1!

## 2. Playtesting Rules That Surface Real Truth

- **Never Explain While Watching**: If you have to say *"Oh, press Q there,"* your UI or telegraph failed—note it silently!
- **Trust Players on Problems, Not Always on Solutions**: When a playtester says *"This boss feels unfair,"* they are 100% right that frustration occurred; diagnose the root cause (unclear telegraph? cramped camera? stingy healing?) before blindly halving boss HP.

Consult `references/one-page-gdd-template.md` for a ready-to-fill GDD & Playtest Log template.

### Reference: `gamedesign-gdd-and-playtesting/references/one-page-gdd-template.md`

# One-Page GDD & Playtest Log Template

## 1. One-Page Game Design Document
```markdown
# [Game Title] — One-Page GDD
- **Hook:** [Genre + Twist + Aura in 1 sentence]
- **Design Pillars:** (1) [...] (2) [...] (3) [...]
- **30-Second Core Loop:** [Action] → [Feedback] → [Decision] → [Reward]
- **Vertical Slice Goal (5-min Playable):** [1 room, 2 enemy types, 1 weapon, core HUD, target art lighting]
- **Out-of-Scope (Explicitly Cut for v1):** [Multiplayer, 50-hour open world, crafting minigame...]
```

## 2. Silent Playtest Observation Log
- **Where did the tester hesitate > 3 seconds?**
- **Which button/mechanic did they forget existed?**
- **Where did they lean forward / grin?** (Double down on THIS!)
- **Where did they sigh or die feeling cheated?** (Fix telegraph/camera/tuning!)

---

<!-- SKILL: gamedesign-level-and-encounter-design -->

---
name: gamedesign-level-and-encounter-design
description: Level design craft covering greyboxing, player sightlines and landmarks ("weenies"), spatial navigation without cluttered waypoints, verticality, pacing rhythm, loop-back shortcuts, and environmental storytelling. Use when designing game maps, dungeons, towns, or combat arenas.
---

# Level Design, Sightlines & Environmental Storytelling

Guide players effortlessly through 3D and 2D worlds using **architecture, lighting, and verticality**—so exploration feels natural and thrilling rather than following a GPS arrow down a corridor.

## 1. Visual Navigation Without UI Clutter

- **Landmarks ("Weenies")**: Place one unmistakable silhouette beacon on the horizon (glowing tower, shattered bridge, giant tree) visible from multiple angles to orient the player subconsciously.
- **Leading Lines & Value Pools**: Use roads, cables, water channels, banners, warm lantern light, and subtle contrasting paint/moss edges to draw the eye naturally toward climbable ledges and exits.
- **3-Beat Space Rhythm**: Alternate **Compression** (tight tense corridor/tunnel) → **Release / Vista** (dramatic overlook revealing the next goal!) → **Combat/Puzzle Arena** → **Quiet Rest / Shortcut Loop**.

## 2. Greybox First, Art Second

Always test jump distances, sightlines, cover height, and flank routes in plain grey blocks BEFORE investing hours in final 3D models or textures. Add **interconnected loop-back shortcuts** (locked gates opened from the far side) to reward exploration and make worlds feel cohesive.

## 3. Environmental Storytelling

Tell silent stories in 3 props: overturned camp stool + half-burned journal + claw marks climbing toward the skylight—let players *discover* what happened instead of reading an exposition popup!

Consult `references/level-design-metrics-and-beats.md` for spatial metric standards and encounter pacing templates.

### Reference: `gamedesign-level-and-encounter-design/references/level-design-metrics-and-beats.md`

# Level Design Spatial Metrics & Pacing Reference

## 1. Third-Person 3D Metric Baseline (Scale to Your Character!)
- **Character Height**: `1.8 m` | **Doorway**: `>= 2.6 m` high × `1.6 m` wide (extra width prevents camera snagging!)
- **Corridor Width**: `>= 3.5–4.5 m` (allows comfortable 3rd-person camera orbit + combat dodge).
- **Waist Cover**: `1.0 – 1.1 m` | **Full Cover**: `>= 2.2 m` | **Vaultable Ledge**: `1.2 – 2.2 m`.

## 2. Encounter Pacing Sine Wave
Never run 5 identical combat rooms back-to-back:
`Exploration / Vista` → `Skirmish (Introduce Mechanic)` → `Quiet Discovery / Shortcut` → `Complex Arena (Twist Mechanic)` → `Rest / Upgrade` → `Climax Boss`.

---

<!-- SKILL: gamedesign-progression-and-economy -->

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

### Reference: `gamedesign-progression-and-economy/references/economy-and-balance-formulas.md`

# Game Economy & Scaling Formulas Reference

## 1. Proven Core Equations
- **Hyperbolic Armor Mitigation**: `DamageTaken = RawDamage * (K / (K + Armor))` (At `Armor = K`, player takes `50%` damage; every `K` armor adds `+100%` effective HP linearly—zero broken invincibility!).
- **Expected Crit Multiplier**: `AvgMult = 1 + CritChance * (CritDamageMult - 1)`.
- **Polynomial XP Curve**: `XP_to_Next(L) = round(Base * (L ** Exponent))` where `Exponent ∈ [1.4, 1.85]`.
- **Drop Probability Over `N` Runs**: `P(at least 1 drop) = 1 - (1 - p)^N`. For `90%` confidence at drop rate `p`, expected runs ≈ `2.3 / p`.

## 2. Balance Red Flags
- **Multiplicative Stacking Explosion**: Multiplying 5 independent `+40%` buffs (`1.4^5 = 5.38x`) breaks bosses—group similar modifiers additively before multiplying distinct buckets!
- **TTK (Time-to-Kill) Targets**: Trash mob `2–5s`; Elite enemy `12–25s`; Major Boss `2.5–5 min`.

---

