# Universal Event Planning, Hosting & Group Logistics AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: event-budgets-and-group-splitting -->

---
name: event-budgets-and-group-splitting
description: Transparent event budget tracking, realistic RSVP no-show buffers (15-20%), vendor deposit protection, and zero-awkwardness group cost splitting for trips, dinners, and parties. Use when managing shared event finances cleanly.
---

# Event Budgets, RSVP Math & Zero-Drama Cost Splitting

Money awkwardness ruins great group trips and parties—**agree on the budget ceiling and split rules BEFORE booking a single deposit!**

## 1. Realistic Attendance & Budget Buffers

- **RSVP Attrition Rule**: For casual open-invite parties, expect **`75–85%`** of "Yes" RSVPs to attend (plan food/seating cleanly without overbuying 40% waste; for seated catered weddings/dinners, lock firm RSVPs `14 days` out).
- **Contingency Line (`15%`)**: Always reserve `15%` of total budget for last-minute ice, extra chairs, delivery tips, and forgotten cables.

## 2. Zero-Awkwardness Group Split Rules

1. **Collect Deposits Upfront for Big Group Rentals**: Never float a `$3,000` Airbnb alone hoping 8 friends pay you back later—collect non-refundable shares *before* confirming the booking!
2. **State Split Method Early**:
   - *Even Split*: Works cleanly when everyone shares similar dishes/rooms.
   - *Itemized Split*: Mandatory when some guests order expensive alcohol/suites while others stay sober or share bunk rooms (always split tax & tip proportionally!).
3. **Track Shared Costs Live**: Log receipts immediately in one shared ledger (`Splitwise` / shared sheet) and settle up within `48 hours` of the event!

Consult `references/group-split-etiquette.md` for polite upfront budget scripts.

### Reference: `event-budgets-and-group-splitting/references/group-split-etiquette.md`

# Group Budget & Cost-Splitting Scripts Reference

## 1. Polite Upfront Group Trip / Party Cost Message
> *"Hey everyone! Looking at [Cabin/Venue] for [Dates] — total comes to `$[X]` per person assuming `[N]` confirmed guests (plus shared groceries split evenly; personal drinks itemized). If you're 100% in, please send the `$[Deposit]` share by [Day] so I can lock the booking!"*

## 2. Proportional Tax & Tip Formula
Never divide a `$200` tax+tip blindly when Person A had `$15` pasta and Person B had `$95` steak+cocktails:
`Person_Total = Person_Subtotal × (1 + TaxRate + TipRate)` — fair to the exact penny!

---

<!-- SKILL: event-food-drinks-and-guest-experience -->

---
name: event-food-drinks-and-guest-experience
description: Accurate guest catering quantities (appetizers, mains, drinks, ice), effortless dietary-restriction inclusion, room flow and acoustic comfort, and warm hosting psychology. Use when sizing food/drinks or designing a memorable guest experience.
---

# Catering Math, Dietary Inclusion & Guest Flow

The two biggest hosting killers are **running out of ice/drinks** and **bottlenecking everyone in a tiny kitchen doorway**.

## 1. Proven Hosting Quantity Rules

- **Drinks**: Plan **`2 drinks` per guest in Hour 1 + `1 drink` per guest each hour after**; keep at least `35–40%` great zero-proof options (sparkling water, citrus mocktails, iced tea) so non-drinkers feel genuinely hosted!
- **Ice (People ALWAYS Underbuy Ice!)**: Plan **`1.5–2 lb` of ice per guest** (covers drinking glasses + chilling cooler tubs; `2.5 lb` outdoors in summer!).
- **Appetizers & Mains**: `4–6` appetizer bites/guest before dinner (`8–12` bites if appetizer-only party!); `6–8 oz` cooked protein + `2` generous sides per adult for dinner.
- **Zero-Stress Dietary Inclusion**: Collect allergies on the RSVP; build modular bars (tacos, bowls, pasta-with-separate-sauces) and put small tent cards labeling `GF`, `Vegan`, `Dairy-Free`, `Contains Nuts` so guests eat comfortably without awkward interrogation!

## 2. Room Flow & Acoustic Warmth

- **Separate Drink Station From Food Table**: Splitting bar and buffet eliminates 90% of crowd jams!
- **Lighting & Music**: Warm lamps/string lights beat harsh overhead fluorescents; keep background music low enough that two people 3 feet apart never have to shout.

## 3. Deterministic Catering & Split-Bill Calculator

Run `scripts/event_planner_calc.py` (pure Python 3) to compute exact appetizer bites, protein weight, drink counts, ice pounds, and fair group bill splitting!

Consult `references/catering-and-flow-cheat-sheet.md` for quick multipliers.

### Reference: `event-food-drinks-and-guest-experience/references/catering-and-flow-cheat-sheet.md`

# Event Catering & Hosting Cheat Sheet

- **Standard Wine / Spirits Yield**: `1` 750ml bottle of wine = `5` pours; `1` 750ml bottle of spirits = `~16` standard `1.5 oz` cocktails.
- **Bathroom Readiness**: Stock `2` extra visible toilet-paper rolls, fresh hand towel, soap, and a small lined trash bin before guests arrive.
- **Trash / Recycling**: Place clearly labeled bins right near the food/drink zone so guests naturally bus their own cups without leaving piles!

---

<!-- SKILL: event-timelines-and-run-of-show -->

---
name: event-timelines-and-run-of-show
description: Backward-counting event planning timelines, minute-by-minute Run-of-Show sheets, vendor confirmation cadence, weather/tech Plan-B buffers, and calm hosting coordination for birthdays, weddings, game nights, dinners, and workshops. Use when organizing any group gathering smoothly.
---

# Event Timelines & Run-of-Show Mastery

Great hosts aren't frantically washing dishes or hunting for an HDMI cable as guests knock on the door—they **work backward from Start Time with built-in buffers**.

## 1. Backward Countdown Architecture

- **Milestone Anchors (Scale to Event Size)**:
  - *4–8 Weeks Out (Parties/Workshops)* / *6–12 Months (Weddings)*: Lock Date, Budget Ceiling, Venue, Guest List, and **Save-the-Date / Invite**.
  - *2 Weeks Out*: Lock RSVP headcount + **collect all dietary/allergen notes** + confirm catering/AV/rentals.
  - *3 Days Out*: Buy all non-perishable drinks, plates, napkins, and decor; prep playlist & test projector/speakers!
  - *Day Before*: Prep cold dishes/sauces, chill drinks, set up tables/chairs, lay out extension cords & trash/recycling bins.
  - *T-60 Min (The Host Buffer)*: Everything is **ready 1 hour before guests arrive** so you shower, put ice out at T-15 min, turn on music + lights, and greet guest #1 relaxed!

## 2. The 1-Page Run-of-Show Sheet

Assign **1 clear owner** (never *"everyone"*!) to every transition (`Setup → Arrival/Welcome → Main Meal/Activity → Toast/Highlight → Dessert/Wind-Down → Teardown`). Always include a **1-line Rain / Late-Vendor / AV Plan B**.

Consult `references/run-of-show-template.md` for a ready-to-fill Run-of-Show table.

### Reference: `event-timelines-and-run-of-show/references/run-of-show-template.md`

# 1-Page Event Run-of-Show Template

| Time | Block / Cue | Owner | Key Notes / Plan B |
| :--- | :--- | :---: | :--- |
| `T - 60m` | Final setup, music on, bathrooms stocked | Host | Keep 2 spare phone chargers & stain pen handy |
| `T - 15m` | Fill ice tubs, uncover cold apps, warm oven | Helper A | — |
| `T + 0m` | Doors open — welcome drink in hand within 2 min! | Host | Name tags / icebreaker if groups don't know each other |
| `T + 45m` | Main meal / main workshop / game kickoff | Host | Label ALL dishes with allergens (`GF / Vegan / Nuts`) |
| `T + 2.5h` | Dessert + coffee/water reset | Helper B | Dim lights slightly + mellow playlist for wind-down |

---

