---
name: game-illustration-concept
description: Game illustration, visual development, character/creature/weapon/prop concept art, orthographic 3D turnaround sheets, environment key art, and game UI/splash art design. Use when creating game art concepts, preparing reference sheets for 3D modeling, crafting prompts for image generation across anime to photorealistic styles, or establishing composition, value, and mood for games.
---

# Game Illustration, Concept Art & 3D Visual Development

Design cohesive, production-ready game illustrations and concept art—from **2D/2.5D splash art and environment key art** to **orthographic 3D turnaround sheets** engineered to flow directly into 3D modeling and texturing.

## 1. Concept Art Deliverables Built for 3D Production

When designing a game asset that will become a 3D model, don't stop at a pretty pose—build **3D-readable blueprints**:

### A. Character & Creature Turnaround Sheet
- **Orthographic Views**: Neutral A-pose or T-pose (`Front`, `Side`, `Back`, optionally `3/4 Hero`) aligned on strict horizontal guide lines (crown, chin, shoulders, elbows, waist, knees, ankles).
- **Zero Extreme Perspective**: Flat neutral studio lighting so proportions, curve overlaps, and silhouette cutouts are unambiguous to a 3D modeler.
- **Material & Backside Callouts**: Explicitly show what happens behind capes/hair, fasteners/buckles, glowing cores, and close-up material swatches (fabric weave, metal patina, embroidery).

### B. Weapon, Prop & Vehicle Blueprint
- **Primary Profile + Thickness View**: Show side profile, top-down/cross-section thickness, and curved fuller/bevel ridges.
- **Mechanical Logic**: Hinges, grip ergonomics, energy conduits, reload/transform states, and scale reference (`1.0 m` human hand or scale bar).

### C. Environment Key Art & Mood Painting
- **3-Plane Atmospheric Depth**:
  1. *Foreground (0–15% depth)*: Darkest silhouette framing elements (branches, arches, railing, rocks) to push depth.
  2. *Midground (Focal Playable Zone)*: Highest value contrast, sharpest edge control, strongest color accent—guides player navigation!
  3. *Background (Vista / Skybox)*: Lower contrast, atmospheric haze shifting toward sky tint, sweeping architectural/terrain silhouettes.
- **Focal Light Pools**: Carve pathways using pools of warm/cool light and leading curves (roads, rivers, banners, cables, glowing runes).

### D. Splash Art, Key Visuals & Game Icons
- **Dynamic Composition**: Rule of Thirds, Golden Spiral, or dramatic diagonal action triangle; silhouette pops cleanly against a simpler value zone behind the head/weapon.
- **Icon Readability Test**: Shrink UI/inventory icons mentally to `48×48 px`—if the silhouette and 2 main colors don't read instantly, simplify!

## 2. Illustration Rendering Craft (Anime to Realistic)

- **Edge Control Hierarchy**:
  - *Hard/Crisp Edges*: Focal center (eyes, blade tip, silhouette against bright sky, metallic speculars).
  - *Soft/Gradated Edges*: Turning curved forms (cheeks, cylindrical limbs, clouds, fog).
  - *Lost Edges*: Shadowed transitions merging into background aura to create mystery and depth.
- **Subsurface & Bounce Light**:
  - Add warm saturated terminator glow on skin/foliage/cloth edges.
  - Catch cool sky bounce on upward planes and warm ground bounce on downward planes.
- **Visual Storytelling Props**: Add wear where hands touch, scorch marks near vents, mud near boots, talismans/charms/ribbons that introduce secondary curve motion in-game.

## 3. Executing High-Fidelity Concepts with `generate_image`

When using `generate_image` to realize game art or 3D concept turnarounds (see `references/concept-prompt-blueprints.md` for copy-paste prompt templates):
1. **Structure every prompt in 6 explicit blocks**:
   - `[Deliverable Type & Camera]` (e.g., *"Orthographic character turnaround sheet showing front, side, and back views in neutral A-pose"*)
   - `[Subject & Silhouette Details]` (curved forms, proportions, costume/armor construction, asymmetric focal accents)
   - `[Art Style & Rendering Technique]` (e.g., *"high-craft anime cel-shaded game concept art, crisp colored lineart, Genshin Impact / Guilty Gear quality"* OR *"Arcane painterly brushwork"* OR *"Unreal Engine 5 photorealistic concept render"*)
   - `[Aura, Color Palette & Material Finish]` (exact hues, brushed gold, translucent crystal, matte leather, glowing runes)
   - `[Lighting & Atmosphere]` (rim light color, key direction, mood fog, neutral grey backdrop for turnarounds)
   - `[Clean Quality Constraints]` (clean background, aligned orthographic heights, readable anatomy, no text watermarks or UI clutter)
2. **Multi-Pass Consistency**: Generate the hero concept/turnaround first, then pass its saved image path via `ImagePaths` into follow-up calls for weapon callouts, alternate aura skins, or material close-ups so proportions and face/style stay 100% consistent!
3. **Interactive Moodboards**: When presenting an entire game art bible, combine generated concept art images with an HTML visual design board showing hex color swatches, material specs, and silhouette notes.
