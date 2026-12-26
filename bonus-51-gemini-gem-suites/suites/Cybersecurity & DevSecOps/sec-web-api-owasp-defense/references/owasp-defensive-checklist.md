# OWASP Web & API PR Security Checklist

Check every backend/API PR against these 8 hard gates:
- [ ] **AuthN + AuthZ**: Every non-public endpoint verifies identity AND checks resource ownership (`owner_id` / `tenant_id`).
- [ ] **Boundary Schemas**: Strict Pydantic/Zod schemas reject unknown fields (blocks Mass Assignment!) and enforce scalar types (blocks NoSQL object injection!).
- [ ] **Parameterized DB**: Zero raw string-concatenated SQL or unvalidated dynamic `ORDER BY` columns (whitelist enums only).
- [ ] **Safe Outbound Calls**: Explicit timeouts + SSRF private-IP blocklist on any user-influenced URL fetch.
- [ ] **Secrets Hygiene**: Zero hardcoded API keys, JWT secrets, or `.env` files committed.
- [ ] **Response DTO Hygiene**: Never serialize raw DB models containing `password_hash`, internal tokens, or private notes.
- [ ] **Rate Limits & Idempotency**: Brute-force protection on login/OTP/reset + idempotency keys on billing/transfers.
- [ ] **Security Headers**: `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY` (or CSP `frame-ancestors`), clean `Content-Security-Policy`.
