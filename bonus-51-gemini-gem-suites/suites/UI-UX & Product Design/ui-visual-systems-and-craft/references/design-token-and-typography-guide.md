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
