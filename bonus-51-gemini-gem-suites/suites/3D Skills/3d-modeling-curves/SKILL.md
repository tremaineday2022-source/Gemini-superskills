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
