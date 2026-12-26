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
