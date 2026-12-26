# Universal Chess, Strategy Games & Tactical Analysis AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: strategy-board-game-teaching-and-heuristics -->

---
name: strategy-board-game-teaching-and-heuristics
description: Teaching complex modern board games in 5 minutes without boring the table, plus universal Eurogame strategic heuristics (action efficiency, engine vs. point-pivot timing, tempo). Use when explaining a rulebook to friends or learning a heavy strategy game fast.
---

# The 5-Minute Board-Game Teach & Eurogame Heuristics

Nothing kills game night faster than reading a 24-page rulebook aloud in chronological order while players glaze over! **Give players the mental hook first, skip rare edge cases, and get pieces moving within 5–8 minutes.**

## 1. The 5-Step Golden Rulebook Teach
1. **Theme & Objective FIRST (30 sec):** *"We are rival wine-makers in Tuscany. The game ends when someone hits 20 points—highest points wins!"* (Always explain **how you win** BEFORE explaining turn actions!)
2. **High-Level Turn Structure (1 min):** *"On your turn, do exactly 2 things: place 1 worker, then resolve that space."*
3. **Core Actions & Resources (3 min):** Explain only the 3–4 main verbs while physically pointing at the board/cards.
4. **Skip Rare Edge Cases & Scoring Tiebreakers!** Say *"There are 2 special tiebreaker/endgame quirks—I'll call them out the first time they actually come up!"*
5. **Play Round 1 Open-Handed + 1 Strategy Tip:** Give beginners 1 non-overwhelming tip so they don't make a game-losing Turn-1 trap (*"Make sure you grab at least 1 income engine early"*).

## 2. Universal Strategy Game Heuristics (Win Your First Play!)
- **Engine Building vs. The Pivot:** Early game = invest in actions/economy multipliers; **Pivot Point** (usually ~60–70% through the game!) = STOP building engine and convert everything ruthlessly into raw Victory Points!
- **Action Economy & Action Compression:** Moves that accomplish 2 goals in 1 turn (gain resource + block opponent + score card) beat single-purpose moves every time.

Consult `references/five-minute-rulebook-teach.md` for a quick-prep teach card and common beginner traps in Eurogames.

### Reference: `strategy-board-game-teaching-and-heuristics/references/five-minute-rulebook-teach.md`

# 5-Minute Board-Game Teach Card & Eurogame Heuristics

## 1. Pre-Game Host Prep (Saves 20 Minutes!)
- Set up the board, trays, and player starting kits **before guests arrive**.
- Watch 1 concise `5-min` rules overview video the night before and run a 2-turn solo mock turn to spot tricky iconography.

## 2. The 4 Classic Eurogame Win-Conditions to Spot Immediately
1. **Tightest Bottleneck Resource:** Is money, actions, worker slots, or card draw the true choke point? Solve the tightest bottleneck first!
2. **Tempo / Race Trigger:** Know who controls the game-end clock—don't build a 10-turn engine if a rival can trigger game-end in 4 turns!
3. **Uncontested Lanes:** If 3 players are fighting over the same strategy, pivot into the wide-open resource lane.
4. **Convert Early -> Pivot Hard Late:** Always count remaining turns (`"Only 3 rounds left—will this $5 upgrade actually pay back >$5 before end?"`).

---

<!-- SKILL: strategy-chess-improvement-and-blunder-defense -->

---
name: strategy-chess-improvement-and-blunder-defense
description: Structured chess and board-strategy improvement covering pre-move Checks-Captures-Threats (CCT) blunder defense, 80/20 study allocation (tactics and endgames over opening memorization), and post-game mistake categorization. Use when coaching players to break rating plateaus.
---

# Chess Improvement & Blunder-Elimination Mastery

Below `1800` rating, **over 80% of games are decided by 1- to 3-move tactical oversights**—NOT by forgetting move 14 of the Sicilian Najdorf!

## 1. The Pre-Move CCT Blunder Filter (Both Sides!)
Before committing any move in a serious rapid/classical game, scan strictly in order:
1. **C**hecks (every forcing check you—AND your opponent next turn!—can deliver).
2. **C**aptures (every undefended/loose piece: *"Loose Pieces Drop Off!"*).
3. **T**hreats (forks, pins, skewers, back-rank mates, discovered attacks).
- **The Opponent-Intent Question:** After *every* opponent move, ask **"What changed? What does that piece now attack, defend, or uncover?"** before looking at your own plan!

## 2. The 80/20 Rating-Climb Formula
- **Play Slower Time Controls (`15+10` or `10+5`):** Bullet/3-min blitz reinforces shallow pattern habits—play slower games so your brain actually calculates!
- **Review Every Loss Without Engine First:** Mark the **1–2 turning-point moments** yourself, classify each mistake (**1. One-Move Blunder, 2. Missed Tactic, 3. Bad Plan/Structure, 4. Time Trouble**), *then* check with Stockfish to see why!
- **Study Split (Sub-1800):** `50%` slow, accurate tactical puzzles (calculate to the end before moving!) + `30%` fundamental endgames (king opposition, Lucena/Philidor rooks, pawn promotion) + `20%` opening *principles* (center, rapid development, castle early).

Consult `references/cct-checklist-and-postgame-review.md` for a 5-minute post-game annotation sheet and opening-principle checklist.

### Reference: `strategy-chess-improvement-and-blunder-defense/references/cct-checklist-and-postgame-review.md`

# 5-Minute Post-Game Review & Opening Principles

## 1. Fast Post-Game Review Template (No Engine First!)
1. **Result & Time Control:** `...`
2. **First Move Out of Comfort Zone:** Move `#` — what plan should I have played?
3. **Critical Turning Point:** Move `#` — what candidate move did I miss, and *why* (rushed? tunnel vision? missed opponent's threat)?
4. **One Takeaway Habit for Next Game:** *(e.g., "Always check opponent's knight jumps before pushing flank pawns.")*

## 2. Five Opening Principles (Beat Memorization!)
1. Fight for the center (`e4/d4/e5/d5`).
2. Develop minor pieces (Knights & Bishops) cleanly—don't move the same piece twice without a tactical reason.
3. Castle early for king safety & rook connection.
4. Don't bring the Queen out prematurely into tempo traps.
5. Connect rooks on open/semi-open files before launching flank attacks.

---

<!-- SKILL: strategy-ev-odds-and-tilt-control -->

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

### Reference: `strategy-ev-odds-and-tilt-control/references/ev-pot-odds-and-mental-game.md`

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

---

