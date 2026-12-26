---
name: media-character-and-style-consistency
description: Maintaining strict character face, outfit, proportion, and art-style consistency across multiple AI-generated shots, comic panels, game assets, and video frames using reference anchors, identity locks, expression sheets, and IP-Adapter/ControlNet/LoRA workflows. Use when generating multi-shot series with the same recurring character or brand style.
---

# Character & Style Consistency Across Multi-Shot Visuals

The hardest challenge in AI visual media is keeping the **exact same character, outfit, scars, weapon, and art style** recognizable across 10 different angles, scenes, and emotions.

## 1. The Anchor-First Pipeline (Never Freestyle Every Shot!)

1. **Step 1 — Generate the Master Identity Sheet First**:
   - Create a clean, flat-lit **Character Turnaround / Identity Anchor** (front, 3/4, profile + clear close-up face) on a neutral mid-grey background BEFORE generating any dramatic action scenes.
2. **Step 2 — Lock 5 Non-Negotiable Visual Identifiers**:
   - Write a reusable **Identity Token Block** (`2–3` concise lines) pasted verbatim into every scene prompt: exact hair silhouette/color, eye color, distinctive scar/accessory, signature silhouette garment + exact hex/color anchors, and fixed art style string.
3. **Step 3 — Pass the Anchor Image Directly (`ImagePaths` / `--cref` / IP-Adapter / Omni-Ref)**:
   - Feed the Master Identity Sheet into every downstream generation and change **only** the Pose, Camera Angle, Expression, and Environment—never re-describe the face differently!
4. **Step 4 — Inpaint / Edit Instead of Full Rerolls**:
   - When 90% of an image is perfect except a hand, emblem, or prop, perform a targeted image-to-image edit preserving composition and lighting rather than rolling from scratch.

## 2. Technical Consistency Stack (ComfyUI / Flux / SD)

- **Pose & Geometry Lock**: ControlNet (`OpenPose` for anatomy/action, `Depth` / `Canny` for 3D greybox-to-illustration paintover!).
- **Face / Identity Lock**: `PuLID` / `IP-Adapter FaceID` / `InstantID` or a dedicated `15–25`-image custom **Character LoRA** (`rank 16–32`).
- **Style Lock**: `IP-Adapter Style` / Midjourney `--sref` / consistent master style phrase across the entire board.

Consult `references/consistency-workflows-and-anchors.md` for reusable Identity Anchor templates.
