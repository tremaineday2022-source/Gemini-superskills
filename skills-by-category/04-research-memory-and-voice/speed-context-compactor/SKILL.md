---
name: speed-context-compactor
description: Restores maximum AI speed, reasoning sharpness, and instruction compliance when a session slows down or grows long by writing a zero-loss STATE_HANDOFF.md snapshot for a fresh context window. Use whenever responses feel slow, token usage climbs, the agent starts forgetting constraints, or before switching subagents or sessions. Do not use on brand-new 1-turn chats.
---

# Speed & Context Compactor

Eliminates "context rot" and high-latency turns by compressing sprawling chat transcripts into a dense, verified state file ready for `/clear`, a Gemini Notebook, or a fresh chat.

## When to Use

- After 20-30 tool-heavy turns when latency increases or accuracy starts slipping
- After finishing one milestone (such as research/planning) and before starting heavy implementation
- When the user asks to speed up, checkpoint, hand off, or reset memory cleanly

## Steps

1. **Audit Real Ground Truth Before Summarizing:**
   Run `git status --short` and `git diff --stat` (when in a repo) so the handoff reflects actual files on disk rather than abandoned earlier chat ideas.
2. **Write or Update `STATE_HANDOFF.md` (Under 80 Lines):**
   Include only verified, high-signal sections:
   - **Objective & Current Phase:** One sentence on the end goal and exact current step.
   - **Locked Decisions & Constraints:** Architectural rules, versions, and things NOT to change.
   - **Completed & Verified Work:** Files modified and tests already passing.
   - **Dead Ends (Do Not Repeat):** Approaches already tried and why they failed.
   - **Immediate Next 3 Actions:** Exact file paths and commands for the fresh session to execute first.
3. **Persist Durable Project Rules (Optional):**
   If a permanent repo convention was discovered, store a 1-line entity/fact in local `memory` MCP (or propose a 1-line addition to `AGENTS.md` / `GEMINI.md`) rather than burying it in chat logs.
4. **Provide the Fresh-Start Bootstrap Prompt:**
   Give the user a 1-line command to paste after `/clear` or in a new window:
   `Read STATE_HANDOFF.md, verify git status, and execute Immediate Next Action #1.`

## Gotchas

- Never copy raw stack traces or lengthy tool logs into `STATE_HANDOFF.md`; record only the 1-line root cause and `file:line` pointer.
- Tag any unfinished or unverified item explicitly as `[PENDING VERIFICATION]`.
