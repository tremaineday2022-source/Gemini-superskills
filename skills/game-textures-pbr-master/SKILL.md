---
name: game-textures-pbr-master
description: Creates, configures, and optimizes 3D game textures, 100% free CC0 PBR material maps (Albedo, NormalGL, Roughness/Smoothness, Metallic, AO, Height), Unity URP/HDRP channel packing, and procedural Blender shaders for Mobile and PC games. Use when sourcing free CC0 textures (Poly Haven, ambientCG, Kenney), packing Unity maps, baking AI 3D UVs, or invoking !mobile, !pc, !shader, or !polyhaven. Do not use for 2D web CSS styling or non-3D tasks.
---

# Game Textures & Free PBR Master (Mobile & PC)

## 1. 100% Free CC0 Texture & Asset Sources (Commercial-Safe)
Always prioritize zero-cost, license-safe sources before paid packs:
- **Poly Haven** (`polyhaven.com`) — Top pick for photoreal PBR textures, HDRIs, and models. Integrates directly inside **Blender MCP** (enable the Poly Haven checkbox in Blender's MCP tab for 1-prompt imports).
- **ambientCG** (`ambientcg.com`) — Huge library of free CC0 PBR material sets (1K–8K).
- **Kenney** (`kenney.nl`) & **Quaternius** (`quaternius.com`) — Clean, mobile-ready low-poly stylized assets and textures.
- **Blender Procedural Nodes** — Zero-download, infinite-resolution materials baked down to lightweight image maps for Unity.

## 2. Mobile vs. PC Game Budgets (Always Respect Target)
| Target | Texture Size | Draw Calls / Material Strategy | Tri Budget (Prop / Hero) |
| :--- | :--- | :--- | :--- |
| **Android / Mobile** | 512px–1024px (2K hero max), ASTC compression | Texture atlases, shared trim sheets, simple URP Lit/Simple Lit | 300–2k / 5k–15k |
| **PC / Console** | 2K–4K, BC7 compression | Full PBR (Albedo, Normal, Mask Map), detail maps, LOD0–LOD2 | 2k–15k / 25k–80k |

## 3. Unity Channel Packing & Blender Bake Verification Checklist
1. **Unity URP Standard Lit:** Pack Smoothness into the **Alpha channel** of the Metallic map (Blender uses **Roughness**, so invert: `Smoothness = 1 - Roughness`).
2. **Unity HDRP Mask Map:** `R = Metallic`, `G = Ambient Occlusion`, `B = Detail Mask`, `A = Smoothness`.
3. **Normal Maps:** Blender defaults to **OpenGL (`+Y`)**, which matches Unity! (When downloading from ambientCG/Poly Haven, always verify `NormalGL`, NOT `NormalDX`.)
4. **Baking AI-Generated 3D Models:** Re-bake messy AI UV islands onto a single clean UV atlas (1024px mobile / 2048px PC) and inspect seams in Material Preview before Unity import.

## Quick Commands
- `!mobile` — Lock all texture sizes, shaders, and poly budgets to smooth Mobile 60/120 FPS.
- `!pc` — Target crisp PC URP/HDRP fidelity with LOD recommendations.
- `!shader <material>` — Output a clean Blender `bpy` procedural Shader Node setup + Unity bake verification steps.
- `!polyhaven <vibe>` — Give exact search terms and Blender MCP prompts to pull matching free CC0 textures + HDRIs.
