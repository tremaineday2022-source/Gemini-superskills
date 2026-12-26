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
