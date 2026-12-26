---
name: game-dev-3d-shaders
description: Real-time 3D game development, game-ready asset optimization (LODs, budgets, rigging, collision), custom shaders (anime cel/toon, SDF face lighting, inverted-hull outlines, PBR, Fresnel aura VFX, dissolve, stylized water/foliage), and lighting/look-dev for Three.js/WebGL, Unity, Unreal Engine, and Godot. Use when making 3D assets game-ready, writing shaders, building real-time 3D scenes, or tuning atmosphere and aura in-engine.
---

# Game Development, Shaders & Real-Time 3D Engine Mastery

Turn 3D models and textures into buttery-smooth, visually breathtaking real-time game assets and interactive worlds across **Three.js / WebGL**, **Godot 4**, **Unity (URP/HDRP)**, and **Unreal Engine 5**.

## 1. Real-Time Game Asset Budgets & Optimization

### Polycount & Texture Reference Targets
| Asset Class | Mobile / WebGL | Stylized Indie / AA | AAA PC / Console | Texture Size |
| :--- | :--- | :--- | :--- | :--- |
| **Hero Character (LOD0)** | 8k – 20k tris | 25k – 60k tris | 80k – 150k tris | 2×2048 or 1×4096 |
| **Hero Weapon (FPS/Action)** | 2k – 6k tris | 6k – 18k tris | 20k – 45k tris | 1×2048 |
| **Medium Prop** | 300 – 1.5k tris | 1.5k – 5k tris | 5k – 15k tris | 1×1024 or Trim Sheet |
| **Modular Environment Kit** | 200 – 1k tris | 1k – 4k tris | 4k – 12k tris | Shared Trim Sheet (2048) |

### Optimization Rules That Keep Visuals Sharp
- **LOD Chain**: Generate `LOD0 (100%)` → `LOD1 (50%)` → `LOD2 (25%)` → `LOD3 (10% / billboard)` preserving outer curved silhouettes first and collapsing flat interior loops first.
- **Draw-Call Hygiene**: Keep each hero prop to `1–2` materials; pack environment props onto shared **Trim Sheets** or **Texture Atlases**; use **GPU Instancing** for foliage, rocks, pillars, and debris.
- **Channel Packing**: Always combine AO + Roughness + Metallic into a single `ORM` (or Unity `MaskMap`) texture.
- **Collision Meshes**: Author simplified convex hulls (`UCX_` prefix for Unreal, `-col` suffix for Godot) — never run physics on high-poly curved meshes!

## 2. Rigging, Skinning & Deformation Standards

- **Clean Skeleton Naming**: Root at `(0,0,0)` on floor → `Hips` → `Spine/Spine1/Chest` → `Neck/Head` + mirrored `Left/Right` limbs (`Shoulder/Clavicle`, `UpperArm`, `LowerArm`, `Hand`, `UpperLeg`, `LowerLeg`, `Foot`, `Toe`).
- **Twist Bones**: Add forearm and upper-arm twist bones (`50%` rotation distribution) to prevent "candy-wrapper" wrist collapse.
- **Secondary Curve Dynamics**: Add spring/jiggle bone chains (`3–5` bones) for anime hair locks, capes, ribbons, tails, and weapon charms so curves flow physically with motion!
- **Weighting Discipline**: Max `4` bone influences per vertex (GPU skinning standard); normalize weights to `1.0`; keep rigid armor plates `100%` weighted to a single bone so metal never stretches like rubber.
- **Facial Rigging**: Combine jaw/eye bones with clean **Blendshapes / Morph Targets** (`blink`, `smile`, `frown`, `brow_angry`, `A/I/U/E/O` anime visemes or 52 ARKit shapes).

## 3. Real-Time Shader & Look-Dev Mastery

Consult `references/shader-snippets.md` for ready-to-use GLSL / Three.js, Godot, and Unity HLSL implementations of:

1. **Anime / Cel-Shaded Shader**:
   - Crisp `smoothstep` shadow threshold on `dot(N, L)` with controllable terminator softness (`0.02` crisp anime → `0.15` soft Ghibli).
   - **Color-Tinted Shadow Map** (mix `albedo * shadowTint` instead of grey darkening) + warm terminator scatter band (`1.0 - abs(ndotl - threshold)`).
   - **View-Dependent Rim Light** gated by directional light (`pow(1.0 - max(dot(N, V), 0.0), rimPower) * smoothstep(...)`) so rim glow hugs the lit silhouette.
   - **Stylized Specular Cut**: Crisp step highlight for gems/metal/anime eyes.
2. **Inverted-Hull Anime Outlines**:
   - Duplicate/second-pass back-face culled mesh extruded along **averaged smooth normals** (`vertex + smoothNormal * width * distanceScale`) to avoid split-edge outline gaps at sharp corners; tint outline to `0.25 * albedo` (dark harmonious ink, never flat `#000000`).
3. **Anime Face SDF Shading**:
   - Sample a baked facial Signed Distance Field threshold map flipped by `sign(dot(lightDirXZ, faceRight))` so face shadows glide like hand-drawn animation at every camera angle.
4. **Aura, Magic & Sci-Fi VFX Shaders**:
   - **Fresnel Energy Aura / Shield**: Additive rim fresnel × scrolling dual-layer Voronoi/simplex noise × vertical pulse wave.
   - **Magical / Cyber Dissolve**: Compare procedural noise to `_Dissolve` threshold (`discard` below), emit bright HDR aura edge band (`edgeWidth = 0.06`) right along the cut!
   - **Stylized Wind Foliage**: World-space sine displacement in vertex shader weighted by vertex color `R` (0 at trunk/root, 1 at leaf tips).

## 4. Real-Time Lighting & Atmosphere Recipes

- **3-Point Studio + Aura Rim**:
  1. *Key Light* (directional, warm or theme-tinted, casts soft PCF shadows, `45°` azimuth / `35°` elevation).
  2. *Fill / Sky Hemisphere Light* (opposite cooler hue, `25–35%` intensity, no shadows).
  3. *Silhouette Rim Light* (behind subject, high-chroma aura hue, crisp outline separation).
- **Color Management & Post-Processing**:
  - Always render in **Linear color space** and finish with **AgX** or **ACES Filmic** tone mapping (prevents saturated anime/neon hues from clipping to harsh flat primaries).
  - Add selective **Bloom** (`threshold > 1.0`, soft radius) driven exclusively by HDR emissive surfaces (`emissiveIntensity = 1.5–4.0`) so auras genuinely radiate light.
  - Use exponential height/distance **Fog** tinted to the horizon sky color for instant scale and cinematic depth.
