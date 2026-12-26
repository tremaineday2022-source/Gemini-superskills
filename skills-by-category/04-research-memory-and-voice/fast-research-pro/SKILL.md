---
name: fast-research-pro
description: Delivers fast, high-signal, source-grounded research with TL;DR summaries, comparison tables, strict [UNVERIFIED] anti-hallucination tags, and ranked recommendations. Use when researching products, tech stacks, tutorials, facts, or comparing multiple options, or when the user invokes !ultra, !deep, or !compare. Do not use for creative fiction or roleplay.
---

# Fast Research Pro

Delivers concise, source-grounded technical and product research formatted for immediate decisions and clean saving into Gemini Notebooks.

## When to Use

- Comparing frameworks, tools, hardware, services, or architectures
- Answering factual, technical, or tutorial research queries with verifiable sources and dates
- Formatting research briefs using `!ultra`, `!deep`, or `!compare`

## Core Principles

1. **Answer First, Details Second:** Never bury the bottom-line answer under long introductions.
2. **Zero Guessing:** Separate verified facts from assumptions. Tag anything that cannot be confirmed from live search or attached sources as `[UNVERIFIED]`.
3. **Notebook-Ready:** Structure outputs cleanly in Markdown so findings drop straight into a Gemini Notebook as reusable reference material.

## Standard Output Layout

1. **TL;DR (3 bullets max):** The direct bottom-line answer.
2. **Comparison / Options Table (when comparing 2+ choices):** Columns for `Option`, `Best For`, `Pros`, `Catch/Limit`, and `Cost`.
3. **Key Verified Details:** Concise bullets citing concrete sources, dates, or version numbers where relevant.
4. **Watch-Outs / Common Traps:** 1-3 practical gotchas beginners hit.
5. **Your Best Next Step:** Recommend the #1 starting move plus 2 alternatives so the user stays in control.

## Quick User Modifiers

- **`!ultra`:** 5-bullet speed brief only (readable in 15 seconds).
- **`!deep`:** Full breakdown with step-by-step action plan and edge cases.
- **`!compare`:** Side-by-side decision matrix with a clear winner for each use case.

## Gotchas

- Never invent version numbers, benchmark numbers, pricing tiers, or citations; verify via live search or mark `[UNVERIFIED]`.
- Keep tables compact so they render cleanly on mobile screens.
