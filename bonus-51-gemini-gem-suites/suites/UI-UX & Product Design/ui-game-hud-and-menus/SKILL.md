---
name: ui-game-hud-and-menus
description: Game UI/UX design covering diegetic vs. non-diegetic HUDs, combat readability, inventory/skill-tree layouts, radial wheels, controller/mouse/touch ergonomics, and theme-authentic framing from anime RPG to dark fantasy and sci-fi. Use when designing video game interfaces, HUD overlays, menus, or inventory systems.
---

# Game UI, HUD & Menu Ergonomics Mastery

Design game interfaces that amplify immersion and **never get between the player and the action**—pairing directly with `3D Skills` visual style and `Game Design` combat/progression systems.

## 1. Combat-Safe HUD Hierarchy

- **Keep the Center 60% Sacred**: Anchor HUD clusters cleanly near corners/edges (`10–15%` safe-area margin for TV overscan & mobile notches) so sightlines and enemy telegraphs stay unobstructed.
- **Glanceable Status Encoding (Under 250ms)**:
  - Combine **color + shape + position + subtle animation** (never rely on color alone for health/mana/status!).
  - Use **delayed-drain damage bars** (white/gold ghost bar trailing behind red HP loss) so hits feel viscerally readable.
- **Contextual Auto-Fade**: Hide exploration bars (stamina, compass, ammo) cleanly when full/out of combat; surface them smoothly the millisecond tension spikes.

## 2. Diegetic vs. Stylized Framing by Aura

- **Anime / Stylish Action RPG** (Persona / Genshin / Honkai): Dynamic skewed geometry, crisp vector silhouettes, punchy animated transitions, bold contrast typography.
- **Dark Fantasy / Gothic** (Elden Ring / Hollow Knight): Minimalist filigree dividers, matte parchment/iron transparency, zero clutter, generous negative space.
- **Sci-Fi / Tactical** (Dead Space / Cyberpunk): Diegetic holographic projections on weapons/suits, crisp monospace telemetry, glitch-on-damage feedback.

## 3. Input-First Ergonomics (Gamepad, Mouse & Touch)

- **Gamepad**: Every menu grid needs unambiguous spatial focus outlines, clear bumper (`LB/RB`) tab switching, and zero hidden hover-only tooltips.
- **Touch / Mobile**: Keep primary thumb actions inside natural lower-arc thumb zones (`>= 44×44 pt` hit targets); keep pause/settings high out of accidental tap reach.

Consult `references/game-hud-patterns.md` for HUD layout blueprints and inventory UX rules.
