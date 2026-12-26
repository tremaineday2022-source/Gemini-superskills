# Universal Product Management, Roadmaps & Project Delivery AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: pm-crisp-prds-and-thin-slicing -->

---
name: pm-crisp-prds-and-thin-slicing
description: Writing crisp 1-page Product Requirements Documents (PRDs) with explicit Non-Goals, measurable success metrics, edge cases, and thin vertical MVP slicing ("skateboard to car"). Use when scoping software, hardware, or operational projects cleanly.
---

# Crisp 1-Page PRDs & Thin-Slice MVP Scoping

Nobody reads a 25-page waterfall spec—and teams ship the wrong thing when requirements are fuzzy! A great **1-Page PRD** aligns engineering, design, and stakeholders in 5 minutes by being crystal clear about **what we are NOT building**.

## 1. The 7-Section 1-Page PRD Architecture

1. **Problem & Evidence (3–4 lines):** Who hurts, how often, and what real user/data evidence proves it matters now?
2. **Goal & Measurable Success Metrics:** Primary outcome metric + **1 Guardrail Metric** (so boosting clicks doesn't tank retention or latency!).
3. **Explicit Non-Goals (THE MOST IMPORTANT SECTION!):** List 3–5 tempting adjacent features we are deliberately **OUT OF SCOPE** for v1 to protect ship dates!
4. **Core User Flow & Edge Cases:** Happy path + error, empty, permission, and rollback states.
5. **Acceptance Criteria:** Testable `Given / When / Then` conditions—zero ambiguous adjectives ("fast", "intuitive").
6. **Thin Vertical Slices (Ship Value Early):** Slice vertically end-to-end (**working skateboard -> scooter -> bike -> car**), NEVER horizontally (building a giant database schema + half-finished API with zero usable UI for 4 months!).
7. **Rollout, Feature Flag & Kill-Switch Plan:** How we release safely (`10% -> 50% -> 100%`) and revert in `< 5 minutes` if metrics break.

Consult `references/one-page-prd-and-mvp-slicing.md` for a copy-ready 1-Page PRD template and thin-slicing examples.

### Reference: `pm-crisp-prds-and-thin-slicing/references/one-page-prd-and-mvp-slicing.md`

# Copy-Ready 1-Page PRD Template & Thin-Slicing Guide

## 1. 1-Page PRD Skeleton
- **Title / Owner / Target Ship Window:** `...`
- **Problem Statement + Evidence:** `...`
- **Success Metric & Guardrail Metric:** `Increase X from A to B without degrading Y`
- **Explicit Non-Goals (Out of Scope for v1):**
  - Not building `...`
  - Not supporting `...` until v2 validates demand
- **Core Flow & Acceptance Criteria:** `Given ..., When ..., Then ...`
- **Dependencies, Risks & Rollback Plan:** `Feature flag name, kill switch, owner`

## 2. Horizontal Trap vs. Vertical Thin Slice
- **Trap (Zero value until Week 12):** Build all 6 export formats + custom template builder + admin permissions before shipping anything.
- **Vertical Thin Slice (Value in Week 2):** Ship clean 1-click CSV export for standard users first -> validate actual usage -> add PDF/custom fields only if users pull for it!

---

<!-- SKILL: pm-execution-risks-and-retros -->

---
name: pm-execution-risks-and-retros
description: Pragmatic project delivery covering lightweight RAID logs (Risks, Assumptions, Issues, Dependencies), honest RAG async status updates, PERT schedule ranges, and blameless post-mortems. Use when keeping cross-functional projects on track without meeting bloat.
---

# Execution Hygiene, RAID Logs & Blameless Retros

Projects rarely fail overnight—they slip **one unspoken dependency and one optimistic single-date estimate at a time**.

## 1. Lightweight Execution Tools (Zero Bureaucracy)

1. **The 4-Row RAID Log:** Track strictly what can derail delivery:
   - **R**isks (*might* happen -> owner + mitigation trigger)
   - **A**ssumptions (unverified beliefs we must validate in Week 1!)
   - **I**ssues (happening *right now* -> blocker + owner + ETA)
   - **D**ependencies (waiting on another team/vendor -> confirm handoff date in writing!)
2. **Async Weekly Status Update (5-Line RAG Format):**
   - **Status:** `GREEN` (on track) / `AMBER` (slip risk, mitigation active) / `RED` (blocked, needs exec decision NOW!).
   - **Shipped This Week** (`2–3 bullets`) -> **Next Week** (`2–3 bullets`) -> **Blockers / Exact Ask** (name the person + decision needed!).
3. **Never Quote a Single Fantasy Date:** Give a **PERT range** (`Expected` vs. `95% Confidence Date`) early—or fix the date and explicitly flex scope!
4. **Blameless Post-Mortems & Retros:** Assume smart people made reasonable decisions with the info they had. Focus 100% on **Timeline -> Contributing System Factors -> Concrete Preventative Action Items** (owner + due date)—never finger-pointing!

Consult `references/raid-logs-and-blameless-retros.md` for copy-ready status templates and a 30-minute retro agenda.

### Reference: `pm-execution-risks-and-retros/references/raid-logs-and-blameless-retros.md`

# Async Status Update & Blameless Post-Mortem Templates

## 1. Crisp Weekly Async RAG Status Template
```markdown
**Project:** [Name] | **Status:** AMBER | **Target Window:** Oct 14–18
- **Shipped:** Completed checkout API integration & staging load test.
- **Next:** Finalize error states + launch 10% feature-flag canary.
- **Risk / Ask:** Need Legal sign-off on updated ToS snippet from @Alex by Wed 3 PM to hold Oct 14 canary.
```

## 2. 30-Minute Blameless Retro Agenda
1. **Facts & Timeline (5 min):** What actually happened (no opinions yet)?
2. **What Went Well (5 min):** Protect habits that worked.
3. **System Friction (10 min):** Where did process, tooling, handoffs, or unclear specs fail us?
4. **Pick MAX 2 Concrete Experiments (10 min):** Assign 1 owner + 1 review date—fixing 2 real bottlenecks beats listing 15 forgotten complaints!

---

<!-- SKILL: pm-prioritization-and-roadmaps -->

---
name: pm-prioritization-and-roadmaps
description: Quantitative backlog prioritization using RICE and WSJF, outcome-driven Now/Next/Later roadmaps, and handling executive or HiPPO feature requests with explicit trade-off framing. Use when deciding what to build next under constrained team capacity.
---

# Quantitative Prioritization & Outcome Roadmaps

When everything is "P0 Urgent," nothing is prioritized. Good roadmaps communicate **outcomes and trade-offs**, not fragile 18-month Gantt fantasies.

## 1. Choosing the Right Prioritization Lens

1. **RICE Scoring (`(Reach * Impact * Confidence) / Effort`):** Best for comparing diverse growth/user features fairly—forces explicit **Confidence %** (`100%` proven data vs. `50%` gut hunch) so loud guesses don't beat validated wins!
2. **WSJF (`Cost of Delay / Job Size`):** Best when deadlines, compliance, or urgent revenue leaks make **delay itself costly** (`Cost of Delay = User Value + Time Criticality + Risk Reduction`).
3. **Now / Next / Later Outcome Roadmaps:**
   - **Now (Committed, 4–6 wks):** High certainty, scoped thin slices.
   - **Next (Validating, 1–2 qtrs):** Problem statements + discovery spikes, not locked UI specs.
   - **Later (Directional):** Strategic themes without fake delivery dates!
4. **Saying "Not Now" to HiPPO / Stakeholder Requests Without Friction:** Never just say "no"—present an **explicit swap**: *"We can pull Feature X into this sprint—which of Priority A or Priority B should we pause to make room?"*

## 2. Deterministic RICE, WSJF & PERT Schedule Calculator
Run `scripts/roadmap_prioritizer_calc.py` (pure Python 3) to score & rank competing initiatives by RICE/WSJF and compute honest 3-point **PERT** schedule confidence bounds!

Consult `references/rice-wsjf-and-stakeholder-alignment.md` for scoring calibration rubrics and stakeholder trade-off scripts.

### Reference: `pm-prioritization-and-roadmaps/references/rice-wsjf-and-stakeholder-alignment.md`

# RICE / WSJF Calibration & Stakeholder Alignment Reference

## 1. RICE Scoring Calibration Scale
- **Reach:** Estimated users impacted per quarter (real number, e.g. `2,500`).
- **Impact:** `3` = Massive, `2` = High, `1` = Medium, `0.5` = Low, `0.25` = Minimal.
- **Confidence:** `1.0` (strong quantitative data + user tests), `0.8` (partial evidence), `0.5` (hypothesis/gut instinct).
- **Effort:** Total cross-functional **person-weeks** (eng + design + QA + rollout—never dev coding hours alone!).

## 2. Three-Question Feature Triage (Fast Filter)
Before scoring any request, ask:
1. *What breaks or hurts if we wait 6 months to build this?*
2. *Is there a manual / no-code test we can run in 2 days to prove demand first?*
3. *Which active top-3 priority does this displace?*

---

