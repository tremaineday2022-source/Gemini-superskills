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
