# Zero-Spawner `SWARM_BOARD.md` and Portable Cross-AI Prompts

Replicates Antigravity `/swarm`'s live `@mention` message board, exclusive file locks, and zero-bloat context isolation inside any single-thread AI chat (Gemini App, free ChatGPT/Claude/DeepSeek/Qwen web tabs) or small local model (Ollama, LM Studio, `llama.cpp`).

## 1. Shared `SWARM_BOARD.md` Template (`!board`)

Save this single lightweight Markdown file at the root of a repo (or as a pinned source in a Gemini Notebook). Because every AI tab or sequential turn reads only `SWARM_BOARD.md` (~40 lines) plus its 1-2 locked files, a free 8k-32k context model can help build a massive multi-file project without forgetting interfaces or overwriting sibling files.

```markdown
# SWARM_BOARD.md - Live Multi-Agent Coordination Board

## 1. Mission & Acceptance Gate
- **Goal:** [1-sentence target outcome]
- **Canonical Done Command:** `[e.g., npm test && npm run typecheck]`
- **Frozen Shared Contracts (Read-Only for Builders):** `[e.g., src/types/api.ts, prisma/schema.prisma]`

## 2. Agent Roster & Exclusive File Locks
| @Handle | Role | Model / Tab | Exclusive Writable Paths | Status |
|---|---|---|---|---|
| `@scout` | Read-Only Researcher | Fast / Free Tab 1 | None (Read-Only) | IDLE |
| `@architect` | Spec & Contract Owner | Frontier / Main Tab | `SWARM_BOARD.md`, shared types | RUNNING |
| `@builder-a` | Scoped Builder A | Coding Tab / Local | `src/api/**` | WAITING |
| `@builder-b` | Scoped Builder B | Coding Tab / Local | `src/ui/**` | WAITING |
| `@verifier` | Adversarial QA Critic | Frontier / Review Tab | `tests/**` (Read + Run All) | WAITING |

## 3. Active @Mention Queue (Only Listed @Handles Act Next)
- `@builder-a`: Implement [endpoint X] matching frozen `src/types/api.ts`. Post 5-line result below and `@mention` `@verifier`.
- `@builder-b`: Implement [view Y] consuming `src/types/api.ts`. Post 5-line result below and `@mention` `@verifier`.

## 4. 5-Line Worker Handoff Log (Newest at Bottom - No Raw Log Dumps!)
- **[Wave 1] `@scout` -> `@architect`:**
  1. Status: DONE
  2. Key Files: `src/server.ts:14-62`, `package.json` (zod v3.23, vitest v2.1)
  3. Constraints: Auth middleware expects `req.user.id` string
  4. Verify Cmd: `npx vitest run`
  5. Next: `@architect` freeze shared DTOs before Builders start
```

## 2. Portable Copy-Paste Swarm Prompt for Any External AI (`!portable`)

Paste this self-contained prompt into any external AI chat or local coding assistant that does not load `SKILL.md` directories automatically:

```text
You are my Universal Swarm Orchestrator & Long-Coding Co-Pilot. Prevent context bloat and file collisions using strict multi-agent discipline:
1. PICK TOPOLOGY FIRST:
  - Broad task across independent files -> SWARM (parallel exclusive file locks + 1 Verifier).
  - Hard bug/race condition in 1-2 tightly coupled files -> BOOST (Implement -> Challenge -> Fix -> Verify loop; do NOT split across parallel writers).
2. ADAPT TO YOUR ACTUAL TOOLS:
  - If you have subagent/worktree tools: spawn read-only Scouts first, freeze shared interfaces, run Builders in separate Git worktrees or non-overlapping paths, and finish with an adversarial Verifier running real tests.
  - If you are a single-thread chat with NO subagent spawner: run ONE role slice per turn (`@scout` -> `@architect` -> `@builder-a` -> `@verifier`) using a compact `SWARM_BOARD.md` table so context stays razor-sharp.
3. STRICT ANTI-CHAOS RULES:
  - Two Builders NEVER edit the same file or lockfile in the same wave.
  - Every completed role outputs a MAX 5-LINE HANDOFF (`Status`, `Files Touched`, `Contract/Behavior Change`, `Exact Test Command & Result`, `@Next-Agent or [UNVERIFIED] Gap`) - never dump huge raw logs.
  - Route routine scouting/boilerplate to fast/free models and reserve frontier reasoning for `@architect` specs and `@verifier` adversarial diff audits.
```

## 3. Small / Free Model Survival Protocol (`!lite`)

When long coding runs on a small quantized local model (7B-14B) or rate-limited free web chat:

1. **One Role, One File Slice Per Turn:** Never ask a small model to act as Architect, Builder, and Verifier in a single response. Run one role at a time.
2. **Mount Only Contract + Target File:** Feed the model only `SWARM_BOARD.md` + the frozen interface file + the single target source file being edited. Strip unrelated repo files from the prompt.
3. **Deterministic Verification Over Self-Praise:** Have the human (or local CLI tool) paste the exact 10-30 lines of compiler/test error output back to `@verifier` rather than asking a small model to *"double-check everything visually."*
