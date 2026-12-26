---
name: 3d-texture-pbr-design
description: Texture design, procedural PBR texture synthesis, stylized and anime hand-painted texturing, UV unwrapping, texel density, seamless tiling, trim sheets, and channel packing. Use when designing or generating textures (Albedo/BaseColor, Normal, Roughness, Metallic, AO, Height, Emissive, ORM), matching any artistic style or aura from anime cel-shaded to photorealistic PBR, or preparing game-ready texture maps.
---

# 3D Texture Design, Procedural PBR & Stylized Texturing

Create seamless, expressive, engine-ready textures for any material, theme, or aura—spanning **photorealistic PBR**, **stylized hand-painted (Arcane / Ghibli / Riot)**, and **anime cel-shaded** pipelines.

## 1. Physically Based Rendering (PBR) Rules — Metallic/Roughness

Every realistic or stylized-PBR surface obeys energy conservation and calibrated value ranges (see `references/pbr-and-stylized-material-library.md`):

- **Albedo / BaseColor (sRGB)**:
  - **De-lit**: Remove directional shadows and strong highlights (bake only subtle micro-cavity tint if stylized).
  - **Dielectrics (Non-Metals)**: Never darker than `#2E2E2E` (`~30–50 sRGB`, even coal/charcoal) and never brighter than `#EAEAEA` (`~235 sRGB`, even fresh snow). Pure black (`0`) or pure white (`255`) breaks lighting!
  - **Metals**: Albedo holds the **specular reflectance tint** and is typically bright (`180–255 sRGB`).
- **Metallic (Linear)**: Primarily binary (`0.0` dielectric or `1.0` raw metal). Intermediate values (`0.2–0.8`) are valid *only* at transition edges (paint chipping over steel, thin dust/oxide layers).
- **Roughness (Linear — THE Storytelling Map)**:
  - Controls micro-surface scatter (`0.0` mirror → `1.0` chalk).
  - Real materials are **never flat single-value roughness**: layer broad variation (fingerprints, polishing, rain dampness, edge burnishing, dusty crevices) so light glides naturally across curved surfaces.
- **Normal Map (Linear Tangent Space)**:
  - **OpenGL (`+Y` Green Up)**: Blender, Three.js, glTF 2.0, Unity, Godot.
  - **DirectX (`-Y` Green Down)**: Unreal Engine, Substance default DX, 3ds Max.
  - *Quick conversion*: Invert the Green (`G`) channel (`255 - G`). Never convert normal maps from sRGB!
- **Ambient Occlusion (Linear)**: Multiplies indirect ambient light inside crevices, joints, and seams—never kills direct sunlight.
- **Height / Displacement (Linear)**: Mid-grey `0.5` neutral; drives parallax occlusion (POM), micro-tessellation, and procedural Normal generation.
- **Special Maps**:
  - **Emissive (sRGB / HDR)**: Self-lit runes, neon trims, lava veins, anime energy cores. Keep unlit regions strictly `#000000`.
  - **Clearcoat**: Car lacquer, wet stone, glazed ceramic, polished cyber armor (`coat=1.0`, `coatRoughness=0.05–0.15`).
  - **Subsurface Scattering (SSS)**: Skin, ears, wax, jade, glowing crystals, backlit anime foliage.
  - **Anisotropy**: Brushed metal, silk, vinyl grooves, **anime hair angel-ring highlights**.

## 2. Stylized & Anime Texturing Craft

### Hand-Painted Stylized (Ghibli / Arcane / Riot Style)
1. **Top-Down Value Gradient**: Gently lighten the top of objects and deepen/cool the bottom so characters & props feel grounded even under flat game lighting.
2. **Color-Shifted AO & Curvature**: Tint AO crevices with warm-deep or cool-saturated hues (e.g., teal/indigo in sunlit stone, crimson/plum in warm skin)—never muddy grey.
3. **Edge Highlighting**: Paint crisp, slightly warmer/brighter accents along convex bevel edges (`curvature > 0.5`) to make silhouette chunks pop.
4. **Brushstroke Directionality**: Align painterly strokes with the 3D surface flow (along cloth tension, muscle fiber, wood grain, or armor curve).

### Anime / Cel-Shaded Texturing
- **Clean Value Blocks**: High clarity, minimal high-frequency photo noise—let the silhouette, crisp shadow ramp, and inked details carry the look.
- **Shadow Map / Tint Mask**: Author a dedicated shadow-color texture (e.g., peach skin → warm coral-pink shadow; white cloth → soft periwinkle shadow) instead of darkening albedo linearly.
- **MatCap & Specular Mask**: Paint a specular intensity mask (`R`) and sharpness/metallic mask (`G`) so anime gems, leather straps, and gold buckles flash crisp cel highlights.
- **Hair Texture Strip**: Vertical root-to-tip gradient + subtle fine strand lines + dedicated anisotropic highlight band mask aligned to straightened vertical UVs.
- **Anime Face SDF Map**: Store a directional Signed Distance Field grayscale threshold map so face shadows sweep cleanly across the nose and cheek without ugly polygonal shadow acne.

## 3. Seamless Tiling, Trim Sheets & UV Discipline

- **Seamless Procedural Math**: Always evaluate periodic noise over a 4D torus (`cos(2πu), sin(2πu), cos(2πv), sin(2πv)`) or tile-wrapped grid coordinates (`x % period`, `y % period`) so textures tile infinitely with **zero visible seams**.
- **UV Padding (Bleed) by Resolution**:
  - `512×512`: `4 px` | `1024×1024`: `8 px` | `2048×2048`: `16 px` | `4096×4096`: `32 px`
  - Prevents mipmap edge bleeding at grazing angles and distance.
- **Texel Density (TD)**: $\text{TD} = \frac{\text{Texture Resolution (px)}}{\text{World UV Span (m)}}$.
  - Standard targets: First-person hero props `10.24 px/cm` (`1024 px/m`); Third-person environment `5.12 px/cm` (`512 px/m`); Mobile stylized `2.56 px/cm`.
- **Trim Sheets**: Pack horizontal tiling strips (ornate cornice, beveled metal border, rivets, leather strap, rune band, plain panel) into one `2048×2048` texture to texture dozens of curved/architectural assets with a single draw call!
- **Engine Channel Packing**:
  - **Unreal / glTF / Godot (`ORM`)**: `R = AO`, `G = Roughness`, `B = Metallic`.
  - **Unity HDRP (`MaskMap`)**: `R = Metallic`, `G = AO`, `B = Detail Mask`, `A = Smoothness (1 - Roughness)`.

## 4. Bundled Procedural Seamless PBR & Stylized Texture Generator

Use `scripts/generate_pbr_textures.py` (Python 3 + Pillow) to instantly generate full tileable texture suites (`albedo.png`, `normal.png`, `roughness.png`, `metallic.png`, `height.png`, `ao.png`, `orm.png`, plus optional `emissive.png`):
- Presets: `stone_brick`, `brushed_metal`, `wood_grain`, `anime_cel_fabric`, `obsidian_runes`, `organic_scales`, `stylized_plaster`, `cyber_hex_panel`.
- Style Modes: `--style realistic`, `--style stylized`, `--style anime`.
- Custom Palette / Aura: Pass `--primary "#HEX"`, `--secondary "#HEX"`, `--accent "#HEX"`, `--normal-format opengl|directx`.
- Example:
  ```bash
  python3 scripts/generate_pbr_textures.py --preset obsidian_runes --style stylized --size 512 --primary "#1D1E26" --secondary "#35384A" --accent "#00F0FF" --out-dir ./textures/obsidian_runes
  ```

Consult `references/pbr-and-stylized-material-library.md` for calibrated physical & stylized recipes across 25+ materials.
