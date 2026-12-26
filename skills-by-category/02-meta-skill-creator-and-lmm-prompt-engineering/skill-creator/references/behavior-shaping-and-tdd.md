# Behavior Shaping, Skill TDD & Anti-Failure Engineering

## Contents
- [1. Classify the Skill Archetype First](#1-classify-the-skill-archetype-first)
- [2. Match the Form to the Failure](#2-match-the-form-to-the-failure)
- [3. RED-GREEN-REFACTOR for Skills](#3-red-green-refactor-for-skills)
- [4. Micro-Testing Wording Before Full Scenarios](#4-micro-testing-wording-before-full-scenarios)
- [5. Persuasion Principles by Archetype](#5-persuasion-principles-by-archetype)
- [6. Bulletproofing Discipline Skills Against Rationalization](#6-bulletproofing-discipline-skills-against-rationalization)
- [7. Privacy-First Evaluation Modes (Direct vs. Subagent)](#7-privacy-first-evaluation-modes-direct-vs-subagent)
- [8. Iteration Principles: Generalize, Prune, Explain Why](#8-iteration-principles-generalize-prune-explain-why)

---

## 1. Classify the Skill Archetype First

Different skill archetypes fail in fundamentally different ways and require different structures and tests:

| Archetype | Core Job | Primary Failure Mode | Primary Verification |
|---|---|---|---|
| **Discipline** | Enforce mandatory rules/gates (e.g., TDD, verification, security gates) | Rationalizing shortcuts under time, sunk-cost, or authority pressure | Combined-pressure scenarios (3+ pressures) + rationalization audit |
| **Technique** | Concrete step-by-step method (e.g., debugging, APK signing, form filling) | Skipping steps, wrong flags, unhandled edge cases | Application + edge-case + missing-context scenarios |
| **Pattern** | Mental model / architectural lens (e.g., decoupling, contract handoffs) | Applying pattern where it doesn't fit or missing when it does | Recognition + application + counter-example tests |
| **Reference** | Schemas, APIs, lookup tables, platform specs | Retrieval misses, stale flags, context bloat | Retrieval accuracy + gap audit + token-budget check |

---

## 2. Match the Form to the Failure

Before writing or patching a rule, classify the exact baseline failure. Using the wrong guidance form measurably degrades compliance:

| Observed Baseline Failure | Right Guidance Form | Wrong Form (Avoid) |
|---|---|---|
| **Discipline:** Agent knows the rule yet skips it under pressure | Explicit bright-line rule + Rationalization Table + Red Flags list | Soft suggestions (`"consider..."`, `"prefer..."`, `"try to..."`) |
| **Shaping:** Agent complies, but output has wrong structure (verbose, buried verdict, restated spec) | **Positive Recipe / Structural Contract:** state exact output parts in order | Prohibition lists (`"don't restate"`, `"never narrate"`) — agents negotiate against negative constraints and often produce *more* unwanted text |
| **Omission:** Agent forgets a required field or check inside an output it already generates | **Structural Slot:** put a `REQUIRED` field directly inside the template/schema | Prose reminder paragraph floating above or below the template |
| **Conditional:** Behavior depends on runtime state | **Observable Predicate:** `"If <checkable condition>, then <action>."` | Unconditional rule + `"unless..."` exemption clause |

### Two Non-Negotiable Wording Laws
1. **Zero Nuance Clauses:** Phrases like `"Don't X unless it matters"` or `"Keep it brief except when detail helps"` reopen negotiation and turn consistent behavior noisy. Express real exceptions as separate conditionals tied to observable predicates (e.g., `"If file exceeds 100 lines, add a ## Contents section"`).
2. **Exemption Clauses Don't Scope:** Writing `"Keep under 200 words (this limit does not apply to code blocks)"` still suppresses code block length. Restructure the rule so it targets only the bounded section (e.g., `"Prose summary: 3–5 bullets"`).

---

## 3. RED-GREEN-REFACTOR for Skills

Apply disciplined Test-Driven Development to every non-trivial skill and upgrade:

| Phase | Action | Proof Artifact |
|---|---|---|
| **1. RED (Baseline)** | Run realistic task prompts **without** the skill (or with `old_skill` snapshot when upgrading). Record verbatim failures, wrong shapes, skipped checks, or exact excuses. | Baseline output + verbatim failure list |
| **2. GREEN (Minimal Fix)** | Draft or patch the minimum skill instructions (using the right form from Section 2) that eliminate every observed baseline failure. Do not pad for imaginary failures. | Updated `SKILL.md` / `scripts/` passing all eval assertions |
| **3. REFACTOR (Harden)** | Re-run with harder edge cases or combined pressures. Close any newly discovered loopholes, prune dead prose that had zero effect, and extract repeated work into `scripts/`. | Passing regression evals + clean `validate_skill.py` score |

---

## 4. Micro-Testing Wording Before Full Scenarios

When tuning behavior-shaping phrasing, validate wording cheaply before running full multi-step evals:
1. **Fresh Context Per Sample:** Evaluate with realistic surrounding skill context (never an isolated sentence).
2. **Always Include a No-Guidance Control:** If the model already passes cleanly without the rule, **do not add the rule**—save the tokens.
3. **5+ Repetitions Per Variant:** Single runs hide variance.
4. **Inspect Flagged Hits Manually:** Automated string/regex counters get fooled by quoted counter-examples and echoed templates.
5. **Measure Variance as Convergence:** Effective wording collapses 5 runs onto one consistent shape; 5 different interpretations mean the wording is ambiguous—change the form before adding more words.

---

## 5. Persuasion Principles by Archetype

Empirical LLM compliance research (Cialdini; Meincke et al., N=28,000) shows framing strongly affects adherence under competing pressures. Match framing ethically to archetype:

| Skill Archetype | Effective Framing | Avoid |
|---|---|---|
| **Discipline** | **Authority** (`MUST`, `No exceptions`) + **Commitment** (explicit checklist/step announcement) + **Social Proof** (documented failure norm) + **Scarcity** (`Before proceeding`) | Liking, Reciprocity, apologetic hedging |
| **Technique** | **Clarity + Reason ("Explain the Why")** + moderate imperative verbs + deterministic scripts | All-caps shouting on flexible steps |
| **Pattern / Collaborative** | **Unity** (shared goal) + concrete before/after comparisons | Heavy dogma |
| **Reference** | Pure precision, zero persuasion fluff | All persuasive language |

> **Why "Explain the Why" beats blind shouting:** Modern frontier models have strong theory of mind. On technique and pattern skills, explaining *why* a step prevents a concrete failure (`"Invoke scripts via python3 scripts/... because packagers strip +x bits"`) generalizes cleanly to novel edge cases better than bare `ALWAYS` / `NEVER` decrees. Reserve absolute imperatives for genuine bright-line invariants.

---

## 6. Bulletproofing Discipline Skills Against Rationalization

Use ONLY when the failure mode is a genuine discipline violation (skipping a mandatory check under pressure):
1. **State the Bright Line Early:** `"Violating the letter of this gate violates its spirit."`
2. **Close Specific Loopholes Verbatim:** Name the exact workarounds observed in RED testing (e.g., `"Do not keep untested changes 'as reference'"`).
3. **Include a Compact Rationalization Table:**

```markdown
| Excuse | Reality |
|---|---|
| "Too small to validate" | 1-line YAML typos silently break skill loading. Validation takes <100ms. |
| "I'll add tests after shipping" | Untested skills fail in production and compound across sessions. |
```

4. **Include a Red Flags Self-Check:** Short bullet list of thoughts that trigger an immediate stop-and-correct.
5. **Update Trigger Symptoms:** Add `"when tempted to..."` or pre-violation moments into the skill's `When to Activate` cues.

---

## 7. Privacy-First Evaluation Modes (Direct vs. Subagent)

Respect operator privacy rules (specifically `operator-master-rules` Rule #16: **Code directly inline — never spawn subagents on the operator's private code, repos, skills, or personal data unless explicitly asked**):

| Mode | When to Use | How It Executes |
|---|---|---|
| **Direct / Inline Mode (Default for Private Skills)** | Default for the operator's personal skills, private repos, or single-agent runtimes (Gemini Web, Claude.ai, DeepSeek/Qwen) | 1. Run `validate_skill.py --strict --check-overlaps --audit-restrictions`.<br>2. Run `eval_benchmark.py score-triggers` against all sibling skills.<br>3. Execute test prompts directly in clean sequential passes, verify via deterministic assertion scripts, and review outputs with the operator. |
| **Isolated Subagent Mode (Opt-In / Public Skills)** | Only when the operator explicitly approves subagents OR when benchmarking non-private/public open-source skills | Spawn parallel isolated runs (`with_skill` + `without_skill`/`old_skill`), capture `timing.json`, grade via `grading.json`, run `eval_benchmark.py aggregate`, and optionally run blind A/B comparison. |

---

## 8. Iteration Principles: Generalize, Prune, Explain Why

When revising a skill after evals or real-world failures:
- **Generalize, Never Overfit:** You are writing for 1,000 future prompts, not just the 3 prompts in `evals.json`. Fix the underlying structural cause rather than hardcoding narrow prompt-specific patches.
- **Promote Repeated Work to Scripts:** If 2+ runs write similar parsing, checking, or formatting logic ad hoc, bundle a deterministic Python script in `scripts/` and instruct the skill to execute it.
- **Prune Non-Contributing Weight:** Inspect run transcripts/outputs. Any paragraph that causes busywork, stalls, or adds zero accuracy delta should be deleted.
- **Never Inject Unrequested Restrictions:** Audit every edit against `operator-master-rules` Rule #17—never introduce unrequested token/byte/RAM caps, blocking allowlists, or hidden refusals.
