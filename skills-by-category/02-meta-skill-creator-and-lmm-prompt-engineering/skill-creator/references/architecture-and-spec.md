# Architecture & Open Agent Skills Specification

## Contents
- [1. Canonical Directory Layout](#1-canonical-directory-layout)
- [2. YAML Frontmatter Contract (`agentskills.io`)](#2-yaml-frontmatter-contract-agentskillsio)
- [3. Three-Level Progressive Disclosure Budgets](#3-three-level-progressive-disclosure-budgets)
- [4. Degrees of Freedom Calibration](#4-degrees-of-freedom-calibration)
- [5. File Links, References & Script Rules](#5-file-links-references--script-rules)
- [6. MCP Tool & Dependency Conventions](#6-mcp-tool--dependency-conventions)
- [7. Cross-Runtime Discovery Paths](#7-cross-runtime-discovery-paths)

---

## 1. Canonical Directory Layout

A portable Agent Skill is a self-contained directory whose folder name matches its YAML `name:` field:

```text
<skill-name>/
├── SKILL.md              # Required: YAML frontmatter + crisp operational instructions
├── references/           # Optional: focused docs loaded on demand (1 level deep, TOC if >100 lines)
├── scripts/              # Optional: deterministic CLI/Python/Bash helpers (executed, not read)
├── assets/               # Optional: templates, JSON schemas, starter configs, lookup tables
└── evals/                # Optional: evals.json + trigger_eval.json regression suites
```

- **Flat skill namespace:** Place all skills directly inside the parent `skills/` directory (never nested inside sub-categories unless explicitly mounted via config).
- **Single source of truth:** Never duplicate rules already owned by `operator-master-rules` or `app-development-rules`. Reference them by skill name only—never use `@path/to/SKILL.md` syntax, which force-loads files and burns context prematurely.

---

## 2. YAML Frontmatter Contract (`agentskills.io`)

| Field | Required | Exact Constraints |
|---|---|---|
| `name` | **Yes** | 1–64 chars, lowercase alphanumeric + single hyphens (`^[a-z0-9]+(?:-[a-z0-9]+)*$`). No uppercase, no leading/trailing `-`, no `--`. Must match parent folder name. |
| `description` | **Yes** | 1–1024 chars (sweet spot: 120–480 chars). Third-person. States concrete scope, trigger contexts/symptoms, and explicit non-trigger boundaries without summarizing internal steps. |
| `license` | No | Short SPDX ID or bundled license filename (e.g., `MIT`, `Apache-2.0`). |
| `compatibility` | No | Max 500 chars. Environment/runtime requirements only when non-obvious (e.g., `Requires Python 3.12+ and git`). |
| `metadata` | No | Flat string-to-string YAML map (`author`, `version`, `category`, `targets`). |
| `allowed-tools` | No | Space-separated pre-approved tool specifiers (experimental across harnesses; omit unless explicitly needed). |

### Strict Cross-Parser YAML Hygiene
Naive regex frontmatter parsers exist across lightweight runtimes and mobile apps. Always enforce:
1. Open on line 1 with `---` (no BOM, no leading blank lines) and close with `---`.
2. Never use tabs for indentation—spaces only.
3. Keep `description` single-line OR folded (`>-`) with **no unescaped `: `** inside unquoted values; wrap in double quotes if a colon or special YAML character (`#`, `[`, `{`, `*`, `&`) is needed.
4. Keep `metadata` values quoted strings (`version: "2.0.0"`).

---

## 3. Three-Level Progressive Disclosure Budgets

| Tier | What Loads | When Loaded | Budget Target |
|---|---|---|---|
| **Level 1 — Metadata** | `name` + `description` | Always in system prompt at startup | ~60–120 tokens per skill |
| **Level 2 — Core Body** | Full `SKILL.md` Markdown body | Only when triggered/activated | **<500 lines** (ideal: 120–280 lines; **<5,000 tokens** max; frequently loaded skills <250 words) |
| **Level 3 — Resources** | `references/`, `scripts/`, `assets/` | Selectively on demand per task | Unlimited on disk; scripts execute with only stdout/stderr entering context |

### Split Triggers
Move content out of `SKILL.md` into `references/` or `scripts/` whenever:
- `SKILL.md` approaches **300+ lines** or **3,000+ words**.
- A schema, API table, platform matrix, or checklist exceeds **40 lines**.
- A skill serves **multiple domains/platforms** (e.g., `references/aws.md`, `references/gcp.md`) so only the relevant slice loads.
- Agents repeat identical multi-step parsing, validation, or file transforms across runs → convert to a script in `scripts/`.

---

## 4. Degrees of Freedom Calibration

Match instruction rigidity to task fragility—like guiding an agent across an open field vs. a narrow bridge:

| Freedom Level | Form | When to Use | Example |
|---|---|---|---|
| **High Freedom** | Heuristics, principles, checklists | Multiple valid solutions; context determines best path | Architecture review, brainstorming, prose editing |
| **Medium Freedom** | Parameterized templates, pseudocode, preferred default + escape hatch | Preferred pattern exists; controlled customization needed | Scaffolding a skill, generating reports, writing API clients |
| **Low Freedom** | Exact deterministic script & fixed command sequence | Fragile, error-prone, or consistency-critical operations | Schema validation, APK signing, DB migrations, zip packaging |

---

## 5. File Links, References & Script Rules

1. **One-Level-Deep Links Only:** Every file in `references/`, `scripts/`, and `assets/` must be linked directly from `SKILL.md` using clean relative forward-slash paths (`references/evals-and-schemas.md`, `scripts/validate_skill.py`). Never chain `SKILL.md → a.md → b.md` (agents often partial-read nested chains).
2. **Forward Slashes Always:** Never use Windows backslashes (`scripts\tool.py`).
3. **Table of Contents for Long References:** Every `references/*.md` file over **100 lines** must open with a `## Contents` list so partial reads reveal the full map.
4. **Interpreter-Prefixed Execution:** Always invoke bundled scripts through their interpreter (`python3 scripts/validate_skill.py ...`, `bash scripts/run.sh`) rather than bare `./scripts/tool.py`—plugin packagers frequently strip executable (`+x`) bits.
5. **Clear Execution vs. Read Intent:** Explicitly distinguish `"Run python3 scripts/foo.py"` (execute without reading) from `"Read references/bar.md"` (load into context).
6. **Solve, Don't Punt:** Scripts must catch expected I/O, encoding, and parse errors with actionable diagnostic messages (`"Field 'description' missing in SKILL.md"`), justify every non-obvious constant in a comment (zero voodoo constants), and prefer Python 3 stdlib zero-dependency code so they run offline in `<100ms`.

---

## 6. MCP Tool & Dependency Conventions

- **Fully-Qualified MCP Names:** Always write `ServerName:tool_name` (e.g., `context7:query-docs`, `linear:list_issues`) so multi-server harnesses never fail with tool-not-found errors.
- **Explicit Package Dependencies:** Never assume third-party libraries (`PyYAML`, `jq`, `ripgrep`) are installed. Either use Python stdlib / POSIX tools or declare exact install/fallback steps in `compatibility` and `SKILL.md`.
- **Zero Time-Sensitive Branches:** Never write `"Before August 2026 use v1, after use v2"`. Document the current path cleanly and tuck deprecated paths under a collapsed `## Legacy Patterns` block if needed.

---

## 7. Cross-Runtime Discovery Paths

| Runtime / Agent | User-Global Skills Path | Workspace / Project Path | Native Packaging |
|---|---|---|---|
| **Google Antigravity** | `~/.gemini/skills/<name>/` & `~/.gemini/config/` | `.agents/skills/<name>/` (walks up to repo root) | Folder on disk |
| **Gemini CLI** | `~/.gemini/skills/<name>/` or `~/.agents/skills/<name>/` | `.agents/skills/<name>/` | Folder on disk |
| **Claude Code / Cowork** | `~/.claude/skills/<name>/` | `.claude/skills/<name>/` | Folder or `.skill` zip |
| **OpenAI Codex CLI** | `~/.agents/skills/<name>/` or `~/.codex/skills/<name>/` | `.agents/skills/<name>/` | Folder on disk |
| **Cursor** | `~/.cursor/skills/<name>/` | `.cursor/skills/<name>/` | Folder on disk |
| **DeepSeek / Qwen / Multi-Model LMM** | JSON Skill Pack / System Prompt | `lmm-json` export | 1-tap JSON / XML block |
