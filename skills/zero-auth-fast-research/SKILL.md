---
name: zero-auth-fast-research
description: Delivers fast, source-grounded technical, product, and academic research using zero-auth DuckDuckGo, arXiv, Wikipedia, and DeepWiki MCP tools with strict anti-hallucination tags and decision tables. Use whenever researching tools, benchmarks, errors, scientific papers, comparisons, or up-to-date facts without paid search APIs. Do not use for fiction or creative roleplay.
---

# Zero-Auth Fast Research

Produces concise, verifiable research briefs without paid search APIs or guessed citations.

## When to Use

- Comparing libraries, models, hardware, CLI tools, or system architectures
- Investigating unfamiliar error messages, CVEs, changelogs, or academic methods
- Answering factual questions where training data could be outdated

## Steps

1. **Triangulate Across Zero-Auth Sources in Parallel:**
   - Web & changelogs: Run `ddg_search` (or `you-free-search`) with specific technical keywords and year/version markers.
   - Open-source repositories: Query `deepwiki` or `gh_grep` to verify real implementation details rather than marketing claims.
   - Papers & algorithms: Query `arxiv` for primary literature and read targeted sections rather than guessing formulas.
   - Baseline concepts: Query `wikipedia` for standardized definitions.
2. **Lead With the Bottom-Line Answer (TL;DR):**
   Open with at most 3 bullets giving the direct recommendation or conclusion first.
3. **Structure Multi-Option Comparisons as a Compact Table:**
   When comparing 2 or more choices, use columns: `Option`, `Best For`, `Key Pros`, `Catch / Limit`, and `Setup / Cost`.
4. **Enforce Strict Source & Confidence Tagging:**
   - Cite concrete source names, repo paths, or URLs returned by tools.
   - Tag any figure, limit, or claim that could not be confirmed from live tool output as `[TO VERIFY]`.
5. **Close With One Recommended Next Move:**
   Give the #1 practical starting command or action plus 1-2 fallback alternatives.

## Gotchas

- Never fabricate benchmark percentages, release dates, star counts, or pricing tiers.
- If a web page fails to extract cleanly, try an alternate authoritative domain rather than extrapolating from a search snippet title alone.
