# Universal Emergency Preparedness & Crisis Readiness AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: crisis-72hr-kit-and-home-readiness -->

---
name: crisis-72hr-kit-and-home-readiness
description: Practical, calm 72-hour Go-Bag and home shelter-in-place readiness covering exact water and calorie math, light/power/NOAA radio gear, offline critical documents, medications, and pet supplies. Use when preparing a household for storms, outages, or evacuations without doom-prepping bloat.
---

# 72-Hour Go-Bag & Home Readiness Mastery

Preparedness isn't paranoia—it is **boring, calm resilience** that turns a 3-day storm outage or sudden evacuation from chaos into an inconvenience.

## 1. The 5 Non-Negotiable Supply Pillars (72-Hour Baseline)

1. **Water (Priority #1)**: **`1 gallon (3.8 L) per person per day`** minimum (drinking + basic hygiene) + extra for pets (`~0.5–1 gal/day` for medium/large dogs) and hot weather! Store unopened commercial jugs or food-grade containers rotated every 6–12 months + backup water filter/purification tablets.
2. **No-Cook Shelf-Stable Food**: `~2,000 kcal/adult/day` of foods your household *actually eats* (peanut butter, canned beans/tuna/chicken with **manual can opener!**, oats, trail mix, energy bars, pet food).
3. **Light, Power & Information**: LED headlamps/lanterns (hands-free beats flashlights; **avoid open candles during outages/quakes**—fire hazard!), charged power banks (`>=20,000 mAh`), AA/AAA batteries, and a battery/hand-crank **NOAA Weather Radio** (works when cell towers die!).
4. **Health, Hygiene & Warmth**: `7-day` backup of essential prescriptions, basic first-aid kit, N95 masks, wet wipes, trash bags, spare glasses, thermal blankets/warm layers.
5. **Grab-and-Go Binder + Cash**: Waterproof zip pouch holding physical copies + encrypted USB of IDs, insurance policies, prescriptions, emergency contacts, and **small-bill cash** (`$1s/$5s/$20s` — card readers fail when power/internet drops!).

## 2. Deterministic Supply Calculator

Run `scripts/emergency_kit_calculator.py` (pure Python 3) to calculate exact water gallons/liters, daily calories, battery backup Wh, and pet rations for your exact household size and target days!

Consult `references/72hr-kit-checklist.md` for a printable Go-Bag vs. Home Bin checklist.

### Reference: `crisis-72hr-kit-and-home-readiness/references/72hr-kit-checklist.md`

# Printable Go-Bag vs. Home Bin Checklist

## 1. Car / Evacuation Go-Bag (Grab in 2 Minutes)
- [ ] `1–2 L` water/person + compact filter straw + high-calorie bars
- [ ] Phone cables + charged `20,000 mAh` power bank + LED headlamp
- [ ] Rain poncho, warm socks/layer, work gloves, whistle, N95 masks
- [ ] Copies of IDs/insurance/meds + small-bill cash + paper local road map
- [ ] Pet leash/carrier + 3 days of kibble + collapsible bowl

## 2. Semi-Annual 10-Minute Maintenance (Daylight Saving Time Reset)
Check expiration dates on food/meds, top off power banks to 80–100%, test smoke & CO detector batteries, and refresh stored water.

---

<!-- SKILL: crisis-family-comms-and-triage-basics -->

---
name: crisis-family-comms-and-triage-basics
description: Household emergency communication plans, out-of-area check-in contacts, rally points, calm 911 reporting scripts, and non-diagnostic first-aid kit readiness. Use when setting up family/roommate crisis plans or preparing basic emergency checklists.
---

# Family Communications Plan & Emergency Basics

When local cell networks overload during a disaster, a **2-minute pre-agreed plan** prevents panic and reunites households fast.

## 1. The 3-Anchor Household Comms Plan

1. **Two Rally Points**:
   - *Immediate Spot* (e.g., neighbor's mailbox across the street for house fire).
   - *Neighborhood / City Spot* (e.g., local library/school parking lot if your block is blocked off).
2. **One Out-of-Area Check-In Contact**: Local calls often jam while **SMS text messages** to an out-of-state relative still slip through! Everyone texts the same out-of-area person `"SAFE at [location]"` as a central relay.
3. **Paper Contact Card**: Keep key phone numbers written on paper in every wallet/backpack (almost nobody memorizes phone numbers anymore when their phone battery dies!).

## 2. Calm 911 / Emergency Dispatch Script

Always give **LOCATION FIRST** (so help can roll even if the call drops!):
1. Exact street address / cross-street / landmark
2. Nature of emergency (*fire, unconscious person, severe bleeding, gas leak*)
3. Number of people affected & immediate hazards; stay on the line until the dispatcher hangs up.

*(Always call local emergency services immediately for life-threatening medical/fire/crime emergencies; take a certified Red Cross / AHA First Aid & CPR course for hands-on skills.)*

Consult `references/family-comms-card-template.md` for a printable wallet card.

### Reference: `crisis-family-comms-and-triage-basics/references/family-comms-card-template.md`

# Printable Household Emergency Contact Card

```text
[HOUSEHOLD EMERGENCY CARD]
- Home Address: __________________________
- Immediate Rally Point (Fire): __________________________
- Out-of-Neighborhood Rally Point: _______________________
- Out-of-Area Check-In Contact: [Name] / [Phone]
- Household Phones: [Name 1: ___] | [Name 2: ___]
- Critical Meds / Allergies / Blood Type: ________________
- Utility Shutoffs: Main Water [___] | Main Breaker [___] | Gas [___]
```

---

<!-- SKILL: crisis-weather-outage-and-evacuation -->

---
name: crisis-weather-outage-and-evacuation
description: Practical action playbooks for prolonged power outages, winter freezes, hurricanes, wildfires, and earthquakes, including strict carbon-monoxide generator safety, food-spoilage timelines, and evacuation triggers. Use when preparing for or managing severe weather or infrastructure disruptions.
---

# Severe Weather, Power Outage & Evacuation Playbooks

Know the **exact life-safety rules** before a storm hits so you never improvise fatal mistakes in the dark.

## 1. Non-Negotiable Carbon Monoxide (CO) & Outage Safety

- **Generators & Grills = OUTDOORS ONLY (`>= 20 feet` from doors, windows & vents)**: **NEVER** run a portable generator, charcoal grill, or camp stove inside a home, basement, carport, or even an *open* garage! Odorless carbon monoxide kills silently in minutes. Keep battery-backed **CO detectors** on every floor!
- **Fridge & Freezer Food-Safety Clock (Keep Doors SHUT!)**:
  - Unopened refrigerator stays safely below `40°F` for **`~4 hours`**.
  - Full unopened freezer holds safe temp **`~48 hours`** (`24 hours` half-full). When in doubt on perishable meat/dairy above `40°F` for `>2h`, throw it out!
- **Protect Electronics**: Unplug sensitive PCs/TVs during outages to protect against grid restoration surges; leave one lamp switched on to see when power returns.

## 2. Hazard-Specific Snap Actions

- **Deep Winter Freeze**: Drip indoor faucets on exterior walls slowly, open under-sink cabinet doors for warm air, disconnect outdoor hoses, and keep one "warm room" sealed with blankets over windows if heat fails.
- **Earthquake**: **Drop, Cover, and Hold On** under sturdy furniture away from glass (do NOT run outside into falling debris or stand in modern doorways!).
- **Wildfire / Flood Evacuation**: Leave EARLY when official orders issue; wear long cotton/wool sleeves + N95 for smoke; **never drive through flooded roadways ("Turn Around, Don't Drown" — 12 inches of rushing water floats a car!)**.

Consult `references/hazard-quick-cards.md` for pre-storm 24-hour prep checklists.

### Reference: `crisis-weather-outage-and-evacuation/references/hazard-quick-cards.md`

# Pre-Storm 24-Hour Action & Hazard Cards

## 1. 24 Hours Before Major Storm / Outage
- Charge all phones, laptops, power banks, and vehicle fuel tanks (`>= 3/4` full—gas pumps need electricity!).
- Freeze water bottles/jugs inside empty freezer gaps (acts as thermal mass + drinking water later!).
- Turn fridge/freezer to coldest setting ahead of time; fill bathtub if water-pressure loss is predicted (for toilet flushing/utility use).
- Photograph home interior/exterior & major belongings quickly for insurance documentation.

---

