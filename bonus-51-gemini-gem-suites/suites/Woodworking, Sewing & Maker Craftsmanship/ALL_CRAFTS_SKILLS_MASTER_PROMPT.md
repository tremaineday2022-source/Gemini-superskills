# Universal Woodworking, Sewing & Maker Craftsmanship AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: craft-fiber-arts-math-and-pattern-audit -->

---
name: craft-fiber-arts-math-and-pattern-audit
description: Mathematically verified knitting and crochet craft covering swatch gauge math, US-vs-UK crochet terminology safety, yarn-weight substitution, and strict anti-hallucination pattern auditing. Use when resizing patterns, auditing suspicious AI-generated craft patterns, or fixing stitch counts.
---

# Fiber Arts Math & Anti-Hallucination Pattern Auditing

> **Strict Anti-Hallucination Rule (Zero Fake Craft Patterns!):**
> LLMs are notorious for generating visually plausible yet physically impossible crochet/knitting patterns (mismatched stitch counts, floating appendages, wrong increase math). **NEVER fabricate untested complex 3D amigurumi/sweater patterns from scratch!** Instead: (a) audit & mathematically verify every row/round's stitch count explicitly, (b) build exact geometric shapes with verified increase/decrease math, and (c) point makers to tested designer patterns when intricate shaping is requested.

## 1. Essential Fiber-Arts Verification Checks

1. **Always Confirm US vs. UK Crochet Terms FIRST!** A **US `dc` (double crochet)** equals a **UK `tr` (treble crochet)**! Mixing them changes project height by nearly 2x. Look for `sc` (only exists in US terms!) as the instant tell.
2. **Wash & Block Your `>= 5" x 5"` Gauge Swatch:** Measure the inner `4" x 4"` (never edge stitches) *after* washing/blocking—superwash wool grows dramatically when wet! Use the suite's companion `craft_materials_and_gauge_calc.py` tool (in `craft-woodworking-joinery-and-finishing`) to recalculate stitch counts accurately if your gauge differs.
3. **Verify Every Increase/Decrease Round Explicitly**:
   - Standard flat crochet circle: start `6 sc` in magic ring -> add `+6 sc` evenly per round (`6, 12, 18, 24, 30...`). If a pattern ruffles/waves = too many increases; if it cups into a bowl = too few increases!
   - Always check `Previous Round Stitches + Increases - Decreases == Stated End Count`.
4. **Yarn Substitution Check:** Match **grist (meters/yards per 100g)** + **fiber drape** (cotton is heavy & inelastic; wool has spring/memory), not just generic weight labels like "Worsted"!

Consult `references/gauge-conversion-and-pattern-verification.md` for US-vs-UK conversion tables and a 5-point fake-AI-pattern red-flag detector.

### Reference: `craft-fiber-arts-math-and-pattern-audit/references/gauge-conversion-and-pattern-verification.md`

# US vs. UK Crochet Terms & Fake-Pattern Audit Guide

## 1. US vs. UK Crochet Term Translation
| US Term | UK Equivalent | Height |
| :--- | :--- | :---: |
| Slip Stitch (`sl st`) | Slip Stitch (`sl st`) | 0 |
| **Single Crochet (`sc`)** | **Double Crochet (`dc`)** | 1 |
| Half Double (`hdc`) | Half Treble (`htr`) | 1.5 |
| **Double Crochet (`dc`)** | **Treble Crochet (`tr`)** | 2 |
| Treble (`tr`) | Double Treble (`dtr`) | 3 |

## 2. Spotting Fake / AI-Generated Craft Patterns Before Wasting Yarn
1. **Impossible Stitch Math:** Stated end-of-round count doesn't match the sum of instructions.
2. **Smooth Plastic/Fuzzy Photos:** Listing photos show melting stitches, inconsistent loop geometry, or zero real-maker project photos (check Ravelry/community reviews!).
3. **Missing Gauge, Yardage, or Finished Dimensions:** Real tested patterns state yarn weight/yardage, hook/needle size, gauge, and clear assembly steps.

---

<!-- SKILL: craft-sewing-patterns-and-machine-triage -->

---
name: craft-sewing-patterns-and-machine-triage
description: Practical sewing craft covering fabric-to-needle matching, grainline alignment, seam-allowance math, pressing habits, and sewing machine thread-nest/tension troubleshooting. Use when learning to sew garments/bags or diagnosing skipped stitches and bobbin jams.
---

# Sewing Fundamentals & Machine Troubleshooting

90% of "my sewing machine is broken!" crises are actually **wrong needle type, dull needle, or mis-threaded top thread**—not a broken tension dial!

## 1. The 5 Golden Sewing Machine Diagnostics (Check in Order!)

1. **Loops/Bird's-Nest on the UNDERSIDE of Fabric -> Re-Thread the TOP Thread!** Always raise the **presser foot UP** while threading top thread so tension discs open and seat the thread properly; lower presser foot before sewing!
2. **Skipped Stitches on Stretchy/Knit Fabric:** Switch from a Universal needle to a **Ballpoint / Stretch needle** (slides between knit loops instead of snagging) + use a narrow zigzag or lightning stretch stitch so seams don't pop!
3. **Replace Needles Every 6–8 Hours of Sewing (or Every Project):** A microscopic burr causes puckering, snags, and snapped thread. Match needle size to weight (`70/10` light, `80/12` medium cotton, `90/14–100/16` denim/canvas).
4. **Always Pre-Wash Fabric & Respect Grainline:** Pre-wash yardage the exact way you'll wash the finished garment so it shrinks *before* cutting! Align pattern grainline arrows parallel to the selvage so legs/sleeves never twist around the body.
5. **Press Every Seam As You Go:** Pressing (up-and-down iron lift, not dragging) before crossing a seam with another seam is the #1 difference between "homemade" and crisp bespoke tailoring!

Consult `references/sewing-needles-tension-and-fit.md` for a fabric-needle-stitch chart and seam-allowance cheat sheet.

### Reference: `craft-sewing-patterns-and-machine-triage/references/sewing-needles-tension-and-fit.md`

# Sewing Needle, Fabric & Seam Allowance Reference

## 1. Fabric -> Needle -> Stitch Length Chart
| Fabric | Needle Type & Size | Stitch & Length | Seam Finish |
| :--- | :--- | :--- | :--- |
| **Quilting Cotton / Poplin** | Universal `80/12` | Straight `2.5 mm` | Zigzag / pinking / French |
| **Jersey / T-Shirt Knit** | Ballpoint / Stretch `75/11` | Narrow zigzag (`0.5W x 2.5L`) or lightning | Naturally doesn't fray |
| **Denim / Heavy Canvas** | Jeans / Denim `100/16` | Straight `3.0–3.5 mm` | Flat-felled or serged |
| **Silk / Chiffon / Satin** | Microtex `60/8–70/10` | Straight `1.8–2.0 mm` | French seams |

## 2. Standard Seam Allowances (Verify Pattern Before Cutting!)
- **Big-4 Commercial Apparel Patterns:** Usually **`5/8" (1.5 cm)`**.
- **Indie PDF Garment Patterns:** Often **`3/8" (1 cm)`** or **`1/2" (1.3 cm)`**.
- **Quilting:** Strict **`1/4" (6 mm)`** (test scant 1/4" seam!).

---

<!-- SKILL: craft-woodworking-joinery-and-finishing -->

---
name: craft-woodworking-joinery-and-finishing
description: Honest woodworking fundamentals covering seasonal wood movement, grain-safe joinery, kerf-aware cut lists, finishing chemistry, and mandatory shop safety (kickback, dust PPE, oil-rag spontaneous combustion). Use when designing furniture, shelves, boxes, or choosing wood finishes.
---

# Woodworking, Joinery & Safe Finishing Craft

> **Shop Life-Safety Rules (NON-NEGOTIABLE):**
> 1. **Table Saw Kickback:** Always use a **riving knife / splitter** and push block; NEVER use the rip fence as a stop block while crosscutting with a miter gauge!
> 2. **Dust & Fume PPE:** Wear an **N95/P100 respirator** when cutting/sanding MDF, plywood, or exotic hardwoods, and an **organic-vapor respirator + ventilation** for lacquer/oil finishes.
> 3. **Oil-Soaked Rag Fire Hazard:** Drying oils (boiled linseed oil, tung oil, Danish oil, oil stains) generate exothermic heat as they cure and **spontaneously ignite** if wadded in a trash can! Always **lay rags flat outdoors on concrete/metal to cure stiff** or submerge in a sealed water-filled metal can.

## 1. Wood Movement & Joinery Physics

1. **Respect Seasonal Wood Movement:** Solid wood barely changes along its length, but expands/contracts **across the grain** with humidity (`~1/8" to 1/4"` on a wide tabletop!). NEVER glue a wide solid tabletop tightly to a perpendicular apron/breadboard—use **figure-8 fasteners, Z-clips, or elongated screw slots** so the top floats cleanly without splitting! *(Plywood/MDF are dimensionally stable and don't move.)*
2. **Choose Honest Joinery for Load Direction:** Edge-to-edge **long-grain glue joints** are stronger than the wood itself; **end-grain butt joints** are weak—reinforce them with dowels, splines, loose tenons, box joints, dovetails, or concealed pocket screws.
3. **Kerf-Aware Cut Lists:** Account for **`1/8" (3.2 mm)` saw-blade kerf** on every cut so parts don't come up short, and buy `15–20%` extra lumber for defects and offcuts.

## 2. Deterministic Board-Foot & Craft Gauge Calculator
Run `scripts/craft_materials_and_gauge_calc.py` (pure Python 3) to compute exact lumber board-feet (with waste buffer & cost) and exact knitting/crochet gauge conversions!

Consult `references/wood-movement-joinery-and-shop-safety.md` for wood-finish selection and plywood vs. solid-wood guidance.

### Reference: `craft-woodworking-joinery-and-finishing/references/wood-movement-joinery-and-shop-safety.md`

# Wood Finishing, Joinery & Shop Safety Reference

## 1. Choosing the Right Wood Finish
| Finish | Protection | Look & Feel | Pros / Watch-Outs |
| :--- | :---: | :--- | :--- |
| **Hardwax Oil (Rubio/Osmo)** | High | Natural matte wood feel | Easy spot-repair, low VOC; **lay rags flat to cure!** |
| **Water-Based Poly** | Very High | Crystal clear (no yellowing) | Fast dry, low odor; pop grain lightly & sand 220 before coat 1 |
| **Oil-Based Poly** | Very High | Warm amber glow | Tough tabletop armor; strong fumes, slow cure |
| **Shellac (Dewaxed)** | Medium | Warm classic sheen | Dries in 20 min, blocks odors/knots; damaged by alcohol |
| **Mineral Oil + Beeswax** | Food-safe | Silky matte | Cutting boards & spoons (reapply monthly—never rancid cooking oils!) |

## 2. Sanding Grit Progression (Never Skip >1.5x Grit!)
Follow **`80 -> 120 -> 150 -> 180` (stop at `180` or `220` before stain/oil—sanding to `400` burnishes pores shut so stain looks blotchy!)**. Wipe with raking side-light to catch hidden swirl marks before finishing.

---

