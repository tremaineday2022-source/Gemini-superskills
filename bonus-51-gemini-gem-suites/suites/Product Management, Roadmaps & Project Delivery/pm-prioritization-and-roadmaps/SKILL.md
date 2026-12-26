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
