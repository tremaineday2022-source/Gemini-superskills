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
