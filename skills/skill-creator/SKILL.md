---
name: skill-creator
description: Designs, scaffolds, validates, audits, benchmarks, optimizes, and exports portable cross-AI Agent Skills (SKILL.md, references, scripts, evals, and agentskills.io packages). Use whenever creating or scaffolding a reusable skill, turning a workflow into a skill, upgrading or auditing existing skills, fixing skill undertriggering or sibling collisions, benchmarking skill versions, or packaging .skill archives and Multi-Model LMM JSON skill packs. Do not use for toggling active skills, general app coding, database benchmarks, roleplay, or casual chat.
license: MIT
compatibility: Zero external dependencies; requires Python 3.10+ for bundled validation, scaffolding, eval, and export scripts.
metadata:
  archetype: "meta-engineering"
  version: "2.0.0"
  spec: "agentskills.io/1.0"
  targets: "antigravity,gemini-cli,claude-code,codex,cursor,deepseek,qwen,lmm-lmm"
---
# Skill Creator — Precision Cross-AI Meta-Skill Engine

Engineer lean, high-signal, empirically verified, conflict-free Agent Skills compliant with `agentskills.io` and portable across **Google Antigravity / Gemini**, **Gemini CLI**, **Claude Code**, **Codex CLI**, **Cursor**, **DeepSeek**, **Qwen**, and **Multi-Model LMM Apps**.

---

## 1. Mode Selection (Jump Straight to the Active Lane)

| User Intent | Mode | Primary Scripts & References |
|---|---|---|
| Build a skill from scratch or capture a workflow | **Create** | `python3 scripts/scaffold_skill.py` → `validate_skill.py` → `references/architecture-and-spec.md` |
| Improve, split, or fix an existing skill | **Upgrade** | Snapshot first → surgical edit → `validate_skill.py --strict` → `eval_benchmark.py render-report --baseline-dir` |
| Inspect quality, links, bloat, or collisions | **Audit** | `python3 scripts/validate_skill.py <dir> --check-overlaps --audit-restrictions` |
| Measure pass rate, tokens, and regressions | **Eval & Benchmark** | `python3 scripts/eval_benchmark.py init-evals / aggregate / render-report` → `references/evals-and-schemas.md` |
| Fix missed triggers or sibling collisions | **Optimize Triggers** | `python3 scripts/eval_benchmark.py score-triggers` → `references/trigger-and-sdo-playbook.md` |
| Ship to Claude Code, DeepSeek, Qwen, or Multi-Model LMM | **Export & Package** | `python3 scripts/export_skill.py` → `references/cross-ai-export-guide.md` |

---

## 2. Core Engineering Laws

1. **Three-Level Progressive Disclosure:**
   - **Level 1 (Metadata):** `name` + `description` always in startup prompt (~60–120 tokens).
   - **Level 2 (`SKILL.md` Body):** Keep crisp under **500 lines / 5,000 tokens** (ideal: 120–260 lines). Move bulky specs, schemas, and platform matrices into 1-level-deep `references/*.md` (each >100 lines MUST start with `## Contents`).
   - **Level 3 (`scripts/`, `references/`, `assets/`):** Loaded on demand; executable scripts run without reading their source into context.
2. **Match the Form to the Failure** (read `references/behavior-shaping-and-tdd.md` for full TDD & persuasion protocols):
   - **Discipline failure** (skips mandatory gate under pressure) → Bright-line rule + Rationalization Table + Red Flags.
   - **Shaping failure** (wrong output structure) → Positive Recipe / exact ordered Output Contract (never negative prohibition lists, which measurably backfire).
   - **Omission failure** (drops required fields) → Required slot directly inside the template/schema.
   - **Conditional behavior** → Observable predicate (`"If file > 100 lines, add ## Contents"`). Zero nuance clauses (`"unless it matters"`) and zero scoping exemptions (`"doesn't apply to code blocks"`).
3. **Calibrate Degrees of Freedom:** High freedom (heuristics) for open design; Medium freedom (templates + defaults) for structured generation; Low freedom (deterministic `scripts/` via `python3 scripts/...`) for fragile validation, signing, or packaging.
4. **SDO Trigger Discipline:** Write `description` in third person with concrete capabilities, realistic trigger cues/synonyms, and an explicit `"Do not use for..."` boundary. Never summarize internal workflow steps in `description`—agents follow summaries and skip reading `SKILL.md`.
5. **Ecosystem & Operator Invariants:**
   - **Single Source of Truth:** Reference `operator-master-rules` and `app-development-rules` by plain name; never duplicate their rules or use `@path/SKILL.md` force-loading.
   - **Privacy-First Direct Mode:** Default to direct local auditing, trigger scoring, and inline verification (no subagents on private skills/code unless explicitly requested per `operator-master-rules` Rule #16).
   - **Fast `<100ms` Direct Disk Access:** Read/write `~/.gemini/skills/` directly when remote skill RPCs lag; never push unfinished skills to GitHub.
   - **Zero Unrequested Restrictions:** Never inject artificial byte/RAM/token caps, blocking allowlists, or hidden refusals (`operator-master-rules` Rule #17).

---

## 3. End-to-End Execution Protocol

### Step 1 — Scope, Archetype & Overlap Preflight
1. Classify the skill archetype: **Technique** (how-to), **Discipline** (mandatory gate), **Pattern** (mental model), or **Reference** (specs/APIs).
2. Scan installed skills (`ls ~/.gemini/skills` or workspace `.agents/skills`) and run:
   ```bash
   python3 scripts/validate_skill.py ~/.gemini/skills --check-overlaps
   ```
   Upgrade an existing skill surgically instead of creating a colliding duplicate.

### Step 2 — Capture Baseline (RED Phase)
- **New skill:** Identify 2–3 real tasks that fail or drift without the skill (capture concrete failure shapes).
- **Existing skill upgrade:** Preserve exact folder/`name` identity and snapshot the original folder to a scratch/workspace directory (`cp -r <skill> <workspace>/skill-snapshot/`) for before/after proof.

### Step 3 — Scaffold & Author
1. For new skills, generate clean spec-compliant structure deterministically:
   ```bash
   python3 scripts/scaffold_skill.py <skill-name> \
     --target-dir ~/.gemini/skills \
     --archetype technique \
     --description "Concrete capability. Use when <triggers>. Do not use for <near-misses>." \
     --with-scripts --with-references --with-evals
   ```
2. Author crisp instructions explaining **why** fragile constraints exist so models generalize cleanly to unseen prompts.
3. Promote any repeated parsing, validation, or transformation into a zero-dependency Python 3 script under `scripts/` (explicit error handling, justified constants, invoked as `python3 scripts/<name>.py`).

### Step 4 — Validate, Audit & Self-Test (GREEN Phase)
Run strict verification after every edit:
```bash
python3 scripts/validate_skill.py /path/to/<skill-name> --strict --audit-restrictions
python3 scripts/validate_skill.py ~/.gemini/skills --check-overlaps
```
Fix every error, broken link, YAML colon warning, missing TOC, and syntax issue before proceeding.

### Step 5 — Trigger Eval, Benchmark & Dashboard (REFACTOR Phase)
1. Author realistic `evals/trigger_eval.json` (positive direct, casual/indirect edge, competitive wins, and hard near-miss negatives) and score against the full skills library:
   ```bash
   python3 scripts/eval_benchmark.py score-triggers /path/to/<skill-name> \
     --eval-set /path/to/<skill-name>/evals/trigger_eval.json \
     --skills-root ~/.gemini/skills
   ```
2. When running task benchmarks (`with_skill` vs `without_skill`/`old_skill`), aggregate metrics and inspect analyst flags:
   ```bash
   python3 scripts/eval_benchmark.py aggregate <workspace>/iteration-1 --skill-name <skill-name>
   ```
3. Render a standalone offline HTML Audit & Benchmark Dashboard for rapid visual review:
   ```bash
   python3 scripts/eval_benchmark.py render-report /path/to/<skill-name> \
     --skills-root ~/.gemini/skills \
     --out /tmp/<skill-name>-audit.html
   ```

### Step 6 — Multi-AI Export & Self-Learning Feedback
Export validated skills to any target runtime:
```bash
python3 scripts/export_skill.py /path/to/<skill-name> --format skill-archive --out /tmp/<skill-name>.skill
python3 scripts/export_skill.py /path/to/<skill-name> --format lmm-json --out /tmp/<skill-name>.json
python3 scripts/export_skill.py /path/to/<skill-name> --format system-prompt --include-references
python3 scripts/export_skill.py /path/to/<skill-name> --format router-line
```
Whenever a real runtime failure occurs, log **Problem → Root Cause → Permanent Fix** in `learning-capabilities` AND fold the permanent fix + regression test back into the owning skill.

---

## 4. Mandatory Verification Gate (Before Reporting Done)

Do NOT declare a skill finished until all checks pass with printed evidence:
- [ ] `python3 scripts/validate_skill.py <skill-dir> --strict --audit-restrictions` exits `0` with **0 errors**, **0 warnings**, and score **>= 90/100 (A / A+)**.
- [ ] Every relative link in `SKILL.md` resolves on disk, stays 1 level deep, and uses forward slashes.
- [ ] Every bundled `.py` script passes syntax checks and real execution tests (`python3 scripts/self_test.py` for `skill-creator` itself).
- [ ] Trigger eval achieves clean separation on positive + near-miss negative queries with zero unintended sibling collisions.

---

## 5. Common Mistakes & Instant Fixes

| Mistake | Permanent Fix |
|---|---|
| Monolithic 500+ line `SKILL.md` burning context | Split domain/schema tables into 1-level-deep `references/*.md` with `## Contents`. |
| Summarizing steps inside YAML `description` | Keep `description` strictly to scope, triggers, and `"Do not use for..."` boundaries. |
| Using bare `./scripts/tool.py` or Windows `\` paths | Always write `python3 scripts/tool.py` with forward slashes. |
| Adding `"don't..."` lists for formatting problems | Replace prohibitions with an explicit positive Output Contract / template. |
| Creating a duplicate sibling skill (`foo-v2`) | Preserve original folder/`name` and upgrade surgically after snapshotting. |
| Shipping untested skills or hardcoding secrets | Run `validate_skill.py --strict` + trigger/task evals before completion. |

---

## 6. Bundled Scripts (Execute via `python3`, Do Not Load Into Context)

- [`scripts/validate_skill.py`](scripts/validate_skill.py) — Spec compliance, YAML hygiene, relative link/depth/TOC checks, Python AST syntax, secret scan, restriction audit, overlap matrix, and 100-point quality scorecard.
- [`scripts/scaffold_skill.py`](scripts/scaffold_skill.py) — Deterministic generator for `technique`, `discipline`, `pattern`, and `reference` archetypes with instant preflight validation.
- [`scripts/eval_benchmark.py`](scripts/eval_benchmark.py) — `init-evals`, `score-triggers` (BM25 + sibling collision competition), `aggregate` (`benchmark.json` + `benchmark.md` + analyst flags), and `render-report` (offline HTML dashboard).
- [`scripts/export_skill.py`](scripts/export_skill.py) — Multi-AI packager for `.skill` zip archives, Multi-Model LMM JSON packs, XML `<skill>` system prompts, and `<150`-token router lines.
- [`scripts/self_test.py`](scripts/self_test.py) — Zero-dependency `unittest` regression suite verifying all 4 scripts and `skill-creator` itself.

---

## 7. On-Demand References, Templates & Evals (Load Only When Needed)

- [`references/architecture-and-spec.md`](references/architecture-and-spec.md) — Read when designing directory structure, frontmatter fields, progressive-disclosure budgets, MCP tool names, or cross-runtime install paths.
- [`references/behavior-shaping-and-tdd.md`](references/behavior-shaping-and-tdd.md) — Read when applying Match-the-Form-to-the-Failure, Skill TDD (RED-GREEN-REFACTOR), wording micro-tests, persuasion framing, or privacy-first eval modes.
- [`references/trigger-and-sdo-playbook.md`](references/trigger-and-sdo-playbook.md) — Read when engineering or optimizing `description` fields, building 20-query trigger eval sets, or resolving sibling collisions.
- [`references/evals-and-schemas.md`](references/evals-and-schemas.md) — Read when authoring `evals.json`, `grading.json`, `timing.json`, `benchmark.json`, blind A/B comparisons, or HTML reports.
- [`references/cross-ai-export-guide.md`](references/cross-ai-export-guide.md) — Read when packaging for Claude Code, DeepSeek, Qwen, Multi-Model LMM, Cursor, or executing surgical upgrades and self-learning loops.
- Starter templates & schemas: [`assets/technique-template.md`](assets/technique-template.md), [`assets/discipline-template.md`](assets/discipline-template.md), [`assets/pattern-template.md`](assets/pattern-template.md), [`assets/reference-template.md`](assets/reference-template.md), [`assets/evals-schema.json`](assets/evals-schema.json).
- Regression eval suites: [`evals/evals.json`](evals/evals.json) and [`evals/trigger_eval.json`](evals/trigger_eval.json).
