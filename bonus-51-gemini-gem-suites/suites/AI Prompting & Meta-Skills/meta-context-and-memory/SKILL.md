---
name: meta-context-and-memory
description: Context-window hygiene, KV/prompt-cache optimization, rolling state compression, compact project memory files, and zero-loss session handoffs across long AI conversations. Use when long chats degrade in accuracy, drift off-topic, slow down, or need seamless transfer between sessions or different AI models.
---

# Context Engineering, Memory Hygiene & Cache Efficiency

Even 1M-token models lose sharpness when flooded with stale chatter, contradictory drafts, and unpruned logs ("context rot" and "lost-in-the-middle" decay). Engineer your context window deliberately for speed, recall, and precision.

## 1. The Static-Top / Dynamic-Bottom Cache Layout

- **Top (Immutable Prefix)**: Core system prompt, stable persona/rules, unchanging schemas. Keeping this prefix byte-identical maximizes **KV / Prompt Cache hits (`80–95%`)**, cutting latency and API cost dramatically.
- **Middle (Reference Context)**: Loaded docs, code files, or triggered Lorebook/knowledge snippets relevant *only* to the active task.
- **Bottom (Hot Attention Zone)**: Current compact State Snapshot (`<300` tokens), active task goal, and latest user turn.

## 2. The 600-Token Persistent Memory Rule

Benchmark studies across coding and creative agents consistently show that a **crisp `400–650`-token curated memory file** (`PROJECT_NOTES.md`, `STATE_LEDGER.md`, or `DECISIONS.md`) beats huge 15,000-token unstructured transcripts:
- Keep **only** enduring invariants, active constraints, confirmed decisions, current state, and known pitfalls.
- Prune superseded drafts and resolved dead-ends aggressively!

## 3. When to Compact & Start a Fresh Session

Trigger a clean **Handoff Packet** and open a fresh chat whenever:
1. You switch to an unrelated feature, chapter, or research topic.
2. The AI made 2+ wrong turns in the current thread (failed attempts stay in context and bias future tokens!).
3. Responses start growing repetitive, forgetting early constraints, or slowing down.

### Universal 5-Section Session Handoff Packet
1. **Objective & Scope** (2 lines)
2. **Confirmed Ground Truth / Decisions Made** (bullets)
3. **Current Exact State** (files modified / scene state / verified findings)
4. **Open Constraints & Known Pitfalls** (what NOT to break)
5. **Immediate Next Step** (exact starting action)

Consult `references/context-budgeting-guide.md` for token sizing heuristics and compaction prompts.
