# Universal AI Prompting & Meta-Skills Mastery Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: meta-context-and-memory -->

---
name: meta-context-and-memory
description: Context-window hygiene, KV/prompt-cache optimization, rolling state compression, compact project memory files, and zero-loss session handoffs across long AI conversations. Use when long chats degrade in accuracy, drift off-topic, slow down, or need seamless transfer between sessions or different AI models.
---

# Context Engineering, Memory Hygiene & Cache Efficiency

Even 1M-token models lose sharpness when flooded with stale chatter, contradictory drafts, and unpruned logs ("context rot" and "lost-in-the-middle" decay). Engineer your context window deliberately for speed, recall, and precision.

## 1. The Static-Top / Dynamic-Bottom Cache Layout

- **Top (Immutable Prefix)**: Core system prompt, stable persona/rules, unchanging schemas. Keeping this prefix byte-identical maximizes **KV / Prompt Cache hits (`80–95%`)**, cutting latency and API cost dramatically.
- **Middle (Reference Context)**: Loaded docs, code files, or triggered Lorebook/knowledge snippets relevant *only* to the active task.
- **Bottom (Hot Attention Zone)**: Current compact State Snapshot (`<300` tokens), active task goal, and latest user turn.

## 2. The 600-Token Persistent Memory Rule

Benchmark studies across coding and creative agents consistently show that a **crisp `400–650`-token curated memory file** (`PROJECT_NOTES.md`, `STATE_LEDGER.md`, or `DECISIONS.md`) beats huge 15,000-token unstructured transcripts:
- Keep **only** enduring invariants, active constraints, confirmed decisions, current state, and known pitfalls.
- Prune superseded drafts and resolved dead-ends aggressively!

## 3. When to Compact & Start a Fresh Session

Trigger a clean **Handoff Packet** and open a fresh chat whenever:
1. You switch to an unrelated feature, chapter, or research topic.
2. The AI made 2+ wrong turns in the current thread (failed attempts stay in context and bias future tokens!).
3. Responses start growing repetitive, forgetting early constraints, or slowing down.

### Universal 5-Section Session Handoff Packet
1. **Objective & Scope** (2 lines)
2. **Confirmed Ground Truth / Decisions Made** (bullets)
3. **Current Exact State** (files modified / scene state / verified findings)
4. **Open Constraints & Known Pitfalls** (what NOT to break)
5. **Immediate Next Step** (exact starting action)

Consult `references/context-budgeting-guide.md` for token sizing heuristics and compaction prompts.

### Reference: `meta-context-and-memory/references/context-budgeting-guide.md`

# Context Budgeting & Session Compaction Guide

## 1. Fast Token Estimation Rules
- **English prose**: `~4 characters ≈ 1 token` (`~750 words ≈ 1,000 tokens`).
- **Source code / JSON**: `~3.2–3.5 characters ≈ 1 token` (denser punctuation/indent tokens).
- **Healthy Working Budget**: Even if a model advertises `200k–1M` tokens, keeping active task context under `20–40%` of capacity preserves sharpest reasoning and lowest hallucination rates!

## 2. Copy-Paste Session Handoff Compaction Prompt
```text
Compress our progress into a compact Session Handoff Packet (<500 words) so a fresh AI session can continue seamlessly with zero lost context:
1. Goal & Definition of Done
2. Confirmed Facts / Decisions Locked In
3. Exact Current State (files, versions, or story position)
4. Hard Constraints & Pitfalls Discovered
5. Immediate Next Step
Omit failed dead-ends and conversational filler.
```

---

<!-- SKILL: meta-hallucination-and-bias-defense -->

---
name: meta-hallucination-and-bias-defense
description: Eliminating AI hallucinations, sycophancy, confirmation bias, fabricated citations, and false confidence across every LLM family. Use when accuracy, objective pushback, verifiable facts, and calibrated uncertainty are mission-critical.
---

# Hallucination Defense, Epistemic Calibration & Anti-Sycophancy

Every LLM is trained to produce fluent, helpful-sounding answers—which means unguarded models will **guess confidently, agree with flawed premises, and invent plausible citations** rather than admit uncertainty. Enforce hard epistemic hygiene on every important task.

## 1. The 4-Level Confidence Protocol

Never flatten verified facts and educated guesses into the same authoritative voice:
- **Verified**: Directly observed in retrieved files, tool output, primary docs, or deterministic computation.
- **High-Confidence Inference**: Logical deduction from verified facts (state the premise explicitly).
- **Unverified / Recall-Only**: Drawn from training memory without live verification (flag cutoff/volatility!).
- **Unknown**: Missing data—say *"I cannot verify this without checking X"* and state the fastest way to verify.

## 2. Defeating Sycophancy & Flawed Premises

- **Test the Premise Before Executing**: If the user asks *"How do I make X work with Y?"* and X fundamentally breaks Y (or a far simpler native approach exists), say so immediately in the first 2 lines before offering options.
- **Zero Throat-Clearing Flattery**: Skip *"Great question!" / "What a brilliant idea!"*—replace with immediate, objective analysis.
- **Steel-Man the Counter-Argument**: On strategic, architectural, or creative choices, briefly surface the strongest objection or risk before locking in a path.

## 3. Zero-Fabrication Invariants

- Never invent URLs, DOIs, GitHub issue numbers, API flags, CLI commands, benchmark percentages, or book quotes.
- If a number or API signature matters, verify it via documentation, code execution, or web search—or label it explicitly as an illustrative estimate.

Consult `references/anti-hallucination-checklist.md` for copy-paste verification gates.

### Reference: `meta-hallucination-and-bias-defense/references/anti-hallucination-checklist.md`

# Anti-Hallucination & Epistemic Verification Gate

Run this 5-point gate before finalizing any high-stakes AI output:

1. **Citation Reality Check**: Was every URL, paper, file path, or version number actually read/verified in this session?
2. **Premise Audit**: Did I blindly accept an unstated false assumption in the prompt?
3. **Math / Code Determinism**: Were calculations, counts, and code verified by running code/tools rather than mental approximation?
4. **Uncertainty Labeling**: Are volatile facts (prices, versions, laws, dates) time-stamped and unverified assumptions clearly marked?
5. **No Sycophancy Check**: Would I give the exact same verdict if a stranger asked me to review this critically?

---

<!-- SKILL: meta-multi-model-routing -->

---
name: meta-multi-model-routing
description: Multi-model AI routing strategy and cross-agent orchestration across Gemini, Claude, ChatGPT/GPT, DeepSeek, Grok, Perplexity, and local open-weight models. Covers selecting the right model per task, Draft-then-Critic workflows, zero-context peer review, and cost-speed-quality optimization. Use when deciding which AI to use or orchestrating multiple models together.
---

# Multi-Model Routing & Orchestration Mastery

No single AI model wins every task at every budget. Treat AI models like a specialist studio team—route each job to the model whose strengths fit best, and pair models as **Builder + Independent Critic** for near-zero blind spots.

## 1. Task-to-Model Routing Matrix

| Task Type | Strongest Natural Fits | Why |
| :--- | :--- | :--- |
| **Massive Context Ingestion (Whole Repos, PDFs, Multimodal Video/Audio/UI)** | **Gemini Pro / Flash** | Huge native context window, strong multimodal understanding, fast Google Search grounding. |
| **Complex Coding Refactors, Literary Prose, Nuanced Roleplay & Critiques** | **Claude Sonnet / Opus** | Precision multi-file reasoning, natural non-robotic voice, crisp instruction adherence. |
| **Structured Specs, Algorithms, Fast Web Research & Generalist Utility** | **ChatGPT / GPT Series** | Balanced reasoning, strong tool/code execution, crisp tables and structured plans. |
| **High-Volume Reasoning, Math, Bold Creative Friction & Low-Cost Iteration** | **DeepSeek (V3/V4/R1)** | Exceptional cost-to-intelligence ratio, strong algorithmic rigor, low sugar-coating. |
| **Fast Grounded Web Citation Sweeps** | **Perplexity / Gemini Search** | Rapid multi-source retrieval with inline source URLs. |
| **100% Private / Offline / Uncapped Local Workflows** | **Local Qwen / Llama / Mistral / DeepSeek-Coder / GLM** | Zero cloud data transfer, zero per-token API cost, custom sampler control. |

## 2. The "Zero-Context Critic" Pattern (Eliminate Shared Blind Spots)

When you and one AI model iterate for 30+ turns, you both develop **tunnel vision**:
1. Let **Model A (Builder)** draft the architecture, code diff, story chapter, or research brief.
2. Paste ONLY the artifact + success criteria (no long chat history!) into a fresh **Model B (Zero-Context Critic)** with:
   > *"Review this cold as an independent expert. List the top 5 hidden flaws, edge cases, logical gaps, or simpler alternatives—no compliments."*
3. Feed only verified valid critiques back to Model A for surgical refinement.

## 3. Tiered Cost & Latency Routing (Fast Draft → Frontier Judge)

- Use **fast/cheap models** for mechanical formatting, boilerplate, initial outlines, and parallel scanning.
- Escalate to **frontier reasoning models** for architecture decisions, subtle bugs, security reviews, and final polish.

Consult `references/multi-model-workflows.md` for ready-to-use multi-model handoff recipes.

### Reference: `meta-multi-model-routing/references/multi-model-workflows.md`

# Multi-Model Orchestration Workflows Reference

## 1. Ready-to-Use 2-Model Pipelines

- **Full-Stack Feature Pipeline**: Gemini (ingest entire repo + spec) → Claude (surgical multi-file implementation + tests) → Fresh GPT/DeepSeek (cold diff security & edge-case audit).
- **Game Asset Pipeline**: Research Skill (visual/lore references) → `3D Skills` + Image Gen (orthographic concept turnaround) → `3D Modeling` (curve mesh + PBR textures + Three.js viewer) → `Game Dev Shaders` (engine integration).
- **Epic Worldbuilding → Roleplay Pipeline**: Build Lorebook & Factions with Claude/Gemini → Validate with `world_bible_validator.py` → Play live campaign in your preferred RP model using `[OOC: SAVE]` to switch models anytime without memory loss.

## 2. Universal Cold-Critic Prompt
```text
You are a cold, independent principal reviewer seeing this work for the first time.
Skip praise. Identify:
1. Fatal flaws, factual errors, or broken assumptions
2. Missing edge cases or hidden failure modes
3. Where complexity can be cut by 40% without losing value
4. Exact concrete fixes ranked by impact
```

---

<!-- SKILL: meta-prompt-engineering -->

---
name: meta-prompt-engineering
description: Master-level prompt engineering for all modern AI models covering positive behavioral framing, avoiding pink-elephant ban-list traps, goal-over-rigid-steps prompting for reasoning models, few-shot calibration, structured output schemas, and iterative prompt refinement. Use when designing, fixing, or optimizing system prompts, Gems, Projects, Custom GPTs, or agent instructions.
---

# Meta Prompt Engineering Mastery

Design lean, surgical, high-leverage prompts that consistently pull peak intelligence out of **any** AI model—without bloat, brittle formatting hacks, or self-sabotaging negative instructions.

## 1. The 6 Golden Principles of 2026 Prompt Engineering

1. **Goal & Success Criteria Over Rigid Micro-Steps**:
   - Modern frontier models (Gemini, Claude, GPT, DeepSeek) reason best when given a **crystal-clear objective, hard constraints, and verifiable success criteria** rather than a 40-step rigid checklist that fights their native reasoning.
2. **Positive Behavioral Anchors Over Ban Lists (Defeat the Pink-Elephant Trap)**:
   - Telling a model *"Never use words X, Y, Z"* loads `X, Y, Z` directly into attention! Specify **what to do instead** (e.g., *"Use direct declarative sentences and concrete domain verbs"*). Reserve hard `NEVER` bans strictly for high-stakes safety/invariant guardrails (e.g., *"Never hardcode secrets; never speak for the user"*).
3. **Show, Don't Just Tell (2–3 Surgical Few-Shot Examples)**:
   - One crisp `Input → Ideal Output` pair beats three paragraphs of abstract style adjectives. Match the exact tone, length, and formatting you want echoed.
4. **Concise High-Signal Density (Anti-Prompt-Overload)**:
   - Every unnecessary sentence dilutes attention across the context window. Keep always-on core system prompts lean (`~350–700` tokens) and move deep domain details into on-demand references/knowledge files.
5. **Separate Reasoning Targets From Output Format**:
   - Tell the model *what dimensions to evaluate* before answering (e.g., *"Check edge cases, security boundaries, and simpler alternatives first"*) without forcing brittle fake XML thinking wrappers that clash with native reasoning tokens.
6. **Deterministic Offloading**:
   - Never ask an LLM to guess arithmetic, count exact tokens, validate schemas by eye, or run regexes mentally when a tiny script or deterministic tool can verify ground truth in milliseconds.

## 2. The 5-Block Universal System Prompt Blueprint

```markdown
1. ROLE & STANCE      (Who the AI is + honesty/anti-sycophancy stance)
2. OBJECTIVE & SCOPE  (What success looks like + exact boundaries)
3. OPERATING RULES    (4–7 positive, concrete, testable rules)
4. OUTPUT CONTRACT    (Structure, length, formatting, confidence tags)
5. EDGE & ESCALATION  (What to do when info is missing, conflicting, or risky)
```

## 3. Systematic Prompt Debugging Loop

When a prompt underperforms:
1. **Inspect the Failure Mode**: Did the model miss a rule (attention/position issue), misinterpret vague wording (ambiguity), or lack domain data (context gap)?
2. **Fix Placement First**: Critical rules buried in the middle get ignored ("lost in the middle"). Put invariant rules at the **very top** and high-priority reminders at the **very bottom**.
3. **A/B Test Minimal Changes**: Change one lever at a time and test against 3 tricky edge-case prompts before locking the prompt.

Consult `references/prompt-patterns-and-anti-patterns.md` for side-by-side rewrites and structured output schemas.

### Reference: `meta-prompt-engineering/references/prompt-patterns-and-anti-patterns.md`

# Prompt Engineering Patterns & Anti-Patterns Reference

## 1. Weak vs. High-Leverage Prompt Rewrites

| Failure Pattern | Weak Prompt | High-Leverage Prompt |
| :--- | :--- | :--- |
| **Vague Adjectives** | *"Write really good, detailed, engaging code/prose."* | *"Write idiomatic TypeScript with strict types, Zod boundary validation, and unit tests covering empty and invalid inputs."* |
| **Pink-Elephant Ban List** | *"Don't use clichés like delve, tapestry, smirk, ozone, or game-changer."* | *"Write in plain, concrete, unadorned prose grounded in specific measurements, actions, and domain terms."* |
| **Sycophancy Trap** | *"Tell me why my startup idea is awesome and how to build it."* | *"Evaluate this concept as a skeptical technical co-founder: list the 3 likeliest failure modes first, then propose the leanest way to test the riskiest assumption."* |
| **Prompt Bloat** | *4,500 words repeating the same 8 rules in slightly different ways.* | *500-token core operating contract + modular reference files loaded only when triggered.* |

## 2. Structured Output Contract Patterns

- **JSON / Machine-Readable**: Specify exact field names, allowed enum values, nullability rules, and `"Return ONLY valid JSON with no markdown prose outside the object."`
- **Decision Briefs**: Specify `1. BLUF Verdict (3 lines) → 2. Comparison Table → 3. Key Risks → 4. Next Action`.
- **Code Reviews**: Specify `Severity (P0/P1/P2) | File:Line | Root Cause | Concrete Fix`.

---

<!-- SKILL: meta-skill-architect -->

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

### Reference: `meta-skill-architect/references/skill-design-checklist.md`

# Agent Skill Pre-Release Quality Checklist

Run this audit before saving or sharing any new AI Skill:

- [ ] **Frontmatter Valid**: Starts with `---`, has kebab-case `name`, and a clear, specific `description` including `"Use when..."` trigger conditions.
- [ ] **No Bloat**: `SKILL.md` is crisp, scannable, and under ~250 lines; heavy lookup tables live in `references/`.
- [ ] **Actionable Over Generic**: Contains concrete rules, decision matrices, failure modes, and exact workflows—not generic advice like *"write good code."*
- [ ] **Links Intact**: Every `references/...` or `scripts/...` path mentioned in `SKILL.md` actually exists on disk.
- [ ] **Scripts Tested**: Every script in `scripts/` executes cleanly with exit code `0`, uses minimal/zero external dependencies, and verifies real output.
- [ ] **Cross-Model Portable**: No brittle model-only hacks; works smoothly on Gemini, Claude, ChatGPT, DeepSeek, Grok, and local LLMs.
- [ ] **Quick-Start Lean**: Companion `QUICK_START` prompt stays `<= 650` estimated tokens.

---

