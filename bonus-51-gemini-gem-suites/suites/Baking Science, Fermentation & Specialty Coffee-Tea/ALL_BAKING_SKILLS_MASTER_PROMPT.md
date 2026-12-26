# Universal Baking Science, Fermentation & Specialty Coffee-Tea AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: baking-bakers-math-and-pastry-science -->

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

### Reference: `baking-bakers-math-and-pastry-science/references/baking-ratios-and-troubleshooting.md`

# Master Baking Ratios & Symptom Troubleshooting

## 1. Classic Ratios by Weight (Flour = Base)
| Bake | Flour : Liquid : Fat : Sugar (Weight) | Key Technique |
| :--- | :--- | :--- |
| **Lean Hearth Bread** | `100% flour : 68–75% water : 2% salt` | Time + folds build gluten; bake with steam |
| **3-2-1 Pie Dough** | `3 flour : 2 cold butter : 1 ice water` | Keep butter pea-sized & cold; rest 1 hr |
| **Pound / Butter Cake** | `1 flour : 1 butter : 1 sugar : 1 eggs` | Cream butter + sugar at `65°F`; don't overmix flour |
| **Drop Cookies (Chewy)** | `3 flour : 2 butter : 2 sugar` (high brown sugar) | Chill dough 2–24 hrs to prevent flat spread |
| **Pancake / Waffle Batter** | `2 flour : 2 milk : 1 egg : 0.5 fat` | Leave small lumps—overmixing turns rubbery |

## 2. Instant Bake Diagnostics
- **Cake sank in the middle:** Underbaked center, opened oven door too early, too much leavener, or oven too cold.
- **Cookies spread pancake-flat:** Butter too warm/melted, hot baking sheet, too little flour, or skipped chill.
- **Soggy pie crust bottom:** Bake on a preheated baking steel/sheet in the lower-third rack + blind-bake wet fillings!

---

<!-- SKILL: baking-sourdough-yeast-and-fermentation -->

---
name: baking-sourdough-yeast-and-fermentation
description: Sourdough starter care, temperature-driven bulk fermentation (never blind clock hours), gluten development via stretch-and-folds, cold proofing, and crumb-reading diagnostics. Use when troubleshooting flat, gummy, or under/over-proofed sourdough and artisan yeast breads.
---

# Sourdough & Artisan Fermentation Mastery

The #1 beginner sourdough mistake is **following a recipe's clock instead of dough temperature and volume rise**. At `80°F`, dough finishes bulk fermentation in ~3.5 hours; at `68°F`, the exact same dough takes 8–10 hours!

## 1. Temperature-First Fermentation Rules

1. **Healthy Starter Test:** Feed `1:1:1` or `1:2:2` by weight (`starter : flour : water`). It is ready to bake when it reliably **doubles+ in 4–6 hours** at `75°F` with a domed top and pleasant yogurt/fruity aroma (not sharp acetone).
2. **Watch Volume + Dough Temp, Not Clock Hours**:
   - Use a straight-sided clear container to read true rise percentage (`+30–40%` rise if dough is warm `78–80°F` before cold retard; `+65–75%` rise if cool `68–70°F`).
   - Perform **3–4 gentle coil folds / stretch-and-folds** spaced 30 min apart during the first 2 hours—then leave the dough alone!
3. **Cold Retard (`38–40°F` for 10–16 hrs)**: Develops complex tang, makes scoring clean with a cold lame/razor, and lets you bake on *your* schedule.
4. **Steam + Wait Before Cutting**: Bake covered in a preheated Dutch oven (`450–475°F`, `20 min` lid on for oven spring, `20–25 min` lid off for mahogany crust). **Wait at least `90–120 minutes`** before slicing—cutting hot turns interior starch gummy!

Consult `references/fermentation-temp-and-crumb-reading.md` for a crumb-reading diagnostic chart (fool's crumb vs. overproofed) and starter recovery fixes.

### Reference: `baking-sourdough-yeast-and-fermentation/references/fermentation-temp-and-crumb-reading.md`

# Sourdough Crumb Reading & Temperature Chart

## 1. Reading Your Crumb (Instant Root-Cause Diagnosis)
| Crumb Pattern | Diagnosis | Next Bake Fix |
| :--- | :--- | :--- |
| Dense gummy band at bottom + giant cavern tunnels near crust ("Fool's Crumb") | **Under-fermented** (or weak starter) | Strengthen starter with 2 peak feeds; extend bulk rise by +25% or warm dough to `76°F` |
| Flat pancake loaf, collapsed shoulders, sour/torn surface | **Over-fermented** (gluten broke down) | End bulk rise earlier (`+40–50%` at `76°F`), shape tighter, check fridge is `<= 40°F` |
| Tight even crumb, little oven spring, dull pale crust | **Too little steam / weak tension** | Preheat Dutch oven 45 min + drop 1 ice cube under parchment + tighten final shaping |
| Gummy center despite great rise | **Sliced too hot!** | Cool full 2 hours on wire rack before cutting |

## 2. Target Bulk Rise by Dough Temperature (before 12h Fridge Retard)
- `78–80°F (26–27°C)` -> Shape at **`+30–40%`** rise (warm dough keeps fermenting in fridge!).
- `73–75°F (23–24°C)` -> Shape at **`+50–60%`** rise.
- `68–70°F (20–21°C)` -> Shape at **`+70–80%`** rise.

---

<!-- SKILL: craft-specialty-coffee-and-tea-extraction -->

---
name: craft-specialty-coffee-and-tea-extraction
description: Dialing in specialty coffee and loose-leaf tea by weight, grind size, water temperature, and taste-based extraction troubleshooting (sour/under-extracted vs. bitter/over-extracted). Use when fixing harsh, weak, or sour pour-over, espresso, AeroPress, French press, or bitter green/oolong tea.
---

# Specialty Coffee & Tea Extraction Craft

Great coffee and tea require **fresh whole beans/leaves, good water, a `$15` gram scale, and changing ONE variable at a time**.

## 1. The Coffee Extraction Compass (Taste -> Exact Fix)

- **Tastes SOUR, sharp, salty, thin, or grassy -> UNDER-EXTRACTED:**
  - *Fix (pick one):* **Grind FINER** (biggest lever!) -> OR use **hotter water** (light roasts love `205–212°F`!) -> OR extend steep/contact time.
- **Tastes BITTER, dry/astringent, hollow, or harsh -> OVER-EXTRACTED:**
  - *Fix (pick one):* **Grind COARSER** -> OR lower water temp slightly (dark roasts prefer `195–200°F`) -> OR shorten brew time.
- **Tastes WEAK/watery (not sour) vs. TOO INTENSE (not bitter) -> STRENGTH (Ratio):**
  - Keep grind fixed; adjust coffee-to-water ratio (filter baseline **`1:16`**, e.g. `20g` coffee : `320g` water; espresso baseline **`1:2`** in `25–32 sec`).
- **Equipment Priority Order:** Fresh beans (roasted 1–5 weeks ago) + **Burr grinder** (never whirling blade grinders!) + filtered water > fancy machine!

## 2. Tea Temperature & Steep Precision (Stop Boiling Green Tea!)
- **Delicate Green / White Tea:** **`165–175°F (74–80°C)`** for `1.5–2.5 min` (boiling water scorches catechins -> instant bitterness!).
- **Oolong:** **`185–195°F (85–90°C)`** for `2–3 min` (or multiple short Gongfu infusions).
- **Black / Pu-erh / Herbal:** **`205–212°F (96–100°C)`** for `3–5 min` (5–7 min for herbal tisanes).

Consult `references/coffee-compass-and-tea-steep-chart.md` for brew method baselines and water-mineral guidelines.

### Reference: `craft-specialty-coffee-and-tea-extraction/references/coffee-compass-and-tea-steep-chart.md`

# Coffee Brew Baselines & Loose-Leaf Tea Chart

## 1. Proven Coffee Method Starting Points
| Method | Ratio (Coffee:Water) | Grind | Water Temp | Total Time |
| :--- | :---: | :--- | :---: | :---: |
| **Pour-Over (V60/Chemex)** | `1:16` (`20g:320g`) | Medium-Fine | `200–210°F` | `2:45–3:30` |
| **AeroPress** | `1:14` (`15g:210g`) | Medium-Fine | `195–205°F` | `2:00–2:30` |
| **French Press (Hoffmann)** | `1:15` (`30g:450g`) | Medium | `205°F` | `4m` steep + `5m` settle |
| **Espresso** | `1:2` (`18g -> 36g` out) | Very Fine | `200°F` | `25–32 sec` |
| **Cold Brew Concentrate** | `1:8` (`100g:800g`) | Coarse | Cold/Room | `14–18 hrs` (dilute 1:1) |

## 2. Golden Rule of Dialing In
Change **only ONE variable per brew** (always adjust **grind size first**, ratio second, temperature third) so you actually learn what fixed the cup!

---

