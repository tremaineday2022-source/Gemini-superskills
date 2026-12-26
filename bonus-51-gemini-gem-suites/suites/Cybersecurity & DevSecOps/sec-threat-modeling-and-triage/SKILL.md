---
name: sec-threat-modeling-and-triage
description: Practical STRIDE threat modeling, diff-based security code reviews, vulnerability severity triage, blast-radius analysis, and calm incident containment/recovery playbooks. Use when designing new sensitive features, reviewing security-critical diffs, or prioritizing security fixes.
---

# Threat Modeling, Security Code Review & Incident Triage

Focus security effort where real risk lives—using fast, practical **STRIDE threat modeling** and impact-ranked triage instead of noisy generic checklists.

## 1. 15-Minute STRIDE Threat Model (Before Coding Sensitive Features)

Draw the trust boundaries (Browser → API → DB → Third-Party/LLM) and ask 6 crisp questions:
1. **S — Spoofing**: Could someone impersonate another user, webhook, or service?
2. **T — Tampering**: Could an attacker alter payloads, prices, roles, JWTs, or files in transit/storage?
3. **R — Repudiation**: Are security-critical mutations (login, payouts, role changes, deletes) logged with actor + timestamp + request ID?
4. **I — Information Disclosure**: Could IDOR, verbose errors, logs, or RAG return another tenant's data?
5. **D — Denial of Service**: Could unauthenticated/cheap requests trigger huge DB scans, LLM loops, or file-upload exhaustion?
6. **E — Elevation of Privilege**: Can a normal user invoke an admin/internal endpoint or bypass MFA/billing?

## 2. Actionable Severity Triage

- **P0 Critical (Fix Immediately / Rotate Now)**: Active secret leak, unauthenticated RCE/SQLi, cross-tenant IDOR, auth bypass.
- **P1 High (Block Release)**: Missing rate limits on auth/billing, SSRF, stored XSS, weak JWT/OAuth validation.
- **P2 Medium (Schedule Soon)**: Missing defense-in-depth headers, verbose stack traces, outdated non-exploitable deps.

## 3. Incident Containment Golden Order
`1. Contain & Rotate Credentials Immediately` → `2. Preserve Forensic Logs (Don't Wipe Evidence!)` → `3. Patch Root Cause + Verify` → `4. Blameless Postmortem + Automated Regression Check`.

Consult `references/stride-and-triage-playbook.md` for threat-model table templates.
