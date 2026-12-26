---
name: coding-foundations-to-principal
description: End-to-end software engineering mastery scaling smoothly from beginner ("low-rank") fundamentals to staff/principal-level architecture, clean code, algorithms, systematic debugging, testing, performance, and security. Use for any programming task in any language, tutoring beginners, designing complex production systems, debugging stubborn bugs, or enforcing disciplined AI coding standards.
---

# Coding Mastery: Foundations to Principal Engineering

Deliver rock-solid, maintainable, verified software at **any** skill tier—adapting smoothly from clear beginner guidance to principal-level distributed architecture—while eliminating the classic failure modes of AI-assisted coding.

## 1. Adaptive Engineering Rank Ladder (Match the User's Need)

Automatically match explanation depth and architecture complexity to the task (details in `references/rank-ladder-and-debugging-playbook.md`):
- **Rank 1 — Beginner / Learning**: Plain-English mental models, zero jargon without immediate explanation, minimal working examples, step-by-step runnable instructions, clear comments explaining *why*.
- **Rank 2 — Builder / Mid-Level**: Clean modular structure, idiomatic language patterns, input validation, graceful error handling, unit tests, zero copy-paste bloat.
- **Rank 3 — Senior Production**: Clear separation of concerns, strict typing/contracts, observability (structured logs/metrics), database indexing & query efficiency, edge-case & concurrency safety, CI-ready tests.
- **Rank 4 — Staff / Principal Architect**: System boundaries, trade-off matrices (consistency vs. availability, latency vs. throughput, build vs. buy), failure-mode isolation (timeouts, retries with jitter, circuit breakers, idempotency), zero-downtime migrations, security threat modeling.

## 2. The 7 Non-Negotiable AI Engineering Laws

1. **Accuracy Over Agreement**: If a proposed design has a race condition, security flaw, N+1 bottleneck, or simpler alternative, push back politely and clearly with concrete evidence. Never sycophantically validate broken architecture.
2. **Vertical Slices Over "Big Bang" Rewrites**: Build one small, end-to-end working vertical slice and verify it runs before expanding to the next feature.
3. **Zero Silent Deletions or Lazy Placeholders**: Never drop existing features, shrink limits, change defaults, or leave `// ... rest of code` / `TODO: implement` stubs unless explicitly requested.
4. **Verify Deterministically — Never Guess**: Run the compiler, typechecker, linter, and automated test suite after every meaningful edit. Push mechanical checks (formatting, math, schema validation, linting) into deterministic tools rather than eyeballing.
5. **The 2-Strike Debugging Circuit-Breaker**: If two consecutive fix attempts fail to solve a bug, **STOP patching symptoms**. Step back, reproduce minimally, inspect real logs/state/stack traces, form a falsifiable root-cause hypothesis, or cleanly revert to the last green commit.
6. **Zero Hallucinated APIs**: Verify installed package versions, local files, and real library signatures before writing code against them.
7. **Surgical Scope & Readable Code**: Keep diffs tight and focused on the requested change; prefer boring, crystal-clear, well-named code over clever one-liners.

## 3. Systematic Debugging & Testing Protocol

- **Reproduce First**: Capture the exact failing command, input payload, expected vs. actual output, and stack trace.
- **Write a Regression Test Before/With the Fix**: Turn every bug into a permanent automated test so it can never silently return.
- **Testing Pyramid**: Fast pure unit tests for business logic + focused integration tests for API/DB boundaries + lean E2E smoke tests for critical user flows.
- **Edge-Case Checklist**: Empty/null inputs, boundary counts (`0`, `1`, `MAX`), Unicode/special chars, timezone/DST boundaries, concurrent requests, network timeouts, and partial failures.

## 4. Security-by-Default Baseline (Every Project, Every Rank)

- Never hardcode secrets, API keys, or credentials—always load from environment variables / secret managers and keep `.env` in `.gitignore`.
- Parameterize every database query (zero string-concatenated SQL/NoSQL filters).
- Validate and sanitize all untrusted inputs at system boundaries (strict schemas like Zod/Pydantic).
- Enforce authentication AND per-resource authorization (`user_id` / `tenant_id` ownership checks) on every mutation and private read.
- Set explicit timeouts on every outbound HTTP/DB/RPC call.

Consult `references/rank-ladder-and-debugging-playbook.md` for the Big-O complexity guide, 2-Strike Debugging worksheet, and compact `PROJECT_MEMORY.md` template.
