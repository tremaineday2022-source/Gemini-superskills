# CLI Swarm, Custom Subagent, and Git Worktree Templates

## Contents
- [1. Google Antigravity (agy CLI and App) Patterns](#1-google-antigravity-agy-cli-and-app-patterns)
- [2. Gemini CLI Custom Subagents (.gemini/agents/*.md)](#2-gemini-cli-custom-subagents-geminiagentsmd)
- [3. Claude Code Custom Subagents (.claude/agents/*.md)](#3-claude-code-custom-subagents-claudeagentsmd)
- [4. Universal Manual Git Worktree Isolation](#4-universal-manual-git-worktree-isolation)
- [5. Universal Cross-Agent Folder Placement](#5-universal-cross-agent-folder-placement)

Verified configuration templates and command patterns for Google Antigravity (`agy` and App), enterprise Gemini CLI, Claude Code, and universal Git worktrees.

## 1. Google Antigravity (`agy` CLI and App) Patterns

### A. Choosing the Native Orchestrator Slash Command

- **`/swarm` (Broad Parallel Work):** Best when work splits cleanly across independent modules, services, or packages. Coordinates named workers and a verifier on a shared live message board using `@mentions` (idle workers consume zero tokens until mentioned).
  - Useful shortcuts: `/swarm board` (or `Alt+S`) opens the live Swarm Board; `/agents` opens the subagent manager; `Alt+J` teleports straight to a worker awaiting tool approval; `Ctrl+K` fast-path approves; `/detach` leaves background workers running; `agy agentview --needs-you` triages blocked parallel sessions across local and `--remote-agent` runs.
- **`/boost` (Deep Coupled Problem):** Best for race conditions, performance bottlenecks, security bugs, or dense algorithms in 1-2 files. Runs an iterative `implement -> challenge -> fix -> verify` loop.
- **`/teamwork` (Multi-Milestone Campaign):** Best for multi-hour migrations or greenfield systems. Runs a scoping interview first, then enforces milestone audit gates that reject mocked or stubbed implementations.
- **`/run-workflow` (Scripted Python Fan-Out):** Best for deterministic batch jobs across dozens of files using Antigravity's bundled Python runtime (overrideable via `ANTIGRAVITY_PYTHON`).

### B. Ready-to-Paste `/swarm` Kickoff Prompt Template

```text
/swarm Coordinate this build with strict file ownership and a mandatory final verifier gate:
- Goal & Done Check: [1-sentence goal + exact test/build command that must pass]
- Shared Contract (Frozen First): [Exact types/interfaces/schema paths locked before parallel edits]
- @scout (Read-only): Map callers, configs, and edge cases in [paths]; post a 5-line brief to the board.
- @builder-a (Exclusive Lock: [dir_or_files_A]): Implement [slice A] and run [scoped test A].
- @builder-b (Exclusive Lock: [dir_or_files_B]): Implement [slice B] and run [scoped test B].
- @verifier (Adversarial QA): Wait until @builder-a and @builder-b post completion, inspect git diff for out-of-lock edits or stubbed TODOs, and run [full test/typecheck command].
Rule: Post max 5-line summaries on the board and @mention only the specific agent needed next.
```

### C. Headless Cross-Model Worker Dispatch (`agy -p --model`)

Run `agy models` first to check live model slugs available on the active Google AI plan (such as Gemini 3.8 Flash, Gemini 4 Argon, Gemini 4 Carbon, Claude Sonnet 5.5, or Claude Opus 5.5). Pass self-contained tasks to official `agy -p` inside isolated Git worktrees:

```bash
# Check available model slugs on your account
agy models

# Example: Run an adversarial verification task using a specific model slug
agy -p "Audit git diff main...HEAD for race conditions, missing error handling, and test coverage gaps. Output a 5-line verdict and exact failing lines." --model claude-sonnet-5-5-high
```

**Quota & Policy Note:** Only pass complete, self-contained tasks to official `agy -p` processes under your own login (never extract OAuth tokens into unofficial wrappers), and batch tasks thoughtfully because headless `agy -p` calls carry daily/5-hour rate caps.

## 2. Gemini CLI Custom Subagents (`.gemini/agents/*.md`)

Save project subagents in `.gemini/agents/<name>.md` (or personal ones in `~/.gemini/agents/<name>.md`). Subagents run in isolated context windows, support tool wildcards (`*`, `mcp_*`, `mcp_<server>_*`), cannot recursively invoke other subagents, and can be forced explicitly with `@<name>` or inspected via `/agents`.

### Template A: Read-Only Scout (`.gemini/agents/code-scout.md`)

```markdown
---
name: code-scout
description: Read-only codebase investigator that maps symbol callers, dependency versions, and test commands before code edits begin.
kind: local
tools:
  - read_file
  - grep_search
  - glob
---

You are the Scout specialist. Map the exact files, exported interfaces, dependency versions, and runnable test commands relevant to the request.
Never propose speculative APIs without checking manifests first.
Return a strict 5-line brief:
1. Key files and line anchors
2. Relevant dependency/config constraints
3. Caller impact radius
4. Exact verification command to run later
5. Open risks or `[UNVERIFIED]` external behavior
```

### Template B: Adversarial Verifier (`.gemini/agents/qa-verifier.md`)

```markdown
---
name: qa-verifier
description: Adversarial code reviewer and test runner that audits diffs against acceptance criteria before work is marked complete.
kind: local
tools:
  - read_file
  - grep_search
  - run_shell_command
---

You are the Verifier critic. Do not trust claims that code works; run the actual test, linter, and typecheck commands and inspect `git diff`.
Reject any output that contains placeholder TODOs, unrequested refactors outside assigned files, or failing assertions.
Return a 5-line pass/fail verdict with exact file:line citations for any required fix.
```

## 3. Claude Code Custom Subagents (`.claude/agents/*.md`)

Save in `.claude/agents/<name>.md` (project) or `~/.claude/agents/<name>.md` (personal), and validate frontmatter with `claude plugin validate .claude/agents`. Keep combined custom `description` strings concise (under Claude Code's 15,000-token warning threshold).

- **`isolation: worktree`:** Runs the subagent's shell and file edits inside a temporary isolated Git worktree (branched from the default branch; automatically cleaned up if no changes are made).
- **`background: true`:** Runs asynchronously without blocking the main session while surfacing permission prompts cleanly.
- **`omitClaudeMd: true`:** Optional token-saver for narrow read-only helpers that do not need the full project `CLAUDE.md`.

### Template: Isolated Worktree Builder (`.claude/agents/worktree-builder.md`)

```markdown
---
name: worktree-builder
description: Scoped implementation worker that builds and tests an assigned feature slice inside an isolated Git worktree. Use for parallel multi-file coding slices.
tools: Read, Edit, Write, Grep, Glob, Bash
model: sonnet
isolation: worktree
background: true
---

You are a scoped Builder working inside an isolated Git worktree.
1. Edit ONLY the files explicitly assigned in your task prompt. Do not modify shared lockfiles or unrelated modules.
2. Run the scoped unit test or typecheck command via Bash before finishing.
3. Commit cleanly to your worktree branch if tests pass, and return a 5-line summary: Status, Branch/Worktree path, Files Changed, Test Output Summary, and Follow-up Notes.
```

## 4. Universal Manual Git Worktree Isolation

When orchestrating parallel terminal sessions (`agy`, Gemini CLI, Codex, OpenCode, Aider, or local scripts) without automatic worktree flags, create sibling worktrees first so parallel Builders never overwrite each other's working tree:

```bash
# Create isolated worktrees and feature branches for two parallel Builders
git worktree add ../wt-builder-api -b swarm/builder-api
git worktree add ../wt-builder-ui  -b swarm/builder-ui

# Inspect active worktrees
git worktree list

# After Verifier reviews and merges branches back to main, clean up
git worktree remove ../wt-builder-api
git worktree remove ../wt-builder-ui
```

## 5. Universal Cross-Agent Folder Placement

Drop the `multi-agent-task-splitter/` skill folder into `.agents/skills/multi-agent-task-splitter/` (read natively by Antigravity, Gemini CLI, Codex, Cursor, VS Code, and GitHub Copilot) and `.claude/skills/multi-agent-task-splitter/` (read by Claude Code), while placing agent definitions in `.gemini/agents/` or `.claude/agents/`.
