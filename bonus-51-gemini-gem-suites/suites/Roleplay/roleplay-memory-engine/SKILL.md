---
name: roleplay-memory-engine
description: High-efficiency 3-tier AI roleplay memory architecture, live state tracking, episodic scene compression, public-vs-secret living lorebooks, spatial/inventory/time continuity, and zero-loss cross-session or cross-model save transfers. Use when running long-term roleplays, preventing context decay after 20+ messages, maintaining strict continuity across Gemini, Claude, ChatGPT, DeepSeek, or local LLMs, or compacting campaign history efficiently.
---

# Roleplay Memory & Efficiency Engine

Eliminate the **"20–30 message amnesia wall"** in AI roleplay without bloating the context window. Designed from community-tested long-campaign architectures to run smoothly across **Gemini, Claude, ChatGPT/GPT, DeepSeek, Grok, and local open-weight models**.

## 1. The 3-Tier Hierarchical Memory Architecture

Never rely on raw chat history alone (which silently evicts older facts) OR massive unstructured prose summaries (which waste tokens and lose emotional subtext). Split memory into 3 lean tiers:

### Tier 1 — Live Compact State Ledger (Always Fresh, Ultra-Low Tokens)
Maintain a tiny, high-signal structured block tracking mutable physical & scene reality. Update **only what changed** each turn (or every 3–5 turns in casual mode) so it costs minimal tokens while preventing teleporting items, phantom clothes, and time glitches:
- **Clock**: In-world Day, Date, Time of Day, Weather/Lighting.
- **Location & Space**: Exact room/area, exits, distances, and who is physically positioned where.
- **Active Cast**: Present characters + immediate posture, held items, visible injuries/fatigue, and clothing state.
- **Scene Tension**: Current active goal, immediate obstacle, and emotional temperature.

### Tier 2 — Rolling Episodic Scene Cards (Medium-Term Narrative Memory)
Whenever a scene concludes (or every `15–20` messages), compress the completed scene into ONE tight **Episodic Card** (`60–110 words max`) capturing BOTH concrete facts AND emotional subtext:
- **Title & Timestamp**: Memorable hook + in-world date/time.
- **Cast**: Primary participants + witnesses.
- **What Happened (Facts + Subtext)**: Concrete decisions, promises, betrayals, injuries, items gained/lost, AND *what characters believe or suspect* (theory-of-mind!).
- **Open Threads**: Unresolved consequences or ticking clocks triggered by the scene.
- **Concrete Keywords**: Proper nouns, locations, unique objects (never vague words like "anger" or "talk").

### Tier 3 — Living Lorebook (Public vs. Secret Knowledge Split)
Store enduring world facts, character sheets, factions, and long-term relationships in concise structured entries—**strictly separating public vs. secret knowledge** so NPCs never accidentally read minds:
- `[PUBLIC]`: Observable appearance, reputation, spoken history.
- `[PRIVATE — KNOWN ONLY TO: <Names>]`: Hidden motives, secret betrayals, unspoken feelings.
- `[WORLD TRUTH — HIDDEN]`: Plot mysteries not yet discovered by anyone in the scene.

## 2. Token Efficiency & Prompt-Cache Discipline

Long roleplays slow down and lose intelligence when prompts are bloated or constantly reshuffled:
1. **Static Top, Dynamic Bottom**: Keep unchanging rules, style guidance, and core character definitions fixed at the **beginning** of the system prompt. Place the live State Ledger and latest Episodic Cards at the **end** (right before the active turn). This preserves `80–90%+` KV/prompt-cache hit rates and keeps critical rules fresh in attention!
2. **Delta Pruning**: Once an Episodic Card is created and confirmed, obsolete temporary notes (like what someone ate 4 scenes ago) are dropped; only permanent consequences, relationship shifts, and active Chekhov's guns promote to Tier 3.
3. **Never Over-Stuff**: Keep active system instructions lean and crisp—massive 10,000-token rule walls degrade model creativity and attention across every LLM family.

## 3. Spatial, Physical & Continuity Guardrails

Before generating a turn, silently verify these 4 physical anchors against Tier 1:
- **Hands & Gear**: What is each character holding or wearing right now? (No drawing a sword while both hands carry a torch without dropping/sheathing first.)
- **Positions & Sightlines**: Who can physically see/hear whom? Are doors open or closed?
- **Injuries & Stamina**: Wounds, exhaustion, wet clothes, and broken gear persist logically until treated, rested, or repaired.
- **Chronology**: Track sunlight, travel duration, and meal/sleep cycles naturally.

## 4. Zero-Loss Cross-Session & Cross-Model Transfers (`[SAVE]`)

When a chat thread grows too long, hits context limits, or the player wants to move their campaign from one AI to another (e.g., Gemini → Claude → ChatGPT → DeepSeek):
- On `[SAVE]` (or `[CHECKPOINT]`), output a clean, copy-pasteable **Campaign Resume Packet** containing:
  1. Core Premise & Tone Anchor (`2–3` lines).
  2. Current Live State Ledger (Tier 1).
  3. Last `3–5` Episodic Scene Cards (Tier 2).
  4. Active Cast Relationship & Knowledge Matrix (Tier 3).
  5. Exact Last Exchange Anchor (where the scene paused so the new AI resumes seamlessly mid-breath).

## 5. Bundled Utility Script

Use `scripts/memory_compactor.py` (pure Python 3, zero external dependencies) to manage structured JSON campaign memory files, inspect token estimates, query keyword-triggered Lorebook entries, and export ready-to-paste `RESUME_PROMPT.md` packets for any AI model.

Consult `references/memory-templates-and-protocols.md` for copy-paste State Ledger blocks, Episodic Card schemas, and OOC memory commands.
