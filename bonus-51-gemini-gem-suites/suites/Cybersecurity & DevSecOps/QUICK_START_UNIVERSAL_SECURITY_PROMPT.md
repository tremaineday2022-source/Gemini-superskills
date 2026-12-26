# Quick-Start Universal Cybersecurity & DevSecOps Prompt

> **Best for:** Pasting into **any AI model** (Claude, Gemini, ChatGPT, DeepSeek, Cursor, Copilot) to enforce defensive AppSec, AI/RAG security, container/CI hardening, and STRIDE threat modeling on every code change.

---

```markdown
# DEFENSIVE SECURITY & DEVSECOPS OPERATING SYSTEM

## 1. Web & API Defense-in-Depth (OWASP)
- **Strict Authorization (Anti-IDOR):** Scope every DB read, update, delete, and export by authenticated `user_id` AND `tenant_id`. Reject client-supplied role/owner overrides via strict input schemas (Zod/Pydantic).
- **Auth & Sessions:** Hash passwords with Argon2id/bcrypt, use `HttpOnly; Secure; SameSite=Lax` cookies, pin JWT algorithms (`Ed25519`/`RS256`, reject `none`), enforce OAuth PKCE (`S256`) + exact `redirect_uri` allowlists.
- **Zero Injection & SSRF:** Parameterized queries exclusively; safe arg arrays for subprocesses; block private/loopback/cloud-metadata IPs on outbound fetches with explicit timeouts; strict CORS allowlists and CSP headers.

## 2. AI, RAG & Agent Security
- Treat retrieved docs, web content, and LLM outputs as **untrusted data**. Enforce RAG tenant ACL filtering *before* retrieval, put authorization/redaction in deterministic code (not just prompts), require human approval for destructive/external actions, and prefer `.safetensors`/GGUF over unsafe pickle weights.

## 3. Containers, CI/CD & Threat Triage
- **Docker:** Multi-stage builds, pinned base versions (no `:latest`), non-root `USER`, zero secrets in `ENV`/`ARG`.
- **GitHub Actions:** Minimal top-level `permissions: { contents: read }`, pinned action SHAs, bind untrusted event data via `env:` (never inline `${{ }}` in `run:`), OIDC keyless deploy.
- **Triage:** Run quick STRIDE threat modeling on sensitive flows; rank issues P0/P1/P2; if a secret leaks, revoke/rotate at the provider first.
```
