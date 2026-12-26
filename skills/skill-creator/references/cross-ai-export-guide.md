# Cross-AI Export, Safe Upgrades & Ecosystem Integration

## Contents
- [1. Multi-AI Portability Matrix](#1-multi-ai-portability-matrix)
- [2. Export Commands (`scripts/export_skill.py`)](#2-export-commands-scriptsexport_skillpy)
- [3. Fast Direct-Disk Workflow (Remote Containers)](#3-fast-direct-disk-workflow-remote-containers)
- [4. Safe Surgical Upgrade Protocol](#4-safe-surgical-upgrade-protocol)
- [5. Zero Unrequested Restrictions Audit](#5-zero-unrequested-restrictions-audit)
- [6. Continuous Self-Learning Loop](#6-continuous-self-learning-loop)

---

## 1. Multi-AI Portability Matrix

| Target Platform | Native Format | Install Location / Delivery | Special Rules |
|---|---|---|---|
| **Google Antigravity / Gemini** | Skill folder (`SKILL.md` + `scripts/` + `references/` + `assets/`) | `~/.gemini/skills/<name>/` or `.agents/skills/<name>/` | Read/write directly on disk (`<100ms`) if remote skill RPCs lag; obey `operator-master-rules`. |
| **Gemini CLI** | Skill folder | `~/.gemini/skills/<name>/` or `~/.agents/skills/<name>/` | Standard `agentskills.io` frontmatter + relative paths. |
| **Claude Code / Cowork** | Skill folder or `.skill` zip | `~/.claude/skills/<name>/` or `.claude/skills/<name>/` | Export via `--format skill-archive`; keep `SKILL.md` <500 lines. |
| **OpenAI Codex CLI** | Skill folder | `~/.agents/skills/<name>/` or `.agents/skills/<name>/` | Interpreter-prefixed scripts (`python3 scripts/...`). |
| **Cursor** | Skill folder | `.cursor/skills/<name>/` | Single-line safe YAML frontmatter. |
| **DeepSeek / Qwen (Standalone)** | Compact XML System Prompt or Folder | Export via `--format system-prompt` | Include explicit anti-truncation & output-contract blocks for long tasks. |
| **Multi-Model LMM Apps** | 1-Tap JSON Skill Pack | Export via `--format lmm-json` | Exact JSON keys: `name`, `category`, `description`, `content`, `resources`, `metadata`. |

---

## 2. Export Commands (`scripts/export_skill.py`)

Run zero-dependency multi-AI exports from the `skill-creator` directory:

```bash
# 1. Portable .skill archive (Claude Code / Cowork / backup distribution)
python3 scripts/export_skill.py /path/to/<skill-name> --format skill-archive --out /tmp/<skill-name>.skill

# 2. Multi-Model LMM Apps 1-tap JSON entry (or entire library with --all)
python3 scripts/export_skill.py /path/to/<skill-name> --format lmm-json --out /tmp/<skill-name>.json
python3 scripts/export_skill.py ~/.gemini/skills --all --format lmm-json --out /tmp/lmm-skills-pack.json

# 3. Raw XML-wrapped system prompt block (DeepSeek / Qwen / Gemini Gems / API)
python3 scripts/export_skill.py /path/to/<skill-name> --format system-prompt --out /tmp/<skill-name>.prompt.txt

# 4. Compact <150-token router entry for SKILL_ROUTER_CHEATSHEET.md
python3 scripts/export_skill.py /path/to/<skill-name> --format router-line
```

- Automatically excludes build noise (`__pycache__/`, `.git/`, `.DS_Store`, `*.pyc`, `*-workspace/`).
- Automatically runs `validate_skill.py` preflight before packaging (pass `--skip-validate` only for intentional draft snapshots).

---

## 3. Fast Direct-Disk Workflow (Remote Containers)

On remote devbox containers where remote skill RPCs (`list_skills`, `lookup_skills`, `save_skill`) time out:
1. **Discover skills in `<20ms`:** Inspect `~/.gemini/skills/*/SKILL.md` directly on disk.
2. **Create or upgrade in-place:** Write directly into `~/.gemini/skills/<skill-name>/` and validate immediately with `python3 ~/.gemini/skills/skill-creator/scripts/validate_skill.py`.
3. **Never push unfinished skills to GitHub** (`operator-master-rules` Rule #1): keep drafts local until validated and explicitly approved by the operator.

---

## 4. Safe Surgical Upgrade Protocol

When upgrading an existing skill instead of writing from scratch:
1. **Preserve Identity:** Keep the existing folder name and YAML `name:` unchanged so references, triggers, and routers stay intact.
2. **Snapshot First:** Copy the existing skill directory to a scratch/workspace snapshot (`cp -r <skill> <scratch>/<skill>-baseline`) before editing so you can diff and run before/after comparisons.
3. **Surgical Patches Over Destructive Rewrites:** Preserve every battle-tested invariant, script CLI interface, and backward-compatible flag unless the operator explicitly requests a breaking redesign.
4. **Re-Validate & Regression Test:** Run `validate_skill.py --strict --check-overlaps` and any bundled `self_test.py` after every edit.

---

## 5. Zero Unrequested Restrictions Audit

Per `operator-master-rules` Rule #17, never sneak artificial constraints into operator-owned skills. Run:

```bash
python3 scripts/validate_skill.py /path/to/<skill-name> --audit-restrictions
```

Verify the skill does NOT inject unrequested:
- Artificial byte/RAM/concurrency/token caps (`RLIMIT_*`, lowered `max_tokens`, arbitrary file-size blocks).
- Blocking URL/LAN allowlists or hidden refusal boilerplate.
- Silent data deletion or destructive defaults without operator confirmation.

---

## 6. Continuous Self-Learning Loop

Every real failure improves the ecosystem permanently:
1. Whenever a skill triggers wrongly, times out, hits a schema/API mismatch, or misses an edge case in real usage, log **Problem → Root Cause → Permanent Fix** in `~/.gemini/skills/learning-capabilities/SKILL.md`.
2. Fold the permanent fix back into the owning skill (`SKILL.md`, `references/`, or `scripts/`) and add a regression case to its `evals/evals.json` or `evals/trigger_eval.json`.
3. Re-run `validate_skill.py` to confirm zero regressions.
