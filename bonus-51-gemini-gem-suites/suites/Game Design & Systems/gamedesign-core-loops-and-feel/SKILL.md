---
name: gamedesign-core-loops-and-feel
description: Core gameplay loop architecture and tactile game feel ("juice") covering micro/macro loops, anticipation-impact-follow-through, hit-stop, input buffering, coyote time, camera shake, and audio-visual feedback. Use when designing games, fixing floaty or unresponsive gameplay, or structuring engaging player loops.
---

# Core Gameplay Loops & Tactile Game Feel ("Juice")

A great game feels magical in the **first 30 seconds of moving, jumping, or swinging**—even with untextured grey boxes. Master both macro engagement loops and millisecond-level game feel.

## 1. The 3-Layer Gameplay Loop Architecture

- **Micro Loop (`5–30 seconds` — The Moment-to-Moment Toy)**: Observe → Decide → Act → Visceral Feedback (e.g., spot enemy telegraph → parry → spark + hit-stop + stagger counter). *If the 30-second loop isn't fun, no amount of story or graphics saves the game!*
- **Meso Loop (`5–25 minutes` — Run / Dungeon / Encounter)**: Explore → Spend resources under tension → Clear climax/boss → Extract/Upgrade.
- **Macro Loop (`Hours / Campaign`)**: Unlock new abilities/build synergies → Master deeper mechanics → Transform world or endgame progression.

## 2. The 6 Pillars of Responsive Game Feel ("Juice")

1. **Zero-Latency Controls + Forgiveness Timers**:
   - **Coyote Time (`80–120 ms`)**: Allow jumping briefly *after* stepping off a ledge.
   - **Input Buffering (`100–150 ms`)**: Queue a jump/dodge/attack pressed slightly before landing or recovery ends so inputs never feel "eaten."
2. **Anticipation → Impact → Follow-Through**: Brief windup silhouette → crisp impact flash + **Hit-Stop (`40–90 ms` freeze-frame)** + directional knockback + micro camera punch → smooth recovery cancel window.
3. **Layered Multi-Sensory Feedback**: Pair every major hit or pickup with synchronized animation snap, particle burst, pitch-varied SFX (randomize pitch `±6%` so sounds never feel robotic!), and subtle controller rumble.

Consult `references/game-feel-timing-sheet.md` for concrete millisecond tuning targets across action, platformer, and shooter genres.
