# Universal UI-UX & Product Design Mastery Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: ui-accessibility-and-motion -->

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

### Reference: `ui-accessibility-and-motion/references/wcag-and-motion-curves.md`

# WCAG Accessibility & Motion Easing Reference

## 1. Production CSS Motion Curves
- **Standard Deceleration (Entrances)**: `cubic-bezier(0.16, 1, 0.3, 1)` — crisp initial snap, silky landing.
- **Quick Exit (Dismissals)**: `cubic-bezier(0.4, 0, 1, 1)` — leaves the screen promptly.
- **Tactile Press**: `transform: scale(0.97)` on `:active` (`100ms`).

## 2. Semantic HTML & ARIA Quick Rules
- Prefer native `<button>`, `<a href>`, `<input>`, `<dialog>`, and `<label for>` before reaching for custom `role="..."`.
- Use `aria-live="polite"` for toast notifications and `aria-expanded` + `aria-controls` on dropdowns/accordions.
- Trap focus cleanly inside open modals and restore focus to the trigger button on close.

---

<!-- SKILL: ui-game-hud-and-menus -->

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

### Reference: `ui-game-hud-and-menus/references/game-hud-patterns.md`

# Game HUD & Inventory UX Patterns Reference

## 1. Standard Screen-Corner HUD Allocation
- **Top-Left**: Player vitals (HP, Stamina/Mana, active status icons).
- **Top-Right**: Minimap / Compass / Active Objective (auto-collapsible).
- **Bottom-Left**: Quick-slot consumables / Weapon wheel / Stance indicator.
- **Bottom-Right**: Ammo / Skill cooldowns / Contextual interaction prompt.
- **Top-Center / Bottom-Center**: Boss health bar & telegraph banners (only during encounters).

## 2. Inventory & Skill-Tree Sanity Rules
- Always provide **Sort**, **Filter by Category**, and **Direct Equipped-vs-Candidate Stat Delta** (`+12 ATK` green / `-4 DEF` red) side by side.
- Support quick-compare and 1-button "Mark as Junk / Favorite Lock" so players never accidentally dismantle hero gear.

---

<!-- SKILL: ui-visual-systems-and-craft -->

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

### Reference: `ui-visual-systems-and-craft/references/design-token-and-typography-guide.md`

# Design Tokens, Typography & Dark-Mode Elevation Reference

## 1. Curated High-Craft Font Pairings
- **Modern Editorial / Studio**: `Instrument Serif` or `Fraunces` (Display) + `Inter` or `Plus Jakarta Sans` (UI Body)
- **Precision Technical / Dev Tool**: `Space Grotesk` or `Geist` (Headings) + `Inter` (Body) + `JetBrains Mono` (Code/Data)
- **Warm Creative / Consumer App**: `Outfit` or `Bricolage Grotesque` (Headings) + `DM Sans` (Body)

## 2. Dark Mode Elevation Without Muddy Shadows
In dark UIs, drop shadows disappear—communicate elevation by **stepping surface luminance slightly lighter** + crisp `1px` translucent borders:
- Level 0 Canvas: `#0D0F14`
- Level 1 Card: `#141821` + `1px solid rgba(255,255,255,0.08)`
- Level 2 Popover / Modal: `#1C2230` + `1px solid rgba(255,255,255,0.14)`
- Primary Text: `#F2F4F8` (avoid stark `#FFFFFF` halation) | Secondary Text: `#9AA4B2`

---

<!-- SKILL: ux-architecture-and-flows -->

---
name: ux-architecture-and-flows
description: User experience architecture, information hierarchy, frictionless onboarding, user flow mapping, progressive disclosure, and designing complete empty, loading, error, and edge states for web apps, mobile apps, and dashboards. Use when planning app screens, reducing user confusion, or auditing product UX flows.
---

# UX Architecture, User Flows & State Completeness

Design intuitive digital products where users instantly know **where they are, what matters most, and what happens next**—with zero dead ends or guesswork.

## 1. The 5 UX Laws That Eliminate Clutter

1. **One Primary Job Per Screen**: Every screen owns ONE unmistakable focal action; secondary actions recede visually (ghost/text buttons, overflow menus).
2. **Progressive Disclosure**: Show the essential `20%` of controls upfront and reveal advanced settings cleanly on demand (accordions, drawers, tabs)—never dump a 40-field cockpit on first load!
3. **Design All 5 UI States (Never Just the Happy Path)**:
   - *Empty State* (clear value pitch + single primary CTA to create the first item)
   - *Loading State* (layout-matched skeletons preventing layout jump—not giant blocking spinners)
   - *Populated / Ideal State* (real-length text, long names, varying image aspect ratios)
   - *Partial / Overflow State* (graceful truncation, pagination, search/filter feedback)
   - *Error & Recovery State* (plain-English cause + one-click retry/undo—never raw stack traces or dead alerts)
4. **Undo Beats Confirmation Modals**: Prefer instant action + subtle Undo toast over annoying *"Are you sure?"* dialogs; reserve explicit confirmation strictly for irreversible destructive actions (account/database deletion).
5. **Respect Mental Models & Affordances**: Buttons look pressable; inputs look editable; active tabs look unmistakably selected; destructive actions sit away from primary submit buttons.

Consult `references/ux-flow-and-state-matrix.md` for screen-state templates and onboarding checklists.

### Reference: `ux-architecture-and-flows/references/ux-flow-and-state-matrix.md`

# UX Flow & State Completeness Reference

## 1. 5-State Screen Audit Matrix

| State | Amateur Trap | Pro UX Pattern |
| :--- | :--- | :--- |
| **Empty** | Blank white void or raw `"No data"` | Crisp illustration/icon + 1-line explanation + direct primary action button |
| **Loading** | Full-screen spinner hiding everything | Layout-matched shimmer skeletons preserving header & navigation |
| **Error** | `"Error 500: Internal failure"` | Plain-English reason + preserved user input + `"Retry"` / `"Check connection"` action |
| **Overflow** | Text breaks cards or clips silently | `line-clamp` + tooltip/expand + search/filter chips |
| **Success** | Ambiguous silence after click | Immediate optimistic feedback + unobtrusive toast or state transition |

## 2. First-30-Seconds Onboarding Rule
- Show real value *before* forcing a 10-step signup wall whenever possible.
- Pre-populate sample data or 1-click starter templates so users experience the "Aha!" moment within 30 seconds.

---

<!-- SKILL: ux-design-critique-and-conversion -->

---
name: ux-design-critique-and-conversion
description: Objective UX/UI design critique, visual hierarchy scoring, clear interface microcopy, CTA/conversion clarity, and actionable wireframe-to-production polish reviews. Use when reviewing screenshots, landing pages, app layouts, or improving product clarity and conversion.
---

# UX Design Critique, Microcopy & Conversion Craft

Evaluate any website, app screen, dashboard, or game menu like a Principal Product Designer—delivering surgical, prioritized fixes instead of vague *"make it cleaner"* comments.

## 1. The 5-Second Squint & Hierarchy Audit

Look at any layout and answer 4 blunt questions:
1. **5-Second Clarity**: Does a first-time visitor immediately understand what this is, who it's for, and what to click first?
2. **Squint Test**: When squinting, do `1` clear hero focal point, `2` clean supporting blocks, and `3` calm whitespace zones emerge—or is everything screaming at identical weight?
3. **Action-Copy Precision**: Replace vague button labels (`"Submit"`, `"Learn More"`, `"OK"`) with concrete outcome verbs (`"Download 3D Bundle"`, `"Create Campaign"`, `"Delete Project"`).
4. **Trust & Friction Check**: Are pricing/limits transparent, social proof authentic (never fake stock testimonials), and forms stripped to only essential fields?

## 2. Structured Critique Output Format

Always sort UI/UX feedback strictly by user impact:
- **P0 (Blocker)**: Broken contrast, unreadable mobile overflow, ambiguous primary CTA, dead-end error state.
- **P1 (High-Leverage Polish)**: Weak visual hierarchy, cramped spacing, inconsistent borders/radii, vague button copy.
- **P2 (Delight)**: Micro-interaction timing, tabular numbers, keyboard shortcuts, empty-state personality.

Consult `references/ux-critique-scorecard.md` for the 10-point heuristic scoring rubric.

### Reference: `ux-design-critique-and-conversion/references/ux-critique-scorecard.md`

# UX Heuristic Critique Scorecard Reference

Score any screen `1–5` across 6 fast axes before polishing:
1. **Immediate Comprehension** (5-second clarity of purpose & next step)
2. **Visual Hierarchy & Whitespace** (clear primary/secondary/tertiary separation)
3. **Typography & Scannability** (legible sizes, line-length `55–72 ch`, crisp headings)
4. **State & Error Resilience** (empty, loading, error, overflow handled gracefully)
5. **Accessibility & Contrast** (`>= 4.5:1` text, keyboard focus, `44px` hit targets)
6. **Microcopy & Trust** (specific outcome-driven CTA verbs, honest messaging)

---

