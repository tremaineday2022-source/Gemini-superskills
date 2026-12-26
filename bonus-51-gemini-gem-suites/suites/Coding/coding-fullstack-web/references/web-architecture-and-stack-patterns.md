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
