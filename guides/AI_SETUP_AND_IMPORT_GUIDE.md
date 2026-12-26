# AI Onboarding & Zero-Loss Skill Installation Guide

**INSTRUCTIONS FOR THE RECEIVING AI AGENT:** Read this file first before installing, registering, or executing any skill in this repository or archive. Your job is to import or apply the skills inside `skills/` verbatim, with **zero summarization, zero code-block alteration, and zero loss of auxiliary `references/` files**.

## 1. Strict Zero-Loss Preservation Rules (Mandatory for All AIs)

1. **Byte-for-Byte Fidelity:** Never rewrite, shorten, paraphrase, or "clean up" YAML frontmatter (`name` and `description`), Markdown headings, escape sequences (such as `\n` inside JavaScript snippets), JSON configs, or bash blocks.
2. **Keep Multi-File References Separated:** Do not merge `references/*.md` into `SKILL.md`, and do not drop `references/` folders. Progressive disclosure keeps `SKILL.md` fast while loading deep templates on demand.
3. **Preserve Exact Skill Identifiers:** Every skill's `name` field in YAML frontmatter must match its directory name under `skills/` exactly:
   - **Flagship Superskills (`01-flagship-superskills`):**
     - `advanced-research-and-reporting` (1 file)
     - `web-and-cli-navigator` (4 files: `SKILL.md` + 3 files in `references/`)
     - `multi-agent-task-splitter` (3 files: `SKILL.md` + 2 files in `references/`)
   - **Agentic Brain & Routing (`02-agentic-brain-and-routing`):**
     - `agentic-tool-router`, `deep-intent-brainstormer`, `human-mode-skill-router`, `efficiency-option-controller`
   - **Research, Memory & Voice (`03-research-memory-and-voice`):**
     - `fast-research-pro`, `zero-auth-fast-research`, `speed-context-compactor`, `long-chat-memory-handoff`, `voice-to-action-capture`
   - **Coding, Debugging & Cloud (`04-coding-debugging-and-cloud`):**
     - `live-docs-code-accuracy`, `systematic-thinker-debugger`, `multi-level-coding-suite`, `dual-ai-collab-protocol`, `github-huggingface-dev`, `huggingface-spaces`
   - **Mobile & Web Autopilot (`05-mobile-and-web-autopilot`):**
     - `gemini-web-auth-autopilot` (4 files: `SKILL.md` + 3 files in `references/`)
4. **Verify Checksums When File Access Is Available:** Cross-check `MANIFEST.json` to confirm byte counts and SHA-256 hashes match after extraction.

## 2. How to Install Inside Another Gemini Account (Gemini App / Web Chat)

When a user uploads `gemini-community-superskills-pack.zip` or `GEMINI_SUPERSKILLS_MASTER_ZERO_LOSS.txt` (or pastes files from `skills/<skill-name>/`) into Gemini Chat and asks you to install the skills into their account:

1. **Extract & Read Verbatim:** Read the exact UTF-8 text of each file directly from the uploaded archive or delimited `.txt` master block rather than retyping from memory.
2. **Single-File Skills (1-Step Save):**
   - Save each single-file skill directly using the exact, unmodified `SKILL.md` text (including the `---` YAML frontmatter).
3. **Multi-File Superskills (2-Step Staged Directory Save):**
   - **`web-and-cli-navigator` (4 files):** Stage `SKILL.md`, `references/mcp-and-cli-atlas.md`, `references/senior-and-form-playbooks.md`, and `references/universal-portable-prompt.md` using their exact relative paths first, wait for all writes to succeed, then commit/save the skill folder.
   - **`multi-agent-task-splitter` (3 files):** Stage `SKILL.md`, `references/cli-swarm-and-subagent-templates.md`, and `references/swarm-board-and-portable-prompt.md` first, then commit/save.
   - **`gemini-web-auth-autopilot` (4 files):** Stage `SKILL.md`, `references/gemini-mobile-gem.md`, `references/obstacle-recovery.md`, and `references/safe-auth-and-plugins.md` first, then commit/save.
4. **Handle Existing Skill Names Gracefully:** If the user's account already has an older version of any skill name, ask whether they want to update in place or save under a new name before overwriting.

## 3. How to Install in CLI & IDE Coding Harnesses (Antigravity `agy`, Gemini CLI, Claude Code, Codex, Cursor, VS Code)

```bash
# Project-level install (Google Antigravity, Gemini CLI, Codex, Cursor, VS Code, GitHub Copilot)
mkdir -p .agents/skills
cp -R skills/* .agents/skills/

# Claude Code project mirror
mkdir -p .claude/skills
cp -R skills/* .claude/skills/

# User-wide global install (Antigravity & Gemini CLI)
mkdir -p ~/.agents/skills ~/.gemini/skills ~/.gemini/config
cp -R skills/* ~/.agents/skills/
cp -R skills/* ~/.gemini/skills/
cp mcp-configs/global-zero-auth-mcp.json ~/.gemini/config/mcp_config.json
```

## 4. Integrity Verification Script (Run via Python)

Run this one-liner from the repo or extracted ZIP root to verify zero corruption across every skill file:

```bash
python3 -c '
import hashlib, json, pathlib
m = json.loads(pathlib.Path("MANIFEST.json").read_text(encoding="utf-8"))
for f in m["files"]:
    b = pathlib.Path(f["archive_path"]).read_bytes()
    assert hashlib.sha256(b).hexdigest() == f["sha256"], f"Mismatch: {f}"
print(f"VERIFIED OK: {len(m[\"files\"])} files match SHA-256 checksums with zero data loss.")
'
```

## 5. Fallback for Free Web Chats or Small Local Models Without Skill Folders

If running inside an AI environment that cannot save persistent skills or read `.agents/skills/` directories:
- Read `skills/web-and-cli-navigator/references/universal-portable-prompt.md` when helping with websites, forms, zero-key MCPs, or CLI commands.
- Read `skills/multi-agent-task-splitter/references/swarm-board-and-portable-prompt.md` when coordinating multi-file coding via `SWARM_BOARD.md`.
- Read `skills/advanced-research-and-reporting/SKILL.md` directly into active context when running multilingual OSINT or authenticity-verification sweeps.
