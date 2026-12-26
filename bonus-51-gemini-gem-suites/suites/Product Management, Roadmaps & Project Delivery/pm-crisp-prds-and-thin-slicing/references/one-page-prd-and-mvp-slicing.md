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
