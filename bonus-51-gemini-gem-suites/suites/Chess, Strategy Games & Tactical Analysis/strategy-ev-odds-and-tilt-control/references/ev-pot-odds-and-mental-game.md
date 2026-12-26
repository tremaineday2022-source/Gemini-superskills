# Quick Odds Shortcuts & Anti-Tilt Protocol

## 1. Classic Poker "Rule of 4 and 2" (Fast Equity Approximation)
- Count your clean winning "outs" (cards left in deck that make your winning hand):
  - **On the Flop (2 cards to come):** `Outs x 4` ≈ `%` chance to hit by River.
  - **On the Turn (1 card to come):** `Outs x 2` ≈ `%` chance to hit on River.
- *Example:* Flush draw (`9 outs`) on Turn ≈ `18%` equity -> only call if pot odds require `<= 18%` (or strong implied odds).

## 2. Three-Step Tilt Circuit Breaker
1. **Catch Early Body Tell:** Clicking faster, skipping checks, muttering about "lucky opponents."
2. **Invoke Hard Stop:** Close the client/table immediately after the current game (`3-loss stop-loss`).
3. **Shift to Process:** Review ONE tough hand/position calmly tomorrow—never analyze while angry!
