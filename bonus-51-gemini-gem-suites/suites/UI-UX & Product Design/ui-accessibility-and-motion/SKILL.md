---
name: ui-accessibility-and-motion
description: WCAG 2.1 AA/AAA accessibility engineering and purposeful UI motion design covering contrast ratios, keyboard/screen-reader navigation, touch targets, colorblind-safe palettes, spring/easing micro-interactions, and prefers-reduced-motion compliance. Use when polishing UI quality, accessibility, or animation feel.
---

# Accessibility (WCAG) & Purposeful UI Motion

Great design works effortlessly for **every** human and feels responsive, fluid, and physically grounded—never sluggish, jarring, or inaccessible.

## 1. Non-Negotiable WCAG 2.1 AA Baseline

- **Contrast Ratios** (verify deterministically with `design_token_auditor.py` in `ui-visual-systems-and-craft`):
  - Normal text (`<18pt`): **`>= 4.5 : 1`** (AAA target `7.0 : 1`).
  - Large text (`>=18pt` or `14pt bold`) & UI controls/icons/focus borders: **`>= 3.0 : 1`**.
- **Colorblind-Safe Encoding**: Never convey meaning by color alone—pair red/green status indicators with distinct icons, labels, or patterns.
- **Keyboard & Focus Sovereignty**: Every interactive control reachable via `Tab`/`Shift+Tab`, operable via `Enter`/`Space`, dismissible via `Esc`, with unmistakable `:focus-visible` outlines (`>= 2px` offset ring).
- **Hit Targets**: Minimum `44×44 px` touch target (even if the visual icon is `20×20 px`, pad the interactive hit box!).

## 2. Purposeful Micro-Interactions & Motion Physics

Motion should **explain spatial causality**, never waste user time:
- **Speed Budgets**:
  - Micro-feedback (hover/press/toggle): `100–150 ms`
  - Standard panels / dropdowns / tooltips: `180–240 ms`
  - Full-screen / modal entrances: `250–320 ms` (exits `20–30%` faster than entrances!)
- **GPU-Safe Properties Only**: Animate `transform` and `opacity` (never `width`, `height`, `top`, `left` which trigger costly layout reflows!).
- **Respect `prefers-reduced-motion: reduce`**: Swap sliding/bouncing transitions for crisp instant opacity fades when users prefer reduced motion.

Consult `references/wcag-and-motion-curves.md` for easing curves and semantic ARIA checklists.
