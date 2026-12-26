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
