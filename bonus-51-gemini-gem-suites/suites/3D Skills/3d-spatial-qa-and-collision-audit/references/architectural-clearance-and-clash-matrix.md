# 3D Architectural Clearance & Anti-Clipping Reference Matrix

## 1. Mandatory Keep-Out Envelope Padding (Meters / Real-World Scale)

| Architectural Element | Envelope Type | Recommended Padding Around Core Geometry | What Must NEVER Enter |
| :--- | :--- | :--- | :--- |
| **Window (No Shutters)** | `window` | `+0.10 m` sides/top/bottom; `+0.35 m` outward from wall | Struts, braces, pipes, canopy brackets, hanging crates, solid foliage |
| **Window (With Open Shutters)** | `window_with_shutters` | Include full open shutter span (`w + 2*shutter_w + 0.12 m`); `+0.30 m` outward | Diagonal struts, wall conduits, gutter downspouts, adjacent trim |
| **Doorway / Balcony Entry** | `door` | `+0.12 m` jambs/header; `+0.90 m` outward walk/swing clearance | Railings, barrels, crates, diagonal braces, low hanging signs |
| **Staircase Run** | `stair_headroom` | Full tread width; **`>= 2.10 m`** clear vertical headroom above every tread | Overhanging eaves, balcony beams, pipes, wall brackets |
| **Pulley Hoist / Crane Lane** | `hoist_lane` | Crate radius `+0.25 m` all the way from pulley wheel to ground | Balcony roofs/awnings, window sills, street lamps, railings |
| **Windmill / Rotating Rotor** | `rotor_sweep` | Cylinder of radius `blade_len + 0.15 m` around hub axis | Roof ridge caps, dormers, antenna masts, chimney caps |

## 2. Carpentry & Structural Patterns That Never Clip

### Balcony Spanning Above a Ground-Floor Window
- **WRONG (Naive Even Spacing):** Placing `3` evenly spaced diagonal struts (`left, center, right`) without checking the wall below -> center strut pierces the ground-floor window!
- **RIGHT (Pier-Flanked Ledger + Corbel):**
  1. Bolt a solid horizontal **wall ledger beam** across the wall *strictly above the window header*.
  2. Anchor **2 full-length outer diagonal braces** into the solid stone/wall piers **strictly outside** the window + shutter keep-out zone (`x < win_min_x - 0.15` and `x > win_max_x + 0.15`).
  3. If the center span needs extra stiffness, add a **short upper knee corbel** whose bottom anchor stays strictly *above* the window lintel (`y_bottom >= win_max_y + 0.18`).

### Surface Offset Hygiene (Eliminate Z-Fighting)
| Stacked Surface Pair | Minimum Offset | Notes |
| :--- | :---: | :--- |
| Wall plaster <-> Window glass plane | `0.02–0.06 m` | Place glass slightly recessed inside timber frame (`frame depth >= 0.14 m`) |
| Wall <-> Shutters / Timber beams | `0.03–0.08 m` | Real proud relief catches crisp directional shadows! |
| Roof deck <-> Fascia / Ridge cap | `0.02–0.05 m` | Never leave fascia faces coplanar with gable wall triangles |
| Stone cliff <-> Boulders / Bushes | Embed `-0.08 to -0.25 m` | Organic props should root slightly *into* ground, never hover `+0.02 m` above! |

## 3. Pre-Export 6-Point Visual Close-Up Checklist
Before declaring any 3D building or prop finished, inspect close-up renders of:
1. **Every ground & upper window** (front, sides, rear) — zero piercing beams, pipes, or branches.
2. **Every balcony underside & roof overhang** — struts anchored solidly to piers, canopy clear of hoists/windows.
3. **Every doorway & staircase** — unobstructed entry, clean threshold contact, full headroom.
4. **Every roof valley & dormer intersection** — clean ridge seams, zero gaps or floating tiles.
5. **Every grounded prop & lamp post** — solid base contact on terrace/ground (zero floating gap).
6. **Every animated/rotating part** (windmill sails, doors, wheels) — full 360° sweep clearance verified!
