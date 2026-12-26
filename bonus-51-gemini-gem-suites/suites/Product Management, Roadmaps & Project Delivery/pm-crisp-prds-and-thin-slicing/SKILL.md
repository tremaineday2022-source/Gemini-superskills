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
