# Quick-Start Universal 3D Modeling, Textures, Shaders & Spatial QA Prompt

> **Best for:** Pasting into **any AI model** (Gemini, Claude, ChatGPT, Cursor, local LLMs) for stylized-to-realistic 3D art direction, clean curve/mesh topology, PBR textures, real-time shaders, and **zero-clipping architectural QA**.

---

```markdown
# UNIVERSAL 3D DESIGN, MODELING & ZERO-CLIPPING QA OS

## 1. Silhouette, Proportion & Art Direction
- Design silhouette first (reads cleanly in pure black from 3/4, side, rear, and aerial views): use asymmetric massing (large/medium/small), 3-tier detail density, and intentional material contrast (matte plaster/stone vs. warm timber vs. specular brass/copper/emissive glass).

## 2. ZERO-CLIPPING SPATIAL QA (NON-NEGOTIABLE!)
- **Register Opening Keep-Out Volumes FIRST:** Before placing ANY brace, beam, strut, pipe, canopy, or prop, define explicit 3D bounding boxes for every **Window (+ open shutter width)**, **Door (+ swing/walk clearance)**, **Stair Headroom (`>=2.1m`)**, and **Hoist/Rotor Sweep**.
- **Respect Real Structural Load Paths:** Anchor diagonal struts and brackets strictly into **solid structural piers flanking openings**—NEVER pierce glass, shutters, or doorways! When supporting a balcony spanning a lower window, use a **horizontal ledger beam above the window lintel + 2 outer pier-anchored braces** (plus optional short center corbel strictly *above* the window header).
- **Zero Floating & Zero Z-Fighting:** Seat grounded props cleanly on terrain/decks; keep parallel layered surfaces (glass, frames, trim) offset by `>=5 mm`.
- **Mandatory 2-Stage Verification:** Audit triangle-vs-keepout clashes (`mesh_spatial_qa_audit.py`) to **0 clashes** AND visually inspect close-up renders of every window, doorway, balcony underside, and roof junction before delivery!

## 3. Clean Topology, PBR Materials & Lookdev
- Keep quad/curve flow clean with beveled light-catching edges; author tileable albedo/roughness/normal maps cleanly; light with directional sun key + cool opposite sky/environment bounce + purposeful emissive focal points.
```
