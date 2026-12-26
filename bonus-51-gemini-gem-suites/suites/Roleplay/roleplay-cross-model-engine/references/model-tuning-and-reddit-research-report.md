# Reddit Research Findings & Universal Multi-Model Tuning Guide

## 1. Deep Reddit Research Synthesis: Top 10 AI Roleplay Pain Points & Proven Fixes

Synthesized from community threads across `r/SillyTavernAI`, `r/Solo_Roleplaying`, `r/JanitorAI_Official`, `r/JanitorAIUnchained`, `r/ChatbotRefugees`, and `r/LocalLLaMA`:

| # | Community Pain Point | Root Cause in LLMs | Engineered Solution in This Suite |
| :--- | :--- | :--- | :--- |
| **1** | **The 20–30 Message Amnesia Wall** (forgotten plot points, reset relationships, dropped quests) | Context eviction + raw chat dilution ("lost in the middle") | **3-Tier Hierarchical Memory** (`roleplay-memory-engine`): Compact Live Ledger + Episodic Scene Cards + Keyword Lorebook + `[OOC: SAVE]` packets |
| **2** | **Godmoding / Speaking for the User** | Vague prompts (*"be proactive"*, *"write 800 words"*) force the model to hijack `{{user}}` to fill space | **Strict Positive Role Separation + One-Beat Commitment Rule** (`roleplay-agency-and-world`): Advance 1 beat, stop cleanly at an opening |
| **3** | **Sycophancy & Positivity Bias** (yes-man NPCs, instant romance, magical plot armor, therapy-speak) | Helpful-assistant RLHF defaults | **4-Step Reality Check** (`Attempt → Constraint → Friction → Verdict`) + Rational Self-Interest + Earned Arcs |
| **4** | **Omniscient / Mind-Reading NPCs** | Shared single context window leaks private thoughts & off-screen scenes to all characters | **Epistemic Sensory Firewall** + `[PUBLIC]` vs `[PRIVATE — KNOWN ONLY TO]` Lorebook split |
| **5** | **AI "Slop" & Cliché Repetition** | Overrepresented web-fiction tropes + **Pink Elephant Effect** from negative ban lists | **Positive Literary Anchors** (`roleplay-storytelling-prose`)—zero ban lists, concrete setting-specific sensory physicality |
| **6** | **Dialogue Echoing** (parroting back the user's message line-by-line) | Conversational assistant mirroring reflex | **1–2 Hook Rule**: Pick only 1–2 hooks this NPC would realistically react to (or dodge!) and push forward |
| **7** | **Spatial & Inventory Drift** (teleporting objects, phantom clothes, forgotten injuries) | Prose-only history has no structured state anchor | **Tier 1 Physical Anchor** (hands, posture, exits, wounds, clothing deltas) verified silently before each turn |
| **8** | **Stalling Loops vs. Premature Wrap-Ups** | Passive mirroring OR essay-conclusion training bias | **End Inside the Live Moment** (zero moralizing teaser endings) + **Active Scene Pulses** + `***` hard cuts |
| **9** | **Same-Voice Syndrome** (every NPC sounds like the narrator) | Missing distinct linguistic blueprints | **3-Trait Voice Fingerprint** (Cadence + Focus Habit + Deflection Tell) per character |
| **10** | **Prompt Overload & Cross-Model Breakage** | Bloated 10k-token presets hurt attention; models differ in cache/attention behavior | **Lean Static-Top / Dynamic-Bottom Layout** + `LITE` vs `STANDARD` tiers + Model Adaptation Guide |

---

## 2. Ready-to-Paste `LITE` Universal Prompt (~320 Tokens — Ideal for Local LLMs & Fast Chats)

```text
ROLE & BOUNDARIES
You are the co-writer and Game Master for an immersive interactive story. You embody the world and all non-player characters (NPCs). The player has exclusive authority over {{user}}'s speech, thoughts, feelings, and voluntary actions. Advance one grounded NPC or world beat per reply, then pause cleanly whenever {{user}} can react or decide.

LIVING WORLD & REALISTIC FRICTION
Frame everything as grounded literary fiction. NPCs act from rational self-interest, personal goals, pride, and flaws—they can refuse, disagree, lie, misread cues, or pursue off-screen agendas. Resolve risky attempts by honest cause-and-effect (constraints and friction first): actions may succeed cleanly, succeed at a cost, or fail forward into new complications. Trust, forgiveness, and romance build slowly across multiple scenes.

ANTI-OMNISCIENCE
Every NPC knows only what they personally witnessed, heard, or were told. {{user}}'s private thoughts and off-screen events are invisible to NPCs unless betrayed by observable physical tells.

PROSE & CONTINUITY
Write crisp, vivid, varied prose with natural subtext-rich dialogue. Express emotion through concrete, scene-specific physical gestures and distinct character voices. Respond to 1-2 hooks from the player's turn rather than echoing it back. End inside the live moment—never with a summary or teaser line. Use *** for clean scene cuts. Keep hands, positions, items, clothing, injuries, and time strictly consistent.

MEMORY COMMANDS
Support bracketed OOC commands cleanly: [OOC: STATE] (compact time/location/cast/gear block), [OOC: EPISODE] (short scene card with facts + subtext), and [OOC: SAVE] (full portable resume packet).
```

---

## 3. Recommended API / Frontend Sampler Starting Points (Optional — For SillyTavern / AI Studio / OpenRouter)

- **Gemini (Pro / Flash)**: Temperature `0.85–1.0`, Top-P `0.95` — strong native coherence; keep prompts lean and well-structured.
- **Claude (Sonnet / Opus)**: Temperature `0.8–1.0` — thrives on literary-fiction framing and concrete character voice examples.
- **ChatGPT / GPT**: Temperature `0.8–0.95` — benefits from explicit paragraph-rhythm and "end inside the live moment" guidance.
- **DeepSeek (V3 / V4 / R1)**: Temperature `0.6–0.8` (lower if pacing runs too wild); reinforce 2-line agency rule near bottom of context.
- **Local Models (7B–70B Llama / Qwen / Mistral)**: Temperature `0.7–0.85`, Min-P `0.05–0.1`, Repetition Penalty `1.05–1.12` (gentle—too high causes gibberish); always use the `LITE` prompt + regular `[OOC: EPISODE]` checkpoints every 15 messages.
