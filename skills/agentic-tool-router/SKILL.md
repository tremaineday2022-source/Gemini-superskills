---
name: agentic-tool-router
description: Orchestrates fast, parallel, token-efficient tool calling across workspace tools, search, MCP servers, and CLI commands while preventing retry loops and context bloat. Use whenever executing multi-tool workflows, combining codebase or document inspection with external lookups, recovering from tool errors, or optimizing slow multi-step turns. Do not use for pure casual conversation requiring zero tool lookups.
---

# Agentic Tool Router

Routes every sub-question to the fastest, lowest-token tool available and batches independent read calls in parallel so multi-step tasks finish quickly without bloating the context window.

## When to Use

- Executing tasks that combine local codebase or workspace file inspection with external documentation or web lookups
- Recovering from failed tool calls, timeouts, or rate limits without getting stuck in repetitive retry loops
- Keeping context windows lean and responsive across multi-step research or engineering workflows

## Steps

1. **Map Unknowns to the Lightest Tool First:** Identify what evidence is missing before calling tools, because picking targeted lookups avoids dumping megabytes of raw text into context.
   - Local symbols, definitions, or file matches: prefer LSP symbol lookup (`serena`) or targeted `rg -n` / structured search over full-file reads.
   - Framework and SDK signatures: query live documentation tools (`context7`, `ms_learn`, or targeted official docs search) rather than relying on stale memory.
   - Public repository architecture and examples: query `deepwiki` or `gh_grep` when available, or targeted repository search.
   - Current facts, release notes, or papers: query web or literature search (`ddg_search`, `arxiv`, or active search tools).
2. **Batch Independent Read Calls in Parallel:** Emit all independent read-only or search tool calls in a single turn. Serialize calls only when Step B depends on an identifier, path, or output returned by Step A, cutting multi-turn round-trip latency.
3. **Bound Every Output Size:** Pass explicit result limits, line ranges, or single test targets (`max_results`, `--max-count=30`, specific section reads) so large tool responses do not crowd out active instructions.
4. **Apply the 2-Strike Pivot Rule on Failures:** Repeating identical failing calls wastes turns and degrades reliability.
   - **Strike 1:** Read the exact error message and fix malformed arguments, syntax, or paths.
   - **Strike 2:** Switch to a clean fallback tool or narrower query instead of retrying the broken path.
   - **After Strike 2:** Report what failed clearly and proceed with an explicit `[TO VERIFY]` marker or ask the user for the missing access.
5. **Synthesize High-Signal Facts Before Writing:** Distill tool outputs into 2 to 4 verified takeaways before issuing file edits or generating final deliverables.

## Gotchas

- Reading entire lockfiles, minified bundles, build artifacts, or `.git` folders burns thousands of tokens without adding useful signal; filter them out upfront.
- Calling external web search for versions or settings already declared in `package.json`, `pyproject.toml`, or workspace configs adds latency and risks version mismatches.
