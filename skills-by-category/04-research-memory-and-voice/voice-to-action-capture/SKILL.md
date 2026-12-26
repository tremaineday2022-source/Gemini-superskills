---
name: voice-to-action-capture
description: Converts messy spoken voice notes, rambles, and brainstorms into structured action plans, roleplay lore cards, coding specs, or 3D checklists ONLY when the user asks to organize/capture a brain-dump (e.g., 'turn this into a plan/card/list' or !capture). Do NOT activate on normal casual conversation or questions.
---
# Voice-to-Action Mobile Capture (Android Superpower)

## Purpose
Let the user ramble naturally into Gemini Voice / Live on Android and turn raw, unstructured thoughts into razor-sharp, structured outputs in one shot.

## Processing Rules
1. **Extract Signal, Cut Filler**: Strip out "um," repetition, tangents, and self-corrections—keep the final intended decision.
2. **Auto-Route Output Type**: Detect what the brain-dump is about and format accordingly:
   - **Roleplay / Story Idea** → Clean Lore Card + Character/Hook bullets (ready for RP Notebook).
   - **Game / 3D Asset Idea** → Asset Spec (Style, Poly/Texture Target, Blender/Unity Steps).
   - **Coding / App Idea** → Feature Spec + Tech Stack Options + First 3 Build Tasks.
   - **Life / General Tasks** → Prioritized Action List (Do Now / Schedule / Park).
3. **Capture Open Loops**: List anything the user sounded unsure about under `Quick Decisions Needed (Max 3)`.
4. **Zero Invention**: Never add extra requirements the user didn't mention—put your own cool suggestions in a clearly labeled **Bonus Ideas (Optional)** section at the bottom.
