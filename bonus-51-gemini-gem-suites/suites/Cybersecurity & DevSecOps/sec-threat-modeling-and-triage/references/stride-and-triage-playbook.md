# STRIDE Threat Modeling & Incident Triage Playbook

## 1. Compact Threat Model Matrix Template

| Trust Boundary / Asset | STRIDE Threat | Likelihood / Impact | Concrete Mitigation | Verification Test |
| :--- | :--- | :--- | :--- | :--- |
| `POST /api/export` | Info Disclosure (IDOR) | High / Critical | Scope SQL by `session.user_id` | Integration test: User B requests User A's ID → `403/404` |
| Webhook Receiver | Spoofing / Replay | Med / High | HMAC-SHA256 signature + timestamp window + idempotency key | Unit test: invalid sig / replayed event rejected |

## 2. Secret Leak Emergency Checklist (If a Key Hits Git or Logs)
1. **Revoke & rotate the credential at the provider FIRST** (never assume `git commit --amend` hides a pushed secret—automated scrapers harvest public pushes in seconds!).
2. Audit provider billing/access logs for unauthorized usage during the exposure window.
3. Scrub repo history (`git filter-repo`), verify `.gitignore`, and enable GitHub Push Protection.
