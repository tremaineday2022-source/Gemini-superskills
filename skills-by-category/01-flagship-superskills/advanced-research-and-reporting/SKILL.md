---
name: advanced-research-and-reporting
description: Universal deep-OSINT research, multi-tool routing, authenticity verification, and actionable reporting superskill. Conducts parallel multilingual sweeps, search dorking, forum timeline forensics, and hash or metadata pivoting across web search, video APIs, workspace connectors, and available MCP servers to locate hard-to-find sources outside standard indexes, separate real leaks or claims from scam and SEO malware bait, and deliver Notebook-ready dossiers with [UNVERIFIED] tags. Use whenever investigating unauthorized media, software, or IP leaks, brand or counterfeit abuse, elusive foreign-language or off-index archives, or disputed web claims, or when the user invokes !ultra, !deep, !compare, or !dossier.
---

# Advanced Research and Reporting

Executes parallel, token-efficient, multilingual OSINT investigations across native connectors and available MCP servers to locate elusive off-index sources, falsify spoofed bait, verify artifact authenticity, and produce Notebook-ready intelligence or enforcement dossiers.

## When to Use

- Locating and documenting unauthorized media streams, leaked software or datasets, counterfeit listings, or brand and IP infringement outside mainstream search tabs
- Investigating hard-to-find foreign-language sources, archived technical records, or disputed web claims where surface search returns noise or SEO spam
- Separating authentic files, repositories, or mirrors from pre-release scam wrappers, phishing pages, and compromised-domain malware traps
- Producing evidence-backed takedown dossiers, comparative decision matrices, or dense investigation checkpoints ready to save into a Gemini Notebook

## Adaptive Tool and MCP Routing

Route every sub-question to the fastest, lowest-token connector or MCP server available in the active environment before expanding scope:

- **Workspace and Prior Memory First:** Query attached Gemini Notebooks, Drive files, or local workspace configs first so prior hashes, baselines, and logged URLs are reused without redundant web calls.
- **Structured Media and Repository Connectors:** Use dedicated APIs or MCP servers (such as YouTube metadata tools for exact ISO-8601 durations, or `gh_grep`, `deepwiki`, `context7`, and `serena` when connected) instead of scraping raw HTML when structured metadata answers the question directly.
- **Targeted Web and Off-Index Search:** Use web search tools or connected search and fetch MCP servers (`google:search`, `ddg_search`, `fetch`, or headless browser MCPs when available) with explicit operators (`site:`, `intitle:`, `filetype:`, exact-phrase quotes) to reach forums and off-index portals.
- **Parallel Batching and Bounded Reads:** Emit all independent lookups across languages and platforms in a single parallel turn, and cap result counts or line ranges so raw dumps do not bloat context memory.
- **2-Strike Pivot Rule:** On any tool error, empty query, or blocked endpoint, fix syntax or narrow operators on Strike 1, switch to an alternate connector or identifier pivot on Strike 2, and mark remaining gaps `[UNVERIFIED]` or `[TO VERIFY]` rather than looping.

## Core Investigation Workflow

1. **Lock the Ground-Truth Fingerprint First:** Verify canonical baseline facts from authoritative primary sources before hunting targets. Capture exact release or publication dates by region, authentic runtime in minutes, file size or build version, official distribution channels, or canonical checksums so impossible claims fail deterministically.

2. **Launch Parallel Multilingual and Cross-Surface Sweeps:** Batch simultaneous queries in English and relevant source scripts (such as Japanese Kanji/Kana, Chinese, Korean, Cyrillic, or European languages) using native domain vocabulary. Cover four surfaces in parallel:

   - Mainstream platforms and structured video or code APIs (to confirm or clear surface availability using exact durations and timestamps)
   - High-signal community forums (such as Reddit, regional boards, or issue trackers) where users discuss availability and vet links
   - Regional portals and secondary ecosystems outside Western default indexes
   - Off-index directories, archive listings, or torrent and mirror metadata indexes

3. **Run Chronological Thread Forensics:** Inspect both thread creation dates and downstream comment timestamps rather than reading discussions as static text. Separate early pre-release speculation or dead-end complaints from later replies posted after an actual premiere, breach, or release event.

4. **Authenticate Artifacts and Pivot on Hard Identifiers:** Never trust page titles or banner claims alone. Extract verifiable technical fingerprints from candidate listings - container duration, byte size, codec and bitrate, release-group tag, commit SHA, SHA-256, or BitTorrent InfoHash - and execute a second-pass search pivoting on that exact identifier. Identifier pivoting exposes downstream WebTorrent browser streamers, re-hosted mirrors, cloud landing pages, and clone repositories invisible to title searches.

5. **Falsify Scam Bait and Enforce Epistemic Tags:** Apply hypothesis-driven elimination to disqualify false positives:

   - **Timeline Impossibility:** Listings timestamped prior to the earliest public premiere, commit, or event date.
   - **Format Impossibility:** Physical disc rips (`DVDRip`, `BD`), retail builds, or official VOD tags claimed before those formats exist.
   - **Template Spoofing:** Compromised unrelated domains (such as unrelated clubs or small businesses running injected SEO categories) or generic duration badges (such as a default 120-minute badge on a 71-minute film).
   - **Execution Boundary Tagging:** Tag any step that text and metadata connectors cannot directly execute (such as live frame rendering inside a third-party WebTorrent player or gated login portal) as `[UNVERIFIED]` so the human operator knows exact manual audit boundaries.

6. **Synthesize a Universal Decision-Ready Dossier:** Distill verified findings before writing and structure the output for immediate action and clean Gemini Notebook storage:

   - **TL;DR (3 bullets max):** Bottom-line verdict covering confirmed authentic artifacts, off-index mirrors or primary sources, and disqualified bait.
   - **Prioritized Target or Comparison Table:** Compact mobile-friendly Markdown table tailored to the mission. For enforcement or takedowns, use `Target`, `Vector / Role`, `Verified Evidence`, `Catch / Limit`, and `Action / Abuse Channel`. For general research comparisons, use `Option`, `Best For`, `Verified Pros`, `Catch / Limit`, and `Status / Cost`.
   - **Key Verified Details:** Concise bullets citing exact timestamps, durations, sizes, hashes, referral URLs, cleared mainstream platforms, and falsified scam domains.
   - **Watch-Outs and Strategic Escalation:** Highlight operational traps and route enforcement to high-leverage infrastructure layers (reverse-proxy and CDN abuse portals like Cloudflare Abuse, host platforms like GitHub or Cloudflare Pages, community IP forms like Reddit Copyright Removal, and search engine de-indexing like Google Search Copyright Removal) rather than informal outreach to anonymous operators.
   - **Best Next Step + Notebook Persistence:** Recommend the highest-leverage immediate action plus 2 concrete alternatives, including saving a dense zero-hallucination checkpoint source into the user's Gemini Notebook.

## Quick Mode Modifiers

- **`!ultra`:** 5-bullet high-signal speed brief readable in 15 seconds, preserving exact hashes/URLs and `[UNVERIFIED]` tags.
- **`!deep`:** Full forensic breakdown with multi-script query coverage, chronological timeline reconstruction, edge cases, and step-by-step action plan.
- **`!compare`:** Side-by-side verification or decision matrix ranking competing sources, tools, or enforcement vectors by leverage.
- **`!dossier`:** Formal compliance and takedown package grouping infringing URLs by hostname alongside canonical work identification and ready-to-file notice fields.

## Gotchas

- Informal messages to anonymous streaming, mirror, or counterfeit site operators rarely work and can trigger rapid domain hopping. Target upstream CDNs, cloud page hosts, domain registrars, platform IP forms, and search de-indexing queues instead.
- Never report a third-party browser player as actively playing verified video unless a direct media-inspection tool confirmed frames. Report the verified container metadata and hash mount, and mark live playback `[UNVERIFIED]` for manual compliance review.
- Keep outputs compact and noise-free: avoid dumping raw search snippets or unverified rumor links without explicit status tags, so every saved Gemini Notebook entry remains a clean, trustworthy source of truth.
