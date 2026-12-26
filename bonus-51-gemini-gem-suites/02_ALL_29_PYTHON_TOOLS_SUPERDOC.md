# ALL 29 EXECUTABLE PYTHON 3 TOOLS — ZERO-LOSS COMPANION SUPER-DOC

> **Compiled:** 2026-12-10 22:42 UTC | **Companion to:** `01_ULTIMATE_AI_SKILLS_SUPERDOC.md`
> Every Python 3 calculator, auditor, validator, and 3D/coding helper script from `AI SKILLS` is preserved **100% verbatim** below.
> Attach this alongside `01_ULTIMATE_AI_SKILLS_SUPERDOC.md` whenever you want Gemini to inspect, run, or customize any bundled Python tool.

| Tool ID | Suite | Script File | Size |
| :--- | :--- | :--- | :---: |
| `TOOL-01` | 3D Printing, CAD & Hardware Maker Craft | `print_tolerance_and_cost_calc.py` | 3,392 B |
| `TOOL-02` | 3D Skills | `curve_mesh_toolkit.py` | 21,719 B |
| `TOOL-03` | 3D Skills | `mesh_spatial_qa_audit.py` | 16,201 B |
| `TOOL-04` | 3D Skills | `generate_pbr_textures.py` | 18,046 B |
| `TOOL-05` | AI Prompting & Meta-Skills | `validate_skill_pack.py` | 7,034 B |
| `TOOL-06` | Baking Science, Fermentation & Specialty Coffee-Tea | `bakers_and_brew_calc.py` | 4,634 B |
| `TOOL-07` | Business, Marketing & Content Growth | `unit_economics_calc.py` | 2,811 B |
| `TOOL-08` | Chess, Strategy Games & Tactical Analysis | `strategy_ev_and_odds_calc.py` | 3,707 B |
| `TOOL-09` | Coding | `repo_health_audit.py` | 7,310 B |
| `TOOL-10` | Cooking, Meal Prep & Nutrition | `recipe_scaler_and_macros.py` | 2,932 B |
| `TOOL-11` | Cybersecurity & DevSecOps | `security_config_audit.py` | 4,762 B |
| `TOOL-12` | Data Analysis, Excel & Spreadsheets | `csv_quick_profiler.py` | 5,128 B |
| `TOOL-13` | Emergency Preparedness & Crisis Readiness | `emergency_kit_calculator.py` | 2,528 B |
| `TOOL-14` | Event Planning, Hosting & Group Logistics | `event_planner_calc.py` | 3,274 B |
| `TOOL-15` | Fitness, Mobility & Recovery | `workout_progression_calc.py` | 2,956 B |
| `TOOL-16` | Game Design & Systems | `game_balance_sim.py` | 4,544 B |
| `TOOL-17` | Hiking, Camping & Outdoor Adventure Craft | `trail_pacing_and_pack_calc.py` | 4,342 B |
| `TOOL-18` | Interior Design, Room Layout & Decluttering | `room_layout_and_lighting_calc.py` | 4,011 B |
| `TOOL-19` | Investing, Retirement & Tax-Smart Wealth | `investing_and_retirement_calc.py` | 4,035 B |
| `TOOL-20` | Music Theory, Songwriting & Audio Production | `music_theory_helper.py` | 3,269 B |
| `TOOL-21` | Personal Finance & Budgeting | `finance_planner_calc.py` | 4,469 B |
| `TOOL-22` | Product Management, Roadmaps & Project Delivery | `roadmap_prioritizer_calc.py` | 3,398 B |
| `TOOL-23` | RESEARCH AI SKILLS | `research_triage_helper.py` | 7,811 B |
| `TOOL-24` | Roleplay | `memory_compactor.py` | 9,520 B |
| `TOOL-25` | Smart Buying, Car Deals & Consumer Negotiation | `big_ticket_deal_analyzer.py` | 3,933 B |
| `TOOL-26` | Tabletop RPGs, GMing & Campaign Craft | `ttrpg_dice_and_encounter_calc.py` | 3,614 B |
| `TOOL-27` | UI-UX & Product Design | `design_token_auditor.py` | 4,067 B |
| `TOOL-28` | Woodworking, Sewing & Maker Craftsmanship | `craft_materials_and_gauge_calc.py` | 3,623 B |
| `TOOL-29` | Worldbuilding & Creative Writing | `world_bible_validator.py` | 8,148 B |

---

================================================================================
[TOOL-01] SUITE: 3D Printing, CAD & Hardware Maker Craft
SOURCE_PATH: 3D Printing, CAD & Hardware Maker Craft/maker-fdm-and-resin-design-rules/scripts/print_tolerance_and_cost_calc.py
SHA256: d1139ef7fb42da48b975e191ae6fc17f25fce5cf5ac0a07cd1daaf9e6baca29f | BYTES: 3392 | LINES: 87
================================================================================

```python
#!/usr/bin/env python3
"""
print_tolerance_and_cost_calc.py — Zero-dependency 3D Printing & Maker Electronics Calculator.

Deterministically computes:
  1. FDM / Resin print weight (g) & material cost from model volume (cm^3)
  2. Mechanical fit shaft/hole dimensions using proven FDM/Resin clearance offsets
  3. Safe LED current-limiting resistor (Ohms, nearest standard E12 value, and power dissipation)
"""

from __future__ import annotations

import argparse
from typing import Dict, Tuple

DENSITIES = {"pla": 1.24, "petg": 1.27, "abs": 1.04, "asa": 1.07, "tpu": 1.21, "resin": 1.15}
CLEARANCES = {
    "fdm_press": 0.12,
    "fdm_snug": 0.22,
    "fdm_moving": 0.35,
    "resin_snug": 0.15,
    "resin_moving": 0.25,
}
E12_BASE = [10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82]


def nearest_e12_up(ohms: float) -> int:
    for exp in range(0, 6):
        mult = 10 ** exp
        for b in E12_BASE:
            val = b * mult
            if val >= ohms:
                return val
    return int(round(ohms))


def calc_print_cost(volume_cm3: float, material: str, price_per_kg: float) -> Tuple[float, float]:
    density = DENSITIES[material.lower()]
    grams = volume_cm3 * density
    cost = (grams / 1000.0) * price_per_kg
    return round(grams, 1), round(cost, 2)


def calc_fit_hole(shaft_mm: float, fit_type: str) -> Tuple[float, float]:
    cl = CLEARANCES[fit_type]
    return round(shaft_mm + 2.0 * cl, 2), cl


def calc_led_resistor(v_supply: float, v_led: float, current_ma: float) -> Dict[str, float]:
    if v_supply <= v_led:
        raise ValueError("Supply voltage must exceed LED forward voltage!")
    amps = current_ma / 1000.0
    exact_r = (v_supply - v_led) / amps
    std_r = nearest_e12_up(exact_r)
    actual_ma = ((v_supply - v_led) / std_r) * 1000.0
    watts = ((v_supply - v_led) ** 2) / std_r
    return {
        "exact_ohms": round(exact_r, 1),
        "std_e12_ohms": std_r,
        "actual_ma": round(actual_ma, 1),
        "watts": round(watts, 3),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="3D Printing Tolerance/Cost & LED Resistor Calculator")
    parser.add_argument("--vol-cm3", type=float, default=65.0)
    parser.add_argument("--mat", choices=sorted(DENSITIES.keys()), default="pla")
    parser.add_argument("--price-kg", type=float, default=22.0)
    parser.add_argument("--shaft-mm", type=float, default=10.0)
    parser.add_argument("--fit", choices=sorted(CLEARANCES.keys()), default="fdm_snug")
    parser.add_argument("--v-sup", type=float, default=5.0)
    parser.add_argument("--v-led", type=float, default=2.0)
    parser.add_argument("--led-ma", type=float, default=15.0)
    args = parser.parse_args()

    grams, cost = calc_print_cost(args.vol_cm3, args.mat, args.price_kg)
    hole_mm, cl = calc_fit_hole(args.shaft_mm, args.fit)
    led = calc_led_resistor(args.v_sup, args.v_led, args.led_ma)

    print(f"[PRINT ESTIMATE | {args.vol_cm3} cm^3 {args.mat.upper()} @ ${args.price_kg}/kg] Weight: {grams}g | Cost: ${cost:.2f}")
    print(f"[FIT TOLERANCE  | {args.shaft_mm}mm shaft, {args.fit} (+/-{cl}mm/side)] Target Hole ID: {hole_mm} mm")
    print(f"[LED RESISTOR   | {args.v_sup}V supply, {args.v_led}V LED @ {args.led_ma}mA] Exact: {led['exact_ohms']} Ω -> Use E12 {led['std_e12_ohms']} Ω (actual {led['actual_ma']}mA, {led['watts']}W)")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-02] SUITE: 3D Skills
SOURCE_PATH: 3D Skills/3d-modeling-curves/scripts/curve_mesh_toolkit.py
SHA256: 8770309cde6233a0e41cc24fcd0601738fb71e3ff959d295c8919272c0860400 | BYTES: 21719 | LINES: 580
================================================================================

```python
#!/usr/bin/env python3
"""
curve_mesh_toolkit.py — Zero-dependency Python 3 parametric curve & 3D mesh generator.

Features:
- Cubic Bezier & Centripetal Catmull-Rom 3D splines with arc-length resampling
- Double-Reflection Rotation-Minimizing Frames (Bishop frames) for twist-free sweeping
- Profile generators: circle, blade, ribbon, fluted, gothic arch, anime hair lock
- Mesh builders: sweep_profile, lathe_profile, loft_sections
- Exporters: Wavefront OBJ (positions + UVs + smooth normals) & embedded glTF 2.0 (.gltf)
"""

from __future__ import annotations

import argparse
import base64
import json
import math
import struct
from typing import Callable, List, Sequence, Tuple

Vec2 = Tuple[float, float]
Vec3 = Tuple[float, float, float]


# ---------------------------------------------------------------------------
# Vector Math Helpers
# ---------------------------------------------------------------------------

def v_add(a: Vec3, b: Vec3) -> Vec3:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def v_sub(a: Vec3, b: Vec3) -> Vec3:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def v_mul(a: Vec3, s: float) -> Vec3:
    return (a[0] * s, a[1] * s, a[2] * s)


def v_dot(a: Vec3, b: Vec3) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def v_cross(a: Vec3, b: Vec3) -> Vec3:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def v_len(a: Vec3) -> float:
    return math.sqrt(v_dot(a, a))


def v_norm(a: Vec3) -> Vec3:
    length = v_len(a)
    if length < 1e-12:
        return (0.0, 1.0, 0.0)
    return (a[0] / length, a[1] / length, a[2] / length)


def v_lerp(a: Vec3, b: Vec3, t: float) -> Vec3:
    return (
        a[0] + (b[0] - a[0]) * t,
        a[1] + (b[1] - a[1]) * t,
        a[2] + (b[2] - a[2]) * t,
    )


# ---------------------------------------------------------------------------
# Parametric 3D Curves
# ---------------------------------------------------------------------------

def cubic_bezier(p0: Vec3, p1: Vec3, p2: Vec3, p3: Vec3, samples: int = 32) -> List[Vec3]:
    pts: List[Vec3] = []
    for i in range(samples + 1):
        t = i / samples
        u = 1.0 - t
        b0 = u * u * u
        b1 = 3.0 * u * u * t
        b2 = 3.0 * u * t * t
        b3 = t * t * t
        pts.append((
            b0 * p0[0] + b1 * p1[0] + b2 * p2[0] + b3 * p3[0],
            b0 * p0[1] + b1 * p1[1] + b2 * p2[1] + b3 * p3[1],
            b0 * p0[2] + b1 * p1[2] + b2 * p2[2] + b3 * p3[2],
        ))
    return pts


def catmull_rom(
    points: Sequence[Vec3], samples_per_seg: int = 16, alpha: float = 0.5
) -> List[Vec3]:
    """Centripetal (alpha=0.5) Catmull-Rom spline passing smoothly through all control points."""
    if len(points) < 2:
        return list(points)
    pts = list(points)
    # Phantom endpoints via reflection
    p_start = v_sub(v_mul(pts[0], 2.0), pts[1])
    p_end = v_sub(v_mul(pts[-1], 2.0), pts[-2])
    ext = [p_start] + pts + [p_end]

    out: List[Vec3] = []
    for i in range(len(ext) - 3):
        p0, p1, p2, p3 = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]

        def tj(ti: float, pi: Vec3, pj: Vec3) -> float:
            d = max(v_len(v_sub(pj, pi)), 1e-6)
            return ti + (d ** alpha)

        t0 = 0.0
        t1 = tj(t0, p0, p1)
        t2 = tj(t1, p1, p2)
        t3 = tj(t2, p2, p3)

        steps = samples_per_seg
        start_k = 0 if i == 0 else 1
        for k in range(start_k, steps + 1):
            t = t1 + (t2 - t1) * (k / steps)
            a1 = v_add(v_mul(p0, (t1 - t) / (t1 - t0)), v_mul(p1, (t - t0) / (t1 - t0)))
            a2 = v_add(v_mul(p1, (t2 - t) / (t2 - t1)), v_mul(p2, (t - t1) / (t2 - t1)))
            a3 = v_add(v_mul(p2, (t3 - t) / (t3 - t2)), v_mul(p3, (t - t2) / (t3 - t2)))
            b1 = v_add(v_mul(a1, (t2 - t) / (t2 - t0)), v_mul(a2, (t - t0) / (t2 - t0)))
            b2 = v_add(v_mul(a2, (t3 - t) / (t3 - t1)), v_mul(a3, (t - t1) / (t3 - t1)))
            c = v_add(v_mul(b1, (t2 - t) / (t2 - t1)), v_mul(b2, (t - t1) / (t2 - t1)))
            out.append(c)
    return out


def resample_arc_length(points: Sequence[Vec3], count: int) -> List[Vec3]:
    """Resample polyline to `count` evenly spaced points by arc length."""
    if len(points) < 2 or count < 2:
        return list(points)
    cum = [0.0]
    for i in range(1, len(points)):
        cum.append(cum[-1] + v_len(v_sub(points[i], points[i - 1])))
    total = cum[-1]
    if total < 1e-12:
        return [points[0]] * count

    resampled: List[Vec3] = []
    seg = 0
    for i in range(count):
        target = total * (i / (count - 1))
        while seg < len(cum) - 2 and cum[seg + 1] < target:
            seg += 1
        seg_len = max(cum[seg + 1] - cum[seg], 1e-12)
        u = (target - cum[seg]) / seg_len
        resampled.append(v_lerp(points[seg], points[seg + 1], u))
    return resampled


def compute_rmf_frames(points: Sequence[Vec3]) -> List[Tuple[Vec3, Vec3, Vec3]]:
    """
    Double-Reflection Rotation-Minimizing Frames (Wang et al. 2008).
    Returns list of (tangent, right, up) orthonormal frames without Frenet flips.
    """
    n = len(points)
    tangents: List[Vec3] = []
    for i in range(n):
        if i == 0:
            t = v_sub(points[1], points[0])
        elif i == n - 1:
            t = v_sub(points[-1], points[-2])
        else:
            t = v_sub(points[i + 1], points[i - 1])
        tangents.append(v_norm(t))

    t0 = tangents[0]
    ref = (0.0, 1.0, 0.0) if abs(t0[1]) < 0.9 else (1.0, 0.0, 0.0)
    r0 = v_norm(v_cross(ref, t0))
    s0 = v_norm(v_cross(t0, r0))

    frames: List[Tuple[Vec3, Vec3, Vec3]] = [(t0, r0, s0)]
    for i in range(n - 1):
        ti, ri, _ = frames[-1]
        v1 = v_sub(points[i + 1], points[i])
        c1 = v_dot(v1, v1)
        if c1 < 1e-12:
            frames.append(frames[-1])
            continue
        ri_l = v_sub(ri, v_mul(v1, (2.0 / c1) * v_dot(v1, ri)))
        ti_l = v_sub(ti, v_mul(v1, (2.0 / c1) * v_dot(v1, ti)))

        v2 = v_sub(tangents[i + 1], ti_l)
        c2 = v_dot(v2, v2)
        if c2 < 1e-12:
            r_next = v_norm(ri_l)
        else:
            r_next = v_norm(v_sub(ri_l, v_mul(v2, (2.0 / c2) * v_dot(v2, ri_l))))
        s_next = v_norm(v_cross(tangents[i + 1], r_next))
        frames.append((tangents[i + 1], r_next, s_next))
    return frames


# ---------------------------------------------------------------------------
# 2D Cross-Section Profile Generators
# ---------------------------------------------------------------------------

def circle_profile(radius: float = 0.1, segments: int = 20) -> List[Vec2]:
    return [
        (radius * math.cos(2.0 * math.pi * i / segments),
         radius * math.sin(2.0 * math.pi * i / segments))
        for i in range(segments)
    ]


def fluted_profile(
    radius: float = 0.1, flutes: int = 8, depth: float = 0.18, segments: int = 48
) -> List[Vec2]:
    pts: List[Vec2] = []
    for i in range(segments):
        a = 2.0 * math.pi * i / segments
        r = radius * (1.0 - depth * (0.5 + 0.5 * math.cos(flutes * a)))
        pts.append((r * math.cos(a), r * math.sin(a)))
    return pts


def blade_profile(width: float = 0.08, thickness: float = 0.018) -> List[Vec2]:
    """Diamond/fullered sword cross-section with crisp catch-light center ridge."""
    hw = width * 0.5
    ht = thickness * 0.5
    return [
        (hw, 0.0),
        (hw * 0.35, ht * 0.75),
        (0.0, ht),
        (-hw * 0.35, ht * 0.75),
        (-hw, 0.0),
        (-hw * 0.35, -ht * 0.75),
        (0.0, -ht),
        (hw * 0.35, -ht * 0.75),
    ]


def ribbon_profile(width: float = 0.12, thickness: float = 0.014, bevel: float = 0.25) -> List[Vec2]:
    """Beveled flat strap/trim cross-section for armor bands, scrolls, sci-fi ribs."""
    hw = width * 0.5
    ht = thickness * 0.5
    bw = hw * (1.0 - bevel)
    return [
        (hw, 0.0),
        (bw, ht),
        (-bw, ht),
        (-hw, 0.0),
        (-bw, -ht),
        (bw, -ht),
    ]


def hair_lock_profile(width: float = 0.09, thickness: float = 0.045) -> List[Vec2]:
    """Stylized anime hair strand crescent-kite profile for clean specular highlights."""
    hw = width * 0.5
    ht = thickness * 0.5
    return [
        (hw, -ht * 0.2),
        (hw * 0.55, ht * 0.65),
        (0.0, ht),
        (-hw * 0.55, ht * 0.65),
        (-hw, -ht * 0.2),
        (-hw * 0.45, -ht * 0.55),
        (0.0, -ht * 0.15),
        (hw * 0.45, -ht * 0.55),
    ]


# ---------------------------------------------------------------------------
# Mesh Builder + Exporters
# ---------------------------------------------------------------------------

class MeshBuilder:
    def __init__(self, name: str = "ProceduralMesh") -> None:
        self.name = name
        self.vertices: List[Vec3] = []
        self.uvs: List[Vec2] = []
        self.triangles: List[Tuple[int, int, int]] = []

    def add_quad(self, a: int, b: int, c: int, d: int) -> None:
        self.triangles.append((a, b, c))
        self.triangles.append((a, c, d))

    def sweep_profile(
        self,
        spine: Sequence[Vec3],
        profile: Sequence[Vec2],
        scale_fn: Callable[[float], float] = lambda t: 1.0,
        twist_fn: Callable[[float], float] = lambda t: 0.0,
        cap_start: bool = True,
        cap_end: bool = True,
        uv_v_repeat: float = 1.0,
    ) -> None:
        """Sweep a closed 2D profile along a 3D spine using twist-free RMF frames."""
        frames = compute_rmf_frames(spine)
        n_rings = len(spine)
        n_prof = len(profile)
        base_idx = len(self.vertices)

        # Duplicate seam vertex per ring so UV u wraps cleanly 0 -> 1
        ring_stride = n_prof + 1

        for i, (pos, (_, right, up)) in enumerate(zip(spine, frames)):
            t = i / max(n_rings - 1, 1)
            sc = max(scale_fn(t), 1e-4)
            tw = twist_fn(t)
            ct, st = math.cos(tw), math.sin(tw)
            r_rot = v_add(v_mul(right, ct), v_mul(up, st))
            u_rot = v_add(v_mul(right, -st), v_mul(up, ct))

            for j in range(ring_stride):
                px, py = profile[j % n_prof]
                pt = v_add(pos, v_add(v_mul(r_rot, px * sc), v_mul(u_rot, py * sc)))
                self.vertices.append(pt)
                self.uvs.append((j / n_prof, t * uv_v_repeat))

        for i in range(n_rings - 1):
            r0 = base_idx + i * ring_stride
            r1 = base_idx + (i + 1) * ring_stride
            for j in range(n_prof):
                self.add_quad(r0 + j, r0 + j + 1, r1 + j + 1, r1 + j)

        if cap_start:
            c_idx = len(self.vertices)
            self.vertices.append(spine[0])
            self.uvs.append((0.5, 0.0))
            for j in range(n_prof):
                self.triangles.append((c_idx, base_idx + j + 1, base_idx + j))

        if cap_end:
            c_idx = len(self.vertices)
            self.vertices.append(spine[-1])
            self.uvs.append((0.5, uv_v_repeat))
            last_ring = base_idx + (n_rings - 1) * ring_stride
            for j in range(n_prof):
                self.triangles.append((c_idx, last_ring + j, last_ring + j + 1))

    def lathe_profile(
        self,
        profile_rz: Sequence[Vec2],
        radial_segments: int = 36,
        uv_u_repeat: float = 1.0,
    ) -> None:
        """Revolve a 2D (radius, height_y) curve around the +Y axis."""
        n_prof = len(profile_rz)
        base_idx = len(self.vertices)
        ring_stride = radial_segments + 1

        # Arc-length V parameter along profile
        v_coords = [0.0]
        for i in range(1, n_prof):
            dr = profile_rz[i][0] - profile_rz[i - 1][0]
            dy = profile_rz[i][1] - profile_rz[i - 1][1]
            v_coords.append(v_coords[-1] + math.hypot(dr, dy))
        v_total = max(v_coords[-1], 1e-8)

        for i, (r, y) in enumerate(profile_rz):
            v = v_coords[i] / v_total
            for j in range(ring_stride):
                u = j / radial_segments
                ang = 2.0 * math.pi * u
                self.vertices.append((r * math.cos(ang), y, r * math.sin(ang)))
                self.uvs.append((u * uv_u_repeat, v))

        for i in range(n_prof - 1):
            r0 = base_idx + i * ring_stride
            r1 = base_idx + (i + 1) * ring_stride
            for j in range(radial_segments):
                self.add_quad(r0 + j, r1 + j, r1 + j + 1, r0 + j + 1)

    def loft_sections(
        self,
        rings: Sequence[Sequence[Vec3]],
        closed_ring: bool = True,
    ) -> None:
        """Loft smoothly across ordered 3D vertex rings of identical length."""
        if len(rings) < 2:
            return
        n_rings = len(rings)
        n_pts = len(rings[0])
        base_idx = len(self.vertices)
        stride = n_pts + 1 if closed_ring else n_pts

        for i, ring in enumerate(rings):
            v = i / max(n_rings - 1, 1)
            for j in range(stride):
                self.vertices.append(ring[j % n_pts])
                self.uvs.append((j / max(n_pts if closed_ring else n_pts - 1, 1), v))

        for i in range(n_rings - 1):
            r0 = base_idx + i * stride
            r1 = base_idx + (i + 1) * stride
            quads = n_pts if closed_ring else n_pts - 1
            for j in range(quads):
                self.add_quad(r0 + j, r0 + j + 1, r1 + j + 1, r1 + j)

    def compute_vertex_normals(self) -> List[Vec3]:
        acc = [[0.0, 0.0, 0.0] for _ in self.vertices]
        for a, b, c in self.triangles:
            va, vb, vc = self.vertices[a], self.vertices[b], self.vertices[c]
            fn = v_cross(v_sub(vb, va), v_sub(vc, va))
            for idx in (a, b, c):
                acc[idx][0] += fn[0]
                acc[idx][1] += fn[1]
                acc[idx][2] += fn[2]
        return [v_norm((n[0], n[1], n[2])) for n in acc]

    def export_obj(self, filepath: str) -> None:
        normals = self.compute_vertex_normals()
        lines = [f"# Generated by curve_mesh_toolkit.py\no {self.name}"]
        for x, y, z in self.vertices:
            lines.append(f"v {x:.6f} {y:.6f} {z:.6f}")
        for u, v in self.uvs:
            lines.append(f"vt {u:.6f} {v:.6f}")
        for nx, ny, nz in normals:
            lines.append(f"vn {nx:.6f} {ny:.6f} {nz:.6f}")
        lines.append("s 1")
        for a, b, c in self.triangles:
            ia, ib, ic = a + 1, b + 1, c + 1
            lines.append(f"f {ia}/{ia}/{ia} {ib}/{ib}/{ib} {ic}/{ic}/{ic}")
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")

    def export_gltf(self, filepath: str, base_color: Tuple[float, float, float, float] = (0.85, 0.78, 0.65, 1.0), metallic: float = 0.2, roughness: float = 0.4) -> None:
        """Export standalone embedded glTF 2.0 (.gltf) ready for Three.js, Blender, Godot, Unity, Unreal."""
        normals = self.compute_vertex_normals()
        pos_bytes = b"".join(struct.pack("<3f", *v) for v in self.vertices)
        norm_bytes = b"".join(struct.pack("<3f", *n) for n in normals)
        uv_bytes = b"".join(struct.pack("<2f", u, 1.0 - v) for u, v in self.uvs)
        idx_bytes = b"".join(struct.pack("<3I", a, b, c) for a, b, c in self.triangles)

        def pad4(b: bytes) -> bytes:
            rem = len(b) % 4
            return b + (b"\x00" * (4 - rem) if rem else b"")

        pos_b = pad4(pos_bytes)
        norm_b = pad4(norm_bytes)
        uv_b = pad4(uv_bytes)
        idx_b = pad4(idx_bytes)

        blob = pos_b + norm_b + uv_b + idx_b
        uri = "data:application/octet-stream;base64," + base64.b64encode(blob).decode("ascii")

        xs = [v[0] for v in self.vertices]
        ys = [v[1] for v in self.vertices]
        zs = [v[2] for v in self.vertices]

        off_pos = 0
        off_norm = len(pos_b)
        off_uv = off_norm + len(norm_b)
        off_idx = off_uv + len(uv_b)

        gltf = {
            "asset": {"version": "2.0", "generator": "curve_mesh_toolkit.py"},
            "scene": 0,
            "scenes": [{"nodes": [0]}],
            "nodes": [{"mesh": 0, "name": self.name}],
            "materials": [{
                "name": f"{self.name}_Mat",
                "pbrMetallicRoughness": {
                    "baseColorFactor": list(base_color),
                    "metallicFactor": metallic,
                    "roughnessFactor": roughness,
                },
            }],
            "meshes": [{
                "name": self.name,
                "primitives": [{
                    "attributes": {"POSITION": 0, "NORMAL": 1, "TEXCOORD_0": 2},
                    "indices": 3,
                    "material": 0,
                }],
            }],
            "buffers": [{"uri": uri, "byteLength": len(blob)}],
            "bufferViews": [
                {"buffer": 0, "byteOffset": off_pos, "byteLength": len(pos_bytes), "target": 34962},
                {"buffer": 0, "byteOffset": off_norm, "byteLength": len(norm_bytes), "target": 34962},
                {"buffer": 0, "byteOffset": off_uv, "byteLength": len(uv_bytes), "target": 34962},
                {"buffer": 0, "byteOffset": off_idx, "byteLength": len(idx_bytes), "target": 34963},
            ],
            "accessors": [
                {
                    "bufferView": 0, "componentType": 5126, "count": len(self.vertices), "type": "VEC3",
                    "min": [min(xs), min(ys), min(zs)], "max": [max(xs), max(ys), max(zs)],
                },
                {"bufferView": 1, "componentType": 5126, "count": len(normals), "type": "VEC3"},
                {"bufferView": 2, "componentType": 5126, "count": len(self.uvs), "type": "VEC2"},
                {"bufferView": 3, "componentType": 5125, "count": len(self.triangles) * 3, "type": "SCALAR"},
            ],
        }
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(gltf, f, indent=2)


# ---------------------------------------------------------------------------
# Built-in Artistic Curve Demos
# ---------------------------------------------------------------------------

def build_demo(kind: str) -> MeshBuilder:
    mb = MeshBuilder(name=f"Demo_{kind}")
    if kind == "chalice":
        # Smooth Baroque goblet via Bézier lathe profile
        profile_3d = (
            cubic_bezier((0.0, 0.0, 0.0), (0.09, 0.0, 0.0), (0.085, 0.025, 0.0), (0.03, 0.045, 0.0), 16)
            + cubic_bezier((0.03, 0.045, 0.0), (0.014, 0.09, 0.0), (0.04, 0.13, 0.0), (0.018, 0.175, 0.0), 16)[1:]
            + cubic_bezier((0.018, 0.175, 0.0), (0.085, 0.195, 0.0), (0.115, 0.27, 0.0), (0.105, 0.34, 0.0), 20)[1:]
            + cubic_bezier((0.105, 0.34, 0.0), (0.095, 0.345, 0.0), (0.085, 0.25, 0.0), (0.0, 0.20, 0.0), 16)[1:]
        )
        mb.lathe_profile([(max(p[0], 0.001), p[1]) for p in profile_3d], radial_segments=40)
    elif kind == "curved_blade":
        # S-curved fantasy katana/saber blade + swept crescent guard
        spine = resample_arc_length(
            catmull_rom([(0.0, 0.0, 0.0), (0.0, 0.32, 0.015), (0.0, 0.68, 0.065), (0.0, 1.02, 0.145)], 18),
            48,
        )
        mb.sweep_profile(
            spine,
            blade_profile(width=0.075, thickness=0.018),
            scale_fn=lambda t: (1.0 - 0.15 * t) * (1.0 - max(0.0, (t - 0.82) / 0.18) ** 1.4),
            uv_v_repeat=3.0,
        )
        guard = resample_arc_length(
            catmull_rom([(-0.14, -0.02, -0.02), (-0.06, 0.015, 0.0), (0.0, 0.0, 0.005), (0.06, 0.015, 0.0), (0.14, -0.02, -0.02)], 12),
            28,
        )
        mb.sweep_profile(
            guard,
            ribbon_profile(width=0.04, thickness=0.022),
            scale_fn=lambda t: 0.35 + 0.65 * math.sin(math.pi * t),
        )
    elif kind == "demon_horn":
        # Spiraling ribbed fantasy horn
        pts = []
        for i in range(10):
            t = i / 9.0
            ang = t * 1.45 * math.pi
            r = 0.28 * (1.0 - 0.45 * t)
            pts.append((r * math.cos(ang) - 0.28, t * 0.65, r * math.sin(ang)))
        spine = resample_arc_length(catmull_rom(pts, 12), 56)
        mb.sweep_profile(
            spine,
            fluted_profile(radius=0.075, flutes=7, depth=0.14, segments=32),
            scale_fn=lambda t: max(0.03, (1.0 - t) ** 0.85) * (1.0 + 0.05 * math.sin(24.0 * math.pi * t)),
            twist_fn=lambda t: 0.75 * math.pi * t,
            uv_v_repeat=4.0,
        )
    elif kind == "anime_hair_lock":
        # Flowing S-curve stylized anime hair lock
        spine = resample_arc_length(
            catmull_rom([(0.0, 0.55, 0.0), (0.06, 0.42, 0.08), (0.11, 0.22, 0.03), (0.05, 0.06, -0.04), (0.09, -0.05, -0.01)], 14),
            40,
        )
        mb.sweep_profile(
            spine,
            hair_lock_profile(width=0.11, thickness=0.048),
            scale_fn=lambda t: math.sin(math.pi * (0.15 + 0.85 * t)) ** 0.75,
            twist_fn=lambda t: 0.35 * math.sin(math.pi * t),
        )
    else:
        raise ValueError(f"Unknown demo: {kind}")
    return mb


def main() -> None:
    parser = argparse.ArgumentParser(description="Parametric 3D Curve Mesh Toolkit")
    parser.add_argument("--demo", choices=["chalice", "curved_blade", "demon_horn", "anime_hair_lock"], default="chalice")
    parser.add_argument("--out", default="output.obj", help="Output .obj path")
    parser.add_argument("--gltf", default="", help="Optional output .gltf path")
    args = parser.parse_args()

    mesh = build_demo(args.demo)
    mesh.export_obj(args.out)
    print(f"Exported OBJ: {args.out} ({len(mesh.vertices)} verts, {len(mesh.triangles)} tris)")
    if args.gltf:
        mesh.export_gltf(args.gltf)
        print(f"Exported glTF: {args.gltf}")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-03] SUITE: 3D Skills
SOURCE_PATH: 3D Skills/3d-spatial-qa-and-collision-audit/scripts/mesh_spatial_qa_audit.py
SHA256: d9535bd32068b8f598423bed689ee54fc55a41ffe2b33907b097b4a54c94c05f | BYTES: 16201 | LINES: 430
================================================================================

```python
#!/usr/bin/env python3
"""
mesh_spatial_qa_audit.py — Zero-dependency Python 3 3D Spatial Collision & Mesh QA Auditor.

Catches classic procedural/AI 3D modeling defects BEFORE export:
  1. Exact 3D Separating Axis Theorem (SAT) triangle-vs-AABB intersection checks against
     registered semantic Keep-Out Envelopes (windows, doors, shutter zones, hoist lanes, stairs)
  2. Mesh geometry hygiene: NaN/Inf vertices, out-of-bounds indices, zero-area degenerate triangles
  3. Grounding / floating-prop audit (verifies grounded parts contact declared support elevations)

Usage as a Python library inside any 3D generator:
    from mesh_spatial_qa_audit import SpatialGuard, AABB
    guard = SpatialGuard()
    guard.register_keepout("win_ground_front", "window", min_xyz=(0.5, 0.9, 1.9), max_xyz=(1.8, 2.1, 2.3))
    guard.register_part_triangles("balcony_strut_center", "strut", tris)
    report = guard.audit()
    assert report["passed"], report

Usage as a standalone CLI on any .glb or .obj (+ optional keepouts JSON):
    python3 mesh_spatial_qa_audit.py model.glb --keepouts keepouts.json
"""

from __future__ import annotations

import argparse
import json
import math
import struct
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Set, Tuple

Vec3 = Tuple[float, float, float]
Tri = Tuple[Vec3, Vec3, Vec3]


@dataclass
class AABB:
    min_xyz: Vec3
    max_xyz: Vec3

    def __post_init__(self) -> None:
        for i in range(3):
            if self.min_xyz[i] > self.max_xyz[i]:
                raise ValueError(f"Invalid AABB: min[{i}]={self.min_xyz[i]} > max[{i}]={self.max_xyz[i]}")

    @property
    def center(self) -> Vec3:
        return (
            (self.min_xyz[0] + self.max_xyz[0]) * 0.5,
            (self.min_xyz[1] + self.max_xyz[1]) * 0.5,
            (self.min_xyz[2] + self.max_xyz[2]) * 0.5,
        )

    @property
    def half_extents(self) -> Vec3:
        return (
            (self.max_xyz[0] - self.min_xyz[0]) * 0.5,
            (self.max_xyz[1] - self.min_xyz[1]) * 0.5,
            (self.max_xyz[2] - self.min_xyz[2]) * 0.5,
        )

    def overlaps(self, other: "AABB") -> bool:
        return (
            self.min_xyz[0] <= other.max_xyz[0] and self.max_xyz[0] >= other.min_xyz[0]
            and self.min_xyz[1] <= other.max_xyz[1] and self.max_xyz[1] >= other.min_xyz[1]
            and self.min_xyz[2] <= other.max_xyz[2] and self.max_xyz[2] >= other.min_xyz[2]
        )


def _v_sub(a: Vec3, b: Vec3) -> Vec3:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _v_cross(a: Vec3, b: Vec3) -> Vec3:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _v_dot(a: Vec3, b: Vec3) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def tri_intersects_aabb(p0: Vec3, p1: Vec3, p2: Vec3, box: AABB, eps: float = 1e-6) -> bool:
    """
    Exact 3D Triangle-vs-AABB intersection via Tomas Akenine-Möller's Separating Axis Theorem (13 axes).
    Returns True iff the triangle overlaps or touches the AABB interior.
    """
    c = box.center
    e = box.half_extents
    # Shrink slightly by eps so flush external contact doesn't false-positive
    ex, ey, ez = max(0.0, e[0] - eps), max(0.0, e[1] - eps), max(0.0, e[2] - eps)

    v0 = _v_sub(p0, c)
    v1 = _v_sub(p1, c)
    v2 = _v_sub(p2, c)

    # 1. Test 3 AABB face normals (X, Y, Z)
    if max(v0[0], v1[0], v2[0]) < -ex or min(v0[0], v1[0], v2[0]) > ex:
        return False
    if max(v0[1], v1[1], v2[1]) < -ey or min(v0[1], v1[1], v2[1]) > ey:
        return False
    if max(v0[2], v1[2], v2[2]) < -ez or min(v0[2], v1[2], v2[2]) > ez:
        return False

    f0 = _v_sub(v1, v0)
    f1 = _v_sub(v2, v1)
    f2 = _v_sub(v0, v2)

    # 2. Test 9 cross-product axes (e_i x f_j)
    for f in (f0, f1, f2):
        # Axis a00 = (0, -f.z, f.y)
        p_0 = -v0[1] * f[2] + v0[2] * f[1]
        p_1 = -v1[1] * f[2] + v1[2] * f[1]
        p_2 = -v2[1] * f[2] + v2[2] * f[1]
        r = ey * abs(f[2]) + ez * abs(f[1])
        if min(p_0, p_1, p_2) > r or max(p_0, p_1, p_2) < -r:
            return False

        # Axis a01 = (f.z, 0, -f.x)
        p_0 = v0[0] * f[2] - v0[2] * f[0]
        p_1 = v1[0] * f[2] - v1[2] * f[0]
        p_2 = v2[0] * f[2] - v2[2] * f[0]
        r = ex * abs(f[2]) + ez * abs(f[0])
        if min(p_0, p_1, p_2) > r or max(p_0, p_1, p_2) < -r:
            return False

        # Axis a02 = (-f.y, f.x, 0)
        p_0 = -v0[0] * f[1] + v0[1] * f[0]
        p_1 = -v1[0] * f[1] + v1[1] * f[0]
        p_2 = -v2[0] * f[1] + v2[1] * f[0]
        r = ex * abs(f[1]) + ey * abs(f[0])
        if min(p_0, p_1, p_2) > r or max(p_0, p_1, p_2) < -r:
            return False

    # 3. Test triangle plane normal
    n = _v_cross(f0, f1)
    d = _v_dot(n, v0)
    r = ex * abs(n[0]) + ey * abs(n[1]) + ez * abs(n[2])
    if abs(d) > r:
        return False

    return True


@dataclass
class KeepOutZone:
    name: str
    kind: str
    aabb: AABB
    allowed_parts: Set[str] = field(default_factory=set)
    allowed_materials: Set[str] = field(default_factory=set)


@dataclass
class PartRecord:
    name: str
    role: str
    material: str
    triangles: List[Tri]
    aabb: AABB


@dataclass
class GroundCheck:
    name: str
    min_y: float
    expected_support_y: float
    max_gap: float = 0.03


class SpatialGuard:
    """Tracks semantic 3D keep-out volumes and structural parts, auditing clashes and mesh hygiene."""

    def __init__(self) -> None:
        self.keepouts: List[KeepOutZone] = []
        self.parts: List[PartRecord] = []
        self.ground_checks: List[GroundCheck] = []

    def register_keepout(
        self,
        name: str,
        kind: str,
        min_xyz: Vec3,
        max_xyz: Vec3,
        allowed_parts: Sequence[str] = (),
        allowed_materials: Sequence[str] = (),
    ) -> KeepOutZone:
        kz = KeepOutZone(
            name=name,
            kind=kind,
            aabb=AABB(min_xyz, max_xyz),
            allowed_parts=set(allowed_parts),
            allowed_materials=set(allowed_materials),
        )
        self.keepouts.append(kz)
        return kz

    def register_part_triangles(
        self,
        name: str,
        role: str,
        triangles: Sequence[Tri],
        material: str = "generic",
    ) -> None:
        if not triangles:
            return
        min_p = [1e18, 1e18, 1e18]
        max_p = [-1e18, -1e18, -1e18]
        for tri in triangles:
            for p in tri:
                for k in range(3):
                    if p[k] < min_p[k]:
                        min_p[k] = p[k]
                    if p[k] > max_p[k]:
                        max_p[k] = p[k]
        self.parts.append(PartRecord(
            name=name,
            role=role,
            material=material,
            triangles=list(triangles),
            aabb=AABB((min_p[0], min_p[1], min_p[2]), (max_p[0], max_p[1], max_p[2])),
        ))

    def register_grounded(self, name: str, min_y: float, expected_support_y: float, max_gap: float = 0.03) -> None:
        self.ground_checks.append(GroundCheck(name, min_y, expected_support_y, max_gap))

    def audit(self, degenerate_area_eps: float = 1e-10) -> Dict[str, object]:
        clashes: List[Dict[str, object]] = []
        floating: List[Dict[str, object]] = []
        hygiene_errors: List[str] = []
        total_tris = 0
        degenerate_tris = 0

        for part in self.parts:
            total_tris += len(part.triangles)
            for p0, p1, p2 in part.triangles:
                for pt in (p0, p1, p2):
                    if not (math.isfinite(pt[0]) and math.isfinite(pt[1]) and math.isfinite(pt[2])):
                        hygiene_errors.append(f"Non-finite vertex in part '{part.name}': {pt}")
                c = _v_cross(_v_sub(p1, p0), _v_sub(p2, p0))
                area2 = math.sqrt(c[0] * c[0] + c[1] * c[1] + c[2] * c[2])
                if area2 < degenerate_area_eps:
                    degenerate_tris += 1

            for kz in self.keepouts:
                if part.name in kz.allowed_parts or part.material in kz.allowed_materials:
                    continue
                if not part.aabb.overlaps(kz.aabb):
                    continue
                hit_count = 0
                sample_pt: Optional[Vec3] = None
                for p0, p1, p2 in part.triangles:
                    if tri_intersects_aabb(p0, p1, p2, kz.aabb):
                        hit_count += 1
                        if sample_pt is None:
                            sample_pt = (
                                round((p0[0] + p1[0] + p2[0]) / 3.0, 3),
                                round((p0[1] + p1[1] + p2[1]) / 3.0, 3),
                                round((p0[2] + p1[2] + p2[2]) / 3.0, 3),
                            )
                if hit_count > 0:
                    clashes.append({
                        "part": part.name,
                        "role": part.role,
                        "material": part.material,
                        "keepout": kz.name,
                        "keepout_kind": kz.kind,
                        "hit_triangles": hit_count,
                        "sample_xyz": sample_pt,
                    })

        for gc in self.ground_checks:
            gap = gc.min_y - gc.expected_support_y
            if gap > gc.max_gap:
                floating.append({
                    "part": gc.name,
                    "min_y": round(gc.min_y, 3),
                    "expected_support_y": round(gc.expected_support_y, 3),
                    "floating_gap_m": round(gap, 3),
                })

        if degenerate_tris > 0:
            hygiene_errors.append(f"Found {degenerate_tris} zero-area degenerate triangles.")

        passed = (len(clashes) == 0 and len(floating) == 0 and len(hygiene_errors) == 0)
        return {
            "passed": passed,
            "total_parts": len(self.parts),
            "total_triangles": total_tris,
            "keepouts_checked": len(self.keepouts),
            "clashes": clashes,
            "floating": floating,
            "hygiene_errors": hygiene_errors,
        }


# ---------------------------------------------------------------------------
# Standalone GLB / OBJ Loaders for CLI Auditing
# ---------------------------------------------------------------------------

def load_glb_parts(path: Path) -> List[Tuple[str, str, List[Tri]]]:
    data = path.read_bytes()
    magic, ver, length = struct.unpack_from("<4sII", data, 0)
    if magic != b"glTF" or ver != 2 or length != len(data):
        raise ValueError(f"Invalid GLB header in {path}")
    j_len, j_type = struct.unpack_from("<I4s", data, 12)
    if j_type != b"JSON":
        raise ValueError("Missing JSON chunk in GLB")
    gltf = json.loads(data[20:20 + j_len].decode("utf-8"))
    b_off = 20 + j_len
    b_len, b_type = struct.unpack_from("<I4s", data, b_off)
    if b_type != b"BIN\x00":
        raise ValueError("Missing BIN chunk in GLB")
    bin_blob = data[b_off + 8:b_off + 8 + b_len]

    out: List[Tuple[str, str, List[Tri]]] = []
    for node in gltf.get("nodes", []):
        if "mesh" not in node:
            continue
        nname = node.get("name", f"node_{node['mesh']}")
        tx, ty, tz = node.get("translation", [0.0, 0.0, 0.0])
        mesh = gltf["meshes"][node["mesh"]]
        for p_idx, prim in enumerate(mesh.get("primitives", [])):
            m_idx = prim.get("material")
            mname = gltf["materials"][m_idx]["name"] if (m_idx is not None and m_idx < len(gltf.get("materials", []))) else "default"
            pos_acc = gltf["accessors"][prim["attributes"]["POSITION"]]
            bv_p = gltf["bufferViews"][pos_acc["bufferView"]]
            p_off = bv_p.get("byteOffset", 0) + pos_acc.get("byteOffset", 0)
            verts: List[Vec3] = []
            for k in range(pos_acc["count"]):
                x, y, z = struct.unpack_from("<3f", bin_blob, p_off + k * 12)
                verts.append((x + tx, y + ty, z + tz))

            tris: List[Tri] = []
            if "indices" in prim:
                idx_acc = gltf["accessors"][prim["indices"]]
                bv_i = gltf["bufferViews"][idx_acc["bufferView"]]
                i_off = bv_i.get("byteOffset", 0) + idx_acc.get("byteOffset", 0)
                ctype = idx_acc["componentType"]
                fmt, step = ("<H", 2) if ctype == 5123 else ("<I", 4)
                indices = [struct.unpack_from(fmt, bin_blob, i_off + k * step)[0] for k in range(idx_acc["count"])]
                for k in range(0, len(indices), 3):
                    tris.append((verts[indices[k]], verts[indices[k + 1]], verts[indices[k + 2]]))
            else:
                for k in range(0, len(verts), 3):
                    tris.append((verts[k], verts[k + 1], verts[k + 2]))
            out.append((f"{nname}:{mname}#{p_idx}", mname, tris))
    return out


def load_obj_parts(path: Path) -> List[Tuple[str, str, List[Tri]]]:
    verts: List[Vec3] = []
    cur_obj = "default"
    cur_mat = "default"
    grouped: Dict[Tuple[str, str], List[Tri]] = {}
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = s.split()
        tag = parts[0]
        if tag == "v" and len(parts) >= 4:
            verts.append((float(parts[1]), float(parts[2]), float(parts[3])))
        elif tag in ("o", "g") and len(parts) >= 2:
            cur_obj = parts[1]
        elif tag == "usemtl" and len(parts) >= 2:
            cur_mat = parts[1]
        elif tag == "f" and len(parts) >= 4:
            idxs = [int(tok.split("/")[0]) - 1 for tok in parts[1:]]
            key = (cur_obj, cur_mat)
            lst = grouped.setdefault(key, [])
            for i in range(1, len(idxs) - 1):
                lst.append((verts[idxs[0]], verts[idxs[i]], verts[idxs[i + 1]]))
    return [(f"{o}:{m}", m, tris) for (o, m), tris in grouped.items()]


def main() -> None:
    parser = argparse.ArgumentParser(description="3D Spatial Collision & Architectural Clearance QA Auditor")
    parser.add_argument("model", help="Path to .glb or .obj 3D model")
    parser.add_argument("--keepouts", default="", help="Optional JSON file listing keep-out AABBs")
    args = parser.parse_args()

    model_path = Path(args.model)
    ext = model_path.suffix.lower()
    if ext == ".glb":
        raw_parts = load_glb_parts(model_path)
    elif ext == ".obj":
        raw_parts = load_obj_parts(model_path)
    else:
        raise ValueError(f"Unsupported model extension: {ext} (expected .glb or .obj)")

    guard = SpatialGuard()
    for pname, mname, tris in raw_parts:
        guard.register_part_triangles(pname, "mesh", tris, material=mname)

    if args.keepouts:
        kdata = json.loads(Path(args.keepouts).read_text(encoding="utf-8"))
        for k in kdata.get("keepouts", []):
            guard.register_keepout(
                name=k["name"],
                kind=k.get("kind", "opening"),
                min_xyz=tuple(k["min"]),
                max_xyz=tuple(k["max"]),
                allowed_parts=k.get("allowed_parts", []),
                allowed_materials=k.get("allowed_materials", []),
            )

    rep = guard.audit()
    print(f"=== 3D SPATIAL QA AUDIT: {model_path.name} ===")
    print(f"  Parts: {rep['total_parts']} | Triangles: {rep['total_triangles']:,} | Keep-Outs Checked: {rep['keepouts_checked']}")
    for c in rep["clashes"]:
        print(f"  [CLASH] Part '{c['part']}' ({c['material']}) pierces {c['keepout_kind']} '{c['keepout']}' ({c['hit_triangles']} tris @ {c['sample_xyz']})")
    for fl in rep["floating"]:
        print(f"  [FLOATING] Part '{fl['part']}' hovers {fl['floating_gap_m']}m above support y={fl['expected_support_y']}")
    for err in rep["hygiene_errors"]:
        print(f"  [HYGIENE] {err}")

    if not rep["passed"]:
        print("  [FAIL] Spatial QA audit failed — resolve clashes/errors before shipping!")
        sys.exit(1)
    print("  [PASS] Zero clashes, zero floating parts, clean mesh hygiene!")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-04] SUITE: 3D Skills
SOURCE_PATH: 3D Skills/3d-texture-pbr-design/scripts/generate_pbr_textures.py
SHA256: dbcc2cb869622a2e15b0472d33ea9e3076532015b64a3fd6dbb080f1959115df | BYTES: 18046 | LINES: 466
================================================================================

```python
#!/usr/bin/env python3
"""
generate_pbr_textures.py — Seamless Procedural PBR & Stylized Texture Suite Generator.

Uses only Python 3 standard library + Pillow (PIL).
Generates perfectly tileable (seamless) PBR texture maps:
  - albedo.png     (sRGB base color, style-adapted: realistic / stylized / anime)
  - normal.png     (Tangent-space Normal map, OpenGL +Y or DirectX -Y)
  - roughness.png  (Linear grayscale)
  - metallic.png   (Linear grayscale)
  - height.png     (Linear grayscale)
  - ao.png         (Linear ambient occlusion derived from height cavities)
  - orm.png        (Channel-packed R=AO, G=Roughness, B=Metallic)
  - emissive.png   (Optional self-lit aura/rune glow mask when preset uses accent glow)

Presets:
  stone_brick, brushed_metal, wood_grain, anime_cel_fabric,
  obsidian_runes, organic_scales, stylized_plaster, cyber_hex_panel
"""

from __future__ import annotations

import argparse
import math
import os
from typing import Callable, List, Tuple
from PIL import Image


# ---------------------------------------------------------------------------
# Color & Math Helpers
# ---------------------------------------------------------------------------

def clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return lo if x < lo else (hi if x > hi else x)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def smoothstep(edge0: float, edge1: float, x: float) -> float:
    t = clamp((x - edge0) / max(edge1 - edge0, 1e-8))
    return t * t * (3.0 - 2.0 * t)


def parse_hex(hex_str: str) -> Tuple[float, float, float]:
    s = hex_str.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    return (int(s[0:2], 16) / 255.0, int(s[2:4], 16) / 255.0, int(s[4:6], 16) / 255.0)


def lerp_rgb(c1: Tuple[float, float, float], c2: Tuple[float, float, float], t: float) -> Tuple[float, float, float]:
    t = clamp(t)
    return (lerp(c1[0], c2[0], t), lerp(c1[1], c2[1], t), lerp(c1[2], c2[2], t))


def hash2d(ix: int, iy: int, seed: int) -> float:
    h = (ix * 374761393 + iy * 668265263 + seed * 1442695041) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    h ^= (h >> 16)
    return (h & 0xFFFFFF) / float(0x1000000)


# ---------------------------------------------------------------------------
# Tileable (Periodic) Procedural Noise
# ---------------------------------------------------------------------------

def tile_value_noise(u: float, v: float, period_x: int, period_y: int, seed: int) -> float:
    fx = (u % 1.0) * period_x
    fy = (v % 1.0) * period_y
    ix = int(math.floor(fx))
    iy = int(math.floor(fy))
    tx = fx - ix
    ty = fy - iy
    sx = tx * tx * (3.0 - 2.0 * tx)
    sy = ty * ty * (3.0 - 2.0 * ty)

    x0 = ix % period_x
    x1 = (ix + 1) % period_x
    y0 = iy % period_y
    y1 = (iy + 1) % period_y

    v00 = hash2d(x0, y0, seed)
    v10 = hash2d(x1, y0, seed)
    v01 = hash2d(x0, y1, seed)
    v11 = hash2d(x1, y1, seed)

    return lerp(lerp(v00, v10, sx), lerp(v01, v11, sx), sy)


def tile_fbm(u: float, v: float, base_px: int, base_py: int, octaves: int, seed: int, persistence: float = 0.5) -> float:
    total = 0.0
    amp = 1.0
    norm = 0.0
    px, py = base_px, base_py
    for o in range(octaves):
        total += amp * tile_value_noise(u, v, px, py, seed + o * 97)
        norm += amp
        amp *= persistence
        px *= 2
        py *= 2
    return total / norm


def tile_voronoi(u: float, v: float, cells_x: int, cells_y: int, seed: int) -> Tuple[float, float, float]:
    """Periodic Worley/Voronoi noise returning (f1_dist, edge_dist, cell_id)."""
    fx = (u % 1.0) * cells_x
    fy = (v % 1.0) * cells_y
    ix = int(math.floor(fx))
    iy = int(math.floor(fy))

    d1 = 1e9
    d2 = 1e9
    best_id = 0.0

    for oy in (-1, 0, 1):
        for ox in (-1, 0, 1):
            cx = (ix + ox) % cells_x
            cy = (iy + oy) % cells_y
            rx = hash2d(cx, cy, seed + 11)
            ry = hash2d(cx, cy, seed + 37)
            px = (ix + ox) + rx
            py = (iy + oy) + ry
            dx = px - fx
            dy = py - fy
            dist = math.hypot(dx, dy)
            if dist < d1:
                d2 = d1
                d1 = dist
                best_id = hash2d(cx, cy, seed + 71)
            elif dist < d2:
                d2 = dist

    return d1, max(0.0, d2 - d1), best_id


# ---------------------------------------------------------------------------
# Material Presets
# ---------------------------------------------------------------------------

def eval_material(
    preset: str,
    u: float,
    v: float,
    c_prim: Tuple[float, float, float],
    c_sec: Tuple[float, float, float],
    c_acc: Tuple[float, float, float],
    style: str,
    seed: int,
) -> Tuple[Tuple[float, float, float], float, float, float, Tuple[float, float, float]]:
    """
    Returns (albedo_rgb, height, roughness, metallic, emissive_rgb) for UV in [0, 1).
    """
    emissive = (0.0, 0.0, 0.0)
    octaves = 2 if style == "anime" else (3 if style == "stylized" else 5)

    if preset == "stone_brick":
        rows, cols = 6, 3
        row = int(math.floor(v * rows))
        u_shift = (u + (0.5 / cols if row % 2 else 0.0)) % 1.0
        warp = (tile_fbm(u, v, 8, 8, octaves, seed) - 0.5) * (0.012 if style != "anime" else 0.005)
        bu = ((u_shift + warp) * cols) % 1.0
        bv = ((v + warp) * rows) % 1.0
        bid = hash2d(int((u_shift * cols) % cols), row % rows, seed + 5)

        mortar_u = min(bu, 1.0 - bu) * cols
        mortar_v = min(bv, 1.0 - bv) * rows
        edge = min(mortar_u, mortar_v)
        brick_mask = smoothstep(0.04, 0.14, edge)

        grain = tile_fbm(u, v, 16, 16, octaves, seed + 33)
        height = brick_mask * (0.62 + 0.18 * bid + 0.20 * grain)
        col = lerp_rgb(c_sec, c_prim, clamp(0.35 + 0.45 * bid + 0.25 * (grain - 0.5)))
        col = lerp_rgb((c_sec[0] * 0.55, c_sec[1] * 0.55, c_sec[2] * 0.6), col, brick_mask)
        roughness = lerp(0.92, 0.68 + 0.22 * grain, brick_mask)
        metallic = 0.0

    elif preset == "brushed_metal":
        streaks = tile_fbm(u, v, 4, 64, octaves, seed + 3, 0.55)
        broad = tile_fbm(u, v, 6, 6, 3, seed + 19)
        seam_u = smoothstep(0.015, 0.035, min(u, 1.0 - u))
        seam_v = smoothstep(0.015, 0.035, min(v, 1.0 - v))
        panel = seam_u * seam_v
        height = panel * (0.55 + 0.28 * streaks + 0.12 * broad)
        col = lerp_rgb(c_sec, c_prim, clamp(0.35 + 0.5 * streaks + 0.15 * broad))
        col = lerp_rgb((col[0] * 0.45, col[1] * 0.45, col[2] * 0.5), col, panel)
        roughness = clamp(0.22 + 0.24 * streaks + 0.15 * (1.0 - panel), 0.12, 0.78)
        metallic = 0.96 if panel > 0.5 else 0.4

    elif preset == "wood_grain":
        warp = tile_fbm(u, v, 6, 4, octaves, seed + 7)
        ring = 0.5 + 0.5 * math.sin((u * 10.0 + warp * 2.6) * 2.0 * math.pi)
        fine = tile_fbm(u, v, 48, 6, max(2, octaves - 1), seed + 29)
        plank = smoothstep(0.012, 0.032, min((u * 4.0) % 1.0, 1.0 - ((u * 4.0) % 1.0)))
        val = 0.65 * ring + 0.35 * fine
        height = plank * (0.45 + 0.5 * val)
        col = lerp_rgb(c_sec, c_prim, val)
        col = lerp_rgb((c_sec[0] * 0.45, c_sec[1] * 0.42, c_sec[2] * 0.4), col, plank)
        roughness = clamp(0.45 + 0.32 * (1.0 - val), 0.32, 0.88)
        metallic = 0.0

    elif preset == "anime_cel_fabric":
        weave_u = 0.5 + 0.5 * math.sin(u * 48.0 * 2.0 * math.pi)
        weave_v = 0.5 + 0.5 * math.sin(v * 48.0 * 2.0 * math.pi)
        weave = 0.5 * (weave_u + weave_v)
        fold = tile_fbm(u, v, 4, 4, 2, seed + 13)
        # Soft stylized diagonal trim band
        stripe = smoothstep(0.84, 0.90, 0.5 + 0.5 * math.sin((u + v) * 2.0 * 2.0 * math.pi))
        height = 0.45 + 0.35 * fold + 0.12 * weave + 0.08 * stripe
        base_col = lerp_rgb(c_sec, c_prim, smoothstep(0.25, 0.75, fold))
        col = lerp_rgb(base_col, c_acc, stripe)
        roughness = lerp(0.82, 0.35, stripe)
        metallic = 0.75 * stripe

    elif preset == "obsidian_runes":
        d1, edge, cid = tile_voronoi(u, v, 6, 6, seed + 41)
        grain = tile_fbm(u, v, 12, 12, octaves, seed + 53)
        crack = 1.0 - smoothstep(0.02, 0.10, edge)
        # Carved glowing veins along Voronoi edges
        rune_glow = (1.0 - smoothstep(0.0, 0.065, edge)) * smoothstep(0.32, 0.68, tile_fbm(u, v, 4, 4, 2, seed + 91))
        height = clamp((1.0 - crack * 0.85) * (0.55 + 0.25 * cid + 0.20 * grain))
        col = lerp_rgb(c_prim, c_sec, clamp(0.4 * cid + 0.6 * grain))
        col = lerp_rgb(col, c_acc, rune_glow * 0.7)
        roughness = lerp(0.18 + 0.35 * grain, 0.12, rune_glow)
        metallic = 0.08
        emissive = (c_acc[0] * rune_glow * 1.4, c_acc[1] * rune_glow * 1.4, c_acc[2] * rune_glow * 1.4)

    elif preset == "organic_scales":
        rows, cols = 8, 8
        sv = v * rows
        row = int(math.floor(sv))
        su = (u * cols + (0.5 if row % 2 else 0.0)) % cols
        lu = (su % 1.0) - 0.5
        lv = (sv % 1.0) - 0.5
        dist = math.hypot(lu * 1.15, (lv - 0.15) * 0.95)
        scale = 1.0 - smoothstep(0.36, 0.55, dist)
        ridge = 1.0 - smoothstep(0.0, 0.18, abs(lu))
        micro = tile_fbm(u, v, 16, 16, octaves, seed + 61)
        height = clamp(scale * (0.6 + 0.25 * ridge + 0.15 * micro))
        col = lerp_rgb(c_sec, c_prim, clamp(scale * (0.7 + 0.3 * micro)))
        col = lerp_rgb(col, c_acc, scale * ridge * 0.25)
        roughness = clamp(0.28 + 0.42 * (1.0 - scale) + 0.15 * micro, 0.18, 0.85)
        metallic = 0.15 * scale

    elif preset == "stylized_plaster":
        broad = tile_fbm(u, v, 5, 5, octaves, seed + 17)
        trowel = tile_fbm(u, v, 12, 6, max(2, octaves - 1), seed + 79)
        height = clamp(0.35 + 0.45 * broad + 0.20 * trowel)
        col = lerp_rgb(c_sec, c_prim, smoothstep(0.2, 0.85, 0.65 * broad + 0.35 * trowel))
        roughness = clamp(0.72 + 0.22 * (1.0 - trowel), 0.55, 0.96)
        metallic = 0.0

    elif preset == "cyber_hex_panel":
        # Tileable hexagonal grid approximation via periodic offset cells
        d1, edge, cid = tile_voronoi(u, v, 8, 8, seed + 101)
        # Snap Voronoi into structured tech grid feel by blending with regular bevels
        gx = min((u * 4.0) % 1.0, 1.0 - ((u * 4.0) % 1.0))
        gy = min((v * 4.0) % 1.0, 1.0 - ((v * 4.0) % 1.0))
        grid_seam = smoothstep(0.025, 0.06, min(gx, gy))
        circuit_glow = (1.0 - grid_seam) * smoothstep(0.55, 0.72, tile_fbm(u, v, 8, 8, 2, seed + 115))
        micro = tile_fbm(u, v, 24, 24, octaves, seed + 123)
        height = clamp(grid_seam * (0.65 + 0.2 * cid + 0.15 * micro))
        col = lerp_rgb(c_prim, c_sec, clamp(0.5 * cid + 0.3 * micro))
        col = lerp_rgb(col, c_acc, circuit_glow * 0.85)
        roughness = lerp(0.24 + 0.22 * micro, 0.10, circuit_glow)
        metallic = 0.85 * grid_seam
        emissive = (c_acc[0] * circuit_glow * 1.5, c_acc[1] * circuit_glow * 1.5, c_acc[2] * circuit_glow * 1.5)
    else:
        raise ValueError(f"Unknown preset: {preset}")

    # Style post-treatment
    if style == "anime":
        # Quantize slightly into crisp cel value bands & boost clarity
        lum = 0.299 * col[0] + 0.587 * col[1] + 0.114 * col[2]
        q_lum = math.floor(lum * 5.0 + 0.5) / 5.0
        ratio = q_lum / max(lum, 1e-4)
        col = (clamp(col[0] * lerp(1.0, ratio, 0.55)),
               clamp(col[1] * lerp(1.0, ratio, 0.55)),
               clamp(col[2] * lerp(1.0, ratio, 0.55)))
        height = lerp(0.5, height, 0.55)
    elif style == "stylized":
        # Subtle warm-cool value boost
        col = (clamp(col[0] * 1.04), clamp(col[1] * 1.02), clamp(col[2] * 1.04))

    return col, clamp(height), clamp(roughness), clamp(metallic), emissive


# ---------------------------------------------------------------------------
# Map Derivation (Sobel Normal + Cavity AO + ORM Packing)
# ---------------------------------------------------------------------------

def generate_suite(
    preset: str,
    style: str,
    size: int,
    primary_hex: str,
    secondary_hex: str,
    accent_hex: str,
    normal_strength: float,
    normal_format: str,
    seed: int,
    out_dir: str,
) -> List[str]:
    os.makedirs(out_dir, exist_ok=True)
    c_prim = parse_hex(primary_hex)
    c_sec = parse_hex(secondary_hex)
    c_acc = parse_hex(accent_hex)

    albedo_img = Image.new("RGB", (size, size))
    height_grid = [[0.0] * size for _ in range(size)]
    rough_grid = [[0.0] * size for _ in range(size)]
    metal_grid = [[0.0] * size for _ in range(size)]
    emissive_img = Image.new("RGB", (size, size))
    has_emissive = False

    a_px = albedo_img.load()
    e_px = emissive_img.load()

    for y in range(size):
        v = y / float(size)
        for x in range(size):
            u = x / float(size)
            col, h, r, m, em = eval_material(preset, u, v, c_prim, c_sec, c_acc, style, seed)
            a_px[x, y] = (int(clamp(col[0]) * 255), int(clamp(col[1]) * 255), int(clamp(col[2]) * 255))
            height_grid[y][x] = h
            rough_grid[y][x] = r
            metal_grid[y][x] = m
            if em[0] > 0.01 or em[1] > 0.01 or em[2] > 0.01:
                has_emissive = True
            e_px[x, y] = (int(clamp(em[0]) * 255), int(clamp(em[1]) * 255), int(clamp(em[2]) * 255))

    # Derive seamless tangent-space Normal map + Cavity AO using wrapped indexing
    normal_img = Image.new("RGB", (size, size))
    height_img = Image.new("L", (size, size))
    rough_img = Image.new("L", (size, size))
    metal_img = Image.new("L", (size, size))
    ao_img = Image.new("L", (size, size))
    orm_img = Image.new("RGB", (size, size))

    n_px = normal_img.load()
    h_px = height_img.load()
    r_px = rough_img.load()
    m_px = metal_img.load()
    ao_px = ao_img.load()
    orm_px = orm_img.load()

    y_sign = 1.0 if normal_format == "opengl" else -1.0

    for y in range(size):
        ym = (y - 1) % size
        yp = (y + 1) % size
        ym2 = (y - 2) % size
        yp2 = (y + 2) % size
        for x in range(size):
            xm = (x - 1) % size
            xp = (x + 1) % size
            xm2 = (x - 2) % size
            xp2 = (x + 2) % size

            tl = height_grid[ym][xm]
            tc = height_grid[ym][x]
            tr = height_grid[ym][xp]
            ml = height_grid[y][xm]
            mc = height_grid[y][x]
            mr = height_grid[y][xp]
            bl = height_grid[yp][xm]
            bc = height_grid[yp][x]
            br = height_grid[yp][xp]

            dx = (tr + 2.0 * mr + br) - (tl + 2.0 * ml + bl)
            dy = (bl + 2.0 * bc + br) - (tl + 2.0 * tc + tr)

            nx = -dx * normal_strength
            ny = dy * normal_strength * y_sign
            nz = 1.0
            inv = 1.0 / math.sqrt(nx * nx + ny * ny + nz * nz)
            nx *= inv
            ny *= inv
            nz *= inv
            n_px[x, y] = (
                int(clamp(nx * 0.5 + 0.5) * 255),
                int(clamp(ny * 0.5 + 0.5) * 255),
                int(clamp(nz * 0.5 + 0.5) * 255),
            )

            # Cavity Ambient Occlusion: compare center height to local neighborhood average
            avg_nbr = (
                tl + tc + tr + ml + mr + bl + bc + br
                + height_grid[ym2][x] + height_grid[yp2][x]
                + height_grid[y][xm2] + height_grid[y][xp2]
            ) / 12.0
            cavity = max(0.0, avg_nbr - mc)
            ao_val = clamp(1.0 - cavity * 2.8 - (1.0 - mc) * 0.18, 0.25, 1.0)

            h_b = int(mc * 255)
            r_b = int(rough_grid[y][x] * 255)
            m_b = int(metal_grid[y][x] * 255)
            ao_b = int(ao_val * 255)

            h_px[x, y] = h_b
            r_px[x, y] = r_b
            m_px[x, y] = m_b
            ao_px[x, y] = ao_b
            orm_px[x, y] = (ao_b, r_b, m_b)

    written: List[str] = []
    for fname, img in [
        ("albedo.png", albedo_img),
        ("normal.png", normal_img),
        ("roughness.png", rough_img),
        ("metallic.png", metal_img),
        ("height.png", height_img),
        ("ao.png", ao_img),
        ("orm.png", orm_img),
    ]:
        p = os.path.join(out_dir, fname)
        img.save(p)
        written.append(p)

    if has_emissive:
        p = os.path.join(out_dir, "emissive.png")
        emissive_img.save(p)
        written.append(p)

    return written


def main() -> None:
    presets = [
        "stone_brick", "brushed_metal", "wood_grain", "anime_cel_fabric",
        "obsidian_runes", "organic_scales", "stylized_plaster", "cyber_hex_panel",
    ]
    parser = argparse.ArgumentParser(description="Seamless Procedural PBR & Stylized Texture Suite Generator")
    parser.add_argument("--preset", choices=presets, default="obsidian_runes")
    parser.add_argument("--style", choices=["realistic", "stylized", "anime"], default="stylized")
    parser.add_argument("--size", type=int, default=256, help="Square resolution (e.g. 256, 512, 1024)")
    parser.add_argument("--primary", default="#2A2E3B", help="Primary hex color")
    parser.add_argument("--secondary", default="#474E66", help="Secondary hex color")
    parser.add_argument("--accent", default="#00E5FF", help="Accent / emissive hex color")
    parser.add_argument("--normal-strength", type=float, default=3.2)
    parser.add_argument("--normal-format", choices=["opengl", "directx"], default="opengl")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out-dir", default="./generated_textures")
    args = parser.parse_args()

    files = generate_suite(
        preset=args.preset,
        style=args.style,
        size=args.size,
        primary_hex=args.primary,
        secondary_hex=args.secondary,
        accent_hex=args.accent,
        normal_strength=args.normal_strength,
        normal_format=args.normal_format,
        seed=args.seed,
        out_dir=args.out_dir,
    )
    print(f"Generated {len(files)} seamless maps in {args.out_dir}:")
    for f in files:
        print(f"  - {f}")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-05] SUITE: AI Prompting & Meta-Skills
SOURCE_PATH: AI Prompting & Meta-Skills/meta-skill-architect/scripts/validate_skill_pack.py
SHA256: 0c01bf66fdfed4594dbddab0b3ea73d46d3a458b4fa3086657aacc1668658e8c | BYTES: 7034 | LINES: 155
================================================================================

```python
#!/usr/bin/env python3
"""
validate_skill_pack.py — Zero-dependency Agent Skill Suite Validator & Universal Packager.

Checks any AI skill suite directory for:
  1. Valid YAML frontmatter (`name` kebab-case, `description` non-empty) in every SKILL.md
  2. Every referenced `references/...` and `scripts/...` path actually exists on disk
  3. Token budget compliance on QUICK_START prompts (warns/fails if > max_quick_tokens)
  4. Optional compilation of ALL_<PREFIX>_SKILLS_MASTER_PROMPT.md + portable .zip bundle
     with automatic zipfile.testzip() integrity verification!
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import zipfile
from typing import List, Tuple

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
REF_PATH_RE = re.compile(r"`((?:references|scripts)/[A-Za-z0-9_./-]+)`")


def estimate_tokens(text: str) -> int:
    return max(1, (len(text) + 3) // 4)


def validate_suite(suite_dir: str, max_quick_tokens: int = 700) -> Tuple[List[str], List[str], List[str]]:
    suite_dir = os.path.abspath(suite_dir)
    errors: List[str] = []
    warnings: List[str] = []
    skills_found: List[str] = []

    if not os.path.isdir(suite_dir):
        return [f"Directory does not exist: {suite_dir}"], warnings, skills_found

    for entry in sorted(os.listdir(suite_dir)):
        spath = os.path.join(suite_dir, entry)
        sk_md = os.path.join(spath, "SKILL.md")
        if os.path.isdir(spath) and os.path.isfile(sk_md):
            skills_found.append(entry)
            with open(sk_md, "r", encoding="utf-8") as f:
                content = f.read()

            fm = FRONTMATTER_RE.match(content)
            if not fm:
                errors.append(f"{entry}/SKILL.md: missing YAML frontmatter (--- ... ---)")
            else:
                body = fm.group(1)
                m_name = re.search(r"^name:\s*([a-z0-9][a-z0-9_-]*)\s*$", body, re.MULTILINE)
                m_desc = re.search(r"^description:\s*(.+)$", body, re.MULTILINE)
                if not m_name:
                    errors.append(f"{entry}/SKILL.md: missing or invalid kebab-case 'name:'")
                elif m_name.group(1) != entry:
                    warnings.append(f"{entry}/SKILL.md: name '{m_name.group(1)}' differs from folder '{entry}'")
                if not m_desc or len(m_desc.group(1).strip()) < 25:
                    errors.append(f"{entry}/SKILL.md: missing or too-short 'description:'")

            # Verify every referenced local path exists
            for rel_ref in set(REF_PATH_RE.findall(content)):
                target = os.path.join(spath, rel_ref)
                if not os.path.isfile(target):
                    errors.append(f"{entry}/SKILL.md: broken reference `{rel_ref}`")

            line_count = content.count("\n") + 1
            if line_count > 260:
                warnings.append(f"{entry}/SKILL.md: {line_count} lines (consider moving lookup detail to references/)")

    if not skills_found:
        errors.append(f"No modular skill folders (containing SKILL.md) found in {suite_dir}")

    # Validate QUICK_START prompt token count if present
    for fname in sorted(os.listdir(suite_dir)):
        if fname.startswith("QUICK_START") and fname.endswith(".md"):
            with open(os.path.join(suite_dir, fname), "r", encoding="utf-8") as f:
                toks = estimate_tokens(f.read())
            if toks > max_quick_tokens:
                warnings.append(f"{fname}: ~{toks} tokens exceeds recommended <= {max_quick_tokens} budget")

    return errors, warnings, skills_found


def package_suite(suite_dir: str, title: str, master_out: str, zip_out: str) -> Tuple[int, int]:
    suite_dir = os.path.abspath(suite_dir)
    skills = sorted(
        d for d in os.listdir(suite_dir)
        if os.path.isdir(os.path.join(suite_dir, d)) and os.path.isfile(os.path.join(suite_dir, d, "SKILL.md"))
    )

    parts = [
        f"# {title}\n\n",
        "> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.\n\n",
        "---\n\n",
    ]
    for sk in skills:
        with open(os.path.join(suite_dir, sk, "SKILL.md"), "r", encoding="utf-8") as f:
            parts.append(f"<!-- SKILL: {sk} -->\n\n{f.read().strip()}\n\n")
        ref_dir = os.path.join(suite_dir, sk, "references")
        if os.path.isdir(ref_dir):
            for rname in sorted(os.listdir(ref_dir)):
                rpath = os.path.join(ref_dir, rname)
                if os.path.isfile(rpath):
                    with open(rpath, "r", encoding="utf-8") as f:
                        parts.append(f"### Reference: `{sk}/references/{rname}`\n\n{f.read().strip()}\n\n")
        parts.append("---\n\n")

    os.makedirs(os.path.dirname(os.path.abspath(master_out)), exist_ok=True)
    with open(master_out, "w", encoding="utf-8") as f:
        f.write("".join(parts))

    os.makedirs(os.path.dirname(os.path.abspath(zip_out)), exist_ok=True)
    with zipfile.ZipFile(zip_out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(master_out, os.path.basename(master_out))
        for root, _, files in os.walk(suite_dir):
            for fname in sorted(files):
                full = os.path.join(root, fname)
                rel = os.path.relpath(full, suite_dir)
                zf.write(full, rel)

    with zipfile.ZipFile(zip_out, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            raise RuntimeError(f"ZIP integrity check failed on {bad}")

    return os.path.getsize(master_out), os.path.getsize(zip_out)


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate and optionally package a universal AI Skill Suite")
    parser.add_argument("suite_dir", help="Path to the skill suite directory")
    parser.add_argument("--max-quick-tokens", type=int, default=750)
    parser.add_argument("--package-title", default="", help="If set, also build master prompt and zip")
    parser.add_argument("--master-out", default="")
    parser.add_argument("--zip-out", default="")
    args = parser.parse_args()

    errors, warnings, skills = validate_suite(args.suite_dir, args.max_quick_tokens)
    print(f"Suite: {os.path.basename(os.path.abspath(args.suite_dir))} | Skills found: {len(skills)} ({', '.join(skills)})")
    for w in warnings:
        print(f"  [WARN] {w}")
    for e in errors:
        print(f"  [ERROR] {e}")
    if errors:
        sys.exit(1)
    print("  [PASS] Frontmatter, links, and structure validated!")

    if args.package_title and args.master_out and args.zip_out:
        msize, zsize = package_suite(args.suite_dir, args.package_title, args.master_out, args.zip_out)
        print(f"  [PACKAGED] Master: {msize:,} bytes | ZIP (verified): {zsize:,} bytes")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-06] SUITE: Baking Science, Fermentation & Specialty Coffee-Tea
SOURCE_PATH: Baking Science, Fermentation & Specialty Coffee-Tea/baking-bakers-math-and-pastry-science/scripts/bakers_and_brew_calc.py
SHA256: 9491dcefa356591b87fc03e55df2d4b7479a9f4a648d791fcdedb23db3822562 | BYTES: 4634 | LINES: 113
================================================================================

```python
#!/usr/bin/env python3
"""
bakers_and_brew_calc.py — Zero-dependency Baker's Percentage, Pan Scaling & Coffee/Tea Brew Calculator.

Deterministically computes:
  1. Exact gram weights for bread/sourdough doughs AND true total hydration accounting for starter hydration
  2. Exact pan-area scaling multiplier between round/rectangular baking pans
  3. Exact coffee/tea gram-to-water brew weights by method
"""

from __future__ import annotations

import argparse
import math
from typing import Dict

BREW_RATIOS = {
    "espresso": 2.0,
    "aeropress": 14.0,
    "pourover": 16.0,
    "french_press": 15.0,
    "cold_brew_concentrate": 8.0,
}


def calc_dough(
    flour_g: float,
    hydration_pct: float,
    salt_pct: float = 2.0,
    starter_pct: float = 20.0,
    starter_hydration_pct: float = 100.0,
) -> Dict[str, float]:
    if flour_g <= 0 or hydration_pct <= 0 or salt_pct < 0 or starter_pct < 0 or starter_hydration_pct <= 0:
        raise ValueError("Flour, hydration, and starter hydration must be > 0; salt and starter >= 0.")
    water_g = flour_g * (hydration_pct / 100.0)
    salt_g = flour_g * (salt_pct / 100.0)
    starter_g = flour_g * (starter_pct / 100.0)

    # Split starter into its flour & water parts for exact true hydration!
    st_flour = starter_g / (1.0 + starter_hydration_pct / 100.0)
    st_water = starter_g - st_flour

    total_flour = flour_g + st_flour
    total_water = water_g + st_water
    true_hydration = (total_water / total_flour) * 100.0
    total_weight = flour_g + water_g + salt_g + starter_g

    return {
        "flour_g": round(flour_g, 1),
        "water_g": round(water_g, 1),
        "salt_g": round(salt_g, 1),
        "starter_g": round(starter_g, 1),
        "total_dough_g": round(total_weight, 1),
        "true_hydration_pct": round(true_hydration, 1),
    }


def pan_area(shape: str, dim1: float, dim2: float = 0.0) -> float:
    if dim1 <= 0:
        raise ValueError("Pan dimension must be > 0.")
    if shape == "round":
        return math.pi * ((dim1 / 2.0) ** 2)
    if shape == "rect":
        if dim2 <= 0:
            raise ValueError("Rectangular pan requires both length and width > 0.")
        return dim1 * dim2
    raise ValueError(f"Unknown shape: {shape}")


def pan_scale_factor(from_shape: str, from_d1: float, to_shape: str, to_d1: float, from_d2: float = 0.0, to_d2: float = 0.0) -> float:
    a1 = pan_area(from_shape, from_d1, from_d2)
    a2 = pan_area(to_shape, to_d1, to_d2)
    return round(a2 / a1, 3)


def calc_coffee(coffee_g: float, method: str = "pourover") -> Dict[str, float]:
    if coffee_g <= 0:
        raise ValueError("Coffee dose must be > 0.")
    m = method.lower()
    if m not in BREW_RATIOS:
        raise ValueError(f"Unknown brew method: {method}")
    ratio = BREW_RATIOS[m]
    water_ml = round(coffee_g * ratio, 1)
    # Coffee grounds absorb roughly ~2x their dry weight in water (filter methods)
    yield_ml = round(water_ml if m == "espresso" else max(0.0, water_ml - coffee_g * 2.0), 1)
    return {"coffee_g": coffee_g, "ratio": ratio, "water_ml": water_ml, "approx_yield_ml": yield_ml}


def main() -> None:
    parser = argparse.ArgumentParser(description="Baker's Percentage, Pan Scaling & Coffee Brew Calculator")
    parser.add_argument("--flour", type=float, default=500.0)
    parser.add_argument("--hydration", type=float, default=70.0)
    parser.add_argument("--salt", type=float, default=2.0)
    parser.add_argument("--starter", type=float, default=20.0)
    parser.add_argument("--starter-hyd", type=float, default=100.0)
    parser.add_argument("--from-round", type=float, default=8.0)
    parser.add_argument("--to-round", type=float, default=9.0)
    parser.add_argument("--coffee-g", type=float, default=20.0)
    parser.add_argument("--method", choices=sorted(BREW_RATIOS.keys()), default="pourover")
    args = parser.parse_args()

    d = calc_dough(args.flour, args.hydration, args.salt, args.starter, args.starter_hyd)
    sf = pan_scale_factor("round", args.from_round, "round", args.to_round)
    c = calc_coffee(args.coffee_g, args.method)

    print(f"[DOUGH | {d['total_dough_g']}g total | True Hydration: {d['true_hydration_pct']}%]")
    print(f"  Flour: {d['flour_g']}g | Water: {d['water_g']}g | Salt: {d['salt_g']}g | Starter ({args.starter_hyd:g}%): {d['starter_g']}g")
    print(f"[PAN SCALE | {args.from_round:g}\" round -> {args.to_round:g}\" round] Multiply recipe by {sf}x")
    print(f"[COFFEE | {args.method} 1:{c['ratio']:g}] {c['coffee_g']}g coffee -> {c['water_ml']} ml water (est. cup yield ~{c['approx_yield_ml']} ml)")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-07] SUITE: Business, Marketing & Content Growth
SOURCE_PATH: Business, Marketing & Content Growth/biz-unit-economics-and-metrics/scripts/unit_economics_calc.py
SHA256: 12f25fc395adc3d84f74ed9a399efe9c83d3c0083503440966f4daeb405820ad | BYTES: 2811 | LINES: 59
================================================================================

```python
#!/usr/bin/env python3
"""
unit_economics_calc.py — Zero-dependency Business Break-Even, LTV:CAC & Churn Simulator.

Computes contribution margin, break-even customers/units, gross margin, LTV, LTV:CAC ratio,
CAC payback months, and sensitivity to churn reductions.
"""

from __future__ import annotations

import argparse
import math
from typing import Dict


def compute_economics(
    price: float, var_cost: float, fixed_monthly: float, cac: float, monthly_churn: float
) -> Dict[str, float]:
    contrib = price - var_cost
    if contrib <= 0:
        raise ValueError(f"Negative/zero contribution margin (${contrib:.2f}); price must exceed variable cost!")
    gross_margin = contrib / price
    breakeven_units = math.ceil(fixed_monthly / contrib)
    ltv = contrib / max(monthly_churn, 1e-6)
    ltv_cac = ltv / max(cac, 1e-6)
    payback_months = cac / contrib
    return {
        "contrib": round(contrib, 2),
        "gross_margin_pct": round(gross_margin * 100.0, 1),
        "breakeven_units": breakeven_units,
        "ltv": round(ltv, 2),
        "ltv_cac": round(ltv_cac, 2),
        "payback_months": round(payback_months, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Deterministic Business Unit Economics Calculator")
    parser.add_argument("--price", type=float, default=29.0, help="Monthly ARPU / Unit price ($)")
    parser.add_argument("--var-cost", type=float, default=5.5, help="Variable cost per user/unit ($)")
    parser.add_argument("--fixed", type=float, default=3500.0, help="Fixed monthly overhead ($)")
    parser.add_argument("--cac", type=float, default=90.0, help="Customer Acquisition Cost ($)")
    parser.add_argument("--churn", type=float, default=0.05, help="Monthly churn rate (e.g. 0.05 = 5%)")
    args = parser.parse_args()

    res = compute_economics(args.price, args.var_cost, args.fixed, args.cac, args.churn)
    status = "HEALTHY (>=3:1)" if res["ltv_cac"] >= 3.0 else ("WATCH (1.5-3:1)" if res["ltv_cac"] >= 1.5 else "DANGER (<1.5:1)")
    print(f"[UNIT ECONOMICS | Price=${args.price:.2f}, Var=${args.var_cost:.2f}, Churn={args.churn:.1%}]")
    print(f"  Contribution Margin: ${res['contrib']:.2f}/mo ({res['gross_margin_pct']}% gross margin)")
    print(f"  Break-Even Volume:   {res['breakeven_units']:,d} active customers/units to cover ${args.fixed:,.0f}/mo fixed")
    print(f"  Customer LTV:        ${res['ltv']:,.2f} | LTV:CAC = {res['ltv_cac']:.2f}:1 [{status}]")
    print(f"  CAC Payback Period:  {res['payback_months']:.1f} months")

    better = compute_economics(args.price, args.var_cost, args.fixed, args.cac, args.churn * 0.6)
    print(f"[CHURN SENSITIVITY | -40% churn -> {args.churn*0.6:.1%}] LTV jumps to ${better['ltv']:,.2f} ({better['ltv_cac']:.2f}:1)")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-08] SUITE: Chess, Strategy Games & Tactical Analysis
SOURCE_PATH: Chess, Strategy Games & Tactical Analysis/strategy-ev-odds-and-tilt-control/scripts/strategy_ev_and_odds_calc.py
SHA256: aa83b175c56eac8579e995af9b4435abc47a3bdebf7a31b3bad3dd8972884517 | BYTES: 3707 | LINES: 82
================================================================================

```python
#!/usr/bin/env python3
"""
strategy_ev_and_odds_calc.py — Zero-dependency EV, Pot-Odds, Elo & Fractional Kelly Calculator.

Deterministically computes:
  1. Expected Value (EV) of a probabilistic play
  2. Pot-Odds ratio & minimum break-even equity % required to call
  3. Elo expected win probability & post-match rating delta
  4. Full and Half-Kelly optimal risk fraction for positive-edge situations
"""

from __future__ import annotations

import argparse
from typing import Dict


def calc_ev(win_prob: float, win_amount: float, lose_amount: float) -> float:
    if not (0.0 <= win_prob <= 1.0) or win_amount < 0 or lose_amount < 0:
        raise ValueError("win_prob must be in [0, 1] and amounts >= 0.")
    return round(win_prob * win_amount - (1.0 - win_prob) * lose_amount, 2)


def calc_pot_odds(pot_before_call: float, call_amount: float) -> Dict[str, float]:
    if pot_before_call < 0 or call_amount <= 0:
        raise ValueError("pot_before_call must be >= 0 and call_amount > 0.")
    final_pot = pot_before_call + call_amount
    req_equity = call_amount / final_pot
    odds_to_one = pot_before_call / call_amount
    return {
        "final_pot": round(final_pot, 2),
        "odds_to_one": round(odds_to_one, 2),
        "required_equity_pct": round(req_equity * 100.0, 2),
    }


def calc_elo(player_elo: float, opp_elo: float, actual_score: float = 1.0, k_factor: float = 20.0) -> Dict[str, float]:
    if not (0.0 <= actual_score <= 1.0) or k_factor <= 0:
        raise ValueError("actual_score must be in [0, 1] and k_factor > 0.")
    expected = 1.0 / (1.0 + 10.0 ** ((opp_elo - player_elo) / 400.0))
    delta = k_factor * (actual_score - expected)
    return {
        "expected_score": round(expected, 4),
        "rating_delta": round(delta, 2),
        "new_elo": round(player_elo + delta, 1),
    }


def calc_kelly(win_prob: float, net_odds_b: float) -> Dict[str, float]:
    if not (0.0 <= win_prob <= 1.0) or net_odds_b <= 0:
        raise ValueError("win_prob must be in [0, 1] and net_odds_b > 0.")
    q = 1.0 - win_prob
    full_k = max(0.0, (net_odds_b * win_prob - q) / net_odds_b)
    return {
        "full_kelly_pct": round(full_k * 100.0, 2),
        "half_kelly_pct": round(full_k * 50.0, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Strategy Game EV, Pot-Odds, Elo & Kelly Calculator")
    parser.add_argument("--pot", type=float, default=100.0, help="Current pot before your call")
    parser.add_argument("--call", type=float, default=50.0, help="Amount to call")
    parser.add_argument("--equity", type=float, default=0.38, help="Estimated win probability (0-1)")
    parser.add_argument("--elo", type=float, default=1500.0)
    parser.add_argument("--opp-elo", type=float, default=1600.0)
    parser.add_argument("--score", type=float, default=1.0, help="Actual game result (1=win, 0.5=draw, 0=loss)")
    parser.add_argument("--k", type=float, default=20.0)
    args = parser.parse_args()

    po = calc_pot_odds(args.pot, args.call)
    ev = calc_ev(args.equity, args.pot, args.call)
    elo = calc_elo(args.elo, args.opp_elo, args.score, args.k)
    kel = calc_kelly(args.equity, args.pot / args.call)

    print(f"[POT ODDS | Call ${args.call:g} into ${args.pot:g}] {po['odds_to_one']}:1 -> Need {po['required_equity_pct']}% equity | EV @ {args.equity*100:.1f}%: ${ev:+,.2f}")
    print(f"[ELO | {args.elo:g} vs {args.opp_elo:g}] Expected: {elo['expected_score']*100:.1f}% | Result {args.score:g} -> Delta {elo['rating_delta']:+.2f} (New: {elo['new_elo']})")
    print(f"[KELLY SIZING] Full Kelly: {kel['full_kelly_pct']}% | Safer Half-Kelly: {kel['half_kelly_pct']}%")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-09] SUITE: Coding
SOURCE_PATH: Coding/coding-universal-ai-workflow/scripts/repo_health_audit.py
SHA256: c90f8eced7c86252c1002547d6203622e753fbfd587a01ba441db5d4688f3fcf | BYTES: 7310 | LINES: 173
================================================================================

```python
#!/usr/bin/env python3
"""
repo_health_audit.py — Zero-dependency Repository Pre-Flight Auditor & AI Snapshot Generator.

Scans any local project directory to:
  1. Detect potential accidentally committed secrets / API keys (GitHub, Hugging Face, AWS, OpenAI, private keys).
  2. Flag oversized files (>5 MB) that bloat Git history.
  3. Check repo hygiene (.gitignore, README.md, tests, CI workflows, dependency lockfiles).
  4. Tally language breakdown, LOC, and TODO/FIXME hotspots.
  5. Export a compact PROJECT_SNAPSHOT.md (~400-600 tokens) ready to paste into ANY AI model.
"""

from __future__ import annotations

import argparse
import os
import re
from collections import Counter
from typing import Dict, List, Tuple

IGNORE_DIRS = {
    ".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build",
    ".next", ".nuxt", "target", ".dart_tool", ".gradle", "Pods", ".cache",
}

SECRET_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("GitHub Token", re.compile(r"\b(ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b")),
    ("Hugging Face Token", re.compile(r"\bhf_[A-Za-z0-9]{25,}\b")),
    ("OpenAI / Stripe-style Key", re.compile(r"\bsk-(?:proj-|live-|test-)?[A-Za-z0-9_-]{24,}\b")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Private Key Header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]

CODE_EXTS = {
    ".py": "Python", ".ts": "TypeScript", ".tsx": "TypeScript/JSX", ".js": "JavaScript",
    ".jsx": "JavaScript/JSX", ".go": "Go", ".rs": "Rust", ".dart": "Dart/Flutter",
    ".swift": "Swift", ".kt": "Kotlin", ".java": "Java", ".cs": "C#", ".cpp": "C++",
    ".c": "C", ".html": "HTML", ".css": "CSS", ".scss": "SCSS", ".sql": "SQL",
    ".sh": "Shell", ".yml": "YAML", ".yaml": "YAML", ".md": "Markdown", ".json": "JSON",
}


def audit_repo(root_dir: str, max_file_mb: float = 5.0) -> Dict[str, object]:
    root_dir = os.path.abspath(root_dir)
    lang_lines: Counter[str] = Counter()
    lang_files: Counter[str] = Counter()
    secret_hits: List[str] = []
    large_files: List[Tuple[str, float]] = []
    todos: List[str] = []
    top_entries = sorted(os.listdir(root_dir)) if os.path.isdir(root_dir) else []

    hygiene = {
        "has_gitignore": os.path.isfile(os.path.join(root_dir, ".gitignore")),
        "has_readme": any(f.lower().startswith("readme") for f in top_entries),
        "has_ci": os.path.isdir(os.path.join(root_dir, ".github", "workflows")),
        "has_env_file": os.path.isfile(os.path.join(root_dir, ".env")),
        "manifests": [
            f for f in ("package.json", "pnpm-lock.yaml", "package-lock.json", "yarn.lock",
                        "pyproject.toml", "requirements.txt", "Cargo.toml", "go.mod",
                        "pubspec.yaml", "Dockerfile", "docker-compose.yml")
            if os.path.isfile(os.path.join(root_dir, f))
        ],
    }

    total_files = 0
    for cur, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in sorted(dirs) if d not in IGNORE_DIRS]
        for fname in sorted(files):
            fpath = os.path.join(cur, fname)
            rel = os.path.relpath(fpath, root_dir)
            total_files += 1
            try:
                size_bytes = os.path.getsize(fpath)
            except OSError:
                continue

            size_mb = size_bytes / (1024.0 * 1024.0)
            if size_mb >= max_file_mb:
                large_files.append((rel, round(size_mb, 2)))

            _, ext = os.path.splitext(fname)
            ext_l = ext.lower()
            if ext_l in CODE_EXTS and size_bytes <= 1_000_000:
                try:
                    with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                        lines = f.readlines()
                except OSError:
                    continue
                lang = CODE_EXTS[ext_l]
                lang_files[lang] += 1
                lang_lines[lang] += len(lines)

                for idx, line in enumerate(lines, 1):
                    for label, pat in SECRET_PATTERNS:
                        if pat.search(line):
                            secret_hits.append(f"{rel}:{idx} ({label})")
                    if ("TODO" in line or "FIXME" in line) and len(todos) < 25:
                        todos.append(f"{rel}:{idx}: {line.strip()[:90]}")

    return {
        "root": root_dir,
        "name": os.path.basename(root_dir),
        "total_files": total_files,
        "top_entries": [e for e in top_entries if e not in IGNORE_DIRS][:25],
        "hygiene": hygiene,
        "lang_lines": dict(lang_lines.most_common(10)),
        "lang_files": dict(lang_files.most_common(10)),
        "secret_hits": secret_hits,
        "large_files": large_files,
        "todos": todos,
    }


def format_snapshot(report: Dict[str, object]) -> str:
    h = report["hygiene"]
    lines = [
        f"# PROJECT SNAPSHOT — {report['name']}",
        "",
        f"- **Scanned Files:** {report['total_files']}",
        f"- **Detected Manifests:** {', '.join(h['manifests']) or 'None'}",
        f"- **Top-Level Structure:** {', '.join(report['top_entries'])}",
        f"- **Hygiene Checks:** `.gitignore`={'YES' if h['has_gitignore'] else 'MISSING'} | "
        f"`README`={'YES' if h['has_readme'] else 'MISSING'} | "
        f"`GitHub Actions CI`={'YES' if h['has_ci'] else 'MISSING'} | "
        f"`.env present`={'YES (ensure gitignored!)' if h['has_env_file'] else 'No'}",
        "",
        "## Language Breakdown (LOC)",
    ]
    for lang, loc in report["lang_lines"].items():
        cnt = report["lang_files"].get(lang, 0)
        lines.append(f"- **{lang}:** {loc:,} lines across {cnt} files")

    lines += ["", "## Pre-Flight Security & Bloat Findings"]
    if report["secret_hits"]:
        lines.append(f"- **WARNING — Potential Secrets ({len(report['secret_hits'])}):**")
        for hit in report["secret_hits"][:10]:
            lines.append(f"  - `{hit}`")
    else:
        lines.append("- **Secret Scan:** Clean (0 hardcoded token patterns detected)")

    if report["large_files"]:
        lines.append(f"- **Large Files (>threshold):** {', '.join(f'{p} ({s} MB)' for p, s in report['large_files'][:8])}")
    else:
        lines.append("- **Large Files:** None")

    if report["todos"]:
        lines += ["", f"## Active TODO/FIXME Hotspots (showing {len(report['todos'])})"]
        for t in report["todos"][:10]:
            lines.append(f"- `{t}`")

    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Repo Pre-Flight Health Auditor & AI Snapshot Generator")
    parser.add_argument("path", nargs="?", default=".", help="Directory to audit")
    parser.add_argument("--out", default="", help="Optional output markdown snapshot path")
    parser.add_argument("--max-mb", type=float, default=5.0, help="Large file warning threshold in MB")
    args = parser.parse_args()

    report = audit_repo(args.path, max_file_mb=args.max_mb)
    snap = format_snapshot(report)
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(snap)
        print(f"Wrote snapshot to {args.out}")
    else:
        print(snap)


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-10] SUITE: Cooking, Meal Prep & Nutrition
SOURCE_PATH: Cooking, Meal Prep & Nutrition/cooking-budget-meal-prep/scripts/recipe_scaler_and_macros.py
SHA256: 85752e2dacae9acea33fc1b57534445338c770d99f2005a3f26bac0591afc6f3 | BYTES: 2932 | LINES: 69
================================================================================

```python
#!/usr/bin/env python3
"""
recipe_scaler_and_macros.py — Zero-dependency Recipe Scaler, Macro Estimator & Aisle-Sorted Grocery Builder.

Scales recipe ingredients cleanly to any serving count, estimates calories/protein/carbs/fat
per serving, and groups items by grocery aisle so nothing gets missed.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from typing import Dict, List


SAMPLE_RECIPE = {
    "name": "Garlic-Lemon Sheet-Pan Chicken & Rice Bowls",
    "base_servings": 2,
    "ingredients": [
        {"name": "Chicken thighs (boneless)", "qty": 340, "unit": "g", "aisle": "Meat & Protein", "kcal": 610, "p": 68, "c": 0, "f": 36},
        {"name": "Jasmine rice (dry)", "qty": 150, "unit": "g", "aisle": "Grains & Pantry", "kcal": 540, "p": 10, "c": 120, "f": 1},
        {"name": "Broccoli florets", "qty": 250, "unit": "g", "aisle": "Produce", "kcal": 85, "p": 7, "c": 16, "f": 1},
        {"name": "Olive oil", "qty": 1.5, "unit": "tbsp", "aisle": "Oils & Condiments", "kcal": 180, "p": 0, "c": 0, "f": 21},
        {"name": "Lemon", "qty": 1.0, "unit": "whole", "aisle": "Produce", "kcal": 20, "p": 0.5, "c": 6, "f": 0},
        {"name": "Plain Greek yogurt (sauce)", "qty": 100, "unit": "g", "aisle": "Dairy", "kcal": 60, "p": 10, "c": 4, "f": 0.5},
    ],
}


def scale_recipe(recipe: Dict, target_servings: int) -> Dict:
    factor = target_servings / float(recipe["base_servings"])
    scaled_items: List[Dict] = []
    totals = {"kcal": 0.0, "p": 0.0, "c": 0.0, "f": 0.0}
    for ing in recipe["ingredients"]:
        qty = round(ing["qty"] * factor, 2)
        scaled_items.append({**ing, "scaled_qty": qty})
        for k in totals:
            totals[k] += ing[k] * factor
    per_serving = {k: round(v / target_servings, 1) for k, v in totals.items()}
    return {
        "name": recipe["name"],
        "servings": target_servings,
        "factor": round(factor, 2),
        "ingredients": scaled_items,
        "per_serving": per_serving,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Recipe Scaler, Macro Estimator & Aisle-Sorted Grocery List")
    parser.add_argument("--servings", type=int, default=4, help="Target servings")
    args = parser.parse_args()

    res = scale_recipe(SAMPLE_RECIPE, args.servings)
    ps = res["per_serving"]
    print(f"=== {res['name']} (Scaled {res['factor']}x -> {res['servings']} servings) ===")
    print(f"Est. Per Serving: {ps['kcal']} kcal | Protein: {ps['p']}g | Carbs: {ps['c']}g | Fat: {ps['f']}g")
    print("\nAisle-Sorted Grocery List:")
    by_aisle = defaultdict(list)
    for item in res["ingredients"]:
        by_aisle[item["aisle"]].append(f"{item['scaled_qty']} {item['unit']} {item['name']}")
    for aisle in sorted(by_aisle):
        print(f"  [{aisle}]")
        for line in by_aisle[aisle]:
            print(f"    - {line}")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-11] SUITE: Cybersecurity & DevSecOps
SOURCE_PATH: Cybersecurity & DevSecOps/sec-cloud-containers-cicd/scripts/security_config_audit.py
SHA256: 99b99baa02592d4cfbb68f8e8ae20164577dd5cb60faaa852da37e303ab65e9d | BYTES: 4762 | LINES: 109
================================================================================

```python
#!/usr/bin/env python3
"""
security_config_audit.py — Zero-dependency Defensive Static Auditor for Dockerfiles, GitHub Actions & Web Configs.

Scans a local project directory for common high-impact misconfigurations:
  - Dockerfiles: missing non-root USER, mutable ':latest' base images, hardcoded ENV secrets
  - GitHub Actions YAML: missing top-level 'permissions:', unpinned third-party actions,
    potential shell script injection via untrusted ${{ github.event.* }} inside run: blocks
  - Web/API configs: wildcard CORS paired with credentials
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from typing import List, Tuple

IGNORE_DIRS = {".git", "node_modules", ".venv", "venv", "dist", "build", "__pycache__"}

UNTRUSTED_GH_EXPR = re.compile(
    r"\$\{\{\s*github\.event\.(?:issue|pull_request|comment|review|discussion)\.(?:title|body|head\.ref)\s*\}\}"
)
ENV_SECRET_RE = re.compile(r"^\s*(?:ENV|ARG)\s+[A-Z0-9_]*(?:SECRET|PASSWORD|TOKEN|API_KEY)\s*=\s*\S+", re.IGNORECASE)
ACTION_USES_RE = re.compile(r"^\s*-?\s*uses:\s*([A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+)@([^\s#]+)")
SHA40_RE = re.compile(r"^[0-9a-fA-F]{40}$")


def audit_dockerfile(path: str, rel: str) -> List[Tuple[str, str, str]]:
    findings: List[Tuple[str, str, str]] = []
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    has_non_root_user = False
    for idx, line in enumerate(lines, 1):
        s = line.strip()
        if s.upper().startswith("FROM ") and ":latest" in s.lower():
            findings.append(("MEDIUM", f"{rel}:{idx}", "Mutable ':latest' base image tag; pin a specific version or digest."))
        if s.upper().startswith("USER ") and not s.lower().startswith("user root") and not s.lower().startswith("user 0"):
            has_non_root_user = True
        if ENV_SECRET_RE.match(s):
            findings.append(("CRITICAL", f"{rel}:{idx}", "Potential hardcoded secret in Dockerfile ENV/ARG layer."))

    if not has_non_root_user:
        findings.append(("HIGH", rel, "Dockerfile does not switch to a non-root USER before runtime."))
    return findings


def audit_gh_workflow(path: str, rel: str) -> List[Tuple[str, str, str]]:
    findings: List[Tuple[str, str, str]] = []
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    lines = text.splitlines()

    if not re.search(r"^permissions\s*:", text, re.MULTILINE):
        findings.append(("HIGH", rel, "GitHub Actions workflow missing explicit least-privilege 'permissions:' block."))

    for idx, line in enumerate(lines, 1):
        m = ACTION_USES_RE.match(line)
        if m:
            action_name, ref = m.group(1), m.group(2)
            if not SHA40_RE.match(ref):
                findings.append(("LOW", f"{rel}:{idx}", f"Action '{action_name}@{ref}' not pinned to a 40-char commit SHA."))
        if UNTRUSTED_GH_EXPR.search(line) and "run:" in line:
            findings.append(("CRITICAL", f"{rel}:{idx}", "Untrusted github.event expression interpolated inline in run: (script injection risk)."))

    return findings


def audit_directory(root_dir: str) -> List[Tuple[str, str, str]]:
    root_dir = os.path.abspath(root_dir)
    findings: List[Tuple[str, str, str]] = []
    for cur, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in sorted(dirs) if d not in IGNORE_DIRS]
        for fname in sorted(files):
            fpath = os.path.join(cur, fname)
            rel = os.path.relpath(fpath, root_dir)
            fl = fname.lower()
            if fl == "dockerfile" or fl.startswith("dockerfile."):
                findings.extend(audit_dockerfile(fpath, rel))
            elif (".github" + os.sep + "workflows") in rel and (fl.endswith(".yml") or fl.endswith(".yaml")):
                findings.extend(audit_gh_workflow(fpath, rel))
    return findings


def main() -> None:
    parser = argparse.ArgumentParser(description="Defensive Static Security Auditor (Dockerfiles & GitHub Actions)")
    parser.add_argument("path", nargs="?", default=".", help="Directory to audit")
    parser.add_argument("--fail-on-high", action="store_true", help="Exit non-zero if CRITICAL or HIGH findings exist")
    args = parser.parse_args()

    findings = audit_directory(args.path)
    if not findings:
        print(f"[CLEAN] No Dockerfile or GitHub Actions security issues detected in {os.path.abspath(args.path)}")
        return

    print(f"Security Config Audit Findings ({len(findings)}):")
    severe = 0
    for sev, loc, msg in findings:
        print(f"  [{sev}] {loc} — {msg}")
        if sev in ("CRITICAL", "HIGH"):
            severe += 1
    if args.fail_on_high and severe > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-12] SUITE: Data Analysis, Excel & Spreadsheets
SOURCE_PATH: Data Analysis, Excel & Spreadsheets/data-sql-and-exploratory-analysis/scripts/csv_quick_profiler.py
SHA256: 061d8aa6fe00d6a9afad35231168a2562d42fe57b0971b18d831b6c62949339c | BYTES: 5128 | LINES: 146
================================================================================

```python
#!/usr/bin/env python3
"""
csv_quick_profiler.py — Zero-dependency CSV Exploratory Data Analysis (EDA) Profiler.

Audits any CSV file in milliseconds:
  - Row/column counts & exact duplicate row count
  - Per-column missingness %, unique cardinality, inferred type (numeric vs categorical)
  - Numeric stats: min, median (p50), mean, p95, max, and IQR outlier counts
  - Outputs a crisp Markdown EDA table ready to paste into any AI or executive brief.
"""

from __future__ import annotations

import argparse
import csv
import math
import os
import statistics
from typing import Dict, List, Tuple


def percentile(sorted_vals: List[float], p: float) -> float:
    if not sorted_vals:
        return 0.0
    k = (len(sorted_vals) - 1) * p
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return sorted_vals[int(k)]
    return sorted_vals[f] * (c - k) + sorted_vals[c] * (k - f)


def profile_csv(path: str) -> str:
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        rows = list(reader)
    if not rows:
        return "# CSV PROFILE — Empty file\n"

    headers = rows[0]
    data_rows = rows[1:]
    n_rows = len(data_rows)
    n_cols = len(headers)
    seen = set()
    dup_count = 0
    for r in data_rows:
        t = tuple(r)
        if t in seen:
            dup_count += 1
        else:
            seen.add(t)

    lines = [
        f"# CSV QUICK PROFILE — `{os.path.basename(path)}`",
        "",
        f"- **Rows:** {n_rows:,} | **Columns:** {n_cols} | **Exact Duplicate Rows:** {dup_count:,}",
        "",
        "| Column | Type | Missing | Unique | Summary (Min / Median / Mean / p95 / Max or Top Values) | Outliers (IQR) |",
        "| :--- | :---: | :---: | :---: | :--- | :---: |",
    ]

    for ci, col_name in enumerate(headers):
        raw_vals = [r[ci].strip() if ci < len(r) else "" for r in data_rows]
        non_empty = [v for v in raw_vals if v != "" and v.lower() not in ("null", "none", "na", "n/a")]
        missing = n_rows - len(non_empty)
        miss_pct = (missing / n_rows * 100.0) if n_rows else 0.0
        uniq = len(set(non_empty))

        nums: List[float] = []
        is_num = len(non_empty) > 0
        for v in non_empty:
            cleaned = v.replace(",", "").replace("$", "")
            try:
                nums.append(float(cleaned))
            except ValueError:
                is_num = False
                break

        if is_num and nums:
            nums.sort()
            med = statistics.median(nums)
            avg = statistics.mean(nums)
            p25 = percentile(nums, 0.25)
            p75 = percentile(nums, 0.75)
            p95 = percentile(nums, 0.95)
            iqr = p75 - p25
            lo_f, hi_f = p25 - 1.5 * iqr, p75 + 1.5 * iqr
            outliers = sum(1 for x in nums if x < lo_f or x > hi_f)
            summary = f"{nums[0]:g} / {med:g} / {avg:.2f} / {p95:g} / {nums[-1]:g}"
            lines.append(f"| `{col_name}` | Numeric | {missing} ({miss_pct:.1f}%) | {uniq} | {summary} | {outliers} |")
        else:
            counts: Dict[str, int] = {}
            for v in non_empty:
                counts[v] = counts.get(v, 0) + 1
            top = sorted(counts.items(), key=lambda x: -x[1])[:3]
            top_str = ", ".join(f"{k} ({c})" for k, c in top) or "Empty"
            lines.append(f"| `{col_name}` | Text | {missing} ({miss_pct:.1f}%) | {uniq} | Top: {top_str} | — |")

    return "\n".join(lines) + "\n"


def create_sample_csv(path: str) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    sample = [
        ["order_id", "region", "amount", "status"],
        ["1001", "North", "42.50", "paid"],
        ["1002", "South", "55.00", "paid"],
        ["1003", "North", "48.00", "paid"],
        ["1004", "West", "", "pending"],
        ["1005", "East", "51.25", "paid"],
        ["1006", "North", "999.00", "paid"],
        ["1002", "South", "55.00", "paid"],
    ]
    with open(path, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(sample)


def main() -> None:
    parser = argparse.ArgumentParser(description="Zero-dependency CSV EDA Profiler")
    parser.add_argument("csv_path", nargs="?", default="", help="Path to CSV file")
    parser.add_argument("--init-sample", default="", help="Create a sample CSV and profile it")
    parser.add_argument("--out", default="", help="Optional Markdown report output path")
    args = parser.parse_args()

    target = args.csv_path
    if args.init_sample:
        create_sample_csv(args.init_sample)
        print(f"Created sample CSV: {args.init_sample}")
        if not target:
            target = args.init_sample

    if not target:
        parser.error("Provide a csv_path or --init-sample PATH")

    report = profile_csv(target)
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"Wrote CSV profile: {args.out}")
    else:
        print(report)


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-13] SUITE: Emergency Preparedness & Crisis Readiness
SOURCE_PATH: Emergency Preparedness & Crisis Readiness/crisis-72hr-kit-and-home-readiness/scripts/emergency_kit_calculator.py
SHA256: 76f85001f4974528ddbfb87f8cbfe12edaa0b48b7723bce306a06169b38347a9 | BYTES: 2528 | LINES: 60
================================================================================

```python
#!/usr/bin/env python3
"""
emergency_kit_calculator.py — Zero-dependency Household Emergency Supply & Power Calculator.

Computes exact minimum water (gallons & liters), shelf-stable calories, portable battery
backup capacity (Wh), and pet supply reserves for any household size and target days.
"""

from __future__ import annotations

import argparse
from typing import Dict


def calc_supplies(adults: int, kids: int, pets: int, days: int, hot_climate: bool = False) -> Dict[str, float]:
    if adults < 0 or kids < 0 or pets < 0 or days <= 0:
        raise ValueError("Counts must be non-negative and days must be > 0.")
    water_mult = 1.35 if hot_climate else 1.0
    people = adults + kids
    human_gal = people * 1.0 * days * water_mult
    pet_gal = pets * 0.5 * days * water_mult
    total_gal = round(human_gal + pet_gal, 1)
    total_liters = round(total_gal * 3.785, 1)

    total_kcal = int(round((adults * 2000 + kids * 1400) * days))
    # ~20 Wh/person/day for phone recharges + 30 Wh/day shared LED lights/radio
    battery_wh = int(round((people * 20 + 30) * days))
    pet_cups_food = round(pets * 2.5 * days, 1)

    return {
        "people": people,
        "days": days,
        "water_gal": total_gal,
        "water_liters": total_liters,
        "total_kcal": total_kcal,
        "battery_wh": battery_wh,
        "pet_cups_food": pet_cups_food,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Household Emergency Kit Supply Calculator")
    parser.add_argument("--adults", type=int, default=2)
    parser.add_argument("--kids", type=int, default=1)
    parser.add_argument("--pets", type=int, default=1)
    parser.add_argument("--days", type=int, default=3)
    parser.add_argument("--hot", action="store_true", help="Apply +35% hot-climate water buffer")
    args = parser.parse_args()

    res = calc_supplies(args.adults, args.kids, args.pets, args.days, args.hot)
    print(f"=== {args.days}-DAY EMERGENCY SUPPLY PLAN ({args.adults} adults, {args.kids} kids, {args.pets} pets) ===")
    print(f"  Drinking/Hygiene Water: {res['water_gal']} gallons ({res['water_liters']} L)")
    print(f"  Shelf-Stable Food:      {res['total_kcal']:,d} kcal total (~{res['total_kcal']//args.days:,d} kcal/day)")
    print(f"  Min Power Bank Reserve: {res['battery_wh']:,d} Wh (phones + LED light + NOAA radio)")
    if args.pets > 0:
        print(f"  Pet Food Reserve:       ~{res['pet_cups_food']} cups dry food + leash/carrier/meds")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-14] SUITE: Event Planning, Hosting & Group Logistics
SOURCE_PATH: Event Planning, Hosting & Group Logistics/event-food-drinks-and-guest-experience/scripts/event_planner_calc.py
SHA256: 4a793d1f8b1aef934e9df4d89d861ac3a268fd1cf29ee469d012eb69b5d3f1cd | BYTES: 3274 | LINES: 75
================================================================================

```python
#!/usr/bin/env python3
"""
event_planner_calc.py — Zero-dependency Event Catering Quantity & Proportional Bill-Split Calculator.

Computes exact food, drink, ice, and seating quantities for any guest count and duration,
plus penny-accurate proportional tax & tip bill splitting.
"""

from __future__ import annotations

import argparse
import math
from typing import Dict, List, Tuple


def calc_catering(guests: int, hours: float, meal_type: str = "dinner", outdoor_hot: bool = False) -> Dict[str, float]:
    if guests <= 0 or hours <= 0:
        raise ValueError("Guests and hours must be > 0.")
    drinks_per_guest = 2.0 + max(0.0, hours - 1.0) * 1.0
    total_drinks = int(math.ceil(guests * drinks_per_guest))
    non_alc_drinks = int(math.ceil(total_drinks * 0.40))
    alc_drinks = total_drinks - non_alc_drinks
    ice_lb = int(math.ceil(guests * (2.5 if outdoor_hot else 1.75)))
    app_bites = guests * (10 if meal_type == "apps_only" else 5)
    protein_lb = round((guests * 0.45) if meal_type == "dinner" else 0.0, 1)
    return {
        "guests": guests,
        "hours": hours,
        "total_drinks": total_drinks,
        "alc_drinks": alc_drinks,
        "non_alc_drinks": non_alc_drinks,
        "ice_lb": ice_lb,
        "app_bites": app_bites,
        "protein_lb": protein_lb,
    }


def split_bill_proportional(items: List[Tuple[str, float]], tax_pct: float, tip_pct: float) -> Tuple[List[Tuple[str, float]], float]:
    mult = 1.0 + (tax_pct + tip_pct) / 100.0
    raw = [(name, round(amt * mult, 2)) for name, amt in items]
    exact_total = round(sum(a for _, a in items) * mult, 2)
    rounded_sum = round(sum(a for _, a in raw), 2)
    diff = round(exact_total - rounded_sum, 2)
    if raw and abs(diff) > 0:
        # Adjust last penny cleanly so shares sum exactly to grand total
        n, a = raw[-1]
        raw[-1] = (n, round(a + diff, 2))
    return raw, exact_total


def main() -> None:
    parser = argparse.ArgumentParser(description="Event Catering & Proportional Split-Bill Calculator")
    parser.add_argument("--guests", type=int, default=20)
    parser.add_argument("--hours", type=float, default=4.0)
    parser.add_argument("--meal", choices=["dinner", "apps_only"], default="dinner")
    parser.add_argument("--hot", action="store_true")
    args = parser.parse_args()

    cat = calc_catering(args.guests, args.hours, args.meal, args.hot)
    print(f"=== EVENT CATERING PLAN ({args.guests} guests | {args.hours:g}h | {args.meal}) ===")
    print(f"  Total Drinks:     {cat['total_drinks']} ({cat['alc_drinks']} alcoholic / {cat['non_alc_drinks']} zero-proof)")
    print(f"  Ice Needed:       {cat['ice_lb']} lbs (drinking + cooler tubs)")
    print(f"  Appetizer Bites:  {cat['app_bites']} pieces")
    if cat["protein_lb"] > 0:
        print(f"  Cooked Protein:   ~{cat['protein_lb']} lbs (+ 2 generous sides + labeled GF/Vegan options)")

    sample_tab = [("Alex", 24.00), ("Sam", 52.50), ("Jordan", 18.00), ("Taylor", 37.50)]
    shares, grand = split_bill_proportional(sample_tab, tax_pct=8.5, tip_pct=20.0)
    print(f"\n[PROPORTIONAL BILL SPLIT | 8.5% tax + 20% tip | Grand Total: ${grand:.2f}]")
    for name, owed in shares:
        print(f"  {name:10s}: ${owed:6.2f}")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-15] SUITE: Fitness, Mobility & Recovery
SOURCE_PATH: Fitness, Mobility & Recovery/fitness-strength-and-hypertrophy/scripts/workout_progression_calc.py
SHA256: 0b108c98b24ed0ee7ab2e9db25e03523670fb74addd67802fe47f7852df7565c | BYTES: 2956 | LINES: 69
================================================================================

```python
#!/usr/bin/env python3
"""
workout_progression_calc.py — Zero-dependency 1RM Estimator, Warm-Up Ramp & Progressive Overload Planner.

Computes Epley & Brzycki estimated 1-Rep Max (1RM), generates safe warm-up ramp sets
rounded to standard plate increments, and proposes next-session double-progression targets.
"""

from __future__ import annotations

import argparse
from typing import List, Tuple


def round_plate(weight: float, increment: float = 2.5) -> float:
    return round(weight / increment) * increment


def estimate_1rm(weight: float, reps: int) -> Tuple[float, float, float]:
    if reps <= 1:
        return weight, weight, weight
    epley = weight * (1.0 + reps / 30.0)
    brzycki = weight * (36.0 / max(1.0, 37.0 - reps))
    avg = (epley + brzycki) / 2.0
    return round(epley, 1), round(brzycki, 1), round(avg, 1)


def warmup_ramp(working_weight: float, bar_weight: float = 45.0, inc: float = 5.0) -> List[Tuple[float, int]]:
    if working_weight <= bar_weight:
        return [(working_weight, 8)]
    steps = [
        (bar_weight, 10),
        (max(bar_weight, round_plate(working_weight * 0.50, inc)), 6),
        (max(bar_weight, round_plate(working_weight * 0.70, inc)), 4),
        (max(bar_weight, round_plate(working_weight * 0.85, inc)), 2),
    ]
    # Deduplicate non-increasing steps cleanly
    cleaned: List[Tuple[float, int]] = []
    for w, r in steps:
        if w < working_weight and (not cleaned or w > cleaned[-1][0]):
            cleaned.append((w, r))
    return cleaned


def next_progression(weight: float, reps_hit: int, rep_min: int, rep_max: int, inc: float = 5.0) -> str:
    if reps_hit >= rep_max:
        return f"LEVEL UP: Increase load to {weight + inc:.1f} and rebuild from {rep_min} reps (RIR 1-2)."
    return f"HOLD LOAD at {weight:.1f}: Aim for {reps_hit + 1} clean reps next session (target ceiling: {rep_max})."


def main() -> None:
    parser = argparse.ArgumentParser(description="1RM, Warm-Up Ramp & Double-Progression Calculator")
    parser.add_argument("--weight", type=float, default=185.0, help="Working set weight (lb or kg)")
    parser.add_argument("--reps", type=int, default=8, help="Clean reps completed")
    parser.add_argument("--unit", default="lb")
    parser.add_argument("--inc", type=float, default=5.0, help="Smallest load jump")
    args = parser.parse_args()

    ep, br, avg = estimate_1rm(args.weight, args.reps)
    print(f"[1RM ESTIMATE | {args.weight:.1f} {args.unit} x {args.reps}] Epley: {ep} | Brzycki: {br} | Avg: {avg} {args.unit}")
    print("[WARM-UP RAMP]:")
    for idx, (w, r) in enumerate(warmup_ramp(args.weight, bar_weight=45.0 if args.unit == "lb" else 20.0, inc=args.inc), 1):
        print(f"  Set {idx}: {w:.1f} {args.unit} x {r} reps")
    print(f"  Working: {args.weight:.1f} {args.unit} x {args.reps} reps")
    print("[NEXT SESSION]:", next_progression(args.weight, args.reps, 8, 12, args.inc))


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-16] SUITE: Game Design & Systems
SOURCE_PATH: Game Design & Systems/gamedesign-progression-and-economy/scripts/game_balance_sim.py
SHA256: 628d75086ece669938c8652c4708d6978e5213ae8099dcad335a797dc7ddb596 | BYTES: 4544 | LINES: 126
================================================================================

```python
#!/usr/bin/env python3
"""
game_balance_sim.py — Zero-dependency Deterministic Game Balance & Economy Simulator.

Eliminates guesswork in RPG / action-game tuning:
  1. Hyperbolic armor & Monte Carlo combat Time-to-Kill (TTK) & win-rate simulator
  2. Polynomial XP leveling curve table generator
  3. Loot drop-rate & soft-pity percentile analyzer (p50, p90, p99 runs required)
"""

from __future__ import annotations

import argparse
import random
import statistics
from typing import List, Tuple


def effective_damage(raw_dmg: float, armor: float, armor_k: float = 100.0) -> float:
    mitigation = armor_k / (armor_k + max(armor, 0.0))
    return raw_dmg * mitigation


def simulate_combat(
    player_hp: float = 220.0,
    player_dps_hit: float = 28.0,
    player_aps: float = 1.4,
    player_crit: float = 0.20,
    player_crit_mult: float = 1.75,
    player_armor: float = 40.0,
    enemy_hp: float = 380.0,
    enemy_dps_hit: float = 24.0,
    enemy_aps: float = 0.85,
    enemy_armor: float = 55.0,
    trials: int = 1000,
    seed: int = 42,
) -> Tuple[float, float, float]:
    rng = random.Random(seed)
    wins = 0
    win_ttks: List[float] = []
    hp_left_pcts: List[float] = []

    p_cd = 1.0 / player_aps
    e_cd = 1.0 / enemy_aps

    for _ in range(trials):
        p_hp, e_hp = player_hp, enemy_hp
        t, next_p, next_e = 0.0, p_cd, e_cd
        while p_hp > 0 and e_hp > 0 and t < 600.0:
            if next_p <= next_e:
                t = next_p
                dmg = player_dps_hit * rng.uniform(0.9, 1.1)
                if rng.random() < player_crit:
                    dmg *= player_crit_mult
                e_hp -= effective_damage(dmg, enemy_armor)
                next_p += p_cd
            else:
                t = next_e
                dmg = enemy_dps_hit * rng.uniform(0.9, 1.1)
                p_hp -= effective_damage(dmg, player_armor)
                next_e += e_cd
        if e_hp <= 0:
            wins += 1
            win_ttks.append(t)
            hp_left_pcts.append(max(0.0, p_hp) / player_hp * 100.0)

    win_rate = wins / trials * 100.0
    avg_ttk = statistics.mean(win_ttks) if win_ttks else 0.0
    avg_hp_left = statistics.mean(hp_left_pcts) if hp_left_pcts else 0.0
    return win_rate, avg_ttk, avg_hp_left


def xp_curve(max_level: int = 10, base: float = 100.0, exponent: float = 1.6) -> List[Tuple[int, int, int]]:
    rows = []
    cum = 0
    for lvl in range(1, max_level + 1):
        req = int(round(base * (lvl ** exponent)))
        cum += req
        rows.append((lvl, req, cum))
    return rows


def simulate_loot(drop_rate: float = 0.05, pity_start: int = 20, pity_step: float = 0.04, trials: int = 5000, seed: int = 42) -> Tuple[int, int, int]:
    rng = random.Random(seed)
    counts: List[int] = []
    for _ in range(trials):
        runs = 0
        while True:
            runs += 1
            p = drop_rate + (max(0, runs - pity_start) * pity_step if pity_start > 0 else 0.0)
            if rng.random() < min(1.0, p):
                counts.append(runs)
                break
    counts.sort()
    p50 = counts[int(0.50 * len(counts))]
    p90 = counts[int(0.90 * len(counts))]
    p99 = counts[int(0.99 * len(counts))]
    return p50, p90, p99


def main() -> None:
    parser = argparse.ArgumentParser(description="Deterministic Game Balance, XP Curve & Loot Pity Simulator")
    parser.add_argument("--mode", choices=["all", "combat", "xp", "loot"], default="all")
    parser.add_argument("--drop-rate", type=float, default=0.05)
    parser.add_argument("--pity-start", type=int, default=20)
    args = parser.parse_args()

    if args.mode in ("all", "combat"):
        wr, ttk, hpl = simulate_combat()
        print(f"[COMBAT SIM | 1,000 trials] Win Rate: {wr:.1f}% | Avg TTK: {ttk:.2f}s | Avg Player HP Left: {hpl:.1f}%")

    if args.mode in ("all", "xp"):
        print("[XP CURVE | base=100, exp=1.6]")
        for lvl, req, cum in xp_curve(10):
            print(f"  Lv {lvl:2d} -> {lvl+1:2d}: {req:6,d} XP (Cumulative: {cum:7,d})")

    if args.mode in ("all", "loot"):
        raw50, raw90, raw99 = simulate_loot(args.drop_rate, pity_start=0)
        pit50, pit90, pit99 = simulate_loot(args.drop_rate, pity_start=args.pity_start)
        print(f"[LOOT SIM | base p={args.drop_rate:.1%}]")
        print(f"  No Pity:   p50={raw50} runs | p90={raw90} runs | p99={raw99} runs")
        print(f"  Soft Pity: p50={pit50} runs | p90={pit90} runs | p99={pit99} runs (pity starts at run {args.pity_start})")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-17] SUITE: Hiking, Camping & Outdoor Adventure Craft
SOURCE_PATH: Hiking, Camping & Outdoor Adventure Craft/outdoor-trip-planning-pacing-and-nav/scripts/trail_pacing_and_pack_calc.py
SHA256: b4a8750485955f664664d0789ceb729c37af1c0e181a57c80d56153ee83e6849 | BYTES: 4342 | LINES: 100
================================================================================

```python
#!/usr/bin/env python3
"""
trail_pacing_and_pack_calc.py — Zero-dependency Trail Pacing (Naismith) & Pack Weight Calculator.

Deterministically computes:
  1. Elevation-adjusted round-trip hiking time (Naismith's rule + pack-weight & break buffers)
  2. Latest safe turnaround hour given start time and sunset hour (with 1h daylight buffer)
  3. Total pack weight breakdown (base weight + water @ 2.2 lb/L + food @ ~1.75 lb/day / 3000 kcal)
"""

from __future__ import annotations

import argparse
from typing import Dict


def calc_hike_time(
    distance_mi: float,
    elev_gain_ft: float,
    base_mph: float = 2.5,
    pack_lb: float = 15.0,
    break_min: float = 45.0,
) -> Dict[str, float]:
    if distance_mi <= 0 or elev_gain_ft < 0 or base_mph <= 0 or pack_lb < 0 or break_min < 0:
        raise ValueError("Distance and pace must be > 0; elevation, pack weight, and breaks must be >= 0.")
    # Apply modest slowdown for heavy backpacking loads (>20 lb)
    pack_mult = 1.0 + max(0.0, (pack_lb - 20.0) * 0.008)
    flat_hrs = (distance_mi / base_mph) * pack_mult
    climb_hrs = (elev_gain_ft / 1000.0) * 0.5 * pack_mult
    moving_hrs = flat_hrs + climb_hrs
    total_hrs = moving_hrs + (break_min / 60.0)
    return {
        "moving_hrs": round(moving_hrs, 2),
        "total_hrs": round(total_hrs, 2),
        "pack_mult": round(pack_mult, 3),
    }


def calc_turnaround_clock(start_hour_24: float, sunset_hour_24: float, safety_buffer_hrs: float = 1.0) -> Dict[str, float]:
    if not (0.0 <= start_hour_24 < 24.0) or not (0.0 < sunset_hour_24 <= 24.0):
        raise ValueError("Hours must be within valid 24-hour clock bounds.")
    safe_return = sunset_hour_24 - safety_buffer_hrs
    if safe_return <= start_hour_24:
        raise ValueError("Safe return deadline must be after start hour.")
    available_hrs = safe_return - start_hour_24
    # Outbound climb usually takes ~55% of total time; turn back no later than 55% of safe daylight window
    turnaround_hr = start_hour_24 + available_hrs * 0.55
    return {
        "available_hrs": round(available_hrs, 2),
        "turnaround_hr_24": round(turnaround_hr, 2),
        "safe_return_hr_24": round(safe_return, 2),
    }


def calc_pack_weight(base_lb: float, water_liters: float, days: float, food_lb_per_day: float = 1.75) -> Dict[str, float]:
    if base_lb < 0 or water_liters < 0 or days <= 0 or food_lb_per_day < 0:
        raise ValueError("Days must be > 0 and weights must be >= 0.")
    water_lb = water_liters * 2.205
    food_lb = days * food_lb_per_day
    total_lb = base_lb + water_lb + food_lb
    return {
        "base_lb": round(base_lb, 1),
        "water_lb": round(water_lb, 1),
        "food_lb": round(food_lb, 1),
        "total_lb": round(total_lb, 1),
    }


def fmt_hr(hr_float: float) -> str:
    h = int(hr_float)
    m = int(round((hr_float - h) * 60))
    if m == 60:
        h += 1
        m = 0
    return f"{h:02d}:{m:02d}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Trail Pacing (Naismith) & Pack Weight Calculator")
    parser.add_argument("--miles", type=float, default=7.0)
    parser.add_argument("--gain-ft", type=float, default=2000.0)
    parser.add_argument("--pace", type=float, default=2.5)
    parser.add_argument("--base-lb", type=float, default=12.0)
    parser.add_argument("--water-l", type=float, default=2.5)
    parser.add_argument("--days", type=float, default=1.0)
    parser.add_argument("--start-hr", type=float, default=8.0)
    parser.add_argument("--sunset-hr", type=float, default=18.5)
    args = parser.parse_args()

    pw = calc_pack_weight(args.base_lb, args.water_l, args.days)
    ht = calc_hike_time(args.miles, args.gain_ft, args.pace, pw["total_lb"])
    ta = calc_turnaround_clock(args.start_hr, args.sunset_hr)

    print(f"[HIKE PACING | {args.miles} mi + {args.gain_ft:g} ft gain @ {args.pace} mph] Moving: {ht['moving_hrs']}h | With breaks: {ht['total_hrs']}h")
    print(f"[DAYLIGHT SAFETY | Start {fmt_hr(args.start_hr)} | Sunset {fmt_hr(args.sunset_hr)}] Safe Return: {fmt_hr(ta['safe_return_hr_24'])} | Hard Turnaround: {fmt_hr(ta['turnaround_hr_24'])}")
    print(f"[PACK WEIGHT] Base: {pw['base_lb']} lb + Water ({args.water_l}L): {pw['water_lb']} lb + Food: {pw['food_lb']} lb = TOTAL {pw['total_lb']} lb")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-18] SUITE: Interior Design, Room Layout & Decluttering
SOURCE_PATH: Interior Design, Room Layout & Decluttering/interior-layout-clearances-and-zoning/scripts/room_layout_and_lighting_calc.py
SHA256: 57a886dc230d27fe8bd280369f4108e11230c443562dd3688e88d08a3926fb41 | BYTES: 4011 | LINES: 96
================================================================================

```python
#!/usr/bin/env python3
"""
room_layout_and_lighting_calc.py — Zero-dependency Room Layout, Paint & Lighting Calculator.

Deterministically computes:
  1. Floor area (sq ft) & paintable wall area (minus doors/windows) -> exact paint gallons for N coats
  2. Recommended target lumens (ambient + task) & equivalent LED bulb count by room function
  3. Ideal area rug bounds and ergonomic 4K TV viewing distance
"""

from __future__ import annotations

import argparse
import math
from typing import Dict

LUMENS_PER_SQFT = {
    "bedroom": 15.0,
    "living": 20.0,
    "dining": 30.0,
    "office": 40.0,
    "kitchen": 45.0,
    "bathroom": 50.0,
}


def calc_room_metrics(
    length_ft: float,
    width_ft: float,
    height_ft: float = 8.5,
    room_type: str = "living",
    doors: int = 1,
    windows: int = 2,
    coats: int = 2,
    tv_inches: float = 55.0,
) -> Dict[str, float]:
    if length_ft <= 0 or width_ft <= 0 or height_ft <= 0 or coats <= 0:
        raise ValueError("Room dimensions and paint coats must be > 0.")
    if doors < 0 or windows < 0:
        raise ValueError("Door and window counts must be >= 0.")
    if room_type.lower() not in LUMENS_PER_SQFT:
        raise ValueError(f"Unsupported room type: {room_type}")

    floor_sqft = round(length_ft * width_ft, 1)
    gross_wall_sqft = 2.0 * (length_ft + width_ft) * height_ft
    deductions = doors * 20.0 + windows * 15.0
    net_wall_sqft = max(0.0, round(gross_wall_sqft - deductions, 1))
    # Standard 350 sq ft coverage per gallon per coat
    paint_gallons = math.ceil((net_wall_sqft * coats) / 350.0) if net_wall_sqft > 0 else 0

    target_lumens = int(round(floor_sqft * LUMENS_PER_SQFT[room_type.lower()]))
    bulbs_800lm = max(1, math.ceil(target_lumens / 800.0))

    # Rug: leave 1.5 ft border on each side where possible
    rug_l = max(3.0, round(length_ft - 3.0, 1))
    rug_w = max(2.0, round(width_ft - 3.0, 1))

    # Ergonomic 4K TV viewing range: 1.2x - 1.6x screen diagonal (in feet)
    tv_min_ft = round((tv_inches * 1.2) / 12.0, 1)
    tv_max_ft = round((tv_inches * 1.6) / 12.0, 1)

    return {
        "floor_sqft": floor_sqft,
        "net_wall_sqft": net_wall_sqft,
        "paint_gallons": paint_gallons,
        "target_lumens": target_lumens,
        "bulbs_800lm": bulbs_800lm,
        "rug_max_l_ft": rug_l,
        "rug_max_w_ft": rug_w,
        "tv_min_ft": tv_min_ft,
        "tv_max_ft": tv_max_ft,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Interior Room Layout, Paint & Lighting Calculator")
    parser.add_argument("--length", type=float, default=14.0, help="Room length in feet")
    parser.add_argument("--width", type=float, default=12.0, help="Room width in feet")
    parser.add_argument("--height", type=float, default=8.5, help="Ceiling height in feet")
    parser.add_argument("--type", dest="room_type", choices=sorted(LUMENS_PER_SQFT.keys()), default="living")
    parser.add_argument("--doors", type=int, default=1)
    parser.add_argument("--windows", type=int, default=2)
    parser.add_argument("--coats", type=int, default=2)
    parser.add_argument("--tv", type=float, default=55.0, help="TV diagonal in inches")
    args = parser.parse_args()

    res = calc_room_metrics(args.length, args.width, args.height, args.room_type, args.doors, args.windows, args.coats, args.tv)
    print(f"=== ROOM PLAN ({args.length}x{args.width} ft {args.room_type.title()} | {res['floor_sqft']} sq ft) ===")
    print(f"  Paintable Walls:   {res['net_wall_sqft']} sq ft -> {res['paint_gallons']} gal ({args.coats} coats @ 350 sq ft/gal)")
    print(f"  Lighting Target:   {res['target_lumens']:,d} lumens (~{res['bulbs_800lm']} x 800lm LED bulbs across 3 layers)")
    print(f"  Max Rug Footprint: up to {res['rug_max_w_ft']} x {res['rug_max_l_ft']} ft (keeps 18 in wall border)")
    print(f"  {args.tv:g}\" 4K TV Sweet Spot: {res['tv_min_ft']}–{res['tv_max_ft']} ft seating distance (center ~42\" high)")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-19] SUITE: Investing, Retirement & Tax-Smart Wealth
SOURCE_PATH: Investing, Retirement & Tax-Smart Wealth/invest-index-portfolios-and-fee-drag/scripts/investing_and_retirement_calc.py
SHA256: 6ff41f1a0f485fc95e4de0da79143e2b71fa631b2dd3187ef2cde08ec586dce6 | BYTES: 4035 | LINES: 92
================================================================================

```python
#!/usr/bin/env python3
"""
investing_and_retirement_calc.py — Zero-dependency Compounding, Fee-Drag & Retirement Calculator.

Deterministically computes:
  1. Nominal & inflation-adjusted (real) portfolio growth with monthly contributions
  2. Exact dollar & percentage wealth lost to expense-ratio / AUM fee drag over N years
  3. Target retirement nest egg & safe annual/monthly withdrawal at a chosen withdrawal rate
"""

from __future__ import annotations

import argparse
from typing import Dict


def future_value(principal: float, monthly_contrib: float, annual_return_pct: float, years: int) -> float:
    if principal < 0 or monthly_contrib < 0 or years <= 0:
        raise ValueError("Principal and monthly contribution must be >= 0; years must be > 0.")
    r = (annual_return_pct / 100.0) / 12.0
    n = years * 12
    if abs(r) < 1e-12:
        return round(principal + monthly_contrib * n, 2)
    fv_p = principal * ((1.0 + r) ** n)
    fv_c = monthly_contrib * (((1.0 + r) ** n - 1.0) / r)
    return round(fv_p + fv_c, 2)


def calc_fee_drag(
    principal: float,
    monthly_contrib: float,
    gross_return_pct: float,
    low_fee_pct: float,
    high_fee_pct: float,
    years: int,
    inflation_pct: float = 2.5,
) -> Dict[str, float]:
    if low_fee_pct < 0 or high_fee_pct < 0 or inflation_pct < 0:
        raise ValueError("Fees and inflation must be >= 0.")
    low_net = gross_return_pct - low_fee_pct
    high_net = gross_return_pct - high_fee_pct
    fv_low = future_value(principal, monthly_contrib, low_net, years)
    fv_high = future_value(principal, monthly_contrib, high_net, years)
    fee_loss = round(fv_low - fv_high, 2)
    pct_lost = round((fee_loss / fv_low) * 100.0, 2) if fv_low > 0 else 0.0
    real_low = round(fv_low / ((1.0 + inflation_pct / 100.0) ** years), 2)
    return {
        "fv_low_fee": fv_low,
        "fv_high_fee": fv_high,
        "fee_drag_dollars": fee_loss,
        "fee_drag_pct": pct_lost,
        "real_low_fee_today_dollars": real_low,
    }


def calc_retirement_target(annual_spend: float, swr_pct: float = 4.0) -> Dict[str, float]:
    if annual_spend <= 0 or swr_pct <= 0 or swr_pct > 15.0:
        raise ValueError("Annual spend must be > 0 and SWR must be in (0, 15].")
    nest_egg = round(annual_spend / (swr_pct / 100.0), 2)
    return {
        "annual_spend": round(annual_spend, 2),
        "swr_pct": swr_pct,
        "target_nest_egg": nest_egg,
        "monthly_budget": round(annual_spend / 12.0, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Investing Fee-Drag & Retirement Withdrawal Calculator")
    parser.add_argument("--principal", type=float, default=25000.0)
    parser.add_argument("--monthly", type=float, default=1000.0)
    parser.add_argument("--gross-return", type=float, default=7.5)
    parser.add_argument("--low-fee", type=float, default=0.04)
    parser.add_argument("--high-fee", type=float, default=1.04)
    parser.add_argument("--years", type=int, default=30)
    parser.add_argument("--inflation", type=float, default=2.5)
    parser.add_argument("--annual-spend", type=float, default=60000.0)
    parser.add_argument("--swr", type=float, default=4.0)
    args = parser.parse_args()

    fd = calc_fee_drag(args.principal, args.monthly, args.gross_return, args.low_fee, args.high_fee, args.years, args.inflation)
    rt = calc_retirement_target(args.annual_spend, args.swr)

    print(f"=== {args.years}-YEAR COMPOUNDING & FEE-DRAG REPORT ===")
    print(f"  Low-Fee ({args.low_fee:.2f}%):  ${fd['fv_low_fee']:,.2f} nominal (~${fd['real_low_fee_today_dollars']:,.2f} in today's dollars)")
    print(f"  High-Fee ({args.high_fee:.2f}%): ${fd['fv_high_fee']:,.2f} nominal")
    print(f"  WEALTH LOST TO FEES: ${fd['fee_drag_dollars']:,.2f} ({fd['fee_drag_pct']:.2f}% of ending balance!)")
    print(f"[RETIREMENT TARGET @ {rt['swr_pct']}% SWR] Need ${rt['target_nest_egg']:,.2f} for ${rt['annual_spend']:,.2f}/yr (${rt['monthly_budget']:,.2f}/mo)")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-20] SUITE: Music Theory, Songwriting & Audio Production
SOURCE_PATH: Music Theory, Songwriting & Audio Production/music-theory-chords-and-moods/scripts/music_theory_helper.py
SHA256: 816ba54dab1a67d1805fbbc107e636657f3d8babf4ede7f9a8c2c3471e3378ad | BYTES: 3269 | LINES: 97
================================================================================

```python
#!/usr/bin/env python3
"""
music_theory_helper.py — Zero-dependency Scale/Mode Builder, Chord Speller & BPM-to-ms Calculator.

Deterministically computes:
  1. Exact notes for any root & mode (Major, Minor, Dorian, Phrygian, Lydian, Mixolydian, Pentatonic)
  2. Exact chord tones (maj, min, dim, aug, maj7, m7, dom7, sus2, sus4, add9)
  3. Diatonic triad/7th chord palette for any key & mode
  4. Exact DAW delay & reverb pre-delay times in milliseconds for any BPM (whole -> 1/32, dotted, triplet)
"""

from __future__ import annotations

import argparse
from typing import Dict, List

NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
FLAT_MAP = {"Db": "C#", "Eb": "D#", "Gb": "F#", "Ab": "G#", "Bb": "A#"}

MODES: Dict[str, List[int]] = {
    "major": [0, 2, 4, 5, 7, 9, 11],
    "minor": [0, 2, 3, 5, 7, 8, 10],
    "dorian": [0, 2, 3, 5, 7, 9, 10],
    "phrygian": [0, 1, 3, 5, 7, 8, 10],
    "lydian": [0, 2, 4, 6, 7, 9, 11],
    "mixolydian": [0, 2, 4, 5, 7, 9, 10],
    "pentatonic_minor": [0, 3, 5, 7, 10],
}

CHORDS: Dict[str, List[int]] = {
    "maj": [0, 4, 7],
    "min": [0, 3, 7],
    "dim": [0, 3, 6],
    "aug": [0, 4, 8],
    "maj7": [0, 4, 7, 11],
    "m7": [0, 3, 7, 10],
    "7": [0, 4, 7, 10],
    "sus2": [0, 2, 7],
    "sus4": [0, 5, 7],
    "add9": [0, 4, 7, 14],
}


def norm_note(root: str) -> int:
    r = root.strip()
    r = r[0].upper() + r[1:] if r else "C"
    r = FLAT_MAP.get(r, r)
    if r not in NOTES:
        raise ValueError(f"Unknown root note: {root}")
    return NOTES.index(r)


def build_scale(root: str, mode: str) -> List[str]:
    idx = norm_note(root)
    intervals = MODES[mode.lower()]
    return [NOTES[(idx + iv) % 12] for iv in intervals]


def spell_chord(root: str, quality: str) -> List[str]:
    idx = norm_note(root)
    intervals = CHORDS[quality]
    return [NOTES[(idx + iv) % 12] for iv in intervals]


def bpm_delays(bpm: float) -> Dict[str, float]:
    quarter = 60000.0 / bpm
    return {
        "1/2 (Half)": round(quarter * 2.0, 2),
        "1/4 (Quarter)": round(quarter, 2),
        "1/4 Dotted": round(quarter * 1.5, 2),
        "1/8 (Eighth)": round(quarter / 2.0, 2),
        "1/8 Dotted": round(quarter * 0.75, 2),
        "1/8 Triplet": round(quarter / 3.0, 2),
        "1/16 (Pre-delay)": round(quarter / 4.0, 2),
        "1/32 (Tight pre-delay)": round(quarter / 8.0, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Music Theory & DAW BPM Delay Helper")
    parser.add_argument("--root", default="A", help="Root note (e.g., C, F#, Bb)")
    parser.add_argument("--mode", choices=sorted(MODES.keys()), default="dorian")
    parser.add_argument("--chord", default="m7", choices=sorted(CHORDS.keys()))
    parser.add_argument("--bpm", type=float, default=120.0)
    args = parser.parse_args()

    scale = build_scale(args.root, args.mode)
    chord = spell_chord(args.root, args.chord)
    print(f"[SCALE | {args.root} {args.mode.title()}]: {' - '.join(scale)}")
    print(f"[CHORD | {args.root}{args.chord}]: {' - '.join(chord)}")
    print(f"[DAW DELAY / PRE-DELAY TIMES @ {args.bpm:g} BPM]:")
    for label, ms in bpm_delays(args.bpm).items():
        print(f"  {label:24s}: {ms:7.2f} ms")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-21] SUITE: Personal Finance & Budgeting
SOURCE_PATH: Personal Finance & Budgeting/finance-debt-and-credit-strategy/scripts/finance_planner_calc.py
SHA256: 3d2529fd61d5d05b3e946ad3c7c821d5c540f65371fa14b91e1a3269b8ef8ed0 | BYTES: 4469 | LINES: 117
================================================================================

```python
#!/usr/bin/env python3
"""
finance_planner_calc.py — Zero-dependency Deterministic Personal Finance Calculator.

Eliminates LLM mental-math errors for everyday financial literacy:
  1. Debt Payoff Comparator: Avalanche (highest APR) vs. Snowball (smallest balance)
  2. Fixed Loan Amortization Summary (monthly payment, total interest, payoff check)
  3. Compound Savings & Emergency-Fund Runway Calculator
"""

from __future__ import annotations

import argparse
from typing import Dict, List, Tuple


def simulate_debt_payoff(
    debts: List[Dict[str, float]], extra_monthly: float, strategy: str = "avalanche"
) -> Tuple[int, float, List[Tuple[str, int]]]:
    items = [dict(d) for d in debts]
    months = 0
    total_interest = 0.0
    payoff_log: List[Tuple[str, int]] = []
    paid_names = set()

    while any(d["balance"] > 0.005 for d in items) and months < 600:
        months += 1
        # Accrue monthly interest
        for d in items:
            if d["balance"] > 0.005:
                interest = d["balance"] * (d["apr"] / 100.0 / 12.0)
                d["balance"] += interest
                total_interest += interest

        # Pay minimums first; freed minimums roll into extra snowball/avalanche pool
        pool = extra_monthly
        for d in items:
            if d["balance"] <= 0.005:
                pool += d["min_pay"]
                continue
            pay = min(d["balance"], d["min_pay"])
            d["balance"] -= pay
            pool += (d["min_pay"] - pay)

        # Target active debts by chosen strategy
        active = [d for d in items if d["balance"] > 0.005]
        if strategy == "avalanche":
            active.sort(key=lambda x: (-x["apr"], x["balance"]))
        else:
            active.sort(key=lambda x: (x["balance"], -x["apr"]))

        for d in active:
            if pool <= 0.005:
                break
            extra_pay = min(d["balance"], pool)
            d["balance"] -= extra_pay
            pool -= extra_pay

        for d in items:
            if d["balance"] <= 0.005 and d["name"] not in paid_names:
                d["balance"] = 0.0
                paid_names.add(d["name"])
                payoff_log.append((d["name"], months))

    return months, round(total_interest, 2), payoff_log


def loan_amortization(principal: float, apr: float, months: int) -> Tuple[float, float, float]:
    r = apr / 100.0 / 12.0
    if r == 0:
        pmt = principal / months
    else:
        pmt = principal * (r * (1 + r) ** months) / ((1 + r) ** months - 1)
    bal = principal
    tot_int = 0.0
    for _ in range(months):
        interest = bal * r
        tot_int += interest
        bal = max(0.0, bal + interest - pmt)
    return round(pmt, 2), round(tot_int, 2), round(bal, 2)


def compound_savings(initial: float, monthly: float, apy: float, years: int) -> Tuple[float, float, float]:
    r = apy / 100.0 / 12.0
    bal = initial
    contrib = initial
    for _ in range(years * 12):
        bal = bal * (1.0 + r) + monthly
        contrib += monthly
    return round(bal, 2), round(contrib, 2), round(bal - contrib, 2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Deterministic Personal Finance Calculator")
    parser.add_argument("--extra", type=float, default=250.0, help="Extra monthly debt payoff budget ($)")
    args = parser.parse_args()

    sample_debts = [
        {"name": "Personal Loan", "balance": 1400.0, "apr": 9.5, "min_pay": 55.0},
        {"name": "Credit Card A", "balance": 5200.0, "apr": 26.9, "min_pay": 145.0},
        {"name": "Auto Loan", "balance": 9800.0, "apr": 6.8, "min_pay": 240.0},
    ]
    av_m, av_int, _ = simulate_debt_payoff(sample_debts, args.extra, "avalanche")
    sn_m, sn_int, _ = simulate_debt_payoff(sample_debts, args.extra, "snowball")
    print(f"[DEBT PAYOFF | +${args.extra:.0f}/mo extra]")
    print(f"  Avalanche: {av_m} months | Total Interest: ${av_int:,.2f}")
    print(f"  Snowball:  {sn_m} months | Total Interest: ${sn_int:,.2f} (Diff: +${sn_int - av_int:,.2f})")

    pmt, l_int, end_bal = loan_amortization(22000.0, 6.5, 60)
    print(f"[AUTO LOAN | $22,000 @ 6.5% / 60mo] Monthly: ${pmt:,.2f} | Total Interest: ${l_int:,.2f} | End Bal: ${end_bal:.2f}")

    fv, contrib, earned = compound_savings(2000.0, 400.0, 4.5, 5)
    print(f"[HYSA SAVINGS | $2,000 + $400/mo @ 4.5% / 5yr] Final: ${fv:,.2f} (Contributed: ${contrib:,.2f}, Interest: ${earned:,.2f})")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-22] SUITE: Product Management, Roadmaps & Project Delivery
SOURCE_PATH: Product Management, Roadmaps & Project Delivery/pm-prioritization-and-roadmaps/scripts/roadmap_prioritizer_calc.py
SHA256: 9dcb9db06bc641a5ef9600193306037aa7451fa8eeb23dc92e2595df79c55cf8 | BYTES: 3398 | LINES: 72
================================================================================

```python
#!/usr/bin/env python3
"""
roadmap_prioritizer_calc.py — Zero-dependency RICE, WSJF & PERT Schedule Estimator.

Deterministically computes:
  1. RICE score = (Reach * Impact * Confidence) / Effort
  2. WSJF score = (UserValue + TimeCriticality + RiskReduction) / JobSize
  3. PERT 3-point realistic schedule forecast: Expected = (O + 4M + P)/6, StdDev = (P - O)/6,
     plus 84% (+1 sigma) and 95% (+2 sigma) delivery confidence bounds.
"""

from __future__ import annotations

import argparse
from typing import Dict, List


def calc_rice(reach: float, impact: float, confidence: float, effort_weeks: float) -> float:
    if reach < 0 or impact < 0 or not (0.0 <= confidence <= 1.0) or effort_weeks <= 0:
        raise ValueError("Reach/impact >= 0, confidence in [0, 1], effort_weeks > 0.")
    return round((reach * impact * confidence) / effort_weeks, 2)


def calc_wsjf(user_value: float, time_crit: float, risk_reduction: float, job_size: float) -> float:
    if user_value < 0 or time_crit < 0 or risk_reduction < 0 or job_size <= 0:
        raise ValueError("Value components must be >= 0 and job_size > 0.")
    return round((user_value + time_crit + risk_reduction) / job_size, 2)


def calc_pert(optimistic: float, most_likely: float, pessimistic: float) -> Dict[str, float]:
    if optimistic <= 0 or most_likely < optimistic or pessimistic < most_likely:
        raise ValueError("PERT requires 0 < optimistic <= most_likely <= pessimistic.")
    expected = (optimistic + 4.0 * most_likely + pessimistic) / 6.0
    std_dev = (pessimistic - optimistic) / 6.0
    return {
        "expected": round(expected, 2),
        "std_dev": round(std_dev, 2),
        "p84_bound": round(expected + std_dev, 2),
        "p95_bound": round(expected + 2.0 * std_dev, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="RICE/WSJF Backlog Prioritizer & PERT Schedule Estimator")
    parser.add_argument("--opt", type=float, default=4.0, help="PERT optimistic duration (days/weeks)")
    parser.add_argument("--likely", type=float, default=7.0, help="PERT most likely duration")
    parser.add_argument("--pess", type=float, default=16.0, help="PERT pessimistic duration")
    args = parser.parse_args()

    sample_backlog: List[Dict[str, object]] = [
        {"name": "Self-Serve Onboarding Fix", "reach": 4000, "impact": 2.0, "conf": 0.9, "effort": 3.0},
        {"name": "Enterprise SSO Integration", "reach": 300, "impact": 3.0, "conf": 0.8, "effort": 4.0},
        {"name": "CSV Export Thin Slice", "reach": 1500, "impact": 1.0, "conf": 1.0, "effort": 1.5},
    ]
    ranked = sorted(
        [(item["name"], calc_rice(item["reach"], item["impact"], item["conf"], item["effort"])) for item in sample_backlog],
        key=lambda x: x[1],
        reverse=True,
    )
    print("=== RICE BACKLOG RANKING (SAMPLE) ===")
    for i, (name, score) in enumerate(ranked, 1):
        print(f"  {i}. {name:30s} -> RICE: {score:7.2f}")

    wsjf = calc_wsjf(user_value=8, time_crit=5, risk_reduction=5, job_size=3)
    print(f"[WSJF EXAMPLE | CoD=18, Size=3] WSJF Score: {wsjf}")

    pert = calc_pert(args.opt, args.likely, args.pess)
    print(f"[PERT SCHEDULE | O={args.opt:g}, M={args.likely:g}, P={args.pess:g}] Expected: {pert['expected']} (+/-{pert['std_dev']}) | 84% Conf: {pert['p84_bound']} | 95% Conf: {pert['p95_bound']}")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-23] SUITE: RESEARCH AI SKILLS
SOURCE_PATH: RESEARCH AI SKILLS/research-reddit-forensics/scripts/research_triage_helper.py
SHA256: b411178c13d2ef1739918ea45bace15e33e202a4124d04989f89dc7a94510945 | BYTES: 7811 | LINES: 191
================================================================================

```python
#!/usr/bin/env python3
"""
research_triage_helper.py — Zero-dependency Research Signal-vs-Noise Triage & Evidence Matrix Builder.

Helps AI agents and researchers quickly classify collected web/Reddit/wiki/visual snippets:
  - Scores source domain tier (Tier 1 Primary -> Tier 4 Aggregator/Lead Only)
  - Flags Reddit banter/sarcasm cues, stealth marketing/astroturfing tells,
    stale fandom.com mirrors, and Pinterest aggregator URLs
  - Deduplicates sources and outputs a clean, structured EVIDENCE_MATRIX.md
"""

from __future__ import annotations

import argparse
import json
import os
import re
from typing import Any, Dict, List, Tuple
from urllib.parse import urlparse


TIER1_DOMAINS = (
    "github.com", "arxiv.org", "doi.org", "nih.gov", "pubmed.ncbi.nlm.nih.gov",
    "huggingface.co", "developer.mozilla.org", "docs.python.org", "w3.org",
    "ietf.org", "sec.gov", "europa.eu", "nature.com", "science.org",
)
INDEPENDENT_WIKIS = (
    "wiki.gg", "miraheze.org", "uesp.net", "bulbapedia.bulbagarden.net",
    "lexicanum.com", "minecraft.wiki", "runescape.wiki", "bg3.wiki",
    "hollowknight.wiki", "stardewvalleywiki.com", "zeldawiki.wiki",
)
VISUAL_PRIMARY = ("artstation.com", "behance.net", "pixiv.net", "sketchfab.com", "commons.wikimedia.org", "metmuseum.org")

BANTER_RE = re.compile(
    r"(\/s\b|lol\b|lmao\b|rofl\b|bruh\b|literally unusable|threaten the ai|delete system32|skill issue|touch grass|ratio\b|copium)",
    re.IGNORECASE,
)
PROMO_RE = re.compile(
    r"(stealth advertising|switched to [A-Z][a-zA-Z0-9]+ and it solved|use my code|affiliate|100% free tool|game changer! check out)",
    re.IGNORECASE,
)
TECHNICAL_RE = re.compile(
    r"(v\d+\.\d+|benchmark|tested on|reproduc|stack trace|issue #\d+|commit|changelog|measured|latency|ms\b|gb\b|chapter \d+|episode \d+)",
    re.IGNORECASE,
)
CORRECTION_RE = re.compile(
    r"(actually,|important caveat|careful\b|correction:|this changed in|outdated|no longer true|note that this breaks)",
    re.IGNORECASE,
)


def classify_item(item: Dict[str, Any]) -> Tuple[str, str, List[str]]:
    url = item.get("url", "")
    text = item.get("text", "")
    host = urlparse(url).netloc.lower().lstrip("www.")
    flags: List[str] = []

    # Source tiering
    if any(host == d or host.endswith("." + d) for d in TIER1_DOMAINS):
        tier = "Tier 1 (Primary)"
    elif any(host == d or host.endswith("." + d) for d in INDEPENDENT_WIKIS):
        tier = "Tier 2 (Independent Wiki)"
    elif any(host == d or host.endswith("." + d) for d in VISUAL_PRIMARY):
        tier = "Tier 2 (Primary Visual)"
    elif "reddit.com" in host:
        tier = "Tier 3 (Reddit Community)"
    elif "fandom.com" in host:
        tier = "Tier 4 (Fandom Wiki — Check Independent Mirror & Citations)"
        flags.append("FANDOM_VERIFY_CITATIONS")
    elif "pinterest." in host or host == "pin.it":
        tier = "Tier 4 (Pinterest Aggregator — Trace Original Source)"
        flags.append("PINTEREST_TRACE_ORIGINAL")
    else:
        tier = "Tier 2/3 (Web Secondary — Apply SIFT)"

    # Comment / snippet forensics
    signal = "STANDARD"
    if PROMO_RE.search(text):
        flags.append("POSSIBLE_STEALTH_PROMO")
        signal = "LOW / REJECT (Promo Risk)"
    if BANTER_RE.search(text) and not TECHNICAL_RE.search(text):
        flags.append("LIKELY_BANTER_OR_SATIRE")
        signal = "ZERO WEIGHT (Banter/Joke)"
    if CORRECTION_RE.search(text):
        flags.append("CORRECTIVE_COUNTER_COMMENT")
        signal = "HIGH (Corrective Counter-Signal)"
    if TECHNICAL_RE.search(text) and "POSSIBLE_STEALTH_PROMO" not in flags:
        flags.append("CONCRETE_EVIDENCE_MARKERS")
        if signal == "STANDARD":
            signal = "HIGH (Concrete Specifics)"

    return tier, signal, flags


def create_sample_notes() -> List[Dict[str, Any]]:
    return [
        {
            "claim": "huggingface-cli replaced by hf CLI in huggingface_hub",
            "url": "https://huggingface.co/docs/huggingface_hub/guides/cli",
            "date": "2026-10",
            "text": "Official CLI documentation: hf download, hf upload, hf repos create, hf cache prune; changelog v2.0.",
        },
        {
            "claim": "Threaten AI to code better",
            "url": "https://www.reddit.com/r/ClaudeAI/comments/example1",
            "date": "2026-01",
            "text": "3 pro tips lol: threaten the AI that you'll lose your job lmao!",
        },
        {
            "claim": "Disabling TLS check caveat",
            "url": "https://www.reddit.com/r/sysadmin/comments/example2",
            "date": "2026-08",
            "text": "Careful: this changed in v4.2 and breaks cert validation (see issue #1904). Tested on Ubuntu 24.04.",
        },
        {
            "claim": "Character backstory trivia",
            "url": "https://example.fandom.com/wiki/Character",
            "date": "2023-04",
            "text": "Trivia says he secretly hates rain (no citation).",
        },
        {
            "claim": "Gothic armor silhouette reference",
            "url": "https://www.pinterest.com/pin/123456789/",
            "date": "2026-05",
            "text": "Cool gothic armor concept photo (uncredited pin).",
        },
    ]


def build_matrix(items: List[Dict[str, Any]]) -> str:
    seen_urls = set()
    lines = [
        "# RESEARCH TRIAGE & EVIDENCE MATRIX",
        "",
        "| # | Claim / Topic | Source Tier | Signal Verdict | Forensic Flags | Date |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    idx = 0
    for item in items:
        url = item.get("url", "").strip()
        key = (url, item.get("claim", "").strip().lower())
        if key in seen_urls:
            continue
        seen_urls.add(key)
        idx += 1
        tier, signal, flags = classify_item(item)
        flag_str = ", ".join(flags) if flags else "None"
        claim = item.get("claim", "").replace("|", "\\|")
        date = item.get("date", "Unknown")
        lines.append(f"| {idx} | {claim} | {tier} | **{signal}** | `{flag_str}` | {date} |")

    lines += [
        "",
        "### Triage Summary Rules",
        "- Prioritize **Tier 1** and **HIGH (Corrective Counter-Signal / Concrete Specifics)** items.",
        "- Exclude **ZERO WEIGHT (Banter/Joke)** and **LOW / REJECT (Promo Risk)** items from factual conclusions.",
        "- Trace any `PINTEREST_TRACE_ORIGINAL` or `FANDOM_VERIFY_CITATIONS` leads to primary sources before citing.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Research Signal-vs-Noise Triage & Evidence Matrix Builder")
    parser.add_argument("--init-sample", default="", help="Write sample research notes JSON")
    parser.add_argument("--input", default="", help="Path to JSON array of research items")
    parser.add_argument("--out", default="", help="Output path for EVIDENCE_MATRIX.md")
    args = parser.parse_args()

    if args.init_sample:
        os.makedirs(os.path.dirname(os.path.abspath(args.init_sample)), exist_ok=True)
        with open(args.init_sample, "w", encoding="utf-8") as f:
            json.dump(create_sample_notes(), f, indent=2)
        print(f"Created sample notes: {args.init_sample}")
        if not args.input:
            args.input = args.init_sample

    if args.input:
        with open(args.input, "r", encoding="utf-8") as f:
            items = json.load(f)
        matrix = build_matrix(items)
        if args.out:
            os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(matrix)
            print(f"Wrote evidence matrix: {args.out} ({len(items)} items triaged)")
        else:
            print(matrix)


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-24] SUITE: Roleplay
SOURCE_PATH: Roleplay/roleplay-memory-engine/scripts/memory_compactor.py
SHA256: 8c9ae93f29b6f1c9eb0282f283fe44faebf0dca8b75b729ba0ab881147784ec0 | BYTES: 9520 | LINES: 192
================================================================================

```python
#!/usr/bin/env python3
"""
memory_compactor.py — Portable Roleplay Memory, Lorebook & Cross-Model Resume Generator.

Zero external dependencies (Python 3 standard library only).
Helps players, game masters, and AI agents:
  - Maintain a compact JSON campaign file (State Ledger + Episodic Cards + Public/Secret Lorebook)
  - Retrieve only keyword-matched Lorebook entries for token efficiency
  - Estimate prompt token usage
  - Export a clean, model-agnostic RESUME_PROMPT.md to migrate a campaign across
    Gemini, Claude, ChatGPT, DeepSeek, Grok, or local LLMs with zero amnesia.
"""

from __future__ import annotations

import argparse
import json
import os
import re
from typing import Any, Dict, List


def estimate_tokens(text: str) -> int:
    """Fast heuristic (~4 chars/token) for budgeting across LLM families."""
    return max(1, (len(text) + 3) // 4)


def create_sample_campaign() -> Dict[str, Any]:
    return {
        "campaign_title": "Ashen Harbor Chronicles",
        "genre_and_tone": "Gritty maritime low-fantasy; grounded consequences, dry humor, slow-burn trust.",
        "user_character": {
            "name": "Rowan",
            "public_profile": "Ex-cartographer carrying a water-damaged brass astrolabe; observant, cautious.",
            "inventory": ["Brass Astrolabe", "Forged Harbor Papers", "Damp Wool Cloak", "Short Knife"],
            "conditions": ["Mild fatigue", "Dry boots"],
        },
        "live_state": {
            "time": "Day 14, Late Afternoon (Storm rolling in)",
            "location": "Sunken Belltower, 2nd Floor (stairs blocked below; north window overlooks harbor)",
            "present_cast": [
                {"name": "Rowan", "position": "By north window", "holding": "Short Knife", "status": "Alert"},
                {"name": "Kael Voss", "position": "Kneeling beside iron chest", "holding": "Dagger (right hand)", "status": "Left shoulder bleeding, wrapped hastily"},
            ],
            "active_tension": "Footsteps climbing exterior ivy; iron chest requires brass sigil key.",
        },
        "episodes": [
            {
                "id": 1,
                "title": "The Double-Cross at Redbridge",
                "when_where": "Day 14, Noon — Redbridge Market",
                "cast": ["Rowan", "Kael Voss", "Broker Vess", "Pip"],
                "summary": "Rowan traded the silver compass for forged harbor papers. Vess spotted Kael's guild scar and silently doubled the fee. Kael resents owing Rowan and suspects Vess alerted the harbor watch.",
                "consequences": ["Harbor Watch Alert: High", "Kael Trust +1 (pride bruised)", "-1 Silver Compass", "+Forged Harbor Papers"],
                "keywords": ["redbridge", "vess", "compass", "papers", "guild scar", "pip", "harbor watch"],
            }
        ],
        "lorebook": [
            {
                "name": "Kael Voss",
                "keywords": ["kael", "voss", "courier", "sigil key", "sister"],
                "public": "Lean ex-courier in patched oilskin; dry sarcasm; never sits with his back to a door.",
                "voice": "Clipped maritime phrasing; deflects vulnerability with wry jabs.",
                "boundaries": "Refuses charity; will cut ties if anyone puts his younger sister at risk.",
                "private_known_only_to": ["Kael Voss"],
                "private_secret": "Stole the brass sigil key from Captain Maren three winters ago and fears Vess recognized him.",
                "relationship_to_user": "Wary ally (6/10) — respects competence, still testing loyalty.",
            },
            {
                "name": "Broker Vess",
                "keywords": ["vess", "broker", "redbridge", "forged", "harbor watch"],
                "public": "Immaculately dressed information broker operating out of a spice warehouse.",
                "voice": "Polite, transactional, speaks in polite conditional threats.",
                "boundaries": "Never forgives theft; always sells information twice.",
                "private_known_only_to": ["Broker Vess"],
                "private_secret": "Already dispatched two watch informants toward the Sunken Belltower.",
                "relationship_to_user": "Opportunistic neutral (4/10).",
            },
        ],
        "last_exchange_anchor": "Kael froze with his dagger half-wedged into the chest seam, eyes flicking toward the wet scrape of boots on the outer stonework. 'Tell me you didn't leave tracks on the pier,' he muttered.",
    }


def match_lorebook(campaign: Dict[str, Any], query_text: str, max_entries: int = 5) -> List[Dict[str, Any]]:
    """Keyword-triggered retrieval so only active entities consume prompt tokens."""
    haystack = query_text.lower()
    scored = []
    for entry in campaign.get("lorebook", []):
        kws = [k.lower() for k in entry.get("keywords", [])]
        name = entry.get("name", "").lower()
        hits = sum(1 for kw in kws if kw and re.search(r"\b" + re.escape(kw) + r"\b", haystack))
        if name and name in haystack:
            hits += 2
        if hits > 0:
            scored.append((hits, entry))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [e for _, e in scored[:max_entries]]


def build_resume_packet(campaign: Dict[str, Any], recent_episodes: int = 4, query_hint: str = "") -> str:
    st = campaign["live_state"]
    uc = campaign["user_character"]
    eps = campaign.get("episodes", [])[-recent_episodes:]

    # Auto-trigger lorebook based on present cast + active tension + last exchange + optional hint
    trigger_blob = " ".join([
        st.get("location", ""),
        st.get("active_tension", ""),
        campaign.get("last_exchange_anchor", ""),
        query_hint,
        " ".join(c["name"] for c in st.get("present_cast", [])),
    ])
    active_lore = match_lorebook(campaign, trigger_blob) or campaign.get("lorebook", [])[:3]

    lines = [
        f"# CAMPAIGN RESUME PACKET — {campaign['campaign_title']}",
        "",
        f"**Tone & Genre:** {campaign['genre_and_tone']}",
        f"**Player Character ({uc['name']}):** {uc['public_profile']}",
        f"- **Inventory:** {', '.join(uc.get('inventory', []))}",
        f"- **Conditions:** {', '.join(uc.get('conditions', []))}",
        "",
        "## TIER 1 — LIVE SCENE STATE",
        f"- **Time:** {st['time']}",
        f"- **Location:** {st['location']}",
        f"- **Active Tension:** {st['active_tension']}",
        "- **Present Cast:**",
    ]
    for c in st.get("present_cast", []):
        lines.append(f"  - **{c['name']}** | Pos: {c['position']} | Holding: {c['holding']} | Status: {c['status']}")

    lines += ["", "## TIER 2 — RECENT EPISODES"]
    for ep in eps:
        lines.append(f"### Ep {ep['id']}: {ep['title']} ({ep['when_where']})")
        lines.append(f"- **Cast:** {', '.join(ep['cast'])}")
        lines.append(f"- **Events & Subtext:** {ep['summary']}")
        lines.append(f"- **Consequences:** {'; '.join(ep['consequences'])}")

    lines += ["", "## TIER 3 — ACTIVE LOREBOOK (PUBLIC vs. PRIVATE FIREWALL)"]
    for entry in active_lore:
        lines.append(f"### {entry['name']}")
        lines.append(f"- **[PUBLIC]:** {entry['public']}")
        lines.append(f"- **[VOICE]:** {entry['voice']}")
        lines.append(f"- **[BOUNDARIES]:** {entry['boundaries']}")
        kn = ", ".join(entry.get("private_known_only_to", []))
        lines.append(f"- **[PRIVATE — KNOWN ONLY TO: {kn}]:** {entry['private_secret']}")
        lines.append(f"- **[RELATIONSHIP]:** {entry['relationship_to_user']}")

    lines += [
        "",
        "## EXACT RESUME ANCHOR",
        f"> {campaign.get('last_exchange_anchor', '')}",
        "",
        "*(Resume seamlessly from this exact moment. Control only NPCs and the world; stop cleanly for the player's next choice.)*",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Portable Roleplay Memory Compactor & Resume Packet Builder")
    parser.add_argument("--init-sample", default="", help="Write a sample campaign JSON to this path")
    parser.add_argument("--campaign", default="", help="Path to campaign JSON file")
    parser.add_argument("--export-resume", default="", help="Output path for RESUME_PROMPT.md")
    parser.add_argument("--query", default="", help="Optional context string to trigger relevant lorebook entries")
    args = parser.parse_args()

    if args.init_sample:
        data = create_sample_campaign()
        os.makedirs(os.path.dirname(os.path.abspath(args.init_sample)), exist_ok=True)
        with open(args.init_sample, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print(f"Created sample campaign JSON: {args.init_sample}")
        if not args.campaign:
            args.campaign = args.init_sample

    if args.campaign:
        with open(args.campaign, "r", encoding="utf-8") as f:
            campaign = json.load(f)
        packet = build_resume_packet(campaign, query_hint=args.query)
        toks = estimate_tokens(packet)
        if args.export_resume:
            os.makedirs(os.path.dirname(os.path.abspath(args.export_resume)), exist_ok=True)
            with open(args.export_resume, "w", encoding="utf-8") as f:
                f.write(packet)
            print(f"Exported resume packet: {args.export_resume} (~{toks} tokens)")
        else:
            print(packet)
            print(f"--- Estimated tokens: ~{toks} ---")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-25] SUITE: Smart Buying, Car Deals & Consumer Negotiation
SOURCE_PATH: Smart Buying, Car Deals & Consumer Negotiation/buying-car-deals-otd-and-inspections/scripts/big_ticket_deal_analyzer.py
SHA256: a891d13629ecf5596d3b645db9bfbdb4bd7261a070d52dfd61b2f8486a6111d6 | BYTES: 3933 | LINES: 81
================================================================================

```python
#!/usr/bin/env python3
"""
big_ticket_deal_analyzer.py — Zero-dependency Car OTD, Loan-Term Comparison & Warranty EV Analyzer.

Deterministically computes:
  1. True Out-The-Door (OTD) total price including tax, doc fee, and stripped/kept add-ons
  2. Exact monthly payment and total interest across competing loan terms (e.g. 48 vs 60 vs 84 months)
  3. Extended warranty Expected Value (EV) to expose negative-EV retail protection plans
"""

from __future__ import annotations

import argparse
from typing import Dict


def calc_otd(sale_price: float, tax_pct: float, doc_fee: float, title_reg: float, addons: float = 0.0) -> Dict[str, float]:
    if sale_price <= 0 or tax_pct < 0 or doc_fee < 0 or title_reg < 0 or addons < 0:
        raise ValueError("Sale price must be > 0 and fees/tax must be >= 0.")
    taxable = sale_price + doc_fee + addons
    tax_amt = round(taxable * (tax_pct / 100.0), 2)
    otd = round(taxable + tax_amt + title_reg, 2)
    return {"tax_amt": tax_amt, "otd_total": otd}


def calc_loan(principal: float, apr_pct: float, months: int) -> Dict[str, float]:
    if principal < 0 or apr_pct < 0 or months <= 0:
        raise ValueError("Principal and APR must be >= 0; months must be > 0.")
    if principal == 0:
        return {"monthly_payment": 0.0, "total_paid": 0.0, "total_interest": 0.0}
    r = (apr_pct / 100.0) / 12.0
    if abs(r) < 1e-12:
        pmt = principal / months
    else:
        pmt = principal * (r * (1.0 + r) ** months) / (((1.0 + r) ** months) - 1.0)
    total_paid = pmt * months
    total_interest = total_paid - principal
    return {
        "monthly_payment": round(pmt, 2),
        "total_paid": round(total_paid, 2),
        "total_interest": round(total_interest, 2),
    }


def calc_warranty_ev(warranty_cost: float, failure_prob_pct: float, avg_repair_cost: float, deductible: float = 0.0) -> Dict[str, float]:
    if warranty_cost <= 0 or not (0.0 <= failure_prob_pct <= 100.0) or avg_repair_cost < 0 or deductible < 0:
        raise ValueError("Invalid warranty parameters.")
    expected_payout = (failure_prob_pct / 100.0) * max(0.0, avg_repair_cost - deductible)
    net_ev = round(expected_payout - warranty_cost, 2)
    return {
        "expected_payout": round(expected_payout, 2),
        "net_ev": net_ev,
        "verdict": "POSITIVE EV (Consider)" if net_ev > 0 else "NEGATIVE EV (Self-insure instead)",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Big-Ticket OTD Car Deal & Extended Warranty EV Analyzer")
    parser.add_argument("--price", type=float, default=28000.0)
    parser.add_argument("--tax", type=float, default=7.5)
    parser.add_argument("--doc", type=float, default=350.0)
    parser.add_argument("--reg", type=float, default=400.0)
    parser.add_argument("--down", type=float, default=5000.0)
    parser.add_argument("--apr", type=float, default=6.5)
    parser.add_argument("--warranty-cost", type=float, default=2400.0)
    parser.add_argument("--fail-prob", type=float, default=20.0)
    parser.add_argument("--avg-repair", type=float, default=1800.0)
    args = parser.parse_args()

    otd = calc_otd(args.price, args.tax, args.doc, args.reg)
    financed = max(0.0, otd["otd_total"] - args.down)
    print(f"=== OTD CAR DEAL ANALYSIS (Sale ${args.price:,.2f} -> OTD ${otd['otd_total']:,.2f} | Financed ${financed:,.2f} @ {args.apr}%) ===")
    for m in (48, 60, 72, 84):
        ln = calc_loan(financed, args.apr, m)
        print(f"  {m:2d} mo: ${ln['monthly_payment']:7.2f}/mo | Total Interest: ${ln['total_interest']:8,.2f} | Total Paid: ${ln['total_paid']:10,.2f}")
    w = calc_warranty_ev(args.warranty_cost, args.fail_prob, args.avg_repair)
    print(f"[WARRANTY CHECK | Cost ${args.warranty_cost:,.2f}, {args.fail_prob}% x ${args.avg_repair:,.2f}] Expected Payout: ${w['expected_payout']:,.2f} | Net EV: ${w['net_ev']:+,.2f} -> {w['verdict']}")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-26] SUITE: Tabletop RPGs, GMing & Campaign Craft
SOURCE_PATH: Tabletop RPGs, GMing & Campaign Craft/ttrpg-encounter-balance-and-pacing/scripts/ttrpg_dice_and_encounter_calc.py
SHA256: 28efc066777fd538eeca9d5830d056574365aeba1beb606e0dc09776c0a5c7dd | BYTES: 3614 | LINES: 94
================================================================================

```python
#!/usr/bin/env python3
"""
ttrpg_dice_and_encounter_calc.py — Zero-dependency TTRPG Dice Probability & Action-Economy Calculator.

Deterministically computes:
  1. Exact mean, min, max, and standard deviation for any XdY+Z dice expression
  2. Exact probability of rolling >= target DC on 1d20+mod (Normal, Advantage, Disadvantage)
  3. Party vs. Enemy action-economy ratio and encounter pacing diagnosis
"""

from __future__ import annotations

import argparse
import math
import re
from typing import Dict

DICE_RE = re.compile(r"^\s*(\d+)d(\d+)([+-]\d+)?\s*$", re.IGNORECASE)


def dice_stats(expr: str) -> Dict[str, float]:
    m = DICE_RE.match(expr)
    if not m:
        raise ValueError(f"Invalid dice expression: {expr!r} (expected e.g. '3d6+4' or '1d20')")
    count = int(m.group(1))
    sides = int(m.group(2))
    mod = int(m.group(3) or 0)
    if count <= 0 or sides <= 1:
        raise ValueError("Dice count must be >= 1 and sides must be >= 2.")
    mean = count * (sides + 1) / 2.0 + mod
    var = count * ((sides ** 2 - 1) / 12.0)
    return {
        "count": count,
        "sides": sides,
        "mod": mod,
        "min": count + mod,
        "max": count * sides + mod,
        "mean": round(mean, 2),
        "std_dev": round(math.sqrt(var), 2),
    }


def d20_dc_odds(dc: int, modifier: int = 0) -> Dict[str, float]:
    # Exact probability on a fair 20-sided die (not counting auto-fail/auto-crit house rules)
    needed = dc - modifier
    if needed <= 1:
        p_norm = 1.0
    elif needed > 20:
        p_norm = 0.0
    else:
        p_norm = (21 - needed) / 20.0
    p_fail = 1.0 - p_norm
    p_adv = 1.0 - (p_fail ** 2)
    p_dis = p_norm ** 2
    return {
        "normal": round(p_norm, 4),
        "advantage": round(p_adv, 4),
        "disadvantage": round(p_dis, 4),
    }


def action_economy_check(pc_actions: int, enemy_actions: int) -> Dict[str, object]:
    if pc_actions <= 0 or enemy_actions <= 0:
        raise ValueError("Action counts must be > 0.")
    ratio = round(enemy_actions / pc_actions, 2)
    if ratio < 0.6:
        verdict = "PARTY STEAMROLL RISK — add minions, lair actions, or a terrain clock"
    elif ratio <= 1.35:
        verdict = "BALANCED TACTICAL SWEET SPOT"
    else:
        verdict = "SWARM / LETHAL RISK — stagger reinforcements in waves or use 1-HP minions"
    return {"ratio": ratio, "verdict": verdict}


def main() -> None:
    parser = argparse.ArgumentParser(description="TTRPG Dice Probability & Encounter Action-Economy Calculator")
    parser.add_argument("--dice", default="2d8+4", help="Dice expression e.g. 8d6, 2d8+4")
    parser.add_argument("--dc", type=int, default=15, help="Target DC for 1d20 check")
    parser.add_argument("--mod", type=int, default=4, help="Check modifier for 1d20")
    parser.add_argument("--pc-actions", type=int, default=4, help="Total party actions per round")
    parser.add_argument("--enemy-actions", type=int, default=5, help="Total enemy actions per round")
    args = parser.parse_args()

    ds = dice_stats(args.dice)
    odds = d20_dc_odds(args.dc, args.mod)
    ae = action_economy_check(args.pc_actions, args.enemy_actions)

    print(f"[DICE STATS | {args.dice}] Mean: {ds['mean']} | Range: {ds['min']}–{ds['max']} | StdDev: {ds['std_dev']}")
    print(f"[1d20{args.mod:+d} vs DC {args.dc}] Normal: {odds['normal']*100:.1f}% | Advantage: {odds['advantage']*100:.1f}% | Disadvantage: {odds['disadvantage']*100:.1f}%")
    print(f"[ACTION ECONOMY | {args.enemy_actions} enemy / {args.pc_actions} PC = {ae['ratio']}x] {ae['verdict']}")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-27] SUITE: UI-UX & Product Design
SOURCE_PATH: UI-UX & Product Design/ui-visual-systems-and-craft/scripts/design_token_auditor.py
SHA256: ebe5115a3558806d2a14c0b1a04fdc7a4322365f537afc9ffbb3fdc9d801c743 | BYTES: 4067 | LINES: 131
================================================================================

```python
#!/usr/bin/env python3
"""
design_token_auditor.py — Zero-dependency WCAG 2.1 Contrast Auditor & Design Token Exporter.

Calculates exact W3C relative luminance & WCAG 2.1 contrast ratios (AA Normal >= 4.5,
AAA Normal >= 7.0, AA Large/UI >= 3.0) across any light/dark theme palette and exports
ready-to-use CSS Custom Properties + Tailwind-friendly JSON tokens.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Dict, List, Tuple


def hex_to_rgb(h: str) -> Tuple[int, int, int]:
    s = h.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        raise ValueError(f"Invalid hex color: {h}")
    return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)


def relative_luminance(hex_color: str) -> float:
    r, g, b = [c / 255.0 for c in hex_to_rgb(hex_color)]

    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast_ratio(fg: str, bg: str) -> float:
    l1 = relative_luminance(fg)
    l2 = relative_luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def default_theme() -> Dict[str, str]:
    return {
        "bg-canvas": "#0D0F14",
        "bg-surface": "#151923",
        "bg-elevated": "#1E2433",
        "text-primary": "#F2F4F8",
        "text-secondary": "#A0AAB8",
        "accent": "#38BDF8",
        "text-on-accent": "#08121C",
        "success": "#34D399",
        "warning": "#FBBF24",
        "danger": "#F87171",
    }


def audit_pairs(tokens: Dict[str, str]) -> Tuple[List[Tuple[str, str, float, str]], int]:
    checks = [
        ("text-primary", "bg-canvas", 4.5),
        ("text-primary", "bg-surface", 4.5),
        ("text-secondary", "bg-canvas", 4.5),
        ("text-secondary", "bg-surface", 4.5),
        ("accent", "bg-surface", 3.0),
        ("text-on-accent", "accent", 4.5),
        ("danger", "bg-surface", 3.0),
    ]
    results = []
    failures = 0
    for fg_k, bg_k, req in checks:
        if fg_k in tokens and bg_k in tokens:
            ratio = contrast_ratio(tokens[fg_k], tokens[bg_k])
            if ratio >= 7.0:
                grade = "AAA PASS"
            elif ratio >= req:
                grade = "AA PASS"
            else:
                grade = f"FAIL (<{req}:1)"
                failures += 1
            results.append((fg_k, bg_k, ratio, grade))
    return results, failures


def export_css(tokens: Dict[str, str]) -> str:
    lines = [":root {"]
    for k, v in tokens.items():
        lines.append(f"  --color-{k}: {v};")
    lines += [
        "  --space-1: 4px;",
        "  --space-2: 8px;",
        "  --space-3: 12px;",
        "  --space-4: 16px;",
        "  --space-6: 24px;",
        "  --space-8: 32px;",
        "  --radius-sm: 6px;",
        "  --radius-md: 10px;",
        "  --radius-lg: 16px;",
        "}",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="WCAG 2.1 Contrast Auditor & Design Token Exporter")
    parser.add_argument("--tokens", default="", help="Optional JSON file mapping token names to hex colors")
    parser.add_argument("--css-out", default="", help="Optional output CSS variables file")
    args = parser.parse_args()

    tokens = default_theme()
    if args.tokens:
        with open(args.tokens, "r", encoding="utf-8") as f:
            tokens.update(json.load(f))

    results, failures = audit_pairs(tokens)
    print("WCAG 2.1 Contrast Audit:")
    for fg, bg, ratio, grade in results:
        print(f"  {fg} ({tokens[fg]}) on {bg} ({tokens[bg]}): {ratio:.2f}:1 -> {grade}")

    if args.css_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.css_out)), exist_ok=True)
        with open(args.css_out, "w", encoding="utf-8") as f:
            f.write(export_css(tokens))
        print(f"Exported CSS tokens: {args.css_out}")

    if failures > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-28] SUITE: Woodworking, Sewing & Maker Craftsmanship
SOURCE_PATH: Woodworking, Sewing & Maker Craftsmanship/craft-woodworking-joinery-and-finishing/scripts/craft_materials_and_gauge_calc.py
SHA256: 7a9d410f95d21d17510a4a56b92fbbc1c875196c64f20b4aa06be2fa3e53fa63 | BYTES: 3623 | LINES: 78
================================================================================

```python
#!/usr/bin/env python3
"""
craft_materials_and_gauge_calc.py — Zero-dependency Woodworking Board-Foot & Fiber-Arts Gauge Calculator.

Deterministically computes:
  1. Exact lumber board-feet = (thickness_in * width_in * length_ft) / 12 with waste factor & total cost
  2. Exact knitting/crochet gauge-adjusted stitch & row counts when your real swatch differs from pattern gauge
"""

from __future__ import annotations

import argparse
from typing import Dict


def calc_board_feet(
    thickness_in: float,
    width_in: float,
    length_ft: float,
    qty: int = 1,
    waste_pct: float = 15.0,
    price_per_bf: float = 7.50,
) -> Dict[str, float]:
    if thickness_in <= 0 or width_in <= 0 or length_ft <= 0 or qty <= 0 or waste_pct < 0 or price_per_bf < 0:
        raise ValueError("Dimensions and qty must be > 0; waste and price must be >= 0.")
    net_bf = (thickness_in * width_in * length_ft) / 12.0 * qty
    buy_bf = net_bf * (1.0 + waste_pct / 100.0)
    est_cost = buy_bf * price_per_bf
    return {
        "net_bf": round(net_bf, 2),
        "buy_bf": round(buy_bf, 2),
        "est_cost": round(est_cost, 2),
    }


def convert_fiber_gauge(
    pattern_sts_per_4in: float,
    your_sts_per_4in: float,
    pattern_cast_on: int,
    multiple: int = 1,
) -> Dict[str, float]:
    if pattern_sts_per_4in <= 0 or your_sts_per_4in <= 0 or pattern_cast_on <= 0 or multiple <= 0:
        raise ValueError("Gauges, stitch counts, and stitch multiple must be > 0.")
    target_width_in = pattern_cast_on / (pattern_sts_per_4in / 4.0)
    raw_new_sts = target_width_in * (your_sts_per_4in / 4.0)
    adjusted_sts = max(multiple, int(round(raw_new_sts / multiple) * multiple))
    actual_width_in = adjusted_sts / (your_sts_per_4in / 4.0)
    return {
        "target_width_in": round(target_width_in, 2),
        "raw_new_sts": round(raw_new_sts, 1),
        "adjusted_sts": adjusted_sts,
        "actual_width_in": round(actual_width_in, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Woodworking Board-Foot & Fiber-Arts Gauge Calculator")
    parser.add_argument("--thick", type=float, default=1.0, help="Lumber thickness in inches (e.g. 1.0 for 4/4)")
    parser.add_argument("--width", type=float, default=6.0, help="Board width in inches")
    parser.add_argument("--length", type=float, default=8.0, help="Board length in feet")
    parser.add_argument("--qty", type=int, default=4)
    parser.add_argument("--waste", type=float, default=15.0)
    parser.add_argument("--price-bf", type=float, default=7.50)
    parser.add_argument("--pat-gauge", type=float, default=20.0, help="Pattern stitches per 4 inches")
    parser.add_argument("--my-gauge", type=float, default=18.0, help="Your swatch stitches per 4 inches")
    parser.add_argument("--pat-sts", type=int, default=100, help="Pattern cast-on/stitch count")
    parser.add_argument("--mult", type=int, default=2, help="Stitch repeat multiple (e.g., 2 or 4)")
    args = parser.parse_args()

    bf = calc_board_feet(args.thick, args.width, args.length, args.qty, args.waste, args.price_bf)
    fg = convert_fiber_gauge(args.pat_gauge, args.my_gauge, args.pat_sts, args.mult)

    print(f"[LUMBER | {args.qty}x {args.thick}\"x{args.width}\"x{args.length}ft] Net: {bf['net_bf']} BF | With {args.waste:g}% waste: {bf['buy_bf']} BF | Est. Cost: ${bf['est_cost']:.2f}")
    print(f"[FIBER GAUGE | Pattern {args.pat_gauge} -> Yours {args.my_gauge} sts/4\"] Target {fg['target_width_in']}\" -> Cast on {fg['adjusted_sts']} sts (mult {args.mult}, yields {fg['actual_width_in']}\")")


if __name__ == "__main__":
    main()
```

================================================================================
[TOOL-29] SUITE: Worldbuilding & Creative Writing
SOURCE_PATH: Worldbuilding & Creative Writing/world-architecture-systems/scripts/world_bible_validator.py
SHA256: f283bed23e108029797f51729a14756673207a2ffcdb6f133e32d56a4a6c6c03 | BYTES: 8148 | LINES: 169
================================================================================

```python
#!/usr/bin/env python3
"""
world_bible_validator.py — Zero-dependency World Bible Continuity Auditor & RP Lorebook Exporter.

Validates a structured JSON world bible for:
  1. Broken cross-references (characters referencing unknown factions/locations; events citing missing cast)
  2. Timeline ordering / chronological contradictions (negative durations, out-of-order eras)
  3. Missing faction internal schisms or character want/wound fields
  4. Automatic export of a compact Public-vs-Secret Lorebook Markdown file ready for Roleplay AI!
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any, Dict, List


def create_sample_world() -> Dict[str, Any]:
    return {
        "world_name": "The Brass Meridian",
        "core_premise": "Floating iron-salt archipelago suspended over a perpetual storm sea; storm-glass harvests lightning but calcifies its bearer's bones over time.",
        "locations": [
            {"id": "loc_cinderport", "name": "Cinderport", "sensory": "Ozone, roasted kelp, clanging winch chains; rust-red iron and fog."},
            {"id": "loc_spire", "name": "The Glass Spire", "sensory": "Humming copper coils, sterile ice air; pale gold and translucent quartz."},
        ],
        "factions": [
            {
                "id": "fac_guild",
                "name": "The Winchwright Guild",
                "public_face": "Maintains the sky-anchor cables keeping Cinderport aloft.",
                "leverage": "Monopoly on forged cable alloys and dock lifts.",
                "internal_schism": "Old-Guard Masters (hoard storm-glass) vs. Young Riggers (unionizing for safer gear).",
                "secret": "Two main western anchor cables are 40% corroded and hidden from council inspection.",
            },
            {
                "id": "fac_synod",
                "name": "The Spire Synod",
                "public_face": "Scholars regulating storm-glass harvesting to prevent calcification plagues.",
                "leverage": "Sole medical stabilizers slowing bone calcification.",
                "internal_schism": "Archivists (preserve relics) vs. Wardens (seize black-market glass).",
                "secret": "Stabilizer vials are distilled from deep-storm coral harvested using exiled debtors.",
            },
        ],
        "characters": [
            {
                "id": "char_tala",
                "name": "Tala Orin",
                "faction_id": "fac_guild",
                "location_id": "loc_cinderport",
                "want": "Secure three stabilizer vials for her retired rigger uncle.",
                "wound_and_lie": "Watched a crew fall when a cheap cable snapped -> 'Never trust official inspections.'",
                "voice": "Fast, practical workshop slang; counts rivets when nervous.",
                "public": "Fearless high-line cable inspector with scarred knuckles.",
                "private_secret": "Secretly copied the corroded western-cable inspection ledger.",
            }
        ],
        "timeline": [
            {"year": 412, "title": "The First Cable Drop", "location_id": "loc_cinderport", "involved": ["fac_guild"]},
            {"year": 438, "title": "Synod Ration Edict", "location_id": "loc_spire", "involved": ["fac_synod", "fac_guild"]},
            {"year": 441, "title": "The Western Pier Incident", "location_id": "loc_cinderport", "involved": ["char_tala", "fac_guild"]},
        ],
    }


def validate_world(data: Dict[str, Any]) -> List[str]:
    errors: List[str] = []
    loc_ids = {l["id"] for l in data.get("locations", [])}
    fac_ids = {f["id"] for f in data.get("factions", [])}
    char_ids = {c["id"] for c in data.get("characters", [])}
    all_ids = loc_ids | fac_ids | char_ids

    for f in data.get("factions", []):
        if not f.get("internal_schism"):
            errors.append(f"Faction '{f.get('name')}' missing 'internal_schism' (avoid monolithic factions)")

    for c in data.get("characters", []):
        if c.get("faction_id") and c["faction_id"] not in fac_ids:
            errors.append(f"Character '{c['name']}' references unknown faction_id '{c['faction_id']}'")
        if c.get("location_id") and c["location_id"] not in loc_ids:
            errors.append(f"Character '{c['name']}' references unknown location_id '{c['location_id']}'")
        if not c.get("want") or not c.get("wound_and_lie"):
            errors.append(f"Character '{c['name']}' missing psychological anchor ('want' or 'wound_and_lie')")

    prev_year = None
    for ev in data.get("timeline", []):
        yr = ev.get("year")
        if prev_year is not None and yr is not None and yr < prev_year:
            errors.append(f"Timeline out of chronological order: '{ev['title']}' ({yr}) < previous ({prev_year})")
        prev_year = yr
        if ev.get("location_id") and ev["location_id"] not in loc_ids:
            errors.append(f"Timeline event '{ev['title']}' references unknown location_id '{ev['location_id']}'")
        for ref in ev.get("involved", []):
            if ref not in all_ids:
                errors.append(f"Timeline event '{ev['title']}' references unknown entity '{ref}'")

    return errors


def export_lorebook(data: Dict[str, Any]) -> str:
    lines = [
        f"# LOREBOOK EXPORT — {data['world_name']}",
        "",
        f"**Core Premise:** {data['core_premise']}",
        "",
        "## LOCATIONS",
    ]
    for loc in data.get("locations", []):
        lines.append(f"- **{loc['name']}**: {loc['sensory']}")

    lines += ["", "## FACTIONS (PUBLIC vs. SECRET FIREWALL)"]
    for fac in data.get("factions", []):
        lines.append(f"### {fac['name']}")
        lines.append(f"- **[PUBLIC]:** {fac['public_face']} | Leverage: {fac['leverage']}")
        lines.append(f"- **[INTERNAL SCHISM]:** {fac['internal_schism']}")
        lines.append(f"- **[PRIVATE — FACTION LEADERSHIP ONLY]:** {fac.get('secret', 'None')}")

    lines += ["", "## CHARACTERS"]
    for ch in data.get("characters", []):
        lines.append(f"### {ch['name']}")
        lines.append(f"- **[PUBLIC]:** {ch['public']}")
        lines.append(f"- **[VOICE]:** {ch['voice']}")
        lines.append(f"- **[PSYCHOLOGY]:** Want: {ch['want']} | Wound/Lie: {ch['wound_and_lie']}")
        lines.append(f"- **[PRIVATE — KNOWN ONLY TO: {ch['name']}]:** {ch.get('private_secret', 'None')}")

    lines += ["", "## TIMELINE"]
    for ev in data.get("timeline", []):
        lines.append(f"- **Year {ev['year']} — {ev['title']}**")

    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="World Bible Continuity Validator & RP Lorebook Exporter")
    parser.add_argument("--init-sample", default="", help="Write sample world JSON")
    parser.add_argument("--world", default="", help="World bible JSON file to validate")
    parser.add_argument("--export-lorebook", default="", help="Output Markdown Lorebook path")
    args = parser.parse_args()

    if args.init_sample:
        os.makedirs(os.path.dirname(os.path.abspath(args.init_sample)), exist_ok=True)
        with open(args.init_sample, "w", encoding="utf-8") as f:
            json.dump(create_sample_world(), f, indent=2)
        print(f"Created sample world bible: {args.init_sample}")
        if not args.world:
            args.world = args.init_sample

    if args.world:
        with open(args.world, "r", encoding="utf-8") as f:
            data = json.load(f)
        errs = validate_world(data)
        if errs:
            print("VALIDATION ERRORS:")
            for e in errs:
                print(f"  - {e}")
            sys.exit(1)
        print(f"[PASS] World Bible '{data.get('world_name')}' passed all continuity checks!")
        if args.export_lorebook:
            lb = export_lorebook(data)
            os.makedirs(os.path.dirname(os.path.abspath(args.export_lorebook)), exist_ok=True)
            with open(args.export_lorebook, "w", encoding="utf-8") as f:
                f.write(lb)
            print(f"Exported RP Lorebook: {args.export_lorebook} ({len(lb):,} bytes)")


if __name__ == "__main__":
    main()
```
