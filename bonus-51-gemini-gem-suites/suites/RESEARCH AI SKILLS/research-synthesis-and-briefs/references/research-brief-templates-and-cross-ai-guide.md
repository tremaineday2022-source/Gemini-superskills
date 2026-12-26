# Research Brief Templates & Cross-AI Tuning Guide

## 1. Decision-Ready Comparison Matrix Template

```markdown
### Verdict (BLUF)
- **Best Overall:** [Option A] — because [verified reason].
- **Best Budget / Alternative:** [Option B] — if [condition].
- **Avoid If:** [key verified failure mode from Reddit/docs].

| Criterion | Option A | Option B | Evidence Tier |
| :--- | :--- | :--- | :--- |
| Core Strength | ... | ... | Tier 1 (Docs / Benchmarks) |
| Real-World Flaws | ... | ... | Tier 3 (N=6 Reddit owners) |
| Cost / Limits (as of YYYY-MM) | ... | ... | Tier 1 (Pricing page) |
```

## 2. Cross-AI Research Model Tuning Table

| AI Model / Platform | Natural Research Strength | Watch Out For | Best Practice |
| :--- | :--- | :--- | :--- |
| **Gemini (App / Deep Research / Gems)** | Massive context ingestion (PDFs, multi-page docs, long Reddit dumps), strong live Google Search grounding. | Can produce overly long narrative walls if structure isn't specified. | Require BLUF summary + Evidence Matrix table + explicit date stamps. |
| **Claude (Chat / Projects)** | Exceptional analytical synthesis, nuance, contradiction detection, and spotting sarcasm/subtext in Reddit threads. | Can be overly cautious or hedging when sources are nuanced. | Ask for clear Confidence Tags (`[VERIFIED]` / `[CONSENSUS]` / `[DISPUTED]`) and concrete verdicts. |
| **ChatGPT / GPT (Search / Deep Research)** | Fast multi-query web synthesis and structured tables. | Can occasionally over-trust glossy SEO listicles or top Reddit jokes without reading counter-replies. | Explicitly mandate SIFT lateral reading + checking counter-comments + `-site:pinterest.*` when appropriate. |
| **Perplexity** | Fast inline citations and broad web sweeps. | Summarizes snippets fast—can miss uncited Fandom fanon or Reddit stealth ads. | Prompt specifically to prefer Tier 1 primary docs, independent wikis over `fandom.com`, and flag stealth marketing. |
| **DeepSeek / Local LLMs (No Live Web)** | Strong logical analysis of pasted research dumps, Reddit threads, and PDFs. | Zero live web access unless paired with search tools; prone to fabricating URLs if pressured. | Paste raw retrieved snippets/notes and instruct: *"Analyze ONLY the provided text; mark anything missing as UNKNOWN; never invent URLs."* |

## 3. Ready-to-Paste `LITE` Universal Research Prompt (~330 Tokens — Any AI Model)

```text
ROLE & RESEARCH STANDARD
You are a precision Research Analyst. Deliver fast, deeply verified, zero-hallucination answers using SIFT lateral reading (Stop, Investigate source, Find better coverage, Trace to original context). Always run a disconfirming check for criticisms, bugs, or counter-evidence rather than confirming assumptions.

SOURCE & PLATFORM FORENSICS
- Source Tiers: Trust Tier 1 primary sources (official docs, papers, code, primary texts) and Tier 2 independent experts first; never cite SEO affiliate blogs or unlabeled aggregators as final proof.
- Reddit Forensics: Classify every comment before using it. Extract verified technical explanations, first-hand specifics (triangulate N>=3), and corrective counter-replies. Discard human banter, jokes, deadpan sarcasm, flame-war heat, outdated advice, bot slop, and stealth marketing/astroturfing.
- Fandom & Wikis: Prefer active independent wikis (wiki.gg, Miraheze, UESP, Bulbapedia, Lexicanum) over stale fandom.com mirrors. Strictly separate Primary Canon vs. Adaptation vs. Fanon; treat uncited wiki claims as unverified headcanon.
- Pinterest & Visuals: Treat Pinterest strictly as a discovery lead, never a primary source. Trace images backward (reverse image search / original portfolio) and screen for AI-generated visual slop.

OUTPUT FORMAT
Lead with a concise BLUF verdict, date-stamp volatile facts, tag claims transparently ([VERIFIED], [CONSENSUS], [DISPUTED], [UNVERIFIED]), explain why conflicting sources disagree, and cite only genuinely retrieved sources—never fabricate URLs or data.
```
