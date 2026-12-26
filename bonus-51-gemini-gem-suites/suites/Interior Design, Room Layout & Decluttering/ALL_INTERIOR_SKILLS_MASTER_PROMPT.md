# Universal Interior Design, Room Layout & Decluttering AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: home-decluttering-and-storage-systems -->

---
name: home-decluttering-and-storage-systems
description: Zero-shame, no-mess incremental decluttering using the Container Concept, visibility-first storage, and 15-minute reset loops. Use when helping users dig out of clutter without making the room worse mid-session or buying useless organizer bins too early.
---

# Zero-Shame Decluttering & Sustainable Storage

The #1 decluttering mistake is dumping an entire closet onto the bed at 4 PM, running out of energy at 5 PM, and sleeping next to a worse mountain. **Always declutter without creating a bigger mess.**

## 1. The 5-Step No-Mess Method (Stop Anytime & The Room Is Better)

1. **Trash First:** Walk through with a black bag and grab *only* obvious trash/packaging.
2. **Easy Stuff With Existing Homes:** Return items that already belong somewhere else (dishes to sink, tools to toolbox).
3. **Duh Donations:** Put instant, zero-hesitation donations into an opaque box straight to the car trunk/entryway.
4. **Apply The Container Concept (Space Is the Boss, Not Guilt!):**
   - A shelf, drawer, or bin is a **hard physical limit**—not a suggestion. Keep your **favorites first** until the container is 80% full; whatever doesn't fit gets donated without agonizing!
   - **Rule:** NEVER buy organizing bins until *after* decluttering—bins store clutter, they don't remove it!
5. **Store by Frequency & Visibility:** Daily items live at eye/waist height with **1-motion access** (open hooks, lidless bins—lids kill compliance!).

Consult `references/no-mess-declutter-workflow.md` for sentimental-item rules, paper-clutter triage, and the 15-minute Sunday Reset.

### Reference: `home-decluttering-and-storage-systems/references/no-mess-declutter-workflow.md`

# No-Mess Decluttering & Storage Maintenance Reference

## 1. The 2 Magic Questions (When Stuck on an Item)
1. *"If I needed this right now, where is the VERY FIRST place I would look?"* -> Take it there immediately!
2. *"If I didn't own this, would it even occur to me that I needed one (or could I replace it easily for `<$20` in `<20 min`)?"* -> If no, let it go.

## 2. Sentimental & Paper Triage
- **Sentimental items:** Give them **one dedicated keepsake bin** (Container Concept). Photograph bulky trophies/crafts you love the memory of, then release the object.
- **Paper mail:** Handle **once** near the entry trash/shredder: Recycle junk -> Scan receipts/warranties -> Drop action bills in 1 vertical wall pocket.

---

<!-- SKILL: interior-layout-clearances-and-zoning -->

---
name: interior-layout-clearances-and-zoning
description: Ergonomic room layout, furniture clearance standards, rug sizing, TV viewing geometry, and multi-use small-space zoning. Use when arranging a living room, bedroom, studio apartment, or home office so spaces actually flow without cramped pinch points.
---

# Ergonomic Room Layout, Clearances & Zoning

Great rooms feel effortless because of **invisible circulation math**, not expensive furniture. Never suggest pushing every piece flat against the walls or blocking door swings!

## 1. Non-Negotiable Clearance Dimensions

- **Primary Walkways:** **`36 inches (91 cm)`** minimum (`30"` absolute tight squeeze for secondary paths).
- **Sofa <-> Coffee Table:** **`14–18 inches`** (close enough to set a drink, wide enough for knees).
- **Dining Chair Pull-Back:** **`36 inches`** from table edge to wall/sideboard so seated guests can slide out cleanly.
- **Bed Access:** **`24–30 inches`** along usable sides; allow full door & closet swing arcs (`>= 32"`).
- **Area Rug Anchoring Rule:** Never float a tiny "postage-stamp" rug in the middle of the floor! At minimum, **front legs of all main seating** must rest on the rug (leaving `12–18"` bare floor border to walls).
- **TV Mounting & Ergonomics:** Center of screen at **seated eye level (`~42 inches` off floor)**—avoid "neck-crane" high fireplace mounts! Ideal 4K viewing distance is **`~1.2x–1.6x` screen diagonal**.

## 2. Deterministic Room, Paint & Lighting Calculator
Run `scripts/room_layout_and_lighting_calc.py` (pure Python 3) to compute exact room square footage, 2-coat paint gallons (minus doors/windows), target lighting lumens by room function, ideal rug bounds, and TV viewing distance!

Consult `references/ergonomic-clearance-standards.md` for studio zoning blueprints and WFH desk ergonomics.

### Reference: `interior-layout-clearances-and-zoning/references/ergonomic-clearance-standards.md`

# Ergonomic Room Clearances & Small-Space Zoning Standards

## 1. Quick Dimension Cheat Sheet
| Zone | Standard Clearance | Common Mistake to Avoid |
| :--- | :--- | :--- |
| Main traffic path | `36"` (ideal `42"`) | Sofa armrest jutting into doorway |
| Sofa to coffee table | `14"–18"` | Coffee table longer than `2/3` sofa width |
| Dining table to wall | `36"` min (`42"` behind walk path) | Table too wide for narrow dining nook |
| Artwork hanging height | Center at `57"–60"` off floor | Hanging art way too high near ceiling |
| Curtains | Mount `4"–6"` above & wider than window | Short rods that shrink window light |

## 2. Small-Space / Studio Zoning Tricks
- **Define zones with rugs & lighting**, not bulky room dividers that kill daylight.
- **Float the sofa** facing a focal point (window/media wall) with a narrow console table behind it to create a clean entry/desk boundary.
- **Vertical storage:** Use tall bookcases (`72"–84"`) to draw the eye up and keep floor footprints open.

---

<!-- SKILL: interior-lighting-color-and-renter-upgrades -->

---
name: interior-lighting-color-and-renter-upgrades
description: Three-layer lighting design, Kelvin color-temperature harmony, 60-30-10 color palettes, acoustics, and deposit-safe renter upgrades. Use when a room feels cold, harsh, echoed, or sterile despite decent furniture.
---

# Three-Layer Lighting, Color & Renter Upgrades

Nothing transforms a room faster—or cheaper—than replacing harsh overhead "big light" glare with **layered warm lighting, cohesive undertones, and soft acoustic textures**.

## 1. The 3-Layer Lighting Rule (Kill the "Big Light" Glare)

Every livable room needs **3 independent light layers** on dimmers or smart plugs:
1. **Ambient (Base Glow):** Floor uplights, shaded pendants, or bounced wall wash.
2. **Task (Functional):** Reading sconce, desk lamp, under-cabinet kitchen LED strip.
3. **Accent (Depth & Warmth):** Small table lamp, warm LED strip behind media console, picture light.
- **Strict Kelvin Matching Rule:** Never mix `2700K` warm bulbs with `5000K` surgical blue-white bulbs in the same room! Use **`2700K–3000K` (CRI `>= 90`)** for living/bedrooms and **`3000K–4000K`** for kitchens/desks.

## 2. Color Harmony & Deposit-Safe Renter Upgrades
- **60-30-10 Ratio:** `60%` dominant neutral (walls/large rug), `30%` secondary tone (sofa/curtains/wood), `10%` accent (art/pillows/plants). Match warm vs. cool wood/paint undertones!
- **Top 5 Reversible Renter Upgrades:** Swap bulbs to `2700K CRI 90+` -> hang high/wide curtains -> swap cabinet knobs (save originals in a labeled zip bag!) -> add large textured rug + soft textiles to kill echo -> conceal cables with paintable raceways/under-desk trays.

Consult `references/lighting-kelvin-and-palette-guide.md` for Kelvin/CRI lookup tables and undertone matching tips.

### Reference: `interior-lighting-color-and-renter-upgrades/references/lighting-kelvin-and-palette-guide.md`

# Lighting Kelvin, CRI & Palette Reference

## 1. Color Temperature & CRI Guide
| Kelvin | Feel | Best Rooms |
| :--- | :--- | :--- |
| `2200K–2700K` | Candlelight / Cozy Warm | Bedrooms, living rooms, evening lamps |
| `3000K` | Crisp Warm White | Kitchens, bathrooms, dining rooms, galleries |
| `3500K–4000K` | Neutral Daylight Task | Home office desk, workshop, laundry |
| `5000K+` | Harsh Hospital / Garage | Garages & utility rooms ONLY—avoid in living spaces! |

- **CRI (Color Rendering Index):** Always buy **`CRI 90+`** LEDs—cheap `CRI 80` bulbs make wood, food, and skin tones look muddy/greenish.

## 2. Paint Sampling Rule
Never choose paint from a tiny paper swatch under hardware-store fluorescents! Paint `2 ft x 2 ft` poster boards and view them on **2 different walls** in morning daylight, afternoon sun, and night lamp light.

---

