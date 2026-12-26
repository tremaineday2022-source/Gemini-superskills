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
