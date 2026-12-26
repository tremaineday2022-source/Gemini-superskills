# 3D Design, Texturing, Game Illustration, Shaders & Spatial QA Skills Suite

A modular 6-skill production library covering the complete creative and technical 3D pipeline—from translating any artistic vibe or aura ("anime to realistic") into concrete design specs, to curved 3D mesh generation, seamless PBR/stylized textures, game concept illustration, real-time game shaders, and **automated zero-clipping 3D spatial collision QA**.

## Quick Selection Guide
- **Fast Drop-In:** `QUICK_START_UNIVERSAL_3D_PROMPT.md`
- **Full Master Knowledge File:** `ALL_3D_SKILLS_MASTER_PROMPT.md`
- **Portable Archive:** `3d-design-skills-bundle.zip`

## Included Skills

1. **[`3d-art-direction`](./3d-art-direction/SKILL.md)**
   - Translates abstract vibes, themes, and auras into 6-axis 3D production briefs (silhouette hierarchy, shape language, proportion canons from chibi/anime to photorealistic, CS-curve rhythm, color/value grouping, and lighting mood scripts).
   - Reference: [`references/style-and-aura-matrix.md`](./3d-art-direction/references/style-and-aura-matrix.md)

2. **[`3d-modeling-curves`](./3d-modeling-curves/SKILL.md)**
   - Parametric curve design (Cubic Bézier, Centripetal Catmull-Rom, twist-free Rotation-Minimizing/Bishop frames), sweeps, lathes, lofts, quad topology, Blender `bpy` recipes, and interactive WebGL/Three.js previews.
   - Reference: [`references/topology-and-curve-patterns.md`](./3d-modeling-curves/references/topology-and-curve-patterns.md)
   - Executable Toolkit: [`scripts/curve_mesh_toolkit.py`](./3d-modeling-curves/scripts/curve_mesh_toolkit.py) — generates UV-mapped, smooth-normal `.obj` and `.gltf` 3D curved models with zero external dependencies.

3. **[`3d-texture-pbr-design`](./3d-texture-pbr-design/SKILL.md)**
   - Calibrated PBR Metallic/Roughness & stylized/anime hand-painted texturing, seamless tiling, UV padding, texel density, trim sheets, OpenGL/DirectX normals, and ORM/MaskMap channel packing.
   - Reference: [`references/pbr-and-stylized-material-library.md`](./3d-texture-pbr-design/references/pbr-and-stylized-material-library.md)
   - Executable Generator: [`scripts/generate_pbr_textures.py`](./3d-texture-pbr-design/scripts/generate_pbr_textures.py) — synthesizes seamless Albedo, Normal, Roughness, Metallic, Height, AO, ORM, and Emissive texture suites across 8 material presets and 3 styles (`realistic`, `stylized`, `anime`).

4. **[`game-illustration-concept`](./game-illustration-concept/SKILL.md)**
   - Game visual development, 3D-ready orthographic character/weapon turnaround sheets, 3-plane environment key art, icon/splash composition, and multi-pass `generate_image` prompt craft.
   - Reference: [`references/concept-prompt-blueprints.md`](./game-illustration-concept/references/concept-prompt-blueprints.md)

5. **[`game-dev-3d-shaders`](./game-dev-3d-shaders/SKILL.md)**
   - Game-ready polycount/LOD/draw-call budgets, rigging & secondary curve dynamics, custom real-time shaders (Anime Cel/Toon, Inverted-Hull outlines, SDF face lighting, Fresnel Aura/Dissolve VFX), and linear/AgX/ACES lighting setups for Three.js, Godot, Unity, and Unreal Engine.
   - Reference: [`references/shader-snippets.md`](./game-dev-3d-shaders/references/shader-snippets.md)

6. **[`3d-spatial-qa-and-collision-audit`](./3d-spatial-qa-and-collision-audit/SKILL.md)**
   - Mandatory zero-clipping 3D spatial QA: semantic Keep-Out Envelopes (windows + open shutters, doors, stair headroom, hoist/rotor sweeps), pier-anchored structural load paths, anti-Z-fighting offsets, and close-up verification checklists.
   - Reference: [`references/architectural-clearance-and-clash-matrix.md`](./3d-spatial-qa-and-collision-audit/references/architectural-clearance-and-clash-matrix.md)
   - Executable Auditor: [`scripts/mesh_spatial_qa_audit.py`](./3d-spatial-qa-and-collision-audit/scripts/mesh_spatial_qa_audit.py) — exact 3D SAT triangle-vs-AABB clash detector + floating-prop & mesh-hygiene validator for `.glb`, `.obj`, and live Python generators.
