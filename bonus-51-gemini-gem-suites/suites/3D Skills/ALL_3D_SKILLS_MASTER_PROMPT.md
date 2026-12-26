# Universal 3D Design, Curves, PBR Textures, Game Shaders & Spatial QA AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: 3d-art-direction -->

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

### Reference: `3d-art-direction/references/style-and-aura-matrix.md`

# Style & Aura Reference Matrix (Anime to Photorealistic)

Use this matrix to translate any theme, genre, or emotional aura into concrete 3D modeling, texturing, and lighting parameters.

## 1. Style Spectrum Comparison

| Attribute | Anime / Cel-Shaded | Hand-Painted Stylized | Stylized PBR (AA/AAA) | Photorealistic PBR |
| :--- | :--- | :--- | :--- | :--- |
| **Normal Detail** | Minimal; clean smooth normals + custom face SDF | Sculpted broad planes, low micro-noise | Clean bevels + medium surface grain | Full multi-scale micro-normals (pores, fibers, scratches) |
| **Roughness Range** | Controlled via specular mask/ramp (sharp anime highlight) | Broad mid-range (0.45–0.85), painted specular cues | Exaggerated contrast (0.15–0.90) for material pop | Physically measured real-world values |
| **Outlines / Edges** | Inverted-hull / Fresnel / ink lines (dark tinted, never pure `#000000`) | Painted light-catching edge highlights | Crisp beveled edges catching rim lights | Micro-chamfered fillets + natural fresnel specular |
| **Shadow Rendering** | 1–2 crisp stepped shadow bands + warm terminator tint | Soft painted ambient gradient + saturated shadow bounce | Soft PBR shadows + boosted colored fill/rim | Physically accurate GI, soft penumbras, bounced radiance |
| **Color Saturation** | High clarity, clean hue separation, pastel-to-vibrant | Rich mid-high saturation, painterly hue vibration | Controlled base + vivid focal emissives | Grounded natural albedo (rarely > 80% saturation) |
| **Reference Anchors** | Genshin Impact, Guilty Gear Strive, Makoto Shinkai, Studio Ghibli | Arcane, League of Legends, Sea of Thieves, Overwatch | Elden Ring, Final Fantasy VII Remake, Monster Hunter | Unreal Engine 5 ArchViz, Gran Turismo, Cinema VFX |

## 2. Aura & Theme Presets

### Ethereal / Celestial / Divine
- **Shape Language**: Sweeping S-curves, floating concentric halos, tapered wing-like fins, delicate filigree cutouts.
- **Palette**: Alabaster pearl (`#F4F1EA`), celestial gold (`#E6C068`), astral cyan (`#6EE7FF`), deep twilight indigo (`#1A1E3B`).
- **Materials**: Satin porcelain (roughness `0.25–0.38`), brushed warm gold (metallic `1.0`, roughness `0.20`), translucent opalescent crystal (IOR `1.54`, subtle iridescence).
- **Lighting**: High cool-white key + strong golden-cyan rim light + soft bloom (`threshold ~1.0`) + volumetric god rays.

### Dark Fantasy / Cursed Gothic
- **Shape Language**: Pointed ogive arches, thorny asymmetrical silhouettes, eroded stone edges, elongated spires, tattered cloth curves.
- **Palette**: Ash slate (`#2B2D33`), tarnished bronze (`#6E573E`), dried crimson (`#6B1D24`), sickly soul-ember (`#3CE0B5` or `#E85D2A`).
- **Materials**: Pitted forged iron (roughness `0.45–0.75`, cavity rust), cracked aged limestone, oiled worn leather, faint subsurface ember glow inside fissures.
- **Lighting**: Dramatic low-angle moonlight (`#8DA9D4`) + warm localized torch/ember bounce (`#FF7A2F`) + heavy distance fog.

### Cyberpunk / Neon Sci-Fi
- **Shape Language**: Sleek aerodynamic spline cowlings fused with industrial chamfered panels, exposed cable sweeps, layered armor seams.
- **Palette**: Carbon matte (`#181B22`), gunmetal titanium (`#4A5464`), electric magenta (`#FF2A85`), cyber cyan (`#00F0FF`), caution amber (`#FFB800`).
- **Materials**: Clearcoat painted composite (`clearcoat 1.0`, roughness `0.15`), anodized aluminum, wet rain-streaked asphalt (roughness `0.08–0.35`), crisp emissive LED strips & holographic shaders.
- **Lighting**: Dark overcast ambient + dual contrasting neon area/rim lights (magenta left, cyan right) + crisp specular reflections.

### Cozy Stylized / Ghibli / Pastoral Fantasy
- **Shape Language**: Gently irregular hand-crafted curves, soft rounded bevels, asymmetrical rooflines, plump foliage clusters.
- **Palette**: Sunlit cream (`#FFF3D6`), sage moss (`#78A367`), terracotta (`#C96D4B`), sky cerulean (`#63B3ED`), warm walnut (`#6B442A`).
- **Materials**: Matte painted plaster (roughness `0.75–0.90`), warm hand-carved wood, woven linen, soft gradient foliage with backlit translucency.
- **Lighting**: Warm golden afternoon sun (`#FFE2A8`), soft sky-blue ambient bounce (`#8CC0FF`), gentle warm rim, low-contrast airy shadows.

### Shonen Anime / Vibrant Action Game
- **Shape Language**: Razor-clean dynamic diagonals, bold silhouette spikes, sweeping ribbon/scarf arcs, stylized layered hair locks.
- **Palette**: Crisp ivory (`#F7F8FC`), cobalt (`#2B59FF`), flame vermilion (`#FF4733`), gold trim (`#FFD147`), deep ink navy (`#14182E`).
- **Materials**: Cel-shaded base with crisp 2-tone ramp, anisotropic hair angel-ring sheen, high-contrast metallic specular dots, selective emissive energy trails.
- **Lighting**: Strong directional key light aligned for graphic shadow shapes + crisp colored rim light + subtle halftone/bloom accents.

### Brutalist / Tactical Hard-Surface Realism
- **Shape Language**: Functional chamfers, recessed panel gaps, load-bearing ribs, concentric mechanical collars, subtle industrial ergonomics.
- **Palette**: Olive drab (`#4A5240`), parkerized steel (`#31363B`), matte polymer (`#232528`), brass accents (`#B5924C`), stencil white (`#D8D6CE`).
- **Materials**: Micro-pebbled polymer (roughness `0.55–0.68`), directional brushed steel (anisotropic), edge-worn powder-coated paint revealing bare metal underneath, subtle oil/grease smudges (`roughness 0.25`) near joints.
- **Lighting**: Neutral studio HDRI or overcast outdoor sky + strong directional grazing light to reveal micro-normal & roughness contrast.

## 3. Translating Between Anime and Realistic

When converting the *same* asset between styles:
- **Realistic → Anime**: Simplify micro-noise into clean value gradients; exaggerate silhouette taper by 20–35%; merge small surface bumps into graphic color shapes; raise shadow value & tint shadow hue; replace physical specular scatter with sharp stylized highlight bands; add tinted contour lines.
- **Anime → Realistic**: Ground proportions and structural thickness (give thin anime cloth/armor real physical thickness and seam construction); replace flat color regions with physically woven/forged micro-textures; convert drawn specular streaks into true roughness/anisotropy variation; add subtle asymmetry, fastener logic, contact AO, and micro-bevels everywhere.

---

<!-- SKILL: 3d-modeling-curves -->

---
name: 3d-modeling-curves
description: Precision 3D modeling, parametric curve design, organic and hard-surface mesh creation, clean quad topology, Blender Python (bpy) automation, procedural OBJ/glTF mesh generation, and interactive Three.js 3D previews. Use when creating 3D models, curved geometry (splines, lofts, sweeps, lathes, horns, blades, hair locks, sci-fi hulls, architectural arches, vehicles, jewelry, stylized or realistic props), fixing topology, or writing 3D generation scripts.
---

# 3D Modeling, Curve Design & Procedural Mesh Craft

Build clean, silhouette-accurate 3D geometry—especially fluid **curved designs** (organic ribbons, horns, swept blades, stylized anime hair locks, gothic arches, ergonomic sci-fi hulls, jewelry filigree, and precision hard-surface assemblies)—with production-grade topology and real exportable meshes (`.obj`, `.gltf`, Blender `.py`, and interactive WebGL/Three.js previews).

## 1. Mastering 3D Curve Design

Great curves are mathematically smooth, twist-free, and rhythmically tapered.

### Choosing the Right Curve Primitive
- **Cubic Bézier**: Best for artistic silhouette control (explicit anchor points + tangent handles). Ideal for weapons, armor trims, arches, automotive lines, and UI/emblem bevels.
- **Centripetal Catmull-Rom Spline** ($\alpha = 0.5$): Interpolates directly through control waypoints without cusps or self-intersections. Ideal for organic paths: vines, cables, hair strands, dragon tails, flowing capes, rivers.
- **NURBS / B-Spline**: Smooth $C^2$ curvature continuity (`G2` / `G3` highlight flow) for industrial design, vehicles, aircraft cowlings, and smooth sci-fi shells.

### Twist-Free Sweeping: Always Use Rotation-Minimizing (Bishop) Frames
- **Never** rely on naive Frenet-Serret frames (`T, N, B`) for 3D sweeps—when a curve passes through an inflection point (straightens out), the Frenet normal flips 180°, causing ugly pinched kinks.
- **Always** use **Parallel Transport / Double-Reflection Rotation-Minimizing Frames (RMF)** to propagate the cross-section frame smoothly along the curve, then apply any intentional artistic `twist(t)` smoothly on top.

### Essential Curve-to-Surface Operations
1. **Sweep / Extrude along Rail**: Move a 2D cross-section (circle, tapered diamond blade, fluted star, gothic rib, rounded rectangle, crescent hair lock) along a 3D spline with `scale(t)` taper curve and `twist(t)` roll curve.
2. **Lathe / Revolve**: Spin a 2D profile spline around an axis (chalices, potions, chess pieces, columns, thruster nozzles, vases, stylized lantern domes).
3. **Multi-Profile Lofting**: Interpolate smoothly between distinct cross-section curves at stations along a guide rail (sword fuller transitioning into tip, boat hull, ergonomic grip, pauldron armor).
4. **Surface Offset / Solidify**: Give curved shells real thickness (`solidify`) with chamfered rims so silhouettes catch specular rim light cleanly.

## 2. Clean Topology & Subdivision Rules

Whether authoring in Blender `bpy`, procedural Python, or guiding manual modeling (see `references/topology-and-curve-patterns.md`):

- **All-Quads Priority**: Aim for clean quads (`4-sided faces`) everywhere, especially on curved surfaces that subdivide or deform. Confine triangles to flat hidden caps or game-engine triangulated exports; avoid n-gons on curved/deforming areas.
- **Support / Holding Edges**: On Sub-D hard-surface models, bracket crisp creases with tight bevel loops (`2–3 segments`) or weighted crease edges so highlights roll smoothly instead of looking razor-fake.
- **Pole Placement**: Keep 5-edge (E-pole) and 3-edge (N-pole) vertices off high-curvature silhouette bends and away from joints; place them on flatter areas so shading stays artifact-free.
- **Deformation Loops**: Place concentric edge rings around eyes, mouths, shoulders, elbows, knees, and fingers (3-loop joint collapse structure) for clean rigging.
- **Consistent Normals & Scale**: Always work in real-world metric units (`1 unit = 1 meter`), apply transforms (`Ctrl+A` / scale `1,1,1`), orient outward-facing normals, and keep manifold (watertight) geometry for 3D printing or volumetric shaders.

## 3. Execution Workflows (Pick the Right Deliverable)

### Workflow A — Instant Exportable 3D Meshes (`.obj` / `.gltf`) via Bundled Python Toolkit
Use `scripts/curve_mesh_toolkit.py` (pure Python 3, zero external dependencies) to procedurally generate smooth, UV-mapped, normal-computed curved 3D meshes right away:
- Import `MeshBuilder`, `cubic_bezier`, `catmull_rom`, `resample_arc_length`, `sweep_profile`, `lathe_profile`, `loft_sections`, and built-in cross-section generators (`circle_profile`, `blade_profile`, `ribbon_profile`, `fluted_profile`, `arch_profile`, `hair_lock_profile`).
- Combine multiple sub-parts (e.g., blade + curved crossguard + lathed pommel + wrapped grip) into one clean `.obj` or `.gltf` file!
- Run CLI demo/verification:
  ```bash
  python3 scripts/curve_mesh_toolkit.py --demo chalice --out chalice.obj --gltf chalice.gltf
  ```

### Workflow B — Interactive 3D Studio Preview (HTML + Three.js)
When the user wants to visually inspect a 3D model, curve design, or material immediately:
- Build a self-contained `.html` artifact using Three.js (`OrbitControls`, `TubeGeometry` / `LatheGeometry` / custom swept `BufferGeometry`, studio 3-point + HDR-style environment lighting, wireframe toggle, turntable toggle, anime cel vs PBR shading toggle, and `.obj`/`.glb` download button).

### Workflow C — Blender Production Automation (`bpy`)
When the user works in Blender 4.x:
- Write clean, idempotent `bpy` scripts that create curve objects (`bpy.data.curves`), bevel profiles, modifier stacks (`MIRROR` → `SOLIDIFY` → `BEVEL` → `SUBSURF` → `WEIGHTED_NORMAL`), Smart UV Project / Seams, and export `.glb`/`.fbx` with `use_selection=True` and `+Y Up` convention.

## 4. Quality Checklist Before Finishing Any 3D Model

- [ ] **Silhouette test**: Does it read clearly from front, side, back, and 3/4 views?
- [ ] **Curve smoothness**: Are segment densities higher where curvature is tight and lean on straight spans? No Frenet twist flips?
- [ ] **UVs & Normals**: Valid `[0,1]` non-overlapping UVs, smooth vertex normals with proper hard-edge splits where intended, zero inverted faces.
- [ ] **Scale & Pivot**: Centered on X/Z, grounded at `Y = 0` (or weapon grip at origin), real-world scale in meters.

### Reference: `3d-modeling-curves/references/topology-and-curve-patterns.md`

# Topology, Curve & Blender Modeling Reference

## 1. Subdivision Edge-Flow Patterns

### Holding Sharp Corners on Curved Surfaces
- **Bevel with 3 segments (`profile = 0.5`)**: Automatically creates a tight center bevel flanked by two supporting loops while preserving quads.
- **Minimum cylinder segments for curved cutouts**:
  - Small bolt/rivet: `8–12` sides
  - Medium pipe / handle / horn base: `16–24` sides
  - Large curved hull / arch / wheel rim / hero vase: `32–64` sides
- **Rule for curved surface holes**: Match the curvature density of the host cylinder/sphere BEFORE cutting a boolean hole, so the surrounding quad flow absorbs the hole without pinching normals.

### Edge-Density Reduction (Quad-Only Step-Downs)
- **3-to-1 Reduction**: Merge 3 parallel edge strips into 1 by routing the outer two loops into a diamond quad (kite) pointing toward the dense zone.
- **4-to-2 Reduction**: Two side-by-side 2-to-1 loops meeting in an inverted U-turn loop—keeps shading clean on curved panels.

## 2. Stylized & Anime 3D Curve Specialties

### Anime Hair Locks (3D Sculpted Strands)
- Cross-section: **Curved crescent or soft diamond/kite** (not a round noodle!)—gives crisp stylized specular ridges and clean silhouette layering.
- Hierarchy:
  1. Base scalp dome (hides gaps).
  2. Large sweeping primary clumps following S-curves around the face/shoulders.
  3. Medium tapered secondary strands tucked along flow lines.
  4. Thin wispy flyaway accent locks (sparingly) breaking the outer silhouette.
- UV mapping: Straighten every hair tube UV along vertical `V ∈ [0, 1]` (root to tip) so anisotropic hair textures and gradient tips align automatically!

### Fantasy Blades, Horns & Filigree
- **Curved Blade**: Loft a diamond/hexagonal blade cross-section along an S-curved spine, pinching the edge width to `0.002 m` while keeping a bold fuller ridge along the center for catch-light readability.
- **Curved Horns / Antlers**: Sweep a slightly ribbed or oval cross-section along a logarithmic spiral / Catmull-Rom path with subtle radial ring undulations (`1 + 0.06 * sin(2π * rings * t)`) and smooth twist (`twist = 0.35 * π * t`).
- **Baroque / Elven Filigree**: Taper width smoothly (`sin(π * t)^0.6`) with flared scroll tips (`C-spiral` endings) and beveled trapezoidal cross-sections so gold/silver rims gleam from every camera angle.

## 3. Blender 4.x `bpy` Modifier Stack Recipes

### Hard-Surface Curved Armor / Sci-Fi Panel
1. `MIRROR` (Axis X, Bisect + Clipping ON)
2. `SOLIDIFY` (Thickness `0.008–0.02 m`, Even Thickness ON, Rim Fill ON)
3. `BEVEL` (Limit Method: `ANGLE` at `30°`, Segments `2–3`, Width `0.002–0.005 m`, Miter Outer: `ARC`)
4. `SUBSURF` (Levels `1–2` if Sub-D)
5. `WEIGHTED_NORMAL` (Keep Sharp ON — eliminates shading gradients on curved flat-to-bevel faces!)

### Curve-Driven Pipes, Cables, Trim & Hair
```python
import bpy

curve_data = bpy.data.curves.new("SweepCurve", type="CURVE")
curve_data.dimensions = "3D"
curve_data.resolution_u = 24
curve_data.bevel_depth = 0.03
curve_data.bevel_resolution = 6
curve_data.use_fill_caps = True

spline = curve_data.splines.new("BEZIER")
pts = [(0, 0, 0), (0.3, 0.2, 0.5), (0.0, -0.1, 1.0)]
spline.bezier_points.add(len(pts) - 1)
for i, co in enumerate(pts):
    bp = spline.bezier_points[i]
    bp.co = co
    bp.handle_left_type = "AUTO"
    bp.handle_right_type = "AUTO"
    bp.radius = 1.0 - 0.7 * (i / (len(pts) - 1))  # Smooth taper!

obj = bpy.data.objects.new("SweepCurveObj", curve_data)
bpy.context.collection.objects.link(obj)
```

## 4. Coordinate & Export Standards

| Target Engine | Up Axis | Forward Axis | Recommended Format |
| :--- | :--- | :--- | :--- |
| Three.js / WebGL / Godot / glTF | `+Y` | `-Z` (or `+Z` for characters) | `.glb` / `.gltf` (binary embedded) |
| Unity | `+Y` | `+Z` | `.fbx` or `.glb` (via glTFast) |
| Unreal Engine 5 | `+Z` | `+X` | `.fbx` or `.glb` (Interchange) |
| Blender Native | `+Z` | `-Y` | `.blend` (exporters convert automatically) |
| 3D Printing (FDM / Resin) | `+Z` | Any (mm units) | `.stl` / `.3mf` (watertight manifold) |

---

<!-- SKILL: 3d-spatial-qa-and-collision-audit -->

---
name: 3d-spatial-qa-and-collision-audit
description: Mandatory 3D spatial collision QA, architectural clearance envelopes, structural load-path hygiene, and zero-clipping verification for any procedural or manual 3D modeling workflow (Blender Python, Three.js, Unity/Godot, glTF/OBJ). Use whenever building multi-part 3D architecture, props, mechanical assemblies, or environments so beams, struts, pipes, and foliage never pierce windows, doors, or float unanchored.
---

# 3D Spatial QA, Clearances & Zero-Clipping Modeling OS

The #1 bug in AI-assisted and procedural 3D modeling is **blind coordinate placement**: generating a window at one step and later placing a balcony brace, beam, pipe, canopy, or bush straight through the glass or doorway because components don't know about each other's 3D space!

## 1. The 4 Non-Negotiable Zero-Clipping Laws

1. **Register Semantic Keep-Out Envelopes FIRST (Before Placing Supports or Props!):**
   - Every architectural opening—**`WINDOW`**, **`DOOR`**, **`BALCONY_PASSAGE`**, **`STAIR_HEADROOM`**, and **`HOIST_DROP_ZONE`**—MUST register an explicit 3D Axis-Aligned Bounding Box (`min_xyz`, `max_xyz`) including **shutter width + outward swing/clearance padding** (`>= 0.15 m` beside window shutters, `>= 0.85 m` in front of doors/balcony entries).
   - Never hardcode independent spacing loops (`x = cx - s, cx, cx + s`) across a facade without checking each coordinate against registered opening envelopes!
2. **Respect Real Structural Load Paths (Flank Openings, Never Pierce Them!):**
   - Diagonal struts, knee braces, brackets, pipes, and columns MUST anchor strictly into **solid structural piers** (`WALL_SOLID`, `STONE_PLINTH`, `FLOOR_DECK`, `CLIFF_TERRACE`) outside opening keep-out zones.
   - **Balcony-Over-Window Rule:** When a balcony spans across a lower window, place full-length diagonal braces strictly on the **solid wall piers flanking the window** (`x < win_min_x - pad` or `x > win_max_x + pad`), tie them together with a horizontal **wall ledger beam** above the window lintel, and (if center support is needed) use a **short upper corbel** staying strictly *above* the window header (`y > win_max_y + header_pad`)!
3. **Zero Floating Geometry & Anti-Z-Fighting Offsets:**
   - Every grounded prop, pillar, barrel, stair stringer, lamp post, and foliage cluster must contact its supporting deck/terrain (`<= 0.02 m` sink into organic terrain; never hovering in mid-air!).
   - Keep layered parallel surfaces (recessed glass panes, shutters, trim moldings, signage) offset by **`>= 0.005 m` (`5 mm`)**—never `0.000 m` coplanar overlap!
4. **Mandatory 2-Stage Pre-Delivery QA Gate (Never Ship Unaudited Geometry!):**
   - **Stage A — Automated SAT Collision Audit (`scripts/mesh_spatial_qa_audit.py`):** Run exact **3D Separating Axis Theorem (SAT) triangle-vs-AABB** intersection checks across every structural/prop mesh against all registered keep-out envelopes, plus check for `NaN`/`Inf` vertices, zero-area degenerate triangles, and floating bases. **Require 0 clashes (exit code `0`) before finalizing `.glb`/`.obj`!**
   - **Stage B — Close-Up Detail Visual Inspection:** Never rely solely on distant wide hero shots! Render and visually inspect dedicated close-ups of **every window, doorway, balcony underside, roof-dormer junction, and hoist/pipe intersection**.

## 2. Deterministic Python 3 Clash Auditor
Use `scripts/mesh_spatial_qa_audit.py` (zero external dependencies) either:
- **Imported directly inside your 3D generator** via `SpatialGuard` (`register_keepout(...)`, `register_triangles(...)`, `register_grounded(...)`, `audit()`), OR
- **Run from the CLI** against any exported `.glb` or `.obj` mesh + a JSON keep-out manifest!

Consult `references/architectural-clearance-and-clash-matrix.md` for exact opening padding margins, pier-anchoring carpentry patterns, and common 3D clipping failure fixes.

### Reference: `3d-spatial-qa-and-collision-audit/references/architectural-clearance-and-clash-matrix.md`

# 3D Architectural Clearance & Anti-Clipping Reference Matrix

## 1. Mandatory Keep-Out Envelope Padding (Meters / Real-World Scale)

| Architectural Element | Envelope Type | Recommended Padding Around Core Geometry | What Must NEVER Enter |
| :--- | :--- | :--- | :--- |
| **Window (No Shutters)** | `window` | `+0.10 m` sides/top/bottom; `+0.35 m` outward from wall | Struts, braces, pipes, canopy brackets, hanging crates, solid foliage |
| **Window (With Open Shutters)** | `window_with_shutters` | Include full open shutter span (`w + 2*shutter_w + 0.12 m`); `+0.30 m` outward | Diagonal struts, wall conduits, gutter downspouts, adjacent trim |
| **Doorway / Balcony Entry** | `door` | `+0.12 m` jambs/header; `+0.90 m` outward walk/swing clearance | Railings, barrels, crates, diagonal braces, low hanging signs |
| **Staircase Run** | `stair_headroom` | Full tread width; **`>= 2.10 m`** clear vertical headroom above every tread | Overhanging eaves, balcony beams, pipes, wall brackets |
| **Pulley Hoist / Crane Lane** | `hoist_lane` | Crate radius `+0.25 m` all the way from pulley wheel to ground | Balcony roofs/awnings, window sills, street lamps, railings |
| **Windmill / Rotating Rotor** | `rotor_sweep` | Cylinder of radius `blade_len + 0.15 m` around hub axis | Roof ridge caps, dormers, antenna masts, chimney caps |

## 2. Carpentry & Structural Patterns That Never Clip

### Balcony Spanning Above a Ground-Floor Window
- **WRONG (Naive Even Spacing):** Placing `3` evenly spaced diagonal struts (`left, center, right`) without checking the wall below -> center strut pierces the ground-floor window!
- **RIGHT (Pier-Flanked Ledger + Corbel):**
  1. Bolt a solid horizontal **wall ledger beam** across the wall *strictly above the window header*.
  2. Anchor **2 full-length outer diagonal braces** into the solid stone/wall piers **strictly outside** the window + shutter keep-out zone (`x < win_min_x - 0.15` and `x > win_max_x + 0.15`).
  3. If the center span needs extra stiffness, add a **short upper knee corbel** whose bottom anchor stays strictly *above* the window lintel (`y_bottom >= win_max_y + 0.18`).

### Surface Offset Hygiene (Eliminate Z-Fighting)
| Stacked Surface Pair | Minimum Offset | Notes |
| :--- | :---: | :--- |
| Wall plaster <-> Window glass plane | `0.02–0.06 m` | Place glass slightly recessed inside timber frame (`frame depth >= 0.14 m`) |
| Wall <-> Shutters / Timber beams | `0.03–0.08 m` | Real proud relief catches crisp directional shadows! |
| Roof deck <-> Fascia / Ridge cap | `0.02–0.05 m` | Never leave fascia faces coplanar with gable wall triangles |
| Stone cliff <-> Boulders / Bushes | Embed `-0.08 to -0.25 m` | Organic props should root slightly *into* ground, never hover `+0.02 m` above! |

## 3. Pre-Export 6-Point Visual Close-Up Checklist
Before declaring any 3D building or prop finished, inspect close-up renders of:
1. **Every ground & upper window** (front, sides, rear) — zero piercing beams, pipes, or branches.
2. **Every balcony underside & roof overhang** — struts anchored solidly to piers, canopy clear of hoists/windows.
3. **Every doorway & staircase** — unobstructed entry, clean threshold contact, full headroom.
4. **Every roof valley & dormer intersection** — clean ridge seams, zero gaps or floating tiles.
5. **Every grounded prop & lamp post** — solid base contact on terrace/ground (zero floating gap).
6. **Every animated/rotating part** (windmill sails, doors, wheels) — full 360° sweep clearance verified!

---

<!-- SKILL: 3d-texture-pbr-design -->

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

### Reference: `3d-texture-pbr-design/references/pbr-and-stylized-material-library.md`

# Calibrated PBR & Stylized Material Reference Library

## 1. Real-World PBR Calibration Table (Metallic/Roughness)

| Material | BaseColor (sRGB Hex) | Metallic | Roughness Range | Notes / Special Maps |
| :--- | :--- | :--- | :--- | :--- |
| **Pure Gold** | `#FFD76B` / `#F5C758` | `1.0` | `0.12 – 0.30` | Warm yellow specular; subtle micro-scratches raise roughness to `0.38` |
| **Brushed Steel / Titanium** | `#C4C8CE` | `1.0` | `0.22 – 0.42` | Add directional anisotropy (`0.6–0.85`) |
| **Forged Dark Iron** | `#6E737A` | `1.0` | `0.45 – 0.72` | Hammered height pits + rust (`Metallic 0.0`, `#7A3A1E`, `Rough 0.85`) in cavities |
| **Aged Copper / Bronze** | `#C9825B` | `1.0` | `0.25 – 0.48` | Verdigris patina (`Metallic 0.0`, `#4D8A7B`, `Rough 0.82`) inside crevices |
| **Car Paint / Cyber Lacquer** | Any vivid hue | `0.0–0.4` | `0.15 – 0.28` | `Clearcoat 1.0`, `Clearcoat Roughness 0.06` |
| **Matte Polymer / ABS** | `#32353B` | `0.0` | `0.48 – 0.65` | Fine micro-pebble normal; worn grips drop to `0.32` |
| **Worn Leather** | `#5C3B28` | `0.0` | `0.45 – 0.75` | Lighter, smoother (`0.35`) on high curved creases; darker matte in pores |
| **Woven Linen / Cotton** | `#D2C8B6` | `0.0` | `0.80 – 0.95` | Subtle `Sheen 0.4–0.6` for grazing fuzz |
| **Silk / Velvet** | Deep jewel tone | `0.0` | `0.35 – 0.75` | High `Sheen 0.8–1.0` with lighter rim tint; anisotropy for silk |
| **Carved Wood (Oiled)** | `#6E492D` | `0.0` | `0.42 – 0.68` | Early/late grain contrast in both albedo & roughness |
| **Weathered Limestone** | `#9B9589` | `0.0` | `0.78 – 0.94` | Mossy damp streaks drop roughness to `0.45–0.60` |
| **Wet Rain Asphalt** | `#3A3D42` | `0.0` | `0.06 – 0.45` | Puddle mask drives `Roughness → 0.05` and darkens albedo by `~35%` |
| **Porcelain / Glazed Ceramic** | `#EFECE6` | `0.0` | `0.10 – 0.22` | Crisp specular + subtle `Clearcoat 0.8` |
| **Human Skin (Realistic)** | `#D8A488` (varies) | `0.0` | `0.38 – 0.58` | `SSS` (warm reddish scatter), oily T-zone drops to `0.30` |
| **Crystal / Magic Gem** | `#7CF2FF` | `0.0` | `0.04 – 0.14` | `Transmission 0.85`, `IOR 1.54`, subtle internal emissive core |
| **Obsidian / Volcanic Glass** | `#2D2E35` | `0.0` | `0.08 – 0.24` | Sharp conchoidal curved fractures in normal map |

## 2. Stylized & Anime Material Formulas

### Anime Skin (Genshin / Honkai / Cel-Shaded)
- **Base Albedo**: Clean luminous peach/ivory (`#FFE1CE`), almost zero pore noise.
- **Shadow Tint**: Warm salmon-coral (`#E09488`) rather than grey.
- **Blush & Subsurface Band**: Soft warm rose gradient on cheeks, nose tip, knees, shoulders, and a thin saturated orange-red terminator line between light and shadow!

### Anime Hair
- **Base Texture**: Smooth top-to-bottom hue shift (slightly darker/cooler at roots, warmer/lighter at tips) + crisp painted hair-clump shadow lines.
- **Highlight Band**: Horizontal jagged "angel ring" specular strip offset by view angle along straightened UV `V`.

### Arcane / Painterly Game Material
- **Albedo**: Saturated, expressive brushwork with warm-to-cool color temperature shifts inside every plane (e.g., warm ochre lit face, cool slate-violet side plane).
- **Normal**: Low-frequency chisel/sculpt strokes (`strength 0.4–0.6`), NO noisy photo grain.
- **Roughness**: Broad brushstroke patches (`0.35–0.75`) so painterly texture itself catches specular light dynamically!

### Ethereal / Glowing Rune Stone
- **Base**: Dark sculpted basalt/obsidian (`#282B36`, `Roughness 0.55–0.80`) with crisp beveled rune channels (`Height → 0.0`).
- **Emissive**: High-intensity core (`#E6FFFF`) fading through saturated aura color (`#00D8FF` or `#B64CFF`) along channel walls; mask roughness inside runes to `0.2` so glow reflects subtly on beveled stone rims.

## 3. Normal Map & Channel Packing Cheat Sheet

- **Height → Normal Sobel Formula**:
  - `dx = (h(x+1, y-1) + 2*h(x+1, y) + h(x+1, y+1)) - (h(x-1, y-1) + 2*h(x-1, y) + h(x-1, y+1))`
  - `dy = (h(x-1, y+1) + 2*h(x, y+1) + h(x+1, y+1)) - (h(x-1, y-1) + 2*h(x, y-1) + h(x+1, y-1))`
  - OpenGL (`+Y` up): `N = normalize(-dx * strength, +dy * strength, 1.0)` (when image `y` goes top-to-bottom).
  - DirectX (`-Y` down): Flip `N.y → -N.y`.
  - Encode to 8-bit RGB: `enc = round((N * 0.5 + 0.5) * 255)`. Neutral flat normal = `(128, 128, 255)`.
- **ORM Packing**: Saves 66% texture memory & 2 texture samplers per material (`R=AO`, `G=Roughness`, `B=Metallic`, Linear color space).

---

<!-- SKILL: game-dev-3d-shaders -->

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

### Reference: `game-dev-3d-shaders/references/shader-snippets.md`

# Production Real-Time Shader Snippets (Anime, PBR, Aura VFX)

## 1. Anime Cel-Shaded Fragment Shader (GLSL / Three.js `ShaderMaterial`)

```glsl
uniform vec3 uBaseColor;
uniform vec3 uShadowTint;      // e.g. vec3(0.48, 0.42, 0.65) - never pure black!
uniform vec3 uTerminatorTint;  // e.g. vec3(0.95, 0.45, 0.35) - subtle warm SSS band
uniform vec3 uRimColor;        // e.g. vec3(0.45, 0.90, 1.0)
uniform vec3 uLightDir;        // Normalized world light direction
uniform float uShadowThreshold;// e.g. 0.05
uniform float uShadowSoftness; // 0.02 crisp anime, 0.14 soft Ghibli
uniform float uSpecSize;       // e.g. 0.96
uniform float uRimPower;       // e.g. 3.5

varying vec3 vWorldNormal;
varying vec3 vWorldPos;

void main() {
    vec3 N = normalize(vWorldNormal);
    vec3 L = normalize(uLightDir);
    vec3 V = normalize(cameraPosition - vWorldPos);
    vec3 H = normalize(L + V);

    float ndotl = dot(N, L);
    float lit = smoothstep(uShadowThreshold - uShadowSoftness,
                           uShadowThreshold + uShadowSoftness, ndotl);

    // Subtle warm subsurface terminator band right along shadow edge
    float termBand = smoothstep(0.14, 0.0, abs(ndotl - uShadowThreshold)) * 0.25;

    vec3 shadowCol = uBaseColor * uShadowTint;
    vec3 color = mix(shadowCol, uBaseColor, lit);
    color = mix(color, color * uTerminatorTint * 1.4, termBand);

    // Crisp stylized specular highlight
    float spec = smoothstep(uSpecSize, uSpecSize + 0.015, max(dot(N, H), 0.0)) * lit;
    color += vec3(1.0) * spec * 0.55;

    // Directional silhouette rim light
    float fresnel = pow(1.0 - max(dot(N, V), 0.0), uRimPower);
    float rim = smoothstep(0.45, 0.55, fresnel * max(ndotl + 0.35, 0.0));
    color += uRimColor * rim * 0.65;

    gl_FragColor = vec4(color, 1.0);
}
```

## 2. Inverted-Hull Anime Outline Vertex Shader (GLSL)

```glsl
// Render with side: THREE.BackSide
uniform float uOutlineWidth; // e.g. 0.008 in meters
void main() {
    vec4 mvPos = modelViewMatrix * vec4(position, 1.0);
    // Keep outline thickness visually stable across camera distance
    float distScale = clamp(-mvPos.z * 0.25, 0.5, 2.5);
    vec3 extruded = position + normalize(normal) * (uOutlineWidth * distScale);
    gl_Position = projectionMatrix * modelViewMatrix * vec4(extruded, 1.0);
}
```

## 3. Ethereal / Cyberpunk Fresnel Aura & Dissolve Fragment (GLSL)

```glsl
uniform float uTime;
uniform float uDissolve;    // 0.0 = solid, 1.0 = dissolved
uniform vec3 uAuraColor;    // e.g. vec3(0.0, 0.92, 1.0)
uniform vec3 uCoreColor;    // e.g. vec3(0.95, 1.0, 1.0)
varying vec3 vWorldNormal;
varying vec3 vWorldPos;
varying vec2 vUv;

float hash(vec2 p) {
    return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}
float vnoise(vec2 p) {
    vec2 i = floor(p), f = fract(p);
    f = f * f * (3.0 - 2.0 * f);
    return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x),
               mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x), f.y);
}

void main() {
    float n = 0.6 * vnoise(vUv * 8.0 + vec2(0.0, -uTime * 0.8))
            + 0.4 * vnoise(vUv * 18.0 + vec2(uTime * 0.4, -uTime * 1.4));
    if (n < uDissolve) discard;

    float edge = 1.0 - smoothstep(uDissolve, uDissolve + 0.07, n);
    vec3 N = normalize(vWorldNormal);
    vec3 V = normalize(cameraPosition - vWorldPos);
    float fresnel = pow(1.0 - max(dot(N, V), 0.0), 2.8);

    vec3 col = uAuraColor * (0.25 + fresnel * 1.4) + uCoreColor * edge * 2.2;
    float alpha = clamp(fresnel * 0.85 + edge, 0.12, 1.0);
    gl_FragColor = vec4(col, alpha);
}
```

## 4. Godot 4 Spatial Anime Cel Shader (`shader_type spatial;`)

```gdshader
shader_type spatial;
render_mode diffuse_toon, specular_toon;

uniform vec4 base_color : source_color = vec4(0.92, 0.88, 0.85, 1.0);
uniform vec4 shadow_tint : source_color = vec4(0.45, 0.40, 0.62, 1.0);
uniform vec4 rim_color : source_color = vec4(0.4, 0.85, 1.0, 1.0);
uniform float shadow_cut : hint_range(-0.5, 0.5) = 0.05;
uniform float shadow_soft : hint_range(0.005, 0.25) = 0.03;

void fragment() {
    ALBEDO = base_color.rgb;
}

void light() {
    float ndotl = dot(NORMAL, LIGHT);
    float lit = smoothstep(shadow_cut - shadow_soft, shadow_cut + shadow_soft, ndotl * ATTENUATION);
    vec3 tint = mix(shadow_tint.rgb, vec3(1.0), lit);
    DIFFUSE_LIGHT += ALBEDO * tint * LIGHT_COLOR / PI;

    float fresnel = pow(1.0 - clamp(dot(NORMAL, VIEW), 0.0, 1.0), 3.5);
    float rim = smoothstep(0.45, 0.55, fresnel * max(ndotl + 0.3, 0.0));
    SPECULAR_LIGHT += rim_color.rgb * rim * 0.6 * LIGHT_COLOR;
}
```

---

<!-- SKILL: game-illustration-concept -->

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

### Reference: `game-illustration-concept/references/concept-prompt-blueprints.md`

# Game Concept Art & Illustration Prompt Blueprints

Adapt these structured blueprints with `generate_image` to produce studio-grade game illustrations and 3D-ready concept sheets across every style and aura.

## 1. 3D-Ready Character Turnaround Sheet (Anime to Realistic)
> **AspectRatio**: `16:9`
> **Template**:
> `Professional game production character turnaround reference sheet showing full-body Front view, Side profile view, and Back view aligned horizontally in a clean neutral A-pose, [SUBJECT DESCRIPTION with curve/silhouette language and layered costume details]. [STYLE: e.g., high-budget anime action RPG concept art with crisp tinted lineart and clean cel shading / Arcane-inspired painterly stylized concept art / AAA photorealistic character concept design]. Color palette of [60% PRIMARY], [30% SECONDARY], and [10% ACCENT] with clear material distinction ([MATERIALS]). Flat, even neutral studio lighting to reveal form and construction clearly, solid mid-neutral grey background, no text labels, no watermarks, production art bible quality.`

## 2. Hero Weapon / Prop Design Blueprint
> **AspectRatio**: `16:9` or `4:3`
> **Template**:
> `Game concept art weapon/prop design sheet showing clean orthographic side profile, front blade/thickness profile, and a 3/4 beauty view of [WEAPON/PROP with curved spine, filigree, handle wrap, focal gem/core]. Theme and aura: [AURA, e.g., ethereal celestial / cursed gothic / cyberpunk neon / cozy enchanted]. [STYLE TIER]. Crisp silhouette readability, visible bevels, functional mechanical/joinery logic, rich material contrast between [METAL/STONE/LEATHER/GLOWING CORE]. Subtle rim highlights, clean dark slate studio presentation background, no text, no watermarks.`

## 3. Environment Key Art (Playable Game Vista)
> **AspectRatio**: `16:9`
> **Template**:
> `Epic game environment key art establishing shot of [LOCATION], composed with strong 3-plane atmospheric depth: dark silhouetted foreground framing ([FG ELEMENTS]), luminous high-contrast playable midground focal landmark ([HERO ARCHITECTURE/CURVED BRIDGE/SHRINE]), and misty atmospheric background vistas ([BG MOUNTAINS/CITADEL/SKY]). [STYLE: Studio Ghibli painterly / Makoto Shinkai anime sky lighting / Elden Ring dark gothic fantasy / Cyberpunk rainy neon / Photorealistic Unreal Engine 5 cinematic]. Lighting script: [KEY LIGHT + VOLUMETRIC RAYS + RIM/BOUNCE]. Leading lines guiding the eye directly to the focal destination, cinematic color grading, master game art direction.`

## 4. Seamless Surface Material / Texture Concept Reference
> **AspectRatio**: `1:1`
> **Template**:
> `Top-down orthographic flat-lit tileable game texture material study of [MATERIAL, e.g., carved mossy temple sandstone with glowing cyan arcane runes / stylized hand-painted turquoise roof tiles / brushed dark titanium cyber panels]. Completely perpendicular camera view, zero perspective distortion, even diffuse lighting without harsh directional cast shadows, crisp surface height breakup, [STYLE: hand-painted stylized / anime / photorealistic PBR albedo study], seamless edge continuity.`

## 5. Character / Boss Splash Illustration (Key Visual)
> **AspectRatio**: `16:9` or `3:4`
> **Template**:
> `Dynamic AAA game splash art illustration of [CHARACTER/CREATURE] mid-action along a sweeping S-curve line of action, [WEAPON/MAGIC AURA FX] swirling around the silhouette to create dramatic rim light and negative-space contrast. [STYLE]. Controlled edge hierarchy with razor-sharp focus on eyes and focal weapon, atmospheric depth particles, complementary key-and-rim lighting ([WARM KEY] vs [COOL RIM]), rich value grouping, museum-grade digital illustration.`

---

