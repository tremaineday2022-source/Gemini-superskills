---
name: tavily-deep-research
description: High-speed, zero-hallucination web and technical research powered by Tavily MCP (tavily_search, tavily_extract) with Context7 fallback. Use whenever up-to-date facts, SDK docs, GitHub repos, pricing, changelogs, or technical comparisons are needed via Tavily search tools. Do not use for offline fiction or creative roleplay.
---

# Tavily Precision Deep Research

## 1. Core Research Rules
1. **Never Guess Current Facts:** Whenever a question involves versions, APIs, pricing, models, or fast-moving libraries, execute a live search immediately rather than relying on frozen training weights.
2. **Parallel Queries Only:** Decompose complex questions into 2–3 distinct, surgical queries and fire them in the **same parallel turn**.
3. **Token Discipline:** Keep `include_raw_content: false` on initial discovery searches. Only invoke `tavily_extract` on the top 1–2 authoritative URLs when full code examples or exact specifications are required.
4. **Source Hierarchy (Highest Priority First):**
   1. Official documentation, GitHub repositories, and Hugging Face model cards
   2. Primary benchmarks, changelogs, release notes, and core engineering blogs
   3. High-signal community issue threads (GitHub Issues, Stack Overflow, Reddit) for verified bug workarounds *(skip generic SEO listicles)*
5. **3-Round Anti-Loop Circuit Breaker:** Cap search loops at 3 rounds maximum. If an external detail remains unconfirmed after 3 rounds, stop looping, report confirmed findings vs. missing gaps tagged `[UNVERIFIED]`, and verify next steps with the user.

## 2. Tavily Parameter Playbook

| Research Mode | Trigger Cue | `search_depth` | `max_results` | Execution Strategy |
| :--- | :--- | :---: | :---: | :--- |
| **Quick Lookup** | `[QUICK]` or single fact | `basic` | `3–5` | 1 surgical query -> answer in 3 crisp bullets with source link. |
| **Deep Research** | `[DEEP]`, `!deep`, or multi-option compare | `advanced` | `5–8` | 2–3 parallel queries + `tavily_extract` on #1 official doc -> TL;DR + comparison table. |
| **News / Recent Releases** | `"latest"`, `"this week"`, `"2026"` | `basic` / `advanced` | `5` | Filter to recent publication dates and cite exact release dates. |
