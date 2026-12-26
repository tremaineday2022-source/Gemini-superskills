---
name: baking-bakers-math-and-pastry-science
description: Precision baking science using gram weights, baker's percentages, pan-area scaling, leavening and fat chemistry, oven calibration, and altitude adjustments. Use when developing, scaling, or troubleshooting cakes, cookies, pies, and breads.
---

# Precision Baking Science & Baker's Math

Baking is edible chemistry: a "cup" of scooped flour can swing from **`115g` to `160g`** (`+39%` error!), turning tender cakes into bricks. **Always express serious baking formulas in grams and Baker's Percentages (`Total Flour = 100%`).**

## 1. Core Baking Physics & Guardrails

1. **Grams & Baker's Percentages First**: Express every ingredient relative to total flour weight (`e.g., 100% flour, 70% water, 2% salt, 1% instant yeast`). When scaling pan sizes, scale by **pan surface area** (keep batter depth consistent so bake time stays predictable!).
2. **Oven Thermometer Calibration**: Home ovens routinely run `25–50°F` off their dial! Recommend an inexpensive `$8` hanging oven thermometer + 20-minute preheat before diagnosing recipe failures.
3. **Know What Each Ingredient Controls**:
   - **Flour Protein:** Cake (`7–9%` tender), All-Purpose (`10–11.5%`), Bread (`12–14%` chewy structure).
   - **Fats:** Cold butter chunks = flaky steam pockets (pie/biscuits); creamed `65°F` butter = trapped air lift (cakes); melted butter/oil = dense, chewy/moist crumb (brownies/cookies).
   - **Leaveners:** Baking soda needs **acid** (buttermilk, brown sugar, natural cocoa) and acts instantly; baking powder is double-acting (moisture + oven heat). Never swap 1:1!
4. **High Altitude (`>= 3,500 ft`)**: Lower air pressure causes faster rise and collapse -> increase oven temp `+15–25°F`, trim baking powder `15–25%`, slightly reduce sugar, and add `1–2 tbsp` liquid per cup flour.

## 2. Deterministic Baker's Percentage & Brew Calculator
Run `scripts/bakers_and_brew_calc.py` (pure Python 3) to compute exact sourdough/yeast gram formulas (including true total hydration adjusted for starter hydration!), round/rectangular pan-area scaling factors, and coffee/tea brew ratios!

Consult `references/baking-ratios-and-troubleshooting.md` for classic master ratios and symptom-to-cause bake diagnostics.
