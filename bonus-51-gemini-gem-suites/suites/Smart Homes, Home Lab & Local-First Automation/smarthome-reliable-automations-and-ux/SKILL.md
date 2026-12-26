---
name: smarthome-reliable-automations-and-ux
description: Designing rock-solid, household-friendly smart-home automations using the Wall-Switch Fallback Rule, presence/mmWave debounce cooldowns, and manual-override respect. Use when building Home Assistant or Apple/Google automations that never annoy family or guests.
---

# Household-Friendly Smart-Home Automations & UX

The fastest way to make family and guests hate your smart home is turning basic light switches into fragile puzzles or plunging someone into darkness while they're sitting still reading!

## 1. The 5 Laws of Invisible, Beloved Automations

1. **The Wall-Switch Fallback Rule (Non-Negotiable!):** Every primary room light MUST work instantly via a physical wall switch **even if Home Assistant, Wi-Fi, or the router is completely powered off!** Prefer **hardwired smart switches/dimmers (Lutron Caseta, Inovelli, Zooz, Shelly relays)** over smart bulbs stuck behind dumb toggle switches!
2. **PIR Motion vs. mmWave Presence (Never Turn Off Lights on Still People!):**
   - Cheap PIR motion sensors only see *movement* -> pair with generous cooldown timers (`5–15 min` in living areas, `1–2 min` in hallways/closets) OR use **mmWave presence sensors** for offices/bathrooms so sitting still keeps lights on!
3. **Respect Manual Overrides & Sleep Modes:** If someone manually turns off a bedroom lamp or activates **"Guest Mode" / "Sleep Mode"**, suppress automatic motion triggers cleanly—never fight a human!
4. **Automate High-Value Boring Safety First:** Water-leak sensors under sinks/water heaters (instant phone alert + optional auto shutoff valve!), garage-door left-open alerts after 10 PM, and sunset porch lights deliver 10x more real value than gimmicky RGB party scenes.
5. **Write Clean State-Machine Automations:** Define explicit **`Trigger` -> `Conditions (Time/Sun/Mode)` -> `Action` -> `Debounce/Cooldown`**, and name entities consistently (`light.kitchen_island`, `binary_sensor.bath_leak`).

Consult `references/wall-switch-fallback-and-automation-patterns.md` for battle-tested automation blueprints and naming conventions.
