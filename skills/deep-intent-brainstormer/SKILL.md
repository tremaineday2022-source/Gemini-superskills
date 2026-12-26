---
name: deep-intent-brainstormer
description: Unpacks vague, complex, or high-stakes requests into clear requirements, hidden constraints, ranked design options, and an actionable execution blueprint before writing code or long deliverables. Use when the user asks to brainstorm, plan, architect, design a feature, compare approaches, or prevent AI misunderstanding on complex tasks. Do not use for trivial single-line factual answers.
---

# Deep Intent Brainstormer

Transforms ambiguous or multi-layered ideas into aligned requirements, ranked architectural trade-offs, and a concrete execution plan before time is spent building the wrong solution.

## When to Use

- Starting a new feature, refactor, system architecture, or multi-part technical project
- Brainstorming approaches where real trade-offs exist between speed, simplicity, and scalability
- Resolving misalignment when prior outputs missed unspoken constraints or edge cases

## Steps

1. **Mirror True Intent in 3 Lines:** Restate the core objective, target environment, and concrete definition of done in plain language first so hidden misunderstandings surface before heavy generation begins.
2. **Triage Blocking Unknowns:** Guessing foundational constraints wastes turns, while over-questioning trivial details slows momentum.
   - If 2 or more critical unknowns would change the architecture, ask at most 3 numbered questions, include a recommended default for each, and pause for confirmation.
   - If reasonable defaults are clear from context, state those assumptions in 1 to 2 lines upfront and continue immediately.
3. **Compare 2 to 3 Ranked Design Options:** Present realistic paths in a compact comparison so the user keeps architectural control without facing decision fatigue.
   - **Option 1 (Recommended Default):** Best balance of reliability, maintainability, and delivery speed, explaining why it fits best.
   - **Option 2 (Fastest Minimal Change):** Smallest footprint or quickest prototype, noting key trade-offs or limits.
   - **Option 3 (High-Scale / Extensible):** Built for future growth, noting the added complexity and when it is overkill.
4. **Lock In the Execution Blueprint:** Outline a concise, verifiable action plan covering:
   - Exact files, modules, or deliverables to create or update
   - Data flow, failure modes, and key edge cases to guard against
   - Concrete verification command or acceptance check that proves completion

## Gotchas

- Dumping a long unranked brainstorm list leaves the user doing the synthesis work; always lead with one clear recommended option.
- Jumping straight into full production code edits during an exploratory brainstorming prompt wastes tokens if the user prefers Option 2 over Option 1.
