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
