---
name: strategy-ev-odds-and-tilt-control
description: Probabilistic strategy across poker, TCGs, and competitive games covering Expected Value (EV), pot-odds vs. equity math, avoiding "resulting", Elo expectations, and concrete tilt-prevention rules. Use when sharpening decision-tree play under uncertainty.
---

# Expected Value (EV), Odds & Tilt Control

In hidden-information and high-variance games (poker, Magic/TCGs, auto-battlers, competitive esports), **good decisions lose sometimes and bad decisions win sometimes**. Judging a play purely by whether it happened to win ("resulting") ruins long-term skill!

## 1. Probabilistic Decision Thinking

1. **Think in Ranges, Not Single Hands/Moves:** Never say *"He definitely has Ace-King."* Estimate the **range of holdings/lines** consistent with their prior actions and pick the line with highest **Expected Value (EV)** against that *entire* range!
2. **Pot Odds vs. Required Equity:** Calling a bet `$B` into an existing pot `$P` is mathematically profitable whenever your win probability exceeds **`B / (P + 2*B)`** (or simplified `Call / (Final Pot)`!).
3. **Variance & Bankroll Discipline:** Even a huge edge loses 5–10 times in a row! Use **conservative fractional Kelly / strict bankroll limits** so normal variance never forces scared play or bust-outs.
4. **Hard Tilt Stop-Loss Rule:** Tilt destroys weeks of progress in 45 minutes. Enforce a **pre-committed stop-loss** (`e.g., 3 consecutive losses OR feeling heart-rate/anger spike -> mandatory 30-minute break, zero "win it back" rematches!`).

## 2. Deterministic EV, Pot-Odds, Elo & Kelly Calculator
Run `scripts/strategy_ev_and_odds_calc.py` (pure Python 3) to compute exact EV, break-even pot-odds equity, Elo win probability & rating delta, and safe Fractional Kelly sizing!

Consult `references/ev-pot-odds-and-mental-game.md` for quick poker/TCG equity shortcuts and a mental-game reset checklist.
