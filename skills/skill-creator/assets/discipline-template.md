---
name: {{SKILL_NAME}}
description: {{DESCRIPTION}}
metadata:
  archetype: "discipline"
  version: "1.0.0"
---
# {{SKILL_TITLE}}

## 1. The Iron Law
```text
STATE THE NON-NEGOTIABLE INVARIANT HERE IN ONE LINE.
```

**Violating the letter of this rule violates its spirit.** No exceptions for "quick fixes", "obvious edits", or sunk-cost work.

## 2. When This Gate Applies
- Activate BEFORE taking any irreversible or gated action in this domain.
- Trigger symptoms (when tempted to skip): tight deadlines, sunk-cost drafts, `"this is too simple to check"`.
- **Do NOT apply when:** Explicitly exempt observable condition (state observable predicate—never vague nuance clauses).

## 3. Mandatory Gate Procedure
1. **Announce Gate:** State explicitly that this gate is active.
2. **Execute Required Check:** Run the exact verification/baseline step BEFORE proceeding.
3. **Hard Stop on Failure:** If the gate fails, STOP and fix the root cause before moving forward.

## 4. Rationalization Table
| Excuse | Reality |
|---|---|
| "Too simple to need the gate" | Simple oversights cause silent production breaks. The check takes seconds. |
| "I already verified it mentally" | Mental checks miss edge cases and prove nothing. Run the real check. |
| "I will clean it up right after" | Post-hoc fixes rarely happen and hide baseline failures. |

## 5. Red Flags — STOP Immediately
- Thinking `"just this once"` or `"this case is different because..."`
- Keeping unverified output `"as reference"` instead of rerunning properly
- Arguing for a hybrid shortcut that skips the mandatory step

## 6. Verification Proof
- Quote exact command output, test count, or file diff proving the gate passed.
