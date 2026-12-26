# Trigger Design & Skill Discovery Optimization (SDO) Playbook

## Contents
- [1. Why `description` Is the Single Highest-Leverage Field](#1-why-description-is-the-single-highest-leverage-field)
- [2. The Two-Sided Trigger Trap (Undertriggering vs. Workflow Leakage)](#2-the-two-sided-trigger-trap-undertriggering-vs-workflow-leakage)
- [3. Precision Formula for `description`](#3-precision-formula-for-description)
- [4. Designing High-Signal 20-Query Trigger Eval Sets](#4-designing-high-signal-20-query-trigger-eval-sets)
- [5. Deterministic Trigger Scoring & Collision Resolution](#5-deterministic-trigger-scoring--collision-resolution)
- [6. Train/Test Split Description Optimization Loop](#6-traintest-split-description-optimization-loop)
- [7. Aligning With Multi-Mode Routers & Shortcut Tags](#7-aligning-with-multi-mode-routers--shortcut-tags)

---

## 1. Why `description` Is the Single Highest-Leverage Field

At conversation startup, an agent sees **only** each skill's `name` and `description`—never the body. A brilliant `SKILL.md` with a weak `description` fails silently in two ways:
- **False Negative (Undertriggering):** The model ignores the skill when it would have prevented errors or saved time.
- **False Positive (Overtriggering / Bleed):** The skill fires during unrelated tasks, polluting context and overriding the right lane.

---

## 2. The Two-Sided Trigger Trap (Undertriggering vs. Workflow Leakage)

Every skill author must balance two empirically proven phenomena:

### Trap A: Undertriggering (Too Passive or Vague)
Modern agents skip skills when tasks look "probably doable without help" or when user wording uses casual synonyms instead of technical jargon.
- **Bad:** `Helps with spreadsheets.`
- **Fix:** Name concrete user intents, artifact types, symptoms, and casual phrasings (`".xlsx, CSV, pivot tables, revenue/margin formulas, or spreadsheet cleanup"`). Be slightly assertive on genuine trigger cues (`"Use whenever..."`).

### Trap B: Workflow Summary Leakage (Causes Agents to Skip Reading `SKILL.md`)
Testing in `superpowers:writing-skills` demonstrated that when a `description` summarizes the skill's internal step-by-step procedure, agents often follow the 1-line summary directly and **skip loading `SKILL.md`**, missing critical gates, edge cases, and scripts!
- **Bad (Leaks Workflow):** `Use for TDD — write a failing test first, watch it fail, write minimal code, then refactor.`
- **Good (Triggers & Capabilities Only):** `Enforces test-driven development discipline for production code. Use when implementing any feature, bugfix, or refactor before writing implementation code; do not use for throwaway spikes or pure documentation.`

---

## 3. Precision Formula for `description`

Follow this 4-slot contract (third-person, single-line safe YAML, **150–480 chars ideal, <=1024 max**):

```text
[Concrete capability / domain scope]. Use when [specific intents, artifacts, error symptoms, or casual user cues]. Do not use for [1–2 adjacent near-miss boundaries].
```

### Checklist for Every `description`
- **Third-person voice:** `"Validates and packages..."` (never `"I can help you..."` or `"You can use..."`).
- **Symptom & synonym richness:** Include both domain terms and real-world phrasing (e.g., `"flaky/timing/race condition"`, `"slow/freezing/lagging"`, `"export/package/bundle"`).
- **Zero workflow steps:** Describe *what* problem it solves and *when* to load it—never *how* its internal steps execute.
- **Explicit negative boundary:** Name the closest sibling domain it must NOT steal (e.g., `"Do not use for one-off prompt edits or casual chat"`).
- **Zero unquoted colons:** Replace `: ` with `—` or parentheses, or wrap the entire value in double quotes.

---

## 4. Designing High-Signal 20-Query Trigger Eval Sets

Save trigger tests in `evals/trigger_eval.json` as a JSON array of `{"query": "...", "should_trigger": true|false, "bucket": "..."}`.

| Bucket | Count | Design Standard |
|---|---|---|
| **Positive — Direct** | 3–4 | Realistic multi-step tasks matching the skill's core purpose with concrete file names, paths, or constraints. |
| **Positive — Casual / Indirect / Typos** | 3–4 | Messy, voice-dictated, lowercase, or indirect user phrasing that never mentions the skill name yet clearly needs it. |
| **Positive — Competitive Win** | 2 | Prompts that touch an adjacent skill's keywords where *this* skill is the true primary owner. |
| **Negative — Hard Near-Misses** | 8–10 | Prompts that **share vocabulary/keywords** with the skill yet require a different tool, simple one-liner, or sibling skill. |

### Bad vs. Good Queries
- **Too trivial (useless):** Positive: `"Run skill-creator"` | Negative: `"Write a poem about cats"`
- **High-signal (realistic):**
  - Positive (indirect/voice): `"hey gemini can u turn the android signing workflow we just debugged into a reusable skill with a validator script so deepseek and qwen can use it too"`
  - Negative (hard near-miss): `"Can you fix the typo in line 14 of my README.md and explain what YAML frontmatter means?"` (mentions YAML frontmatter, yet is a simple edit + question—NOT skill creation!)

---

## 5. Deterministic Trigger Scoring & Collision Resolution

Run the bundled local scorer in `<50ms` (zero API cost, zero subagents):

```bash
python3 scripts/eval_benchmark.py score-triggers /path/to/<skill-name> \
  --eval-set /path/to/<skill-name>/evals/trigger_eval.json \
  --skills-root ~/.gemini/skills
```

### What It Measures
1. **Precision, Recall, F1 & Accuracy** on all positive vs. near-miss negative queries.
2. **Sibling Collision Detection:** Shows if another installed skill in `--skills-root` outscores your skill on a positive query (indicating duplicate scope or weak distinguishing cues).
3. **Lexical Overlap Matrix (`validate_skill.py --check-overlaps`):** Flags pairs of skills whose descriptions share excessive keyword overlap so you can either merge them or sharpen their boundary clauses.

---

## 6. Train/Test Split Description Optimization Loop

When iterating on a skill's `description` to boost triggering accuracy:
1. Split the 20-query eval set **60% train (12 queries) / 40% held-out test (8 queries)** stratified across positive and negative buckets.
2. Measure baseline scores on both splits.
3. Inspect ONLY train-set misses (false negatives & false positives). Revise the description by adding general intent cues or clarifying negative boundaries—never stuff exact query strings from train into the description.
4. Re-score on BOTH train and held-out test.
5. Select the winning description strictly by **held-out test F1/accuracy** (prevents overfitting).
6. Cap at **3–5 iterations**; if a collision persists with a sibling skill, inspect and sharpen the sibling's boundary instead of bloating one description.

---

## 7. Aligning With Multi-Mode Routers & Shortcut Tags

When creating skills inside an ecosystem with `human-mode-skill-router`:
- Check `human-mode-skill-router/SKILL.md` so new skills sit cleanly in a lane (Dev, Research, RP, Web Errands, Meta/Tooling) without hijacking Chill Chat or Roleplay turns.
- If a skill introduces shortcut tags (e.g., `!skill-audit`), ensure they do not collide with existing tags (`!ask`, `!do`, `!go`, `!chill`, `!rp`, `!lore`, `!research`, `!app`, `!code`, `!3d`, `!art`, `!options`, `!capture`, `!save`, `!split`).
- Respect smart intent detection (`operator-master-rules` Rules #4 & #14): questions *about* a domain trigger explanation mode, while build/update/audit requests trigger full execution.
