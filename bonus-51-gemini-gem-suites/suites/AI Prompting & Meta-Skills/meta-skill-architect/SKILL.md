---
name: meta-skill-architect
description: Designing, structuring, validating, and packaging reusable cross-AI Agent Skills (SKILL.md + references + deterministic scripts + Quick-Start + Master + ZIP bundles). Use when turning domain expertise or hard-won lessons into clean, portable skills any AI model can adopt immediately.
---

# Agent Skill Architecture & Packaging Mastery

Turn any specialized craft, workflow, or repeatedly solved problem into a clean, modular, portable **AI Skill** that works both in native Agent Skills ecosystems (Antigravity, Claude Code, Codex, Cursor) and in standard chat platforms (Gemini Gems, Claude Projects, ChatGPT, DeepSeek, local LLMs).

## 1. Anatomy of a High-Craft Skill Package

```text
<skill-name>/
├── SKILL.md                  # Trigger metadata + crisp core rules (<250 lines)
├── references/               # Deep lookup tables, examples, templates (loaded on demand)
│   └── <topic-guide>.md
└── scripts/                  # Deterministic zero-dependency helpers (math, linting, export)
    └── <helper>.py
```

### Progressive Disclosure (3-Layer Token Economy)
1. **Frontmatter (`name` + `description`)**: ~30–60 tokens; written with clear, specific trigger keywords so agents load the skill at the exact right moment.
2. **`SKILL.md` Body**: Actionable mental models, workflows, invariants, and checklists—never bloated textbook prose!
3. **`references/` & `scripts/`**: Heavy tables, code templates, and deterministic computation kept cleanly out of the default context until needed.

## 2. Rules for Writing Trigger-Sharp `SKILL.md` Files

- **`name`**: Lowercase kebab-case (`domain-specific-craft`), concise and unique.
- **`description`**: Explicitly state **what the skill does** AND **when to use it** (e.g., *"Use when..."* covering realistic user intents and domain terms).
- **Zero Single-Project Hardcoding**: Strip out one-off filenames or personal session quirks so the skill generalizes cleanly across projects and AI models.
- **Pair With Deterministic Scripts Whenever Possible**: If a workflow involves counting, contrast math, secret scanning, mesh generation, balance simulation, or JSON compaction, bundle a pure Python 3 script and test it!

## 3. Universal Distribution Packaging (4 Formats per Suite)

To make any skill suite usable by **any AI** anywhere:
1. **`QUICK_START_UNIVERSAL_<DOMAIN>_PROMPT.md`** (`<= 650` tokens) — Instant paste for chats, Gems, Custom Instructions, and small-context models.
2. **`ALL_<DOMAIN>_SKILLS_MASTER_PROMPT.md`** — All `SKILL.md` + `references/` combined into one clean Knowledge upload file.
3. **`<domain>-skills-bundle.zip`** — One-click archive of the full folder structure.
4. **Modular `<skill-name>/` directories** — Ready for native skill loaders and Git repositories.

## 4. Automated Skill Validation

Run `scripts/validate_skill_pack.py <suite_dir>` to verify YAML frontmatter, check internal file links, measure token budgets, and optionally compile the Master Prompt and `.zip` bundle automatically!

Consult `references/skill-design-checklist.md` for pre-release quality gates.
