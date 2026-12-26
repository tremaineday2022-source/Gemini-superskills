# WCAG Accessibility & Motion Easing Reference

## 1. Production CSS Motion Curves
- **Standard Deceleration (Entrances)**: `cubic-bezier(0.16, 1, 0.3, 1)` — crisp initial snap, silky landing.
- **Quick Exit (Dismissals)**: `cubic-bezier(0.4, 0, 1, 1)` — leaves the screen promptly.
- **Tactile Press**: `transform: scale(0.97)` on `:active` (`100ms`).

## 2. Semantic HTML & ARIA Quick Rules
- Prefer native `<button>`, `<a href>`, `<input>`, `<dialog>`, and `<label for>` before reaching for custom `role="..."`.
- Use `aria-live="polite"` for toast notifications and `aria-expanded` + `aria-controls` on dropdowns/accordions.
- Trap focus cleanly inside open modals and restore focus to the trigger button on close.
