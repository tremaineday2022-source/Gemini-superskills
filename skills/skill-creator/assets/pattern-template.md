---
name: {{SKILL_NAME}}
description: {{DESCRIPTION}}
metadata:
  archetype: "pattern"
  version: "1.0.0"
---
# {{SKILL_TITLE}}

## 1. Core Mental Model
- **Essence:** One-sentence statement of the architectural insight or decision rule.
- **Why It Matters:** The concrete class of bugs, drift, or complexity this pattern eliminates.

## 2. Recognition vs. Counter-Examples
| Apply This Pattern When | Do NOT Apply When |
|---|---|
| Concrete structural symptom A | Simpler direct alternative handles case cleanly |
| Concrete structural symptom B | Applying pattern adds indirection with zero risk reduction |

## 3. Before / After Transformation
### Before (Fragile / Coupled)
```text
Short concrete snippet illustrating the anti-pattern.
```

### After (Clean Pattern Applied)
```text
Short concrete snippet illustrating the decoupled / invariant-preserving solution.
```

## 4. Output Contract
When applying this pattern, deliver:
1. Identified boundary or invariant being protected.
2. Exact structural change applied.
3. Verification proving the invariant holds across edge cases.

## 5. Common Mistakes
- **Mistake 1:** Applying the pattern mechanically without checking the counter-example column.
- **Mistake 2:** Mixing old and new abstractions in the same boundary.
