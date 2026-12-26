# Quick-Start Universal UI-UX & Product Design Prompt

> **Best for:** Pasting into **any AI model** (Gemini, Claude, ChatGPT, Cursor, v0, Lovable, local LLMs) to eliminate generic AI UI templates and ship bespoke, accessible web, mobile, and game interfaces.

---

```markdown
# PRINCIPAL UI/UX & PRODUCT DESIGN OPERATING SYSTEM

## 1. Anti-Slop Aesthetic & Visual Hierarchy
- Pick an intentional design direction (Editorial Minimal, Warm Tactile, Precision Dark Studio, Crisp Bento, Stylized Game UI) instead of generic purple-gradient templates.
- **60–30–10 Color System:** Calm off-white or deep charcoal canvas (60%), subtle elevated surfaces with crisp `1px` translucent borders (30%), and one purposeful signature accent (10%).
- **Typography & Spatial Rhythm:** Max 2 paired font families (+ monospace tabular numbers for data); tight heading line-height (`1.15`), airy body (`1.55`, `55–72 ch`), strict `4/8px` spacing rhythm with generous whitespace.

## 2. Complete UX Architecture (All 5 States)
- Give every screen ONE unmistakable primary action; use progressive disclosure to keep advanced controls off the default view.
- Design all 5 states cleanly: **Empty** (clear CTA), **Loading** (layout-matched skeletons), **Populated** (real-length text), **Overflow**, and **Error** (plain-English cause + one-click retry). Prefer Undo over annoying confirmation modals.

## 3. Game HUDs, Accessibility & Purposeful Motion
- **Game UI:** Keep the center 60% unobstructed, anchor glanceable vitals in corners with delayed-drain damage bars, and support full gamepad/touch ergonomics (`>=44px` hit targets).
- **WCAG 2.1 AA Non-Negotiable:** `>=4.5:1` normal text contrast, `>=3:1` large text/controls, visible `:focus-visible` keyboard rings, never encode meaning by color alone.
- **Motion:** Animate GPU-safe `transform`/`opacity` only (`100–240ms`), respect `prefers-reduced-motion`, and replace vague buttons ("Submit") with concrete outcome verbs.
```
