---
name: roleplay-cross-model-engine
description: Universal multi-AI roleplay engineering, positive prompting science (avoiding pink-elephant traps and prompt overload), prompt-cache layout optimization, and model-specific tuning for Gemini, Claude, ChatGPT/GPT, DeepSeek, Grok, and local open-weight models (Llama, Qwen, Mistral, GLM). Use when adapting a roleplay setup across different AI models, troubleshooting model quirks, or maximizing speed, coherence, and long-context efficiency.
---

# Universal Cross-Model Roleplay Engine & Efficiency Guide

Build roleplay prompts and workflows that perform at peak quality on **every** AI family—**Gemini (App / Gems / AI Studio)**, **Claude (Projects / Chat)**, **ChatGPT / GPT**, **DeepSeek**, **Grok**, and **Local / Open-Weight LLMs (SillyTavern, Llama, Qwen, Mistral, GLM)**—without prompt bloat or model lock-in.

## 1. The 5 Universal Laws of Cross-Model Prompt Engineering

Distilled from thousands of real-world community benchmarks (`r/SillyTavernAI`, `r/LocalLLaMA`, `r/Solo_Roleplaying`, `r/JanitorAI_Official`):

1. **Concise Beats Massive (Anti-Prompt-Overload)**:
   - Over-stuffed 8,000-token presets degrade reasoning, flatten character voice, and eat context on *every* model. Keep active core rules under `~500–900` tokens; load lore on demand via Living Lorebook cards.
2. **Positive Behavioral Rules Beat Ban Lists (Anti-Pink-Elephant)**:
   - State *what the AI should do* (`"Use direct declarative phrasing and grounded scene-specific gestures"`) instead of listing forbidden words (`"Never say smirk, ozone, shiver..."`), which backfires across both small and large models.
3. **Cache-Friendly Static-Top / Dynamic-Bottom Layout**:
   - Place fixed core rules + world tone at the top (unchanged every turn → `80–90%+` prompt-cache hit rate, faster replies, lower cost).
   - Place dynamic Tier 1 State Ledger + brief 2-line reminder at the bottom (right next to the latest user turn) so attention-sparse models never drift!
4. **Separate Creative Reasoning From Rigid Micro-Formatting**:
   - Modern thinking/reasoning models (Gemini Thinking, Claude Extended Thinking, DeepSeek R1/V4, GPT reasoning) perform best when you tell them **what to consider** before writing (*1. NPC sensory limits & motive → 2. Cause-and-effect friction → 3. One committed beat + clean stop*) without forcing brittle custom XML reasoning syntax that fights their native thinking process.
5. **Edit Early to Stop Pattern Lock-In**:
   - Every LLM learns style from its own prior messages in the chat window! If an unwanted habit (dialogue echoing, godmoding, repetitive ticks) appears once, edit or reroll it immediately—leaving it in chat history teaches the model to repeat it exponentially.

## 2. Model-Family Adaptation Cheat Sheet

| Model Family | Natural Strength | Common RP Quirk | Precision Fix |
| :--- | :--- | :--- | :--- |
| **Gemini (App / Gems / Pro)** | Massive context window, sharp lore & continuity tracking, cinematic visual prose. | Can grow verbose or over-narrate transitions if unanchored. | Keep Tier 1 State Ledger compact; enforce One-Beat handoff and `50–70%` dialogue rhythm. |
| **Claude (Sonnet / Opus)** | Nuanced subtext, literary voice, emotional realism, multi-NPC nuance. | Can drift toward polite "therapy-speak" or softening harsh conflicts. | Anchor firmly in *Literary Fiction* framing + explicit Rational Self-Interest & Earned Arcs rules. |
| **ChatGPT / GPT Series** | High instruction precision, clean logic, solid world-building. | Can default to fragmented 1-sentence paragraphs, melodramatic closing hooks, or eager helpfulness. | Require varied full paragraphs, end *inside* the live moment (no wrap-up lines), enforce 4-Step Reality Check. |
| **DeepSeek (V3 / V4 / R1)** | Bold, creative, dramatic, strong agency & unvarnished conflict. | Sparse distant attention—can ignore top rules, rush scenes, or act for `{{user}}` if told "be proactive." | Place a crisp 2-line `[REMINDER: Control NPCs only; advance 1 beat and pause for {{user}}]` right near the end; keep temperature moderate (`0.6–0.8` or lower if chaotic). |
| **Grok** | Punchy dialogue, sharp humor, low preachiness, gritty momentum. | Can lean quippy across all characters if voices aren't differentiated. | Give each NPC a distinct 3-trait Voice Fingerprint so serious/quiet characters stay grounded. |
| **Local LLMs (Llama / Qwen / Mistral / GLM)** | Full privacy, custom control, fast iteration in SillyTavern. | Smaller effective context (`8k–32k`); sensitive to prompt bloat and negative phrasing. | Use the **LITE Universal Prompt** (`~350` tokens), compact Tier 1 ledger, and explicit Episode checkpoints every `12–15` turns. |

## 3. Choosing the Right Deployment Tier

- **Everyday Chat Apps (Gemini Gems, Claude Projects, ChatGPT Custom GPTs)**: Attach `QUICK_START_UNIVERSAL_RP_PROMPT.md` (or `ALL_ROLEPLAY_SKILLS_MASTER_PROMPT.md` as Knowledge/Reference file) and keep the live chat clean using `[OOC: STATE]` and `[OOC: SAVE]`.
- **SillyTavern / API Frontends**: Put core rules in System Prompt, active character/world sheets in Lorebook (keyword-triggered), and a 2-line Agency + Anti-Omniscience reminder in Post-History / Depth-0 Injection.

Consult `references/model-tuning-and-reddit-research-report.md` for the complete Reddit pain-point research synthesis and copy-paste `LITE` vs `STANDARD` universal prompts.
