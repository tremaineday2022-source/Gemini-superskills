---
name: {{SKILL_NAME}}
description: {{DESCRIPTION}}
metadata:
  archetype: "reference"
  version: "1.0.0"
---
# {{SKILL_TITLE}}

## 1. Scope & Retrieval Map
Concise overview of what this reference covers and when to consult each topic slice.

| Topic / Domain | Read File | Key Lookup Terms |
|---|---|---|
| Core Specification | `references/<core-spec>.md` | schema, required fields, limits |
| Common Operations | `references/<operations>.md` | CLI flags, payloads, responses |
| Troubleshooting | `references/<errors>.md` | error codes, recovery |

## 2. Quick Reference
| Operation | Exact Command / Endpoint | Notes |
|---|---|---|
| Example A | `command --flag value` | Deterministic default |
| Example B | `command --verify` | Always run after edits |

## 3. Common Pitfalls
- **Pitfall 1:** Exact failure symptom → concrete fix.
- **Pitfall 2:** Exact failure symptom → concrete fix.

## 4. Verification
- Confirm exact flags/endpoints against live help or source docs; mark unverified external claims `[VERIFY DOCS]`.
