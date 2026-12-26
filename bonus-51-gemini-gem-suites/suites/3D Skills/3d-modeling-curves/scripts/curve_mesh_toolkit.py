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
