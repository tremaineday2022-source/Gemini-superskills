---
name: 3d-art-direction
description: Artistic 3D design direction, visual understanding, and style/aura translation from anime to photorealism. Use when interpreting user prompts for 3D models, characters, props, weapons, environments, or game assets; establishing visual identity, silhouette hierarchy, shape language, proportions, color/value mood, lighting aura, or translating abstract vibes into concrete 3D production specifications.
---

# 3D Art Direction & Artistic Understanding

Translate any user idea—from a vague vibe or aura to a detailed game brief—into an unmistakable, production-ready 3D visual design across the full spectrum from **anime/cel-shaded** to **stylized painterly** to **cinematic photorealism**.

## 1. Deconstructing User Intent (The 6-Axis Visual Brief)

Whenever a user describes a 3D concept, extract or establish these 6 axes before modeling, illustrating, or texturing:

1. **Subject & Function**: What is it, how is it used/held/worn/inhabited, and what story does its wear tell?
2. **Style Fidelity Tier** (see `references/style-and-aura-matrix.md`):
   - *Tier 1 — Anime / Cel-Shaded*: Clean graphic silhouettes, stepped shadow bands, expressive simplified forms, large eye-to-head ratios, flat-to-gradient surfaces with crisp linework.
   - *Tier 2 — Hand-Painted Stylized* (Ghibli / Arcane / Warcraft / Riot): Chunky beveled forms, painterly surface gradients, color-shifted shadows, exaggerated secondary shapes, readable at camera distance.
   - *Tier 3 — Semi-Realistic / Stylized PBR* (Final Fantasy / Overwatch / Elden Ring): Grounded anatomy and real material response (metal/cloth/skin) paired with heroic proportions, idealized silhouettes, and atmospheric grading.
   - *Tier 4 — Photorealistic PBR*: Real-world scale, micro-surface imperfections (pores, dust, machining marks, fresnel falloff), physically plausible light transport and material reflectance.
3. **Aura & Emotional Mood**: What feeling should radiate off the asset? (e.g., *ethereal divine*, *cursed gothic*, *cozy sunlit*, *cyberpunk electric*, *ancient weathered*, *playful whimsical*, *brutalist industrial*).
4. **Shape Language & Silhouette**:
   - **Circles / S-Curves**: Friendly, organic, agile, mystical, flowing, elegant.
   - **Squares / Chamfered Blocks**: Stable, heavy, reliable, ancient, grounded, architectural.
   - **Triangles / Swept Blades**: Aggressive, fast, dangerous, sharp, chaotic, high-energy.
   - Apply the **70 / 20 / 10 Dominance Rule**: 70% primary shape family, 20% contrasting secondary rhythm, 10% sharp accent focal points.
5. **Form Hierarchy (Big–Medium–Small)**:
   - **Primary (Big)**: Overall silhouette readable as pure black against white from gameplay distance.
   - **Secondary (Medium)**: Functional sub-assemblies (armor plates, trim bands, curved ribs, cloth folds, vents) that guide the eye along flow lines.
   - **Tertiary (Small)**: Micro-details (bolts, engravings, stitching, scratches, glowing runes) clustered near focal zones—never evenly scattered. Preserve **30–40% rest areas** of clean surface so the eye can breathe.
6. **Color, Value & Lighting Script**:
   - **60–30–10 Color Budget**: 60% dominant base (lower saturation), 30% supporting complement/analogous, 10% high-chroma focal accent (often emissive or metallic trim).
   - **Value Grouping**: Keep midtones grouped so focal areas own the highest contrast (brightest light next to deepest dark).
   - **Shadow Hue Shift**: Never shade toward pure black. Shift shadows cooler in warm light (sunlight → blue/violet shadows) and warmer in cool light (moonlight/neon → deep plum/teal shadows).

## 2. Proportion Canons (Anime to Realistic)

| Style | Head-to-Body Ratio | Edge / Bevel Character | Surface Detail Density |
| :--- | :--- | :--- | :--- |
| Chibi / Super-Deformed | 2–3.5 heads | Very soft, bulbous curves | Ultra-clean, large graphic blocks |
| Anime (Shonen / Shojo / Action RPG) | 5.5–7 heads (long legs, slim torso) | Crisp outer contour, smooth inner planes | Low-frequency base + crisp emblem/hair accents |
| Stylized Game (Arcane / Overwatch) | 6.5–7.5 heads (tapered limbs, heroic taper) | Broad sculpted bevels that catch rim light | Medium sculpted planes + painterly brush breakup |
| Heroic Semi-Realistic | 7.5–8 heads | Realistic chamfers with slight readability boost | Balanced PBR + stylized storytelling wear |
| Photorealistic | 7.2–8 heads (anatomical variation) | Micro-radius real-world fillets (0.5–3 mm) | High-frequency micro-roughness, pores, imperfections |

## 3. Curve & Flow Aesthetics ("Visual Rhythm")

Great 3D designs feel alive because their curves obey rhythmic flow:
- **CS-Curves (C-curves & S-curves)**: Avoid dead straight lines in organic or heroic designs; pair a **taut straight/shallow arc** against a **generous sweeping curve** (straight-against-curve contrast).
- **Taper & Pinch**: Vary cross-sectional thickness along every curved element (horns, blades, hair locks, cape hems, sci-fi cowlings, furniture legs)—thick at the root/anchor, pinched at transitions, flared or crisply tapered at tips.
- **Line of Action**: Align structural ribs, cloth folds, ornament filigree, and emissive conduits so they lead the viewer's eye toward the primary focal point (face, core gem, blade edge, cockpit).
- **Negative Space**: Deliberate cutouts, floating rings, gaps between armor plates, and curved arches make silhouettes iconic from 360 degrees.

## 4. Aura Translation Framework

When a user asks for a specific *aura* or *theme*, map it across 4 concrete levers (full catalog in `references/style-and-aura-matrix.md`):
1. **Material Palette** (base reflectance, roughness spread, translucency, metallic accents)
2. **Curve & Edge Language** (razor-sharp vs sweeping baroque vs worn organic vs brutalist chamfer)
3. **Lighting & Rim Signature** (key color temp, rim hue/intensity, subsurface glow, bloom threshold)
4. **Atmospheric Storytelling** (emissive veins, dust/mist, patina/verdigris, runes, micro-scratches, iridescence)

## 5. Standard Art Direction Deliverable Workflow

When starting a new 3D asset or scene with a user:
1. **Confirm Vision Concisely**: Summarize Subject, Style Tier, Aura, Shape Language, Color Palette (hex codes), and Target Use (game engine, showcase render, 3D print, interactive WebGL).
2. **Produce Visual Spec / Breakdown**: Define Primary/Secondary/Tertiary forms, material IDs (each with Albedo/Roughness/Metallic/Emissive targets), and curve flow notes.
3. **Hand Off Cleanly**:
   - Need 2D concept/turnaround first? → Use `game-illustration-concept`.
   - Building the 3D geometry/curves? → Use `3d-modeling-curves`.
   - Crafting textures/materials? → Use `3d-texture-pbr-design`.
   - Shaders, lighting, rigging, or game engine setup? → Use `game-dev-3d-shaders`.

Consult `references/style-and-aura-matrix.md` whenever selecting exact palettes, roughness ranges, lighting setups, or anime-to-realistic conversion rules.
