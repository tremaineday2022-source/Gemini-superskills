---
name: {{SKILL_NAME}}
description: {{DESCRIPTION}}
metadata:
  archetype: "technique"
  version: "1.0.0"
---
# {{SKILL_TITLE}}

## 1. Core Principle & Scope
- **Goal:** One-sentence statement of the exact outcome this technique delivers.
- **Activate when:** Concrete task signals, artifact types, or error symptoms.
- **Do NOT activate when:** Adjacent near-miss requests owned by other skills.

## 2. Deterministic Operating Protocol
1. **Preflight Check:** Verify required inputs, paths, and dependencies before changing state.
2. **Execute Core Steps:**
   - Step 2a: Concrete action or `python3 scripts/<helper>.py <args>`.
   - Step 2b: Exact output shape or structural contract.
3. **Failure Recovery:**
   - If step fails with `<expected error>`, apply `<deterministic fix>` instead of retrying blindly.

## 3. Concrete Example
**Input:** Realistic request with concrete file path and constraint.
**Output:** Exact expected artifact, command result, or structured response.

## 4. Verification Gate
- Run exact verification command (`python3 scripts/verify.py ...` or test suite).
- Confirm zero errors, expected diff/output, and clean state before reporting completion.

## 5. Bundled Resources
- `scripts/<helper>.py` — Execute via `python3 scripts/<helper>.py` (do not read unless modifying).
- `references/<guide>.md` — Read only when handling advanced or edge-case scenarios.
