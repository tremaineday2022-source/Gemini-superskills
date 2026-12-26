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
