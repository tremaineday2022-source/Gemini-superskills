# Universal 3D Printing, CAD & Hardware Maker Craft AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: maker-electronics-arduino-and-esp32 -->

---
name: maker-electronics-arduino-and-esp32
description: Safe beginner-to-intermediate low-voltage maker electronics (3.3V/5V Arduino, ESP32, Raspberry Pi Pico, LEDs, servos, sensors), Ohm's Law sizing, flyback diodes, logic-level safety, and strict mains/LiPo battery safety boundaries. Use when building interactive LED props, smart gadgets, or microcontroller prototypes.
---

# Low-Voltage Maker Electronics (Arduino, ESP32 & LED Props)

Add glowing anime runes, motorized prop hinges, or smart sensors to your 3D prints safely—without frying microcontrollers or risking battery fires!

## 1. The 5 Rules That Prevent Fried Boards

1. **Always Use a Current-Limiting Resistor on LEDs**: `R = (V_supply - V_led) / I_led` (e.g., red LED `2.0V @ 15mA` on `5V` → `200–220 Ω`). Never wire bare LEDs straight across power rails!
2. **Never Power Motors or Bright LED Strips Through Microcontroller GPIO Pins**: GPIO pins safely source only `~12–20 mA` (`ESP32` is strictly **`3.3V` logic**—feeding `5V` into an ESP32 GPIO fries it!). Drive motors/servos/relays through a **MOSFET/driver board** + external power supply + **shared GND wire**!
3. **Flyback Diode on Inductive Loads**: Always place a reverse-biased flyback diode (`1N4007` / `1N5819`) across DC motor or relay coils to absorb lethal voltage kickback spikes.
4. **Addressable LEDs (`WS2812B / NeoPixel`) Budget**: Each RGB pixel draws up to `~60 mA` at full white (`50 LEDs = 3.0 Amps` at `5V`!). Add a `330–470 Ω` data-line resistor and `1000 µF` decoupling cap across `5V/GND`.
5. **Hard Safety Boundaries**: Stay strictly on low-voltage DC (`<= 24V`); **never** wire bare `120V/240V AC` mains without certified enclosed relays/training; treat **puffed/punctured LiPo batteries** as extreme fire hazards (never charge unattended or crush inside tight 3D-printed shells!).

Consult `references/electronics-pin-and-safety-sheet.md` for quick resistor/wiring reminders.

### Reference: `maker-electronics-arduino-and-esp32/references/electronics-pin-and-safety-sheet.md`

# Low-Voltage Maker Electronics Quick Sheet

- **Ohm's Law**: `V = I × R` | **Power (Watts)**: `P = V × I` (confirm resistor wattage `>= 2×` calculated `P`!).
- **Logic Levels**: Arduino Uno = `5V`; **ESP32 / Raspberry Pi Pico / STM32 = `3.3V` ONLY** (use a bidirectional logic-level shifter when mixing `5V` sensors with `3.3V` boards!).
- **Common Ground Rule**: Separate power supplies for controller + servo/LED strip MUST connect their `GND` wires together so data signals share a reference!

---

<!-- SKILL: maker-fdm-and-resin-design-rules -->

---
name: maker-fdm-and-resin-design-rules
description: Designing 3D models and CAD parts that actually print cleanly and strongly on FDM and SLA/Resin printers—covering the 45-degree overhang rule, layer-line shear orientation, wall loops vs. infill strength, chamfered bottom edges, mechanical fit clearances (0.2-0.4mm), and resin hollowing/ventilation PPE safety. Use when preparing 3D models or figurines for physical 3D printing.
---

# 3D Printing Design Rules (FDM & SLA/Resin Craft)

A gorgeous digital 3D mesh can snap in half or turn into spaghetti on a print bed if it ignores **layer physics and real-world tolerances**. Design parts right the first time!

## 1. The 6 Golden Rules of Print-Ready CAD & Meshes

1. **Watertight Manifold Geometry Only**: Zero open non-manifold holes, zero inverted face normals, zero paper-thin zero-thickness planes (`min wall >= 1.2–1.6 mm` for FDM `0.4 mm` nozzles; `>= 1.0–1.5 mm` for Resin).
2. **Orient for Layer-Line Strength**: FDM parts are weakest **pulling apart between layers (Z-axis)**. Orient load-bearing brackets, hooks, and sword tangs so primary bending force runs *along* continuous XY filament strands!
3. **Wall Loops Beat High Infill**: Adding **4–5 perimeter wall loops** (`15–25%` Gyroid infill) creates a vastly stronger, faster, lighter part than 2 walls at 80% infill!
4. **The `45°` Overhang & Chamfer Rule**: Use **`45°` chamfers** instead of steep rounded fillets along the bottom bed-contact edge (prevents ugly sagging & elephant's foot!); shape horizontal holes as **teardrops** so they print support-free!
5. **Real-World Fit Clearances (Per Side on FDM)**:
   - *Tight Press Fit*: `0.10 – 0.15 mm`
   - *Snug Sliding / Snap-Fit Lid*: `0.20 – 0.25 mm`
   - *Free Moving Hinge / Print-in-Place*: `0.30 – 0.40 mm`
6. **SLA / Resin Safety & Hollowing (Non-Negotiable!)**: Uncured UV resin is a toxic skin sensitizer and releases VOC fumes—**always wear nitrile gloves + safety glasses + active outdoor/enclosure ventilation**; hollow large figurines (`2–2.5 mm` walls) WITH **`>= 2` drain holes** so uncured resin never traps inside and cracks the model later!

## 2. Bundled Tolerance, Print Cost & Electronics Calculator

Run `scripts/print_tolerance_and_cost_calc.py` (pure Python 3) to compute exact clearance offsets, filament/resin weight & cost, and safe Ohm's Law / LED resistor values!

Consult `references/fdm-vs-resin-tolerance-sheet.md` for quick design tables.

### Reference: `maker-fdm-and-resin-design-rules/references/fdm-vs-resin-tolerance-sheet.md`

# FDM vs. SLA Resin Print Rules Reference

| Rule | FDM (`0.4 mm` Nozzle) | SLA / MSLA Resin |
| :--- | :--- | :--- |
| **Best For** | Strong functional brackets, enclosures, cosplay armor, large props | Ultra-fine anime figurines, tabletop minis, jewelry, smooth curved sculptures |
| **Min Embossed Detail** | `>= 0.8 mm` width × `0.4 mm` depth | `>= 0.25 mm` crisp micro-detail |
| **Clearance Gap (Moving)** | `0.30 – 0.40 mm` | `0.15 – 0.25 mm` |
| **Orientation Tip** | Flat largest face on bed; orient stress along XY | Tilt `30–45°` to minimize flat suction-cup peel forces |
| **Post-Processing** | Sanding + filler primer / heat-set brass threaded inserts | IPA wash + full UV post-cure (dispose cure-hardened waste responsibly—never down drains!) |

---

<!-- SKILL: maker-materials-and-print-troubleshooting -->

---
name: maker-materials-and-print-troubleshooting
description: Selecting the right 3D printing filament or resin (PLA, PETG, ABS, ASA, TPU) for heat, UV, and impact needs plus systematic print-defect troubleshooting (adhesion, warping, stringing, wet filament, z-banding). Use when choosing print materials or fixing failed prints.
---

# 3D Print Material Selection & Defect Triage

Pick the right polymer for the real environment (e.g., **PLA melts inside a hot summer car!**) and fix 90% of print defects systematically without randomly tweaking 15 slicer sliders.

## 1. Filament Selection Quick Matrix

- **PLA / PLA+**: Easiest, stiffest, sharpest detail for indoor figurines, cosplay props, organizers. *Weakness*: Softens at `~55–60°C` (warps in hot cars/direct summer sun!).
- **PETG**: Tougher, higher heat resistance (`~75–80°C`), water/chemical resistant—great for functional clips, planters, and mechanical parts. *(Keep dry! Absorbs moisture fast → stringing!)*
- **ASA / ABS**: High heat (`~100°C`), UV-resistant (`ASA` excels outdoors & inside cars!). *Requires*: Enclosed heated chamber + active fume filtration!
- **TPU (Flexible `95A`)**: Rubber-like gaskets, phone cases, drone bumpers—print slow (`20–35 mm/s`) with direct-drive extruder and minimal retraction.

## 2. Top 5 Print Failure Fixes (Check Physical Causes First!)

1. **First Layer Won't Stick**: Wash build plate with warm dish soap & water (finger oils ruin adhesion—IPA alone often just smears grease!), re-verify Z-offset squish.
2. **Stringing / Fuzzy Zits / Popping Nozzles**: **Wet filament!** Dry spool in a filament dryer (`PLA ~45–50°C`, `PETG ~60–65°C` for `4–6h`) BEFORE chasing retraction tweaks!
3. **Corner Warping / Lifting**: Eliminate room drafts, add a `5–8 mm` outer **brim**, verify bed temp.
4. **Under-Extrusion / Gaps**: Check partial nozzle clog (cold pull), tangled spool, or printing too fast for hotend melt flow.
5. **Layer Shifts**: Tighten loose XY belts, lower excessive travel acceleration, confirm cables aren't snagging.

Consult `references/filament-and-defect-triage.md` for quick temperature & drying ranges.

### Reference: `maker-materials-and-print-troubleshooting/references/filament-and-defect-triage.md`

# Filament Temperatures & Drying Quick Reference

| Filament | Nozzle (°C) | Bed (°C) | Drying Temp (4–6h) | Enclosure Needed? |
| :--- | :---: | :---: | :---: | :---: |
| **PLA / PLA+** | `195 – 220` | `55 – 65` | `45 – 50°C` | No (leave door open!) |
| **PETG** | `230 – 250` | `70 – 85` | `60 – 65°C` | Optional |
| **ASA / ABS** | `245 – 270` | `95 – 110` | `70 – 80°C` | **Yes + Fume Venting!** |
| **TPU 95A** | `215 – 235` | `40 – 60` | `50 – 55°C` | No |

---

