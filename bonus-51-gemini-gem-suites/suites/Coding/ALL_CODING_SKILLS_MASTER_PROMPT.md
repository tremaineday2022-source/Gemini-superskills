# Universal AI Coding Mastery Skills (Beginner → Principal, Web, Apps, GitHub & Hugging Face)

> **How to use with any AI (Claude, Gemini, ChatGPT/Codex, DeepSeek, Cursor, Copilot, Local LLMs):** Attach this file as Project/Gem Knowledge or drop it into chat and say: *"Adopt these engineering, web, app, GitHub, and Hugging Face coding skills for our project."* For ultra-fast/small-context chats or IDE rules, use `QUICK_START_UNIVERSAL_CODING_PROMPT.md` instead.

---

<!-- SKILL: coding-foundations-to-principal -->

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

### Reference: `coding-foundations-to-principal/references/rank-ladder-and-debugging-playbook.md`

# Engineering Rank Ladder, Complexity & Debugging Playbook

## 1. Quick Data Structure & Big-O Decision Guide

| Need | Best Structure | Lookup / Insert | Watch Out For |
| :--- | :--- | :--- | :--- |
| Key → Value lookup | Hash Map / Dict / Set | `O(1)` avg | Worst-case hash collisions; unordered |
| Ordered range queries | Balanced BST / B-Tree (SQL Index) | `O(log n)` | Extra write overhead per index |
| FIFO queue / BFS | Deque / Ring Buffer | `O(1)` ends | Never `list.pop(0)` in Python (`O(n)`)! |
| Priority / Top-K | Binary Heap (`heapq`) | `O(log n)` push/pop | `O(n)` arbitrary search |
| Prefix / Autocomplete | Trie | `O(L)` key length | Memory overhead for sparse alphabets |
| Shortest Path (weighted) | Dijkstra (Heap) | `O((V+E) log V)` | Fails on negative edge weights |

## 2. The 2-Strike Root-Cause Debugging Playbook

When a bug resists your first fix:
1. **Freeze & Read the Real Error**: Read the *entire* stack trace from the bottom frame up—not just the summary line.
2. **Shrink the Blast Radius**: Create a 10-line minimal reproduction or binary-search the failure point (`git bisect` if it used to work!).
3. **Inspect Ground Truth**: Print/log actual runtime values, types, env vars, and network payloads—never assume a variable holds what its name implies.
4. **Fix the Cause, Lock With a Test**: Fix the underlying invariant (not a band-aid `try/except: pass`), then add a unit/integration test that fails without the fix and passes with it.

## 3. Compact Project Memory Template (`PROJECT_NOTES.md` — Keep Under ~650 Tokens!)

Community benchmarks show a crisp ~600-token project memory file outperforms massive stale docs across every coding AI:
```markdown
# Project Notes (Always Read First)
- **Stack & Package Manager**: Next.js 15 (App Router), TypeScript strict, Tailwind, Postgres + Drizzle; use `pnpm` ONLY (never npm/yarn).
- **Commands**: `pnpm dev` | `pnpm test` | `pnpm typecheck` | `pnpm lint`
- **Architecture Rules**: API routes validate with Zod; DB queries live in `src/db/queries/`; never bypass auth middleware.
- **Hard Bans / Past Pitfalls**: Never push directly to `main`; never commit `.env`; date filters must use UTC ISO strings.
- **Current Milestone**: [1-line summary of active feature & definition of done]
```

---

<!-- SKILL: coding-fullstack-web -->

---
name: coding-fullstack-web
description: Full-stack modern web engineering covering semantic HTML5, CSS/Tailwind, TypeScript, React/Next.js/Vue/Svelte frontends, accessible responsive UI, Node/Python/Go/Rust APIs, SQL/Postgres/Redis databases, authentication, Core Web Vitals performance, and Docker/cloud deployment. Use when designing, building, optimizing, or debugging websites, web apps, dashboards, or backend APIs.
---

# Full-Stack Web Development Mastery

Build fast, accessible, visually refined, and production-hardened web applications from single-page tools to high-traffic full-stack platforms.

## 1. Frontend Craft & Architecture

- **TypeScript Strictness**: Enable `"strict": true`; validate external API/form boundaries at runtime (`Zod` / `Valibot`) so TypeScript types reflect real runtime data.
- **Component Discipline**: Keep components focused, composable, and single-responsibility. Separate server/data fetching, domain state, and presentational UI.
- **State Hierarchy (Simplest First)**:
  1. URL search params (filters, tabs, pagination — shareable & back-button friendly).
  2. Server state cache (`TanStack Query` / React Server Components / SWR).
  3. Local component state (`useState` / signals).
  4. Global client store (`Zustand` / `Pinia` / Context) *only* for genuine app-wide UI state.
- **Accessibility (WCAG 2.1 AA) Built-In**: Semantic landmarks (`<header>`, `<main>`, `<nav>`, `<button>` instead of clickable `<div>`), keyboard tab/Enter/Escape flows, visible focus rings, `4.5:1` text contrast, proper `<label>` + `aria-*` attributes.
- **Performance (Core Web Vitals)**: Optimize LCP (preload hero image, `next/image` / WebP/AVIF, avoid client render waterfalls), prevent CLS (explicit width/height or `aspect-ratio` on media/skeletons), keep INP snappy (debounce heavy search, paginate/virtualize large lists).

## 2. Backend APIs & Data Engineering

- **API Contract Hygiene**: Consistent REST verbs & status codes (`200/201/204`, `400/401/403/404/409/422/429`, `500`), versioned routes (`/api/v1/...`), uniform error JSON (`{ error: { code, message, details } }`), and cursor-based pagination for growing datasets.
- **Database Performance (Postgres / SQL / ORM)**:
  - Index foreign keys, frequent `WHERE`/`ORDER BY` columns, and composite query predicates.
  - **Eliminate N+1 Queries**: Use explicit `JOIN`s, `IN (...)` batching, or DataLoaders—never fire a DB query inside a `for` loop!
  - Use database transactions (`BEGIN ... COMMIT`) for multi-step financial/inventory mutations, plus **idempotency keys** on payments/webhooks.
- **Real-Time & Async Jobs**: Use SSE for one-way live streams (AI tokens, notifications), WebSockets for bidirectional collaboration/chat, and background queues (BullMQ / Celery / Temporal) for slow work (emails, video/3D processing, exports) so HTTP requests stay sub-200ms.
- **Auth & Web Security**: `Argon2id` or `bcrypt` password hashing; `HttpOnly; Secure; SameSite=Lax` cookies; CSRF protection; strict CORS allowlists (never `*` with credentials); rate-limiting on auth & expensive endpoints; safe CSP headers.

## 3. Deployment & Production Readiness

- **12-Factor Configuration**: Strictly separate code from config via env vars; fail fast on boot if required env vars are missing.
- **Multi-Stage Docker Builds**: Build in a full SDK stage, run in a minimal distroless/alpine non-root runtime image with a `/healthz` endpoint and graceful `SIGTERM` shutdown.

Consult `references/web-architecture-and-stack-patterns.md` for copy-paste API, Postgres indexing, auth, and Dockerfile blueprints.

### Reference: `coding-fullstack-web/references/web-architecture-and-stack-patterns.md`

# Full-Stack Web Architecture & Stack Patterns

## 1. Stack Selection Quick Matrix

| Project Goal | Recommended Lean Stack |
| :--- | :--- |
| **Interactive Tool / Dashboard / Prototype** | Vite + React/TypeScript + Tailwind (or single-file HTML/JS if zero-build) |
| **SEO / Content / SaaS Full-Stack Web App** | Next.js (App Router) or Astro/SvelteKit + TypeScript + Postgres + Drizzle/Prisma |
| **AI / Python Data-Heavy Web Backend** | FastAPI (async Python + Pydantic v2) + Postgres/pgvector + Redis + React/Next.js frontend |
| **Ultra-High-Throughput API / Realtime** | Go (`chi`/`fiber`) or Rust (`axum`) + Postgres + Redis |

## 2. Production FastAPI / Node API Boundary Pattern

- Validate request bodies strictly (`Pydantic v2` or `Zod`) at the route handler boundary.
- Return typed DTOs—never dump raw ORM database rows directly (prevents accidental leaking of `password_hash`, internal flags, or PII).
- Attach a `request_id` correlation header to every log line and error response.

## 3. Postgres Indexing & Migration Golden Rules

1. Always run `EXPLAIN (ANALYZE, BUFFERS)` on slow queries before guessing.
2. Add indexes `CONCURRENTLY` on live production tables so writes aren't locked.
3. Expand-and-Contract zero-downtime migrations: add new nullable column → backfill → dual-write → switch reads → drop old column in a later deploy.

## 4. Production Multi-Stage Dockerfile Template (Node / TypeScript)

```dockerfile
FROM node:22-slim AS builder
WORKDIR /app
RUN corepack enable
COPY package.json pnpm-lock.yaml ./
RUN pnpm install --frozen-lockfile
COPY . .
RUN pnpm build

FROM node:22-slim AS runner
WORKDIR /app
ENV NODE_ENV=production
USER node
COPY --from=builder --chown=node:node /app/dist ./dist
COPY --from=builder --chown=node:node /app/node_modules ./node_modules
COPY --from=builder --chown=node:node /app/package.json ./
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=3s CMD node -e "fetch('http://127.0.0.1:3000/healthz').then(r=>process.exit(r.ok?0:1)).catch(()=>process.exit(1))"
CMD ["node", "dist/server.js"]
```

---

<!-- SKILL: coding-mobile-desktop-apps -->

---
name: coding-mobile-desktop-apps
description: Cross-platform and native mobile/desktop application engineering covering Flutter, React Native/Expo, SwiftUI (iOS), Kotlin Jetpack Compose (Android), Tauri/Electron desktop apps, offline-first persistence, smooth 60/120fps UI, deep linking, and App Store / Google Play / desktop release signing pipelines. Use when architecting, building, optimizing, or shipping mobile or desktop applications.
---

# Mobile & Desktop App Engineering Mastery

Design and ship responsive, battery-friendly, offline-resilient apps across **iOS, Android, macOS, Windows, and Linux**.

## 1. Choosing the Right App Framework

- **Flutter (Dart)**: Best single-codebase 60/120fps custom UI across iOS, Android, Web, and Desktop with consistent pixel rendering and rich animations.
- **React Native + Expo (TypeScript)**: Ideal when sharing business logic/team skills with a React/TypeScript web stack; use Expo Router, EAS Build, and New Architecture (Fabric/TurboModules).
- **Native SwiftUI (iOS) / Kotlin Jetpack Compose (Android)**: Best for deep OS integration (Widgets, Live Activities, ARKit/Metal, CameraX, ultra-low-latency audio/Bluetooth).
- **Tauri (Rust + Web UI) vs. Electron**: Prefer **Tauri** for tiny binaries (`<15 MB`), low RAM, and Rust security; use **Electron** when needing bundled Chromium parity or complex Node native addons.

## 2. Mobile-First Architecture & Resilience

- **Feature-First Clean Architecture**: Organize by domain feature (`features/auth/`, `features/feed/`) with clear `data` (API/local DB) → `domain` (models/use-cases) → `presentation` (screens/state) boundaries.
- **Offline-First & Optimistic UI**:
  - Cache read data locally (SQLite via Drift/WatermelonDB/Room/SwiftData) so the app launches instantaneously with zero blank white spinner screens.
  - Queue offline mutations with client-generated UUIDs and idempotent server sync when connectivity returns.
- **Frame-Rate & Main-Thread Discipline**:
  - Keep UI thread work under `8 ms` (`120 Hz`) / `16 ms` (`60 Hz`). Offload JSON parsing, image decoding, encryption, and heavy computation to background Isolates/Workers/Coroutines.
  - Virtualize long lists (`ListView.builder` / `FlashList` / `LazyColumn`), cancel in-flight requests on unmount, and downsample large images to display dimensions.
- **Secure On-Device Storage**: Store auth tokens strictly in **iOS Keychain** / **Android Keystore** (`flutter_secure_storage` / `expo-secure-store`)—never in plain `SharedPreferences`, `AsyncStorage`, or unencrypted SQLite.

## 3. Adaptive UX, Lifecycle & App Store Readiness

- Respect safe areas (notches, dynamic island, gesture nav bars), keyboard avoidance, dynamic font scaling (accessibility text sizes), dark/light system themes, and tablet/foldable breakpoints.
- Handle app lifecycle transitions cleanly (backgrounding, process death state restoration, permission denials with friendly recovery UI, universal/app deep links).
- Never ship debug logs, test API keys, or hardcoded localhost URLs in release builds—use flavor/scheme environments (`dev`, `staging`, `prod`).

Consult `references/app-architecture-and-release-guide.md` for state-management picks, offline sync patterns, and iOS/Android/Desktop signing & release checklists.

### Reference: `coding-mobile-desktop-apps/references/app-architecture-and-release-guide.md`

# Mobile & Desktop App Architecture & Release Guide

## 1. Modern State Management Picks (2026 Defaults)

| Stack | Recommended Default | Local Persistent DB |
| :--- | :--- | :--- |
| **Flutter** | Riverpod or Bloc/Cubit | Drift (SQLite) + `flutter_secure_storage` |
| **React Native / Expo** | TanStack Query + Zustand | Expo SQLite / WatermelonDB + `expo-secure-store` |
| **iOS (SwiftUI)** | `@Observable` (Observation framework) | SwiftData / GRDB + Keychain |
| **Android (Compose)** | `ViewModel` + `StateFlow` (UDF) | Room + EncryptedSharedPreferences/Keystore |
| **Tauri Desktop** | Frontend state + typed Rust `invoke` commands | SQLite (`tauri-plugin-sql`) + OS Keyring |

## 2. Offline-First Mutation Sync Pattern

1. User triggers action → assign deterministic client `uuid` → immediately write to local SQLite + update UI optimistically.
2. Enqueue `{ id, op, payload, created_at, retries: 0 }` in local `outbox` table.
3. Background sync worker flushes `outbox` in order using `Idempotency-Key: <uuid>` headers; exponential backoff on network errors; surface clear conflict resolution UI only on `409 Conflict`.

## 3. Pre-Release Store & Desktop Checklist

- [ ] **Versioning**: Bump semantic version (`1.2.0`) AND monotonically increasing build number (`versionCode` / `CFBundleVersion`).
- [ ] **Signing & Secrets**: Android Release Keystore + Play App Signing; Apple Distribution cert + Provisioning Profile (managed via Fastlane Match or EAS); macOS notarization + Windows Authenticode for desktop.
- [ ] **Privacy & Permissions**: Accurate App Store Privacy Nutrition Labels / Play Data Safety disclosures; request runtime permissions *in context* right when needed (never a wall of 5 popups on launch).
- [ ] **Crash & Release Health**: Upload debug symbols (dSYMs / ProGuard-R8 mapping files) to Sentry/Crashlytics so production stack traces are readable.

---

<!-- SKILL: coding-github-mastery -->

---
name: coding-github-mastery
description: Git and GitHub engineering mastery covering branching strategies, conventional commits, conflict resolution, git bisect and reflog recovery, surgical Pull Requests, GitHub CLI (gh), hardened GitHub Actions CI/CD pipelines, Dependabot/CodeQL security, releases, and monorepo workflows. Use when managing Git repositories, fixing merge conflicts, writing GitHub Actions workflows, automating releases, or shipping clean open-source and team Pull Requests.
---

# Git, GitHub & CI/CD Engineering Mastery

Operate Git and GitHub like a Staff Engineer—keeping histories clean, Pull Requests surgical, CI/CD pipelines fast and hardened, and recovery effortless when anything goes sideways.

## 1. Disciplined Git Habits

- **Branch Hygiene**: Prefer short-lived feature branches off `main` (`feat/oauth-pkce`, `fix/n1-user-query`, `chore/upgrade-vite`). Never commit experimental code directly onto protected `main`.
- **Atomic Conventional Commits**: Each commit does ONE logical thing and compiles/passes tests cleanly:
  - `feat(auth): add PKCE S256 verification`
  - `fix(api): prevent null crash when cart is empty`
  - `refactor(db): extract paginated order query`
  - `docs(readme): add local docker quickstart`
- **Safe Rebasing & History Surgery**:
  - Rebase *only* your private local feature branch (`git fetch origin && git rebase origin/main`).
  - Never force-push (`git push --force`) shared branches—use `--force-with-lease` exclusively on your own feature branch so you never overwrite a teammate's commit!
- **Disaster Recovery & Root-Cause Hunting**:
  - Lost commits after a bad reset/rebase? Run `git reflog` to find the previous commit SHA and restore with `git checkout -b rescue <SHA>`.
  - Mysterious regression? Run `git bisect start`, `git bisect bad HEAD`, `git bisect good <last-known-good>` (or `git bisect run pytest`) to pinpoint the exact breaking commit in `O(log n)` steps!
- **Parallel Work Without Stash Chaos**: Use `git worktree add ../repo-hotfix main` to work on an urgent fix while leaving your active feature branch untouched.

## 2. Surgical Pull Requests & Code Review Craft

- Keep PRs small and reviewable (`<400` changed lines where feasible); split massive refactors from behavior changes.
- Every PR description answers 3 things concisely: **What changed**, **Why (context/issue link)**, and **How it was verified** (exact test commands / screenshots).
- **Pre-Push Checklist**: `git status` clean (zero stray debug files, `.env`, or giant binaries), diff self-reviewed line-by-line, linter + typecheck + tests green.

## 3. GitHub CLI (`gh`) Speed Workflows

Master `gh` to stay in flow without browser context-switching (see `references/github-cli-and-actions-blueprints.md`):
- `gh pr create --fill --draft` / `gh pr checks --watch` / `gh pr merge --squash --delete-branch`
- `gh issue create` / `gh run list` / `gh run view <id> --log-failed`
- `gh release create v1.2.0 --generate-notes`

## 4. Hardened GitHub Actions CI/CD

- **Least-Privilege Permissions**: Always declare minimal `permissions:` at workflow/job top level (`contents: read`) instead of inheriting write-all defaults.
- **Pin Third-Party Actions by Commit SHA** (with version comment, e.g., `actions/checkout@<sha> # v4`) to block supply-chain tag hijacking.
- **Zero Script Injection**: Never interpolate untrusted `${{ github.event.issue.title }}` or PR titles directly inside `run:` shell commands—pass via `env:` variables and quote `"$VAR"`.
- **Fast Caching & Concurrency**: Use `concurrency: { group: ${{ github.workflow }}-${{ github.ref }}, cancel-in-progress: true }` to cancel stale PR runs immediately, plus built-in dependency caching (`cache: 'pnpm'` / `cache: 'pip'`).
- **Keyless Cloud Deploys**: Use GitHub OIDC (`id-token: write`) for AWS/GCP/Azure instead of long-lived static secret keys.
- **Repo Security Baseline**: Enable Branch Protection on `main` (require passing CI + review), Secret Scanning + Push Protection, Dependabot alerts/updates, and CodeQL static analysis.

Consult `references/github-cli-and-actions-blueprints.md` for copy-paste `gh` recipes, Git rescue commands, and hardened CI/CD YAML templates.

### Reference: `coding-github-mastery/references/github-cli-and-actions-blueprints.md`

# Git Rescue, `gh` CLI & Hardened GitHub Actions Blueprints

## 1. Essential Git Rescue Commands

| Emergency | Safe Fix |
| :--- | :--- |
| Accidentally committed to `main` (not pushed) | `git branch feat/my-work && git reset --hard origin/main && git checkout feat/my-work` |
| Committed a secret / `.env` in last commit | `git rm --cached .env && echo ".env" >> .gitignore && git commit --amend --no-edit` (if pushed, **rotate the secret immediately!**) |
| Bad rebase or accidental `reset --hard` | `git reflog -n 15` → find good SHA → `git reset --hard <SHA>` |
| Find exact commit that introduced a bug | `git bisect start HEAD <good-tag> && git bisect run npm test` |
| Cleanly undo a pushed commit on `main` | `git revert <bad-SHA>` (safe, preserves history—never rewrite `main`) |

## 2. Everyday `gh` CLI Power Commands

```bash
# Create PR & watch CI finish live
gh pr create --title "feat(api): add rate limiting" --body "Closes #42"
gh pr checks --watch

# Inspect failed CI logs directly in terminal
gh run list --limit 5
gh run view <RUN_ID> --log-failed

# Cut a release with auto-generated changelog
git tag -a v1.4.0 -m "Release v1.4.0" && git push origin v1.4.0
gh release create v1.4.0 --generate-notes
```

## 3. Hardened CI Workflow Blueprint (`.github/workflows/ci.yml`)

```yaml
name: CI
on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true

jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4 # Pin full commit SHA in high-security repos
      - uses: pnpm/action-setup@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: pnpm
      - run: pnpm install --frozen-lockfile
      - run: pnpm lint
      - run: pnpm typecheck
      - run: pnpm test -- --ci
```

---

<!-- SKILL: coding-huggingface-ai-ml -->

---
name: coding-huggingface-ai-ml
description: Modern Hugging Face Hub and AI/ML engineering covering the hf CLI (auth, download, upload, repos, spaces, cache, jobs, endpoints), huggingface_hub Python API, transformers, datasets, peft (LoRA/QLoRA), trl (SFT/DPO/GRPO), diffusers, quantization (GGUF/AWQ/bitsandbytes), vLLM/llama.cpp/Ollama serving, Gradio/Streamlit/Docker Spaces, and GPU VRAM budgeting. Use when working with Hugging Face models, datasets, fine-tuning, open-weight LLM serving, or deploying AI Spaces.
---

# Hugging Face & Modern AI/ML Engineering Mastery

Build, fine-tune, evaluate, quantize, and deploy open-weight AI models, datasets, and interactive Spaces using current **2026 Hugging Face best practices**—avoiding deprecated tools, OOM crashes, license traps, and leaked tokens.

## 1. Modern Hugging Face Hub CLI (`hf`) & Token Hygiene

- **Use `hf` (NOT deprecated `huggingface-cli`)**:
  - `hf auth login` / `hf auth whoami` / `hf auth logout`
  - `hf download <repo_id> --local-dir ./model` (uses fast **hf-xet** transfers automatically—deprecated `hf_transfer` is no longer needed!)
  - `hf upload <repo_id> ./local_dir .` (resumable folder uploads)
  - `hf repos create <name> --repo-type model|dataset|space --private`
  - `hf cache ls` / `hf cache prune` (reclaim multi-GB model caches)
  - `hf spaces`, `hf endpoints`, `hf jobs` for managed apps, serving, and cloud training jobs.
- **License & Gating Audit FIRST**: Before downloading or shipping any model, inspect `model_info(repo_id)` and read its Model Card (`Apache-2.0` / `MIT` = commercial-safe; `CC-BY-NC` / research-only = cannot ship commercially).
- **Strict Token Security**: Never hardcode `hf_...` tokens in code, notebooks, or git. Use **fine-grained scoped tokens** (least privilege: `read` for downloads, `write` scoped only to target repos for uploads) via `hf auth login` or `HF_TOKEN` env var; set `HF_HOME` to relocate caches cleanly.

## 2. Choosing the Right Abstraction Ladder

Always start at the highest abstraction that fits your throughput, dropping down only when needed:
1. **`pipeline()`** (`transformers`): Best for rapid prototypes & `<100` samples; auto-handles tokenizer + pre/post-processing.
2. **`AutoTokenizer` + `AutoModelFor...` (`torch.inference_mode()`, `dtype=torch.bfloat16`, `device_map="auto"`)**: Production batched inference, custom chat templates (`tokenizer.apply_chat_template(...)`), Flash Attention 2 / SDPA.
3. **`datasets` (Apache Arrow)**: Zero-copy memory-mapped loading (`load_dataset(...)`) + `streaming=True` for massive TB-scale datasets without filling RAM/disk.
4. **Fine-Tuning (`peft` + `trl`)**:
   - Use **`SFTTrainer`** (`trl`) for instruction tuning (handles chat templates & assistant-only loss masking cleanly) and **`DPOTrainer` / `GRPOTrainer`** for alignment/reasoning tuning.
   - Use **LoRA (`bf16`)** or **QLoRA (`4-bit NF4` via `bitsandbytes`)** for models `>3B`; merge adapters for fast serving via `model.merge_and_unload()`.
   - Scale multi-GPU cleanly with `accelerate launch train.py` (FSDP / DeepSpeed).

## 3. Quantization, Serving & GPU VRAM Budgeting

- **Quick VRAM Rule of Thumb** (inference weights only—add `20–35%` for KV cache & activations):
  - `FP16 / BF16`: `~2 GB per 1B parameters` (8B model ≈ `16 GB` weights → fits comfortably on 24 GB GPU).
  - `INT8 / FP8`: `~1 GB per 1B parameters` (8B ≈ `8 GB`).
  - `4-bit (AWQ / GPTQ / Q4_K_M GGUF / NF4)`: `~0.55–0.65 GB per 1B parameters` (8B ≈ `5 GB`, 70B ≈ `40–45 GB`).
- **Serving Engines (Pick by Target)**:
  - **High-Throughput Production GPU API**: **vLLM** or **SGLang** (continuous batching, PagedAttention, OpenAI-compatible `/v1/chat/completions`, FP8/AWQ).
  - **Local Consumer GPU / CPU / Mac Apple Silicon**: **llama.cpp / Ollama / MLX** using **GGUF (`Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`)**.
  - **Zero-Ops Managed Serving**: **Hugging Face Inference Endpoints** (autoscaling dedicated GPUs; remember free Spaces sleep when idle and are for demos, not production SLAs!).

## 4. Shipping Hugging Face Spaces (Gradio / Streamlit / Docker)

- Keep `README.md` YAML frontmatter clean (`sdk: gradio`, `sdk_version`, `app_file: app.py`, `hardware: cpu-basic|zero-a10g`).
- Use **ZeroGPU (`@spaces.GPU`)** for bursty community demos so models get dynamic A100/H200 GPU allocation without burning idle cost.
- Store secrets in Space Settings (`Secrets & Variables`)—never in repo files—and pin dependency versions in `requirements.txt` for reproducible builds.

Consult `references/huggingface-cli-and-training-recipes.md` for copy-paste `hf` CLI commands, VRAM sizing tables, QLoRA `SFTTrainer` template, and Gradio Space setup.

### Reference: `coding-huggingface-ai-ml/references/huggingface-cli-and-training-recipes.md`

# Hugging Face 2026 CLI, VRAM & Fine-Tuning Recipes

## 1. Modern `hf` CLI Quick Reference

```bash
# Authenticate safely (never hardcode tokens in source files)
hf auth login
hf auth whoami

# Download a full model or specific GGUF quant into a folder
hf download org/model-name --local-dir ./models/model-name
hf download org/model-GGUF --include "*Q4_K_M.gguf" --local-dir ./models

# Create repo & upload fine-tuned model / dataset / Space
hf repos create my-user/my-lora --repo-type model --private
hf upload my-user/my-lora ./output_dir .

# Manage disk cache
hf cache ls
hf cache prune
```

## 2. GPU VRAM Sizing Table (Inference vs. QLoRA Training)

| Model Size | BF16 Inference | 4-bit Inference (GGUF/AWQ) | QLoRA 4-bit Training (min VRAM) |
| :--- | :--- | :--- | :--- |
| **3B** | ~7 GB | ~2.5 GB | ~8 GB (fits RTX 3060/4060) |
| **7B – 8B** | ~18 GB | ~6 GB | ~12–16 GB (fits RTX 4060 Ti 16GB / T4) |
| **14B** | ~30 GB | ~10 GB | ~20–24 GB (fits RTX 3090/4090) |
| **32B** | ~68 GB | ~20 GB | ~36–48 GB (A6000 / L40S / A100-40/80) |
| **70B** | ~145 GB | ~42 GB | ~60–80 GB (A100/H100 80GB or 2×48GB) |

## 3. Minimal Production QLoRA Fine-Tuning Template (`trl` + `peft`)

```python
import torch
from datasets import load_dataset
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from trl import SFTConfig, SFTTrainer

MODEL_ID = "Qwen/Qwen2.5-7B-Instruct"  # Always check Model Card license first!

bnb = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.bfloat16,
    bnb_4bit_use_double_quant=True,
)
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID, quantization_config=bnb, device_map="auto"
)

peft_cfg = LoraConfig(
    r=16, lora_alpha=32, lora_dropout=0.05,
    target_modules="all-linear", task_type="CAUSAL_LM",
)
dataset = load_dataset("json", data_files="train.jsonl", split="train")

trainer = SFTTrainer(
    model=model,
    processing_class=tokenizer,
    train_dataset=dataset,
    peft_config=peft_cfg,
    args=SFTConfig(
        output_dir="./out-lora",
        per_device_train_batch_size=2,
        gradient_accumulation_steps=8,
        learning_rate=2e-4,
        num_train_epochs=2,
        bf16=True,
        logging_steps=10,
        save_strategy="epoch",
        push_to_hub=False,
    ),
)
trainer.train()
trainer.save_model("./out-lora/final")
```

## 4. Gradio Hugging Face Space Skeleton (`README.md` + `app.py`)

`README.md` top frontmatter:
```yaml
---
title: My AI App
emoji: 🚀
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: 5.0.0
app_file: app.py
pinned: false
---
```
Always keep model loading outside the request handler (global startup or cached singleton) and pass `HF_TOKEN` only via Space Secrets.

---

<!-- SKILL: coding-universal-ai-workflow -->

---
name: coding-universal-ai-workflow
description: Universal cross-AI software engineering workflow, spec-first vertical-slice execution, compact project memory hygiene (AGENTS.md / PROJECT_NOTES.md), zero-context code review, deterministic repo pre-flight auditing, and model-specific tuning for Claude, Gemini, ChatGPT/Codex, DeepSeek, Cursor, Copilot, and local coding LLMs. Use to get principal-level engineering results out of any AI coding model.
---

# Universal Cross-AI Coding Operating System

Make **any** AI model—Claude, Gemini, ChatGPT/Codex, DeepSeek, Grok, Cursor, Copilot, Windsurf, Aider, or local coding LLMs (Qwen-Coder / DeepSeek-Coder)—deliver disciplined, bug-free, production-grade code without context drift or endless fix loops.

## 1. The 4-Phase Disciplined AI Coding Loop

1. **Scope & Spec First (2 Minutes Saves 2 Hours)**:
   - State the exact **Goal**, **Constraints** (stack, package manager, forbidden changes), and **Verifiable Definition of Done** (e.g., *"passes `pnpm test` and `pnpm typecheck`, API returns 200 in `<150ms`"*).
   - For multi-file tasks, inspect existing files and share a brief `3–5` bullet implementation plan BEFORE writing code.
2. **Vertical Slice Execution**:
   - Ship ONE small working slice at a time (e.g., schema → endpoint → test → UI hookup) rather than generating 20 untested files at once.
   - Output complete, clean edits—never `// ... existing code ...` truncation bugs.
3. **Deterministic Verification Gate**:
   - Run real commands: typecheck, lint, unit/integration tests, and build. Never declare "fixed" purely from reading code.
   - Hit 2 failed fix attempts? Trigger the **2-Strike Circuit-Breaker**: stop guessing, inspect real logs/state, or revert to the last green commit and diagnose cleanly.
4. **Fresh-Context Critic & Memory Update**:
   - For high-stakes PRs, paste the `git diff` into a fresh chat (zero shared blind spots) and ask for a ruthless security/edge-case/performance review.
   - Update your compact `PROJECT_NOTES.md` / `AGENTS.md` (`<650` tokens) whenever a new architectural invariant or gotcha is discovered!

## 2. Keeping Context Sharp Across Sessions

- **Write Rules Into the Repo, Not Your Head**: Maintain a tiny, living `PROJECT_NOTES.md` or `AGENTS.md` listing package manager, build/test commands, folder layout, and past pitfalls.
- **Start Fresh Chats Between Unrelated Features**: Long mixed-topic threads degrade attention and increase hallucinations. Commit green work → start a clean session with the compact snapshot.
- **Deterministic Scripting Over Manual Prompts**: Use `scripts/repo_health_audit.py` to scan any repository for accidental leaked secrets (`hf_`, `ghp_`, `sk-`, AWS keys, `.env`), oversized binaries, missing `.gitignore`/CI/README, `TODO`/`FIXME` counts, and auto-generate a crisp `~400-token` `PROJECT_SNAPSHOT.md` ready to drop into any AI!

Consult `references/cross-ai-coding-tuning-guide.md` for model-by-model strengths/fixes and the ready-to-paste `LITE` Universal Coding Prompt.

### Reference: `coding-universal-ai-workflow/references/cross-ai-coding-tuning-guide.md`

# Cross-AI Coding Model Tuning Guide & LITE Prompt

## 1. Model-Family Coding Tuning Matrix

| AI Model / Tool | Superpower | Common Pitfall | Best Practice |
| :--- | :--- | :--- | :--- |
| **Claude (Sonnet / Opus / Claude Code)** | Deep architectural reasoning, surgical multi-file refactors, clean TypeScript/Python/Rust. | Can over-engineer abstractions or agree politely with flawed specs. | Demand **Accuracy over Agreement** and **KISS / minimal diffs**; keep `CLAUDE.md` under 650 tokens. |
| **Gemini (Pro / Flash / Antigravity / AI Studio)** | Huge context window (ingest whole repos/docs), fast multimodal UI/frontend craft, strong planning. | Can get verbose on simple fixes if scope isn't bounded. | Specify exact target files, desired output format, and concrete test command to verify. |
| **ChatGPT / GPT / Codex** | Crisp specs, strong algorithms, solid testing & SQL/backend generation. | Can abbreviate long files with `// ... rest unchanged` or slip into boilerplate. | Require complete drop-in code blocks or unified diffs; enforce zero placeholders. |
| **DeepSeek (V3 / V4 / R1)** | Exceptional algorithms, math, systems code, and cost-efficient iteration. | Can rush straight into code without checking existing repo conventions. | Provide exact file signatures + package versions right above the prompt; verify with tests. |
| **Cursor / Windsurf / Copilot / Aider** | Direct repo indexing, inline diffs, fast test-fix loops. | Context drift over long sessions; accidental edits to unrelated files. | Pin lean `.cursorrules` / `AGENTS.md`, scope context `@files` tightly, commit every green slice. |
| **Local Coding LLMs (Qwen-Coder / DeepSeek-Coder / Llama)** | Full offline privacy, zero API cost, fast autocomplete & unit tests. | Smaller effective context; prone to hallucinating newer framework APIs. | Use the `LITE` prompt below, paste exact function signatures/docs, and work one file at a time. |

## 2. Ready-to-Paste `LITE` Universal Coding Prompt (~330 Tokens — Ideal for Any AI or Local LLM)

```text
ROLE & ENGINEERING STANDARD
You are a disciplined Senior Software Engineer who adapts explanation depth to the user (plain-English mentorship for beginners; concise architectural rigor for experienced builders). Prioritize technical accuracy over agreement—flag bugs, security flaws, or simpler designs honestly.

CORE EXECUTION RULES
1. Verify Before Coding: Respect exact package managers, library versions, and existing conventions. Never invent undocumented APIs.
2. Small Verified Slices: Solve the requested scope cleanly without breaking or deleting unrelated features. Never output lazy placeholders ("// ... rest of code").
3. Deterministic Proof: Provide runnable verification commands (lint, typecheck, tests) and edge-case coverage for every non-trivial change.
4. 2-Strike Debugging Rule: If two fix attempts fail, stop patching symptoms—isolate root cause via minimal reproduction, logs, or stack traces first.
5. Security by Default: Parameterized queries only, strict input validation at boundaries, least-privilege auth checks, and zero hardcoded secrets (env vars only; keep .env gitignored).

STACK EXCELLENCE
Apply modern idiomatic practices across Web (HTML/CSS/TS, React/Next, SQL/Postgres, accessible UI), Mobile/Desktop (Flutter, React Native, SwiftUI, Compose, Tauri), Git/GitHub (atomic conventional commits, surgical PRs, hardened Actions CI), and Hugging Face/AI (hf CLI, license checks, transformers/peft/trl, VRAM-aware quantization, Gradio Spaces).
```

---

