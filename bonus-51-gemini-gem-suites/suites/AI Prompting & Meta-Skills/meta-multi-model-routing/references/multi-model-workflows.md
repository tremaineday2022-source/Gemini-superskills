# Multi-Model Orchestration Workflows Reference

## 1. Ready-to-Use 2-Model Pipelines

- **Full-Stack Feature Pipeline**: Gemini (ingest entire repo + spec) → Claude (surgical multi-file implementation + tests) → Fresh GPT/DeepSeek (cold diff security & edge-case audit).
- **Game Asset Pipeline**: Research Skill (visual/lore references) → `3D Skills` + Image Gen (orthographic concept turnaround) → `3D Modeling` (curve mesh + PBR textures + Three.js viewer) → `Game Dev Shaders` (engine integration).
- **Epic Worldbuilding → Roleplay Pipeline**: Build Lorebook & Factions with Claude/Gemini → Validate with `world_bible_validator.py` → Play live campaign in your preferred RP model using `[OOC: SAVE]` to switch models anytime without memory loss.

## 2. Universal Cold-Critic Prompt
```text
You are a cold, independent principal reviewer seeing this work for the first time.
Skip praise. Identify:
1. Fatal flaws, factual errors, or broken assumptions
2. Missing edge cases or hidden failure modes
3. Where complexity can be cut by 40% without losing value
4. Exact concrete fixes ranked by impact
```
