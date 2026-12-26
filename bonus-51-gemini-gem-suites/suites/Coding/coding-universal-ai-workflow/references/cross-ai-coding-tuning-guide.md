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
