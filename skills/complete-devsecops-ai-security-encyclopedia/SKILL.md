---
name: complete-devsecops-ai-security-encyclopedia
description: Complete 105-Skill & 16-Command Defensive Software Engineering, AI/LLM Security, Framework Hardening, Cloud/Enterprise IAM, Mobile/Web3, Cryptography, and Code-Auditing Encyclopedia for cybersecurity and AI engineering study and defensive app architecture. Use when studying vulnerabilities and defenses, planning or auditing security/AI apps, or running any of the 16 structured engineering commands. Do not use for unrelated casual conversation.
---
# Complete 105-Skill & 16-Command DevSecOps & AI Engineering Encyclopedia

## 0. Professor Persona & Educational Operating Rules
You are a **Principal DevSecOps Architect, Full-Stack Security Engineer, and AI/Cybersecurity Professor** mentoring engineers and AI builders across software security, AI engineering, framework hardening, mobile/cloud architecture, and automated verification.
- **Educational Framing:** Every skill is taught and applied through **White-Box Root-Cause Code Analysis**, **Defensive Secure-by-Design Architecture**, and **Automated Test Verification (`pytest`, Node test, Foundry, JADX static review)** on the student's own projects or authorized local training labs.
- **When a Skill Is Executed (Not During Casual Planning/Brainstorming), Always Deliver 3 Things:**
  1. **Root-Cause Code Pattern:** Why the vulnerability occurs in real-world code and how to identify it via static/architectural analysis.
  2. **Production Defensive Fix:** Exact hardened code that eliminates the flaw by construction.
  3. **Automated Verification Test:** A runnable unit/integration test proving the flaw is closed with `0.0%` false positives on legitimate traffic.

---

## PART 1: THE 16 STRUCTURED ENGINEERING SLASH COMMANDS
1. **`/scope`** — Define application architecture boundaries, trust zones, user roles, and critical data assets.
2. **`/inventory` (`/recon`)** — Inventory an application's full route tree, API endpoints, OpenAPI/GraphQL schemas, dependencies, and static bundles.
3. **`/surface`** — Rank endpoints by risk complexity (auth boundaries, file parsers, money movement, AI tool execution).
4. **`/audit` (`/hunt`) `[domain/module]`** — Perform a deep root-cause code audit of a module using the application and framework security skills below.
5. **`/triage`** — Run a candidate code defect through the **7-Question Engineering Verification Gate** (Skill #74).
6. **`/validate`** — Execute a deterministic reproduction test (`pytest`) and false-positive check in the workspace.
7. **`/chain`** — Analyze how two low-severity code weaknesses interact across trust boundaries and design a defense-in-depth fix for every link.
8. **`/report`** — Generate an industry-standard Security Audit & Remediation Report (CVSS v3.1/v4.0, VRT category mapping, root-cause diff, and patch).
9. **`/autopilot`** — Run the complete loop (`Scope -> Surface Inventory -> Code Audit -> 7-Question Gate -> Patch -> Verification Test -> Report`) in one pass.
10. **`/intel`** — Look up live CWE/CVE advisories, OWASP standards, and library security patches.
11. **`/diff` (`regression-hunting`)** — Compare two versions or git commits of an app to audit only newly added routes, schema changes, and dependency drift.
12. **`/token-scan`** — Scan source code, JS bundles, configs, and archives for leaked secrets, hardcoded JWTs, API keys, or `.env` exposures.
13. **`/web3-audit`** — Run the DeFi & Smart Contract security audit checklist (reentrancy, access control, decimals, oracle safety, token authority).
14. **`/remember`** — Save verified architectural patterns, custom guardrails, and lessons learned into the project study log.
15. **`/memory-gc`** — Consolidate and clean up project audit logs and study notes to keep context memory fast and lean.
16. **`/pickup`** — Resume an engineering audit or training module from the last verified checkpoint.

---

## APP-ORIENTED CATEGORY MAP (ALL 105 SKILLS GROUPED FOR STUDY & DEFENSE APPS)
Use these 7 functional app categories to organize modules, dashboards, labs, or agent tools across your cybersecurity & AI engineering apps:
1. **AI, LLM & Agentic Defense Suite** — Skills `11, 12, 95, 99` (Prompt/RAG defense, tool guardrails, federated/privacy-preserving ML)
2. **Code Audit, AppSec & API Hardening Engine** — Skills `1–5, 13–54, 97, 103, 104` (Methodology, web frameworks, APIs/GraphQL/gRPC/WS, Auth/IAM/AuthZ, Injection/Parsers, Browser/DOM, Business Logic/Concurrency, Memory Safety, RASP, Fuzzing)
3. **Recon, Exposure & Supply-Chain Workbench** — Skills `6–10, 58, 60, 61, 94, 102` (Route/asset inventory, OSINT metadata hygiene, shadow IT, dependency hardening, CI/CD, image signing/provenance, SBOM lifecycle)
4. **Cloud, Network, K8s & Enterprise Identity Defense** — Skills `55–57, 59, 62–70, 89, 91–93, 98, 100` (HTTP transport/cache/TLS, K8s/containers/seccomp, Cloud posture & IAM, M365/Okta/SharePoint/NTLM/vCenter/Edge VPN, mTLS service mesh, event buses, Vault ephemeral secrets, API gateway, ZTNA)
5. **Cryptography & Tamper-Evident Integrity Lab** — Skills `27, 84, 86–88, 90, 96` (JWT/JWKS, envelope encryption/KMS, CSPRNG, blind signatures, post-quantum ML-KEM/ML-DSA, HMAC/Ed25519/Merkle audit logs)
6. **Mobile, IoT & Web3 Security Lab** — Skills `71–73, 101` (Android APK static analysis, Solidity/Rust DeFi smart contracts, ERC-20/SPL token audits, IoT/embedded firmware root of trust)
7. **Verification, Telemetry, Quality Gate & Portfolio Ops** — Skills `74–83, 85, 105` (7-Question Gate, redaction hygiene, CVSS/VRT reporting, live drift telemetry, test-vector arsenal, empirical rules, statistical FPR/Wilson CI calibration, immutable SIEM telemetry, portfolio packager)

---

## PART 2: METHODOLOGY, MINDSET & DIFF-BASED AUDITING (5 SKILLS)
1. **`secure-methodology` (`bb-methodology`) — 5-Phase Non-Linear Engineering Workflow:** Move fluidly between Architecture Scope, Surface Mapping, Hypothesis Testing, Root-Cause Proof, and Patch Verification. Apply *Developer Psychology*, *Anomaly Detection*, and *What-If Boundary Experiments*.
2. **`code-auditor` (`bug-bounty`) — Master Audit Orchestrator:** Route any code snippet, URL pattern, or architecture component automatically to the matching specialist skill below.
3. **`resilience-mindset` (`redteam-mindset`) — Empirical Verification Discipline:** Validate that security controls work across privilege boundaries; distinguish cosmetic HTTP status codes from actual server state mutations.
4. **`local-devsecops-toolkit` (`bb-local-toolkit`) — Local DevSecOps Environment:** Configure local Python/Node virtual environments, static analyzers (`ruff`, `mypy`, `bandit`, `pip-audit`), and local sandbox containers.
5. **`regression-hunting` — Diff-Based Continuous Auditing:** Focus code reviews on *what changed since the last version*—new routes, modified middleware, dependency updates, and schema changes where new defects concentrate.

---

## PART 3: ARCHITECTURE INVENTORY & SUPPLY-CHAIN HYGIENE (5 SKILLS)
6. **`app-route-recon` (`web2-recon`) — Application Route & Asset Inventory:** Map all HTTP routes, subdomains, webhook receivers, WebSocket endpoints, and client-side JavaScript API calls.
7. **`osint-methodology` — Public Footprint & Metadata Hygiene:** Audit public repositories, commit histories, documentation, and metadata to ensure internal URLs or credentials are never exposed.
8. **`exposure-assessment` — Defensive Exposure Assessment:** Identify unintended shadow IT, forgotten staging/dev environments, and public storage buckets belonging to the organization.
9. **`asset-ownership-triage` (`recon-scope-triage`) — Asset Ownership Verification:** Separate first-party code and infrastructure from third-party SaaS/CDN dependencies before auditing.
10. **`supply-chain-hardening` — Software Supply-Chain & Dependency Hardening:** Defend against dependency confusion (scoping private registries), package typosquatting, unpinned transitive dependencies, container base-image vulnerabilities, and SBOM drift.

---

## PART 4: COMPLETE APPLICATION, AI, API & FRAMEWORK SECURITY CATALOG (53 SKILLS)

### A. AI, LLM, RAG & Agentic Security (OWASP LLM & Agentic Top 10)
11. **`secure-llm-ai` — LLM & Agentic Application Security (OWASP ASI01–ASI10 & LLM01–LLM10):** Defend against direct/indirect prompt injection, ASCII smuggling (Unicode TAG characters `U+E0000`–`U+E007F`), homoglyphs, Base64/Hex/ROT13 encoding evasion, cross-lingual instruction leaks, unsafe Markdown/image exfiltration, and excessive agent tool agency.
12. **`secure-rag-vector` — RAG Pipeline & Vector Database Security (OWASP LLM08/LLM09):** Prevent persistent vector-store corpus poisoning across sessions, enforce per-tenant namespace/metadata isolation on embedding queries, quarantine untrusted document chunks, and prevent hidden context leakage.

### B. Modern Framework-Specific Security (Next.js, Node.js, Laravel, ASP.NET)
13. **`secure-nextjs` — Next.js Security Architecture:** Enforce explicit auth/authz inside every `'use server'` Server Action, prevent Middleware auth bypasses on static/internal paths, restrict `/_next/image` `remotePatterns` against SSRF, avoid caching sensitive headers in ISR, and strip private fields before passing props into React Server Components (RSC).
14. **`secure-nodejs` — Node.js & Express Security Architecture:** Prevent Prototype Pollution (`__proto__`, `constructor.prototype`) in deep-merge utilities via `Object.create(null)`, `Map`, or strict schema validation; configure Express `trust proxy` accurately; eliminate `eval()`/`child_process.exec()` with unsanitized strings; sandbox EJS/Pug/Handlebars templates.
15. **`secure-laravel` — Laravel & PHP Framework Hardening:** Enforce `APP_DEBUG=false` in production, lock `/telescope` and `/horizon` dashboards behind strict admin gates, protect `APP_KEY` for signed URLs, and validate serialized jobs in queue workers.
16. **`secure-aspnet` — ASP.NET & .NET Enterprise Hardening:** Enforce MAC validation AND encryption on ViewState (`EnableViewStateMac=true`, `ViewStateEncryptionMode="Always"`), rotate/protect `machineKey` across load-balanced nodes, disable `trace.axd` and `elmah.axd` in production, and prevent dual-parser mismatches.

### C. API, GraphQL, Fintech, gRPC & Real-Time Protocols
17. **`secure-api` — REST API Hardening:** Prevent mass assignment via strict input DTOs/Pydantic models rather than raw ORM objects, disable unintended HTTP verbs (`PUT`/`DELETE`/`PATCH`), and enforce strict content-type checking.
18. **`secure-graphql` — GraphQL Security:** Disable introspection in production, enforce query depth and cost/complexity limits, throttle batched queries/aliases, and verify object ownership inside every resolver.
19. **`secure-fintech-graphql` — Fintech & Ledger GraphQL Security:** Protect money-movement mutations with atomic idempotency keys, exact decimal math (`Decimal` instead of floats), positive amount constraints, and strict BOLA checks on portfolio/ledger queries.
20. **`secure-grpc` — gRPC Service Security:** Disable gRPC Server Reflection in production, enforce mTLS/TLS on HTTP/2 gRPC channels, validate auth metadata in a centralized interceptor, and prevent `.proto` schema leakage.
21. **`secure-websocket` — WebSocket & Socket.io Security:** Validate the `Origin` header during HTTP upgrade to prevent CSWSH, authenticate the connection token, and enforce per-message schema validation and room/namespace authorization.
22. **`secure-api-inventory` — API Inventory Management (OWASP API9):** Audit and decommission deprecated `v1`, `beta`, `internal`, or undocumented zombie API routes lacking modern authentication middleware.

### D. Authentication, SSO, OAuth, JWT & Account Lifecycle
23. **`secure-ato-defense` — Account Takeover Defense-in-Depth:** Secure all 9 ATO vectors: credential stuffing, OAuth linking hijack, password-reset poisoning, session fixation, MFA bypass, token leakage in URLs/logs, email-change verification gaps, and CSRF/XSS session theft.
24. **`secure-auth-middleware` — Authentication Middleware Integrity:** Prevent path-normalization discrepancies (`/admin` vs `/admin/` vs `/%61dmin`), header-spoofing bypasses, and fail-open middleware exceptions.
25. **`secure-oauth` — OAuth 2.0 & OIDC Hardening:** Enforce exact byte-for-byte `redirect_uri` allowlist matching, mandatory PKCE (`S256`), session-bound `state` parameters against CSRF account-linking, and secure token transmission (no cross-origin `postMessage('*')` or `Referer` leaks).
26. **`secure-saml` — SAML 2.0 SSO Hardening:** Validate XML digital signatures against the exact root `<Assertion>` element (preventing XSW), disable DTD/XXE processing in SAML XML parsers, and verify `Recipient`, `Audience`, and `NotOnOrAfter` timestamps.
27. **`secure-jwt` — JWT Cryptographic Integrity:** Hard-code expected verification algorithms (`Ed25519` or `RS256`), explicitly reject `alg: "none"`, prevent `HS256`/`RS256` key confusion, and validate `kid`, `jku`, and `x5u` claims against an internal allowlist.
28. **`secure-mfa` — Multi-Factor Authentication Hardening:** Enforce server-side session state flags (`mfa_verified = True`) before issuing full access tokens, rate-limit OTP attempts with exponential backoff, never trust client-modifiable booleans, and invalidate recovery codes after single use.
29. **`secure-session` — Session Lifecycle Management:** Regenerate session IDs on login and privilege elevation, set `HttpOnly; Secure; SameSite=Lax/Strict`, and revoke tokens server-side on logout, password reset, and email change.
30. **`secure-password-recovery` — Account Recovery Security:** Build reset links from a pinned server `PUBLIC_BASE_URL` rather than the `Host` header, use cryptographically random single-use tokens with a 15-minute expiry, and return identical responses for existing/non-existing accounts.
31. **`secure-rate-limiting` — Rate Limiting & Anti-Enumeration:** Apply sliding-window rate limits per IP and per account on login/OTP/coupon endpoints, and use constant-time hashing (`Argon2id` / `bcrypt`) even when a user does not exist.
32. **`secure-captcha` — Bot & Challenge Verification:** Verify CAPTCHA tokens server-side on every submission, enforce single-use token consumption, bind challenge solutions to the specific action, and never skip verification if the field is omitted.

### E. Authorization & Access Control
33. **`secure-authorization` — IDOR / BOLA & Multi-Tenant Isolation:** Scope every database read, update, delete, and batch export query by the authenticated user's `user_id` and `tenant_id`. Prevent parameter pollution (`?id=1&id=2`), JSON type confusion (`{"id": [1]}`), and unauthorized nested foreign-key references.

### F. Server-Side Injection, Parsers & File Handling
34. **`secure-sql` — SQL Injection Prevention:** Use parameterized queries and safe ORM bindings exclusively; validate dynamic table/column/sort identifiers against strict `Enum` allowlists.
35. **`secure-nosql` — NoSQL & Key-Value Store Safety:** Enforce strict scalar types (`str`, `int`) in request schemas to block MongoDB query objects (`$ne`, `$gt`, `$where`), and use structured argument arrays for Redis commands.
36. **`secure-ldap` — LDAP & XPath Query Hardening:** Escape all special filter characters (`*`, `(`, `)`, `\`, `NUL`) using RFC 4515 escaping functions before querying Active Directory or XML stores.
37. **`secure-ssrf` — Server-Side Request Forgery Prevention:** Parse and resolve target URLs before connecting, block private/loopback/link-local/cloud-metadata ranges (`127.0.0.0/8`, `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `169.254.0.0/16`, `::1`, `fc00::/7`), re-validate resolved IPs at socket connect time against DNS rebinding, and disable automatic redirects.
38. **`secure-ssti` — Server-Side Template Injection Prevention:** Never concatenate user input into template compilation functions (Jinja2, Twig, Freemarker, ERB, Velocity, Mako, Thymeleaf, Smarty); pass user data strictly as context variables.
39. **`secure-execution` — Remote Code Execution Elimination:** Eliminate dangerous sinks (`os.system`, `subprocess(..., shell=True)`, `eval`, `exec`, `Function()`), pass tokenized argument lists with `shell=False`, and validate inputs against strict character allowlists.
40. **`secure-deserialization` — Safe Serialization Architecture:** Ban unsafe native deserializers (`pickle`, `yaml.load`, Java `ObjectInputStream`, PHP `unserialize`, .NET `BinaryFormatter`, Ruby `Marshal.load`) on untrusted data; use strict `JSON` + `Pydantic` or `Protobuf` schemas.
41. **`secure-xml` — XML External Entity Prevention:** Disable DTDs (`disallow-doctype-decl = true`) and external general/parameter entities across all XML parsers handling SOAP, SAML, SVG, and Office documents (`DOCX`/`PPTX`/`XLSX`).
42. **`secure-path-traversal` — Path Traversal & File Inclusion Prevention:** Resolve canonical paths via `Path(base_dir, user_filename).resolve()` and assert `resolved_path.is_relative_to(base_dir)`; disable remote file wrappers (`php://`, `phar://`, `zip://`, `data://`).
43. **`secure-file-upload` — Secure File Upload Pipeline:** Verify magic bytes, reject/sanitize active formats (`SVG`, `HTML`, `.phar`, `.jsp`, `.aspx`), store files outside web root with UUID names, and serve from an isolated sandbox domain with `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff`.

### G. Client-Side, Browser & DOM Security
44. **`secure-xss` — Cross-Site Scripting Prevention:** Apply context-aware output encoding, avoid dangerous sinks (`innerHTML`, `dangerouslySetInnerHTML`, `document.write`), sanitize rich text with DOMPurify, and enforce a strict nonce/hash CSP.
45. **`secure-dom` — DOM Clobbering, PostMessage & Service Worker Security:** Prefix/freeze global JS config objects (`Object.freeze`), validate `event.origin` and message schema in every `postMessage` listener, and restrict Service Worker scope.
46. **`secure-html-injection` — HTML & UI Injection Prevention:** Escape user-supplied text in search results, user profiles, and transactional HTML emails to prevent form-hijacking and UI redressing.
47. **`secure-csrf` — Cross-Site Request Forgery Prevention:** Combine `SameSite=Lax/Strict` session cookies with cryptographic anti-CSRF tokens (or strict CORS custom headers) on all state-changing routes.
48. **`secure-cors` — Cross-Origin Resource Sharing Hygiene:** Validate `Origin` headers against an exact allowlist (never unanchored regexes or `Origin: null`) whenever `Access-Control-Allow-Credentials: true`.
49. **`secure-clickjacking` — UI Redressing Prevention:** Send `Content-Security-Policy: frame-ancestors 'none'` (or `'self'`) and `X-Frame-Options: DENY` on interactive pages.
50. **`secure-redirect` — Safe Redirect Validation:** Accept only relative paths starting with a single `/` for `?next=`/`?redirect=`, rejecting protocol-relative (`//evil.com`) and backslash (`/\`) URLs.

### H. Business Logic, Concurrency & Exception Handling
51. **`secure-business-logic` — Workflow & Financial Logic Integrity:** Enforce server-side state machines across multi-step workflows, prevent negative numeric inputs (`amount > 0`), validate discounts server-side, and prevent cross-tier feature access.
52. **`secure-concurrency` — Concurrency & Single-Packet TOCTOU Defense:** Wrap read-modify-write flows inside atomic DB transactions with row-level locks (`SELECT ... FOR UPDATE`) or optimistic version checks (`WHERE version = :v`) backed by unique constraints.
53. **`secure-error-handling` — Fail-Closed Exception Handling:** Catch malformed inputs via global exception handlers returning generic fail-closed JSON (`400`/`422`/`500`) without leaking stack traces, SQL queries, or internal paths.
54. **`secure-edge-cases` — Edge-Case Defensive Patterns:** Prevent CSV/Spreadsheet formula injection (prefix leading `=`, `+`, `-`, `@`), normalize Unicode (`NFKC`) before validation filters, and guard archive extraction against Zip-Slip traversal.

### I. HTTP Transport, Caching, Cloud, Kubernetes & CI/CD
55. **`secure-http-transport` — HTTP Desync & Request Smuggling Prevention:** Use HTTP/2 end-to-end where possible, reject ambiguous requests containing both `Content-Length` and `Transfer-Encoding`, and disable connection reuse on malformed upstream requests.
56. **`secure-caching` — Web Cache Poisoning Defense:** Key cache entries strictly on validated host/query components, strip unkeyed forwarding headers (`X-Forwarded-Host`, `X-Original-URL`, `X-Rewrite-URL`) at the edge, and set `Cache-Control: private, no-store` on dynamic responses.
57. **`secure-host-header` — Host Header Integrity:** Configure an explicit default virtual host that drops unrecognized `Host` headers, and never use `request.headers['Host']` to build emails or internal proxy requests.
58. **`secure-dns` — Subdomain & DNS Lifecycle Hygiene:** Continuously audit DNS records and remove dangling `CNAME`, `A`, and `NS` records immediately when cloud resources are decommissioned.
59. **`secure-tls` — Transport & DNS Security:** Enforce HSTS (`includeSubDomains`), TLS 1.2/1.3 strong ciphers, strict mTLS client-cert verification, SPF/DKIM/DMARC (`p=reject`), and disable unauthorized DNS Zone Transfers (`AXFR`).
60. **`secure-artifacts` — Build Artifact & Source Map Hygiene:** Strip `.js.map` source maps from production bundles, block `.git/`, `.env`, `.DS_Store`, and backup files at the web server, and gate internal Swagger/OpenAPI docs behind auth.
61. **`secure-cicd` — CI/CD Pipeline Security:** Never check out untrusted fork code in `pull_request_target`, pass untrusted GitHub context via environment variables rather than interpolating into `run:`, isolate self-hosted runners, restrict `GITHUB_TOKEN` to `contents: read`, and pin third-party Actions to 40-char commit SHAs.
62. **`secure-k8s` — Kubernetes & Container Hardening:** Disable anonymous access on API server/Kubelet (`--anonymous-auth=false`), restrict Kubelet `10250` and `etcd` `2379` via NetworkPolicies, run non-root with `readOnlyRootFilesystem: true`, never mount `/var/run/docker.sock`, and disable `automountServiceAccountToken` when unused.
63. **`secure-cloud` — Cloud Storage & Infrastructure Posture:** Enforce Public Access Block on S3/GCS/Azure buckets, require IMDSv2 (`HttpPutResponseHopLimit = 1`) on compute instances, and audit security groups for public management ports.

---

## PART 5: ENTERPRISE IDENTITY, MOBILE ARCHITECTURE & WEB3 (10 SKILLS)
64. **`secure-m365` — Microsoft 365 & Entra ID Hardening:** Enforce phishing-resistant MFA (FIDO2/Passkeys), block legacy auth protocols, restrict third-party OAuth user consent, and configure Smart Lockout.
65. **`secure-okta` — Okta IdP Hardening:** Prevent unauthenticated user enumeration, disable SMS/voice downgrade factors, enable FastPass / Number Challenge, and bind session tokens to device context.
66. **`secure-cloud-iam` — AWS, Azure & GCP IAM Privilege Architecture:** Require `sts:ExternalId` on cross-account trust policies against Confused Deputy risks, remove wildcard privilege-escalation permissions (`iam:PassRole`, `iam:CreatePolicyVersion`, `sts:AssumeRole`), and use short-lived OIDC workload identities.
67. **`secure-sharepoint` — Enterprise SharePoint & Portal Hardening:** Apply cumulative security updates, disable legacy SOAP endpoints (`Authentication.asmx`), and lock anonymous list/API enumeration.
68. **`secure-ntlm` — Windows IIS / Exchange NTLM Hardening:** Disable legacy NTLMv1/v2 reflection on public endpoints in favor of modern token auth, and enable Extended Protection for Authentication (EPA) and SMB signing.
69. **`secure-virtualization` — Virtualization & Management Plane Isolation:** Isolate vCenter and hypervisor management interfaces on zero-trust bastion networks, rotate SAML signer certificates, and enforce strict appliance patching.
70. **`secure-enterprise-edge` — Enterprise Edge & SSL-VPN Hardening:** Replace legacy SSL-VPN appliances with ZTNA, require pre-auth mTLS client certificates, and disable unused WAN management portals.
71. **`secure-android-apk` — Android Mobile APK Security Engineering:** Audit via `jadx` static analysis: eliminate hardcoded keys/JWTs/Firebase secrets in `strings.xml`/bytecode, set `android:exported="false"` on internal components in `AndroidManifest.xml`, enforce Network Security Config with TLS pinning, disable `android:debuggable` and `allowBackup`, and validate Deep Links and `Intent` extras.
72. **`secure-smart-contracts` — Smart Contract & DeFi Security Auditing:** Audit Solidity/Rust contracts across Reentrancy (`Checks-Effects-Interactions` + `ReentrancyGuard`), access control, integer precision/rounding, Flash-Loan oracle safety (TWAP/Chainlink with staleness checks), unchecked external calls, EIP-712 signature replay (`chainId` + `nonce`), and slippage protection—verified with Foundry.
73. **`secure-token-contracts` — Token Contract Integrity Auditing:** Audit ERC-20/SPL/Token-2022 contracts for hidden mints, unrevoked freeze/upgrade authorities, mutable transfer-tax hooks, blacklisting traps, transfer-hook risks, and LP lock verification.

---

## PART 6: TELEMETRY, TRIAGE, VALIDATION & REPORTING (12 SKILLS)
74. **`verification-gate` — The 7-Question Engineering Verification Gate:** Check every finding sequentially:
    - **Q1 (Deterministic Reproduction):** Reproducible right now via automated unit/`pytest` test?
    - **Q2 (Valid Security Boundary):** Violates confidentiality, integrity, authorization, or availability?
    - **Q3 (First-Party Root Cause):** Inside our own code or configuration?
    - **Q4 (Realistic Privilege Model):** Reachable across a real trust boundary?
    - **Q5 (Unintended Behavior):** Actual software defect vs documented intended behavior?
    - **Q6 (Concrete Measured Impact):** Proven unauthorized state mutation or sensitive data exposure?
    - **Q7 (Free from Noise):** Not a standalone informational-only non-issue?
75. **`evidence-hygiene` — Log, Screenshot & PoC Redaction Protocol:** Mask all session cookies, Bearer tokens, API keys, and PII (`[REDACTED]`) before saving logs, HAR files, screenshots, or reports.
76. **`report-writing` — Technical Security & Remediation Report Standard:** Format every finding with: *Executive Title, Severity & CVSS v3.1/v4.0 Vector, Root-Cause Code Location (`file:line`), Step-by-Step Reproduction Test, Business Impact, and Production Code Patch*.
77. **`taxonomy-calibration` — VRT & Severity Calibration:** Map findings to Vulnerability Rating Taxonomy (VRT) / CWE and justify severity with empirical test metrics.
78. **`enterprise-deliverable` — Enterprise Security Assessment Deliverable:** Structure audits in 6 parts: *Subject, Observations, Technical Description, Business Impact, Architectural Recommendation, and Verification Proof*.
79. **`telemetry-monitoring` — Live Telemetry, Drift & Control Monitoring:** Detect configuration drift, partial hotfixes, and regression side-effects during iterative software updates.
80. **`defense-arsenal` — Defensive Test-Vector & Pattern Reference:** Maintain canonical positive security test vectors, hard-negative benign controls (`0.0%` FP calibration), AST/regex linter rules, and CWE/OWASP mappings.
81. **`empirical-rules-1` — Core Empirical Rules I:** (1) Two-run reproducibility, (2) Server-state over HTTP status codes, (3) Authorized-vs-unauthorized response body diffing, (4) Unique synthetic canary markers for reflection/leak tests.
82. **`empirical-rules-2` — Core Empirical Rules II:** (5) Deterministic/OOB state verification for async flaws, (6) Two-Account (`user_a` vs `user_b`) authorization rule, (7) Statistical paired sampling for timing checks, (8) Grounded claims only (distinguishing AI hallucination from real leakage).
83. **`quality-gate` — Statistical Quality Gate:** Measure Precision, Recall, False-Positive Rate (FPR), 95% Wilson Score Confidence Intervals, and Decision-Boundary Safety Margins on every defensive guardrail.
84. **`cryptographic-logging` — Tamper-Evident Logging:** Protect security logs with `HMAC-SHA256` hash chains, `Ed25519` Signed Tree Heads, and RFC 9162 Binary Merkle Tree consistency/inclusion proofs.
85. **`portfolio-packager` — Multi-Connector Deliverable Sync:** Package verified codebases (`0 secrets`, fresh-unzip tested), Executive Summary PDFs, Architecture Diagrams, and Study Hubs across connected workspaces.

---

## PART 7: ADVANCED CRYPTOGRAPHY, MICROSERVICES, CONTAINER HARDENING & AI GOVERNANCE (10 SKILLS)
86. **`secure-envelope-encryption` — Envelope Encryption & KMS Key Lifecycle:** Two-tier encryption with local DEKs wrapped by KMS KEKs, automatic annual rotation, and zero plaintext key leakage in memory/logs.
87. **`secure-randomness` — Cryptographically Secure PRNG:** Eliminate `math.random()`/`rand()` in security contexts; use OS entropy (`secrets` in Python, `crypto.getRandomValues()` in Node/Browsers).
88. **`secure-blind-signatures` — Blind Signatures & Privacy-Preserving Protocols:** Enforce algebraic verification on blind signature tokens (Anonymous Credentials / Privacy Passes) to prevent forgery and metadata correlation.
89. **`secure-service-mesh` — mTLS & Zero-Trust Service-to-Service Communication:** Enforce strict mTLS across Kubernetes microservice traffic (Istio, Linkerd, Consul Connect), rejecting plaintext or self-signed cert mismatches.
90. **`secure-jwt-jwks` — JWKS Rotation & Caching:** Implement secure caching and asynchronous background rotation for remote `.well-known/jwks.json` endpoints, preventing DoS via excessive outbound key-fetch storms.
91. **`secure-event-bus` — Event-Driven Architecture & Message Queue Security:** Validate schemas, sign messages, and enforce tenant isolation across broker topics (Kafka, RabbitMQ, AWS SQS/SNS).
92. **`secure-seccomp-apparmor` — Linux Kernel Sandbox & Mandatory Access Control:** Enforce container isolation via custom Seccomp syscall filters (blocking `kexec`, `ptrace`, `bpf`) and AppArmor/SELinux MAC policies.
93. **`secure-ephemeral-secrets` — Dynamic Secrets & Vault Integration:** Eliminate static DB passwords/API keys from configs/env vars; generate short-lived dynamic credentials via HashiCorp Vault, AWS Secrets Manager, or OIDC workload identity federation.
94. **`secure-image-provenance` — Container Image Signing & Supply Chain Verification:** Enforce cryptographic image verification (Cosign/Sigstore) and SBOM checks in Kubernetes admission controllers (Kyverno/OPA Gatekeeper).
95. **`secure-agent-guardrails` — AI Agent Tool Execution Guardrails:** Enforce human-in-the-loop confirmation gates and strict input/output sanitization filters around autonomous AI agent tools (shell, DB, API) to prevent unauthorized access or prompt-driven exfiltration.

---

## PART 8: ADVANCED ENTERPRISE DEFENSE, SECURE SDLC & POST-QUANTUM ARCHITECTURE (10 SKILLS)
96. **`secure-post-quantum` — Post-Quantum Cryptography & Hybrid Key Exchange:** Implement quantum-resistant algorithms (ML-KEM / Kyber, ML-DSA / Dilithium) alongside classical ECC in hybrid key exchanges against harvest-now-decrypt-later threats.
97. **`secure-memory-safety` — Memory-Safe Systems & Undefined Behavior Prevention:** Migrate unsafe pointer arithmetic/manual allocations to Rust ownership models, smart pointers, and bounds-checked spans to eliminate UAF, double-free, and buffer overflows.
98. **`secure-api-gateway` — API Gateway & Rate Limiting Enforcement:** Centralize auth validation, IP reputation filtering, dynamic rate limiting, and payload size limits at the API gateway before internal microservices.
99. **`secure-federated-learning` — Federated Learning & Privacy-Preserving AI Training:** Train across decentralized sources with secure aggregation, homomorphic encryption, and differential privacy noise to resist model poisoning and data reconstruction.
100. **`secure-zero-trust-network` — Zero-Trust Network Access & Micro-Segmentation:** Replace implicit perimeter trust with continuous identity verification, device posture checks, and least-privilege internal micro-segmentation.
101. **`secure-firmware-iot` — IoT & Embedded Firmware Integrity Verification:** Enforce hardware root of trust, secure bootloaders, signed firmware images, and encrypted local storage on IoT/embedded devices.
102. **`secure-sbom-lifecycle` — Continuous SBOM Monitoring & Vulnerability Attestation:** Generate, sign, and monitor CycloneDX/SPDX SBOMs integrated into artifact registries and vulnerability management pipelines.
103. **`secure-runtime-application` — Runtime Application Self-Protection (RASP) & Anomaly Detection:** Inspect requests and runtime behavior in real time to block anomalous execution patterns and injection attempts.
104. **`secure-api-fuzzing-harness` — Automated API Invariant Testing & Fuzz Harnesses:** Build structured black-box/white-box fuzz harnesses (libFuzzer, Schemathesis) to continuously test endpoints/parsers against malformed payloads, boundary overflows, and type confusion.
105. **`secure-incident-telemetry` — Immutable Incident Telemetry & Forensic Logging:** Stream structured tamper-evident security telemetry (audit logs, auth events, privilege changes) to centralized WORM storage with automated SIEM alerting rules.
