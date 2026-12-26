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
