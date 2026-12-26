---
name: sec-web-api-owasp-defense
description: Defensive web and API application security covering OWASP Top 10 & API Security Top 10: IDOR/BOLA authorization scoping, SQLi/NoSQLi/SSRF/XSS/CSRF prevention, OAuth2/PKCE/JWT hardening, session security, and rate limiting. Use when building, reviewing, or hardening web apps and APIs defensively.
---

# Defensive Web & API Security (OWASP Hardening)

Build security directly into code architecture from line one—preventing the highest-severity vulnerabilities found in modern web apps and APIs.

## 1. Authentication, Sessions & Token Integrity

- **Passwords**: Hash exclusively with `Argon2id` (preferred) or `bcrypt` (`cost >= 12`); apply sliding-window rate limits per IP + per account and return uniform login/reset error messages to prevent account enumeration.
- **Sessions**: Regenerate session ID on login & privilege escalation; enforce `HttpOnly; Secure; SameSite=Lax` (or `Strict`) cookies; revoke tokens server-side on logout/password reset.
- **JWT Hardening**: Pin the exact expected signing algorithm (`Ed25519` / `RS256`), reject `alg: "none"`, never verify `HS256` with an `RS256` public key, validate `iss`/`aud`/`exp`, and never expose tokens in URLs or `Referer` headers.
- **OAuth 2.0 / OIDC**: Exact byte-for-byte `redirect_uri` allowlist, mandatory PKCE (`S256`), and session-bound `state` CSRF verification.

## 2. Authorization & Injection Defenses

- **IDOR / BOLA (The #1 API Vulnerability)**: Scope **every** database read, update, delete, and export query by authenticated `user_id` AND `tenant_id` (`WHERE id = $1 AND owner_id = $2`). Never trust client-supplied `role`, `is_admin`, or `tenant_id` fields!
- **Parameterized Queries Only**: Zero string interpolation in SQL, NoSQL (`$where`, unvalidated query objects), LDAP, or shell commands (`execFile` with arg arrays instead of `sh -c`).
- **SSRF Defense**: Parse URLs, resolve DNS, block loopback/private/link-local/cloud-metadata ranges (`127.0.0.0/8`, `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `169.254.0.0/16`, `::1`, `fc00::/7`), re-check resolved IP on connect, and disable unvalidated redirects.
- **XSS / CSRF / CORS**: Auto-escaping templates + strict Content-Security-Policy (`CSP`), `SameSite` + CSRF tokens for cookie-auth mutations, and explicit CORS origin allowlists (never `Access-Control-Allow-Origin: *` with `Allow-Credentials: true`).

Consult `references/owasp-defensive-checklist.md` for a rapid PR security gate.
