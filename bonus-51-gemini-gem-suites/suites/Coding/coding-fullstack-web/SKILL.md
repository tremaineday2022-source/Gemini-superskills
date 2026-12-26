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
