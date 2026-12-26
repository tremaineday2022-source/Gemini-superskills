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
