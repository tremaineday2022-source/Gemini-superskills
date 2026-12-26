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
