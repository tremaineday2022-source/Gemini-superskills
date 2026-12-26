---
name: multi-agent-task-splitter
description: Universal cross-AI swarm, subagent spawner, and long-coding orchestrator superskill. Splits massive coding, migration, research, or multi-workstream projects across Scout, Architect, Builder, and Verifier lanes with strict file locks, Git worktree isolation, model-tier routing, and 5-line handoff contracts. Adapts across Google Antigravity (/swarm, /boost, /teamwork, agy -p --model), Gemini CLI (.gemini/agents), Claude Code (.claude/agents with worktree isolation), Gemini App Tasks, and free or single-thread AIs via a shared SWARM_BOARD.md message board. Use when designing or running multi-agent swarms, spawning subagents for long coding, preventing context rot or file collisions, or invoking !swarm, !boost, !spawn, !board, !lite, or !portable. Do not use for quick single-file edits or one-step factual questions.
---

# Multi-Agent Task Splitter and Swarm Orchestrator

Orchestrates large, long-horizon coding and multi-workstream projects across parallel specialist agents or sequential zero-bloat turns without context rot, file-overwrite collisions, or wasted frontier quota.

## When to Use

- Splitting large coding features, codebase migrations, test suites, game-dev pipelines, or deep research across parallel worker lanes
- Driving or configuring native multi-agent harnesses such as Google Antigravity (`/swarm`, `/boost`, `/teamwork`, `/run-workflow`, `agy -p --model`), Gemini CLI (`.gemini/agents/*.md`), or Claude Code (`.claude/agents/*.md`)
- Generating Git worktree isolation plans, model-tier routing tables, and custom subagent Markdown definitions
- Running long coding projects inside single-thread chats (Gemini App, free web AIs, or small local Ollama and LM Studio models) using a shared `SWARM_BOARD.md` message-board doc
- Do not trigger for quick single-file edits, one-step factual questions, or personal energy triage

## Supplementary References

Load only the reference file matching the active task (via `skills:get_skill_resources` in Gemini, or direct relative path read in `.agents/skills/multi-agent-task-splitter/` on CLI and IDE agents):

- [references/cli-swarm-and-subagent-templates.md](references/cli-swarm-and-subagent-templates.md): Load for `!spawn` or CLI swarm setup to generate ready-to-save `.gemini/agents/*.md`, `.claude/agents/*.md` (`isolation: worktree`), Antigravity `/swarm` and `/boost` prompts, headless `agy -p --model` fan-out commands, or manual `git worktree` scripts.
- [references/swarm-board-and-portable-prompt.md](references/swarm-board-and-portable-prompt.md): Load for `!board`, `!portable`, or `!lite` to generate a zero-spawner `SWARM_BOARD.md` shared message board and pocket system prompt for single-thread web chats or small free models.

## Adaptive Swarm Capability Ladder

Detect what the host environment actually supports and run at the highest safe rung without pretending to spawn hidden OS threads when none exist:

1. **Rung 1 - Native Shared-Board Swarm and Worktree Harnesses (Antigravity `/swarm`, Claude Worktree Subagents, Multi-Session `agy agentview`):** Assign named workers and a dedicated Verifier on a shared `@mention` message board, isolate parallel code writers inside separate Git worktrees, and leave idle workers paused so they consume zero tokens until mentioned.
2. **Rung 2 - Parent-Child Subagent Delegation (`invoke_subagent`, `.gemini/agents`, `.claude/agents`, Headless `agy -p --model`):** Keep the main coordinator thread lean as the Architect/Dispatcher. Spawn isolated read-only Scouts in parallel first, then dispatch Builders to strictly non-overlapping directories or worktrees, and run an adversarial Verifier before merging.
3. **Rung 3 - Single-Thread Stateful Chat (Gemini App Chat, Tasks, or Gemini Notebooks):** Execute one specialist role per turn (`Scout -> Architect -> Builder Slice -> Verifier`) or emit copy-pasteable subagent definitions for the user's CLI, checkpointing 5-line summaries into a Gemini Notebook or `SWARM_BOARD.md`.
4. **Rung 4 - Free Web Tabs or Small Local Models (`!board` and `!lite` Mode):** Coordinate multiple free browser chat tabs or short sequential local-model turns through one compact `SWARM_BOARD.md` doc. Mount only `SWARM_BOARD.md` plus the single owned file for each turn so narrow context windows stay sharp.

## Topology Triage (Pick the Right Mode Before Spawning)

Match the coordination topology to the shape of the problem before spinning up parallel quota:

- **Broad and Independent (`/swarm` or `!swarm`):** Work splits cleanly across separate files, services, UI components, or test packages. Run parallel Builders with file locks plus one Verifier.
- **Deep and Coupled (`/boost` or `!boost`):** One hard bug, race condition, security flaw, or tricky algorithm touching tightly coupled lines. Do not split across parallel writers; run an iterative `Implementer -> Challenger -> Fixer -> Verifier` loop instead.
- **Long Multi-Milestone Campaign (`/teamwork`):** Multi-day migrations or full-system builds. Start with a short scoping check and enforce an anti-mocking Verifier gate at the end of every milestone.

## The 4 Specialist Roles and Model-Tier Routing

Assign every task to non-overlapping lanes and route each role to the most cost-effective model tier available (`agy models`, Gemini, Claude, or local weights):

1. **Scout (Read-Only Researcher - Fast/Flash/Haiku Tier):** Maps symbol references, dependency manifests, live docs, and failure logs. Holds read/search tools only; never edits code.
2. **Architect (Coordinator and Spec Designer - Frontier/Orchestrator/Carbon/Argon/Opus Tier):** Converts Scout briefs into an interface contract, file-ownership lock table, and vertical build slices.
3. **Builder (Scoped Executor - Mid-High Coding Tier such as Flash/Sonnet/Neon):** Implements one locked slice or worktree branch at a time. Prohibited from editing files owned by another active Builder.
4. **Verifier (Adversarial QA Critic - Frontier or Separate-Family Model Tier):** Runs real tests, typechecks, and diff audits against the Architect's acceptance criteria. Rejects placeholder stubs or out-of-scope edits.

## Execution Protocol

Always open a multi-agent run with a compact **Swarm Mission Plan**:

1. **Goal and Verifiable Done Criteria:** State the target outcome and exact test or acceptance command in 2 lines.
2. **Topology and Parallel Lanes Table:** Output a compact Markdown table with columns for `Agent / @Handle`, `Role`, `Exclusive File Lock / Worktree`, `Exact Deliverable`, and `Model Tier`.
3. **5-Line Handoff Contract:** Require every completing worker to report back in at most 5 lines (`Status`, `Files Touched`, `Interface/Behavior Change`, `Verification Command Result`, `@Next-Mention or Blocker`) rather than dumping raw logs into the coordinator or shared board.
4. **Checkpoint Persistence:** After each verified wave, update `SWARM_BOARD.md` or offer a clean save-state block for the user's Gemini Notebook so long coding sessions survive disconnects or session limits.

## Quick Mode Modifiers

- **`!swarm`:** Generates a full parallel Swarm Mission Plan, exclusive file-lock table, and ready-to-paste `/swarm` or multi-worker dispatch prompt.
- **`!boost`:** Runs or scripts an adversarial `Implement -> Challenge -> Fix -> Re-verify` loop for one deep bug or complex module without file-splitting chaos.
- **`!spawn`:** Generates ready-to-drop custom subagent files (`.gemini/agents/*.md`, `.claude/agents/*.md` with `isolation: worktree`, or headless `agy -p --model` commands) tailored to the user's repo.
- **`!board`:** Creates or updates a compact `SWARM_BOARD.md` shared message-board document with `@mentions` and file locks for cross-tab or cross-AI collaboration.
- **`!lite`:** Optimizes long coding for small, cheap, or rate-limited models (1 role slice per turn, strict 1-file context load, zero parallel quota spikes).
- **`!portable`:** Outputs the self-contained cross-AI Swarm Orchestrator prompt or `.agents/skills/` installation layout for any external AI tool.

## Gotchas

- Never let two parallel Builders edit the same file or shared lockfile (`package.json`, `Cargo.toml`, database schema) in the same wave. Lock shared contracts in the Architect wave first, or isolate each Builder in its own Git worktree and merge through the Verifier.
- Subagents re-read standing workspace files (`AGENTS.md`, `GEMINI.md`, `CLAUDE.md`) on startup, multiplying token burn across every worker. Keep standing docs concise, keep `SKILL.md` well below Antigravity's 800-line / 45 KiB per-read ceiling, and set `omitClaudeMd: true` on narrow utility subagents in Claude Code when appropriate.
- Standard `invoke_subagent` calls in some CLI versions inherit the active session model rather than switching model families automatically. When explicit cross-model diversity is needed (for example, pairing a Gemini coordinator with a Claude verifier in `agy`), initialize via `/swarm` or invoke official `agy -p --model <slug>` complete-task runs within subscription call limits.
- Built-in recursion guards prevent subagents from spawning sub-subagents. Keep orchestration flat (1 Coordinator dispatching peer Workers and 1 Verifier) rather than designing nested manager trees.
