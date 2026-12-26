---
name: ui-visual-systems-and-craft
description: Bespoke visual UI design systems eliminating generic AI template slop across web and mobile apps. Covers intentional typography pairing, 4/8px spacing rhythm, surface elevation, dark/light color calibration, token architectures, and responsive grid polish. Use when styling interfaces, creating design systems, or upgrading bland layouts into distinctive, high-craft UI.
---

# Visual UI Systems & Anti-Slop Aesthetic Craft

Kill generic "AI Tailwind purple-gradient boilerplate" forever. Build unmistakable, tactile, studio-grade interfaces grounded in disciplined visual hierarchy, typography, and color math.

## 1. Breaking Out of Generic AI UI Slop

- **Pick an Intentional Aesthetic Direction First**: Match the product's soul (*Swiss Editorial Minimal*, *Warm Tactile Craft*, *Precision Dark Studio*, *Crisp Bento Utility*, *Atmospheric Neo-Brutalist*, *Playful Stylized*) instead of defaulting to generic indigo gradients on flat `#0F172A` boxes.
- **Strict 60–30–10 Color Architecture**:
  - `60%` Calm Surface Canvas (warm off-white `#FAF9F6` or deep charcoal `#0E1116`—avoid harsh `#000000` / `#FFFFFF` glare).
  - `30%` Elevated Surface & Hairline Borders (`1 px` subtle alpha borders create crisper hierarchy than heavy blurry drop shadows!).
  - `10%` Single Signature Accent reserved exclusively for primary actions, active focus, and key data highlights.
- **Typography Does 70% of the Visual Work**:
  - Pair at most **2 font families** (expressive Display/Heading + ultra-legible Body UI, plus clean Monospace for numbers/code with `font-variant-numeric: tabular-nums`).
  - Use clear size + weight + color hierarchy: tight line-height (`1.1–1.25`) & subtle negative tracking (`-0.02em`) for large headings; airy `1.5–1.6` line-height and `55–72 ch` max measure for readable body copy.
- **Spatial Rhythm (`4 px / 8 px` Scale)**:
  - Group related items tightly (`4–8 px`), separate sibling elements cleanly (`12–16 px`), and give distinct sections generous breathing room (`32–64 px`). Whitespace IS structure!

## 2. Deterministic Token & Contrast Verification

Use `scripts/design_token_auditor.py` (pure Python 3) to compute exact WCAG 2.1 contrast ratios across your light/dark palette tokens and export production CSS custom properties, Tailwind config, and JSON tokens automatically!

Consult `references/design-token-and-typography-guide.md` for curated font pairings, spacing scales, and dark-mode elevation rules.
