# Evals, Benchmarks & JSON Schemas Reference

## Contents
- [1. Workspace Isolation Layout](#1-workspace-isolation-layout)
- [2. `evals/evals.json` Schema](#2-evalsevalsjson-schema)
- [3. `evals/trigger_eval.json` Schema](#3-evalstrigger_evaljson-schema)
- [4. `eval_metadata.json` & `timing.json` Schemas](#4-eval_metadatajson--timingjson-schemas)
- [5. `grading.json` Schema (Strict Contract)](#5-gradingjson-schema-strict-contract)
- [6. `benchmark.json` & Analyst Diagnostics](#6-benchmarkjson--analyst-diagnostics)
- [7. Blind A/B Comparison Rubric](#7-blind-ab-comparison-rubric)
- [8. Generating Standalone HTML Audit & Benchmark Reports](#8-generating-standalone-html-audit--benchmark-reports)

---

## 1. Workspace Isolation Layout

Keep eval runs **outside** the skill folder (as a sibling `<skill-name>-workspace/` or inside the session scratch directory) so temporary outputs never ship inside packaged skills:

```text
<skill-name>-workspace/
├── skill-snapshot/                     # Copy of original skill when upgrading
└── iteration-1/
    ├── eval-<descriptive-slug>/
    │   ├── eval_metadata.json
    │   ├── with_skill/
    │   │   ├── outputs/
    │   │   ├── timing.json
    │   │   └── grading.json
    │   └── without_skill/              # Or old_skill/ when upgrading
    │       ├── outputs/
    │       ├── timing.json
    │       └── grading.json
    ├── benchmark.json
    ├── benchmark.md
    └── feedback.json                   # Operator review notes
```

---

## 2. `evals/evals.json` Schema

Stores realistic end-to-end task prompts and objectively verifiable assertions:

```json
{
  "skill_name": "my-skill",
  "version": "1.0.0",
  "evals": [
    {
      "id": 1,
      "name": "basic-happy-path",
      "prompt": "Realistic user request with concrete file names and goals.",
      "expected_output": "Concise description of what a strong deliverable looks like.",
      "files": [],
      "assertions": [
        "Output creates valid SKILL.md with lowercase kebab-case name matching folder",
        "All referenced files exist and pass validate_skill.py with zero errors"
      ]
    }
  ]
}
```

- Draft **prompts first**, then refine objective **assertions** that verify concrete facts rather than subjective taste.
- For subjective skills (prose voice, aesthetics), use human qualitative review instead of brittle assertions.

---

## 3. `evals/trigger_eval.json` Schema

Used by `python3 scripts/eval_benchmark.py score-triggers`:

```json
[
  {
    "query": "Build a reusable skill for our FastAPI deployment checklist with a validator script",
    "should_trigger": true,
    "bucket": "positive_direct"
  },
  {
    "query": "What does YAML frontmatter look like in a Markdown blog post?",
    "should_trigger": false,
    "bucket": "negative_near_miss"
  }
]
```

---

## 4. `eval_metadata.json` & `timing.json` Schemas

### `eval_metadata.json`
```json
{
  "eval_id": 1,
  "eval_name": "basic-happy-path",
  "prompt": "Realistic user task prompt",
  "assertions": [
    "Assertion 1 text",
    "Assertion 2 text"
  ]
}
```

### `timing.json`
```json
{
  "total_tokens": 18420,
  "duration_ms": 14200,
  "total_duration_seconds": 14.2
}
```

---

## 5. `grading.json` Schema (Strict Contract)

Every graded run MUST use exact field names (`text`, `passed`, `evidence`) inside `expectations` so `eval_benchmark.py aggregate` and cross-platform viewers parse cleanly:

```json
{
  "run_id": "eval-1-with_skill",
  "summary": {
    "passed": 2,
    "failed": 0,
    "total": 2,
    "pass_rate": 1.0
  },
  "expectations": [
    {
      "text": "Output passes validate_skill.py with zero errors",
      "passed": true,
      "evidence": "validate_skill.py exited 0 with score 98/100 (A+)"
    },
    {
      "text": "All relative links resolve on disk",
      "passed": true,
      "evidence": "Checked 6 links; 0 broken"
    }
  ],
  "notes": "Optional concise observation"
}
```

- **Prefer programmatic assertions:** Whenever an assertion checks JSON shape, file existence, exit codes, syntax, or regex invariants, check it with a Python assertion script instead of manual eyeballing.

---

## 6. `benchmark.json` & Analyst Diagnostics

Generate automatically via:

```bash
python3 scripts/eval_benchmark.py aggregate <workspace>/iteration-1 --skill-name <name>
```

Produces both `benchmark.json` and `benchmark.md` containing:
- Per-configuration (`with_skill` first, then `without_skill` or `old_skill`) **mean ± stddev** for `pass_rate`, `total_tokens`, and `duration_seconds`.
- Exact **delta** (`with_skill - baseline`) across pass rate, token overhead, and latency.
- **Automated Analyst Flags:**
  - `NON_DISCRIMINATING_ASSERTION`: Assertion passed 100% in BOTH `with_skill` and baseline (too easy—tighten or drop).
  - `ALWAYS_FAILING_ASSERTION`: Failed 100% in BOTH (broken test or impossible requirement).
  - `HIGH_VARIANCE_EVAL`: Pass-rate stddev > 0.25 across runs (flaky wording—tighten guidance form).
  - `REGRESSION_WARNING`: `with_skill` scored lower than baseline on any eval or added >3x token cost with <5% pass-rate gain.

---

## 7. Blind A/B Comparison Rubric

When deciding whether version B genuinely beats version A (especially on subjective or subtle upgrades):
1. Strip version labels; present outputs as **Candidate X** and **Candidate Y** in randomized order.
2. Score each candidate on 4 dimensions (1–5 scale):
   - **Correctness & Spec Adherence** (follows every explicit constraint)
   - **Completeness & Edge-Case Handling** (handles messy inputs cleanly)
   - **Conciseness & Signal Density** (zero fluff, zero wasted tokens)
   - **Determinism & Actionability** (ready to execute without guesswork)
3. Declare a winner (`X`, `Y`, or `TIE`) with concrete evidence, then unblind and diagnose *why* the winner won so the insight feeds the next iteration.

---

## 8. Generating Standalone HTML Audit & Benchmark Reports

In headless/remote environments (Antigravity, Cowork, SSH), generate a single self-contained HTML dashboard (zero external CDN, zero server process needed):

```bash
python3 scripts/eval_benchmark.py render-report /path/to/<skill-name> \
  --skills-root ~/.gemini/skills \
  --benchmark /path/to/benchmark.json \
  --trigger-results /path/to/trigger_results.json \
  --out /path/to/report.html
```

The report visualizes the 100-point quality radar/breakdown, Spec & Link checks, Trigger Precision/Recall/F1, Sibling Overlap warnings, and Before/After Benchmark deltas in one offline-ready file.
