# Roleplay Memory Templates & Continuity Protocols

Copy and paste the template that fits your campaign's complexity. Keep ledgers compact—shorter structured blocks yield stronger recall and faster responses on every AI model.

## 1. Compact Live State Ledger Templates (Tier 1)

### A. Ultra-Light Mode (Casual / Slice-of-Life / Fast Chats — ~45 tokens)
```text
[STATE | Day 3, Tue 19:40 | Rainy Dusk | Harbor Diner, Corner Booth]
Present: {{user}} (seated across, wet coat on hook) | Mara (holding coffee mug, guarded)
Active: Mara knows about the missing ledger; hasn't mentioned her brother yet.
```

### B. Full Campaign RPG Mode (~90–120 tokens)
```text
[SCENE STATE]
Time: Day 14, Late Afternoon (Storm approaching) | Loc: Sunken Belltower, 2nd Floor (stairs blocked below)
Space: {{user}} by north window (bow drawn); Kael kneeling beside iron chest (bleeding left shoulder); Door barred.
Gear/Cond: {{user}} (2 arrows left, damp cloak, steady) | Kael (dagger in right hand, wound wrapped hastily)
Threads: Footsteps ascending exterior ivy | Iron chest locked (requires brass sigil key)
```

## 2. Episodic Scene Card Schema (Tier 2)

Create one card at the end of every major scene (or every 15–20 turns):
```markdown
### Episode [##]: [Short Memorable Title]
- **When / Where**: Day 14, Noon — Redbridge Market
- **Cast**: {{user}}, Kael, Broker Vess (witness: street urchin Pip)
- **Outcome & Subtext**: {{user}} traded the silver compass for safe passage papers, but Vess noticed Kael's guild scar and silently doubled the price. Kael resents owing {{user}} and suspects Vess already tipped off the harbor watch.
- **State Changes**: -1 Silver Compass, +Forged Papers, Kael Trust +1 / Pride Bruised, Harbor Watch Alert = High.
- **Keywords**: Redbridge, Vess, silver compass, forged papers, guild scar, Pip, harbor watch
```

## 3. Living Lorebook Entry Schema (Tier 3 — Public vs. Secret Split)

```markdown
### Character: Kael Voss
- **[PUBLIC]**: Lean ex-courier in a patched oilskin coat; dry humor; favors left-side exits; never sleeps with his back to a door.
- **[VOICE]**: Clipped sentences, maritime slang, deflects personal questions with dry sarcasm.
- **[BOUNDARIES]**: Refuses charity outright; will abandon a partner who endangers his sister.
- **[PRIVATE — KNOWN ONLY TO: Kael]**: Stole the brass sigil key from his former captain three winters ago and fears Vess recognized him.
- **[RELATIONSHIP TO {{user}}]**: Wary ally (6/10) — respects competence, still testing loyalty.
```

## 4. Universal OOC Memory Commands (Works on Any AI)

Drop any of these bracketed commands into chat whenever needed:
- `[OOC: STATE]` — Output or refresh the compact Tier 1 State Ledger without advancing the scene.
- `[OOC: EPISODE]` — Compress the last scene into a Tier 2 Episodic Scene Card.
- `[OOC: LORE UPDATE]` — Update Tier 3 character relationships, injuries, inventory, and secrets.
- `[OOC: SAVE]` — Generate a complete **Cross-Model Campaign Resume Packet** to start a fresh chat or switch AI models with zero memory loss.
- `[OOC: AUDIT]` — Check the last 3 turns for continuity errors (positions, items, NPC omniscience) and fix any drift.
- `[OOC: RETCON: <correction>]` — Cleanly adjust a specific fact in memory and replay from the last beat.
