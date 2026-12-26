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
