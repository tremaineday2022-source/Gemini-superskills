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
