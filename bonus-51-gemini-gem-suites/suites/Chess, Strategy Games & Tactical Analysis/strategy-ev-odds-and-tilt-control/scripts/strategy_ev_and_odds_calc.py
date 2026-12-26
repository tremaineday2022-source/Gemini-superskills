#!/usr/bin/env python3
"""
strategy_ev_and_odds_calc.py — Zero-dependency EV, Pot-Odds, Elo & Fractional Kelly Calculator.

Deterministically computes:
  1. Expected Value (EV) of a probabilistic play
  2. Pot-Odds ratio & minimum break-even equity % required to call
  3. Elo expected win probability & post-match rating delta
  4. Full and Half-Kelly optimal risk fraction for positive-edge situations
"""

from __future__ import annotations

import argparse
from typing import Dict


def calc_ev(win_prob: float, win_amount: float, lose_amount: float) -> float:
    if not (0.0 <= win_prob <= 1.0) or win_amount < 0 or lose_amount < 0:
        raise ValueError("win_prob must be in [0, 1] and amounts >= 0.")
    return round(win_prob * win_amount - (1.0 - win_prob) * lose_amount, 2)


def calc_pot_odds(pot_before_call: float, call_amount: float) -> Dict[str, float]:
    if pot_before_call < 0 or call_amount <= 0:
        raise ValueError("pot_before_call must be >= 0 and call_amount > 0.")
    final_pot = pot_before_call + call_amount
    req_equity = call_amount / final_pot
    odds_to_one = pot_before_call / call_amount
    return {
        "final_pot": round(final_pot, 2),
        "odds_to_one": round(odds_to_one, 2),
        "required_equity_pct": round(req_equity * 100.0, 2),
    }


def calc_elo(player_elo: float, opp_elo: float, actual_score: float = 1.0, k_factor: float = 20.0) -> Dict[str, float]:
    if not (0.0 <= actual_score <= 1.0) or k_factor <= 0:
        raise ValueError("actual_score must be in [0, 1] and k_factor > 0.")
    expected = 1.0 / (1.0 + 10.0 ** ((opp_elo - player_elo) / 400.0))
    delta = k_factor * (actual_score - expected)
    return {
        "expected_score": round(expected, 4),
        "rating_delta": round(delta, 2),
        "new_elo": round(player_elo + delta, 1),
    }


def calc_kelly(win_prob: float, net_odds_b: float) -> Dict[str, float]:
    if not (0.0 <= win_prob <= 1.0) or net_odds_b <= 0:
        raise ValueError("win_prob must be in [0, 1] and net_odds_b > 0.")
    q = 1.0 - win_prob
    full_k = max(0.0, (net_odds_b * win_prob - q) / net_odds_b)
    return {
        "full_kelly_pct": round(full_k * 100.0, 2),
        "half_kelly_pct": round(full_k * 50.0, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Strategy Game EV, Pot-Odds, Elo & Kelly Calculator")
    parser.add_argument("--pot", type=float, default=100.0, help="Current pot before your call")
    parser.add_argument("--call", type=float, default=50.0, help="Amount to call")
    parser.add_argument("--equity", type=float, default=0.38, help="Estimated win probability (0-1)")
    parser.add_argument("--elo", type=float, default=1500.0)
    parser.add_argument("--opp-elo", type=float, default=1600.0)
    parser.add_argument("--score", type=float, default=1.0, help="Actual game result (1=win, 0.5=draw, 0=loss)")
    parser.add_argument("--k", type=float, default=20.0)
    args = parser.parse_args()

    po = calc_pot_odds(args.pot, args.call)
    ev = calc_ev(args.equity, args.pot, args.call)
    elo = calc_elo(args.elo, args.opp_elo, args.score, args.k)
    kel = calc_kelly(args.equity, args.pot / args.call)

    print(f"[POT ODDS | Call ${args.call:g} into ${args.pot:g}] {po['odds_to_one']}:1 -> Need {po['required_equity_pct']}% equity | EV @ {args.equity*100:.1f}%: ${ev:+,.2f}")
    print(f"[ELO | {args.elo:g} vs {args.opp_elo:g}] Expected: {elo['expected_score']*100:.1f}% | Result {args.score:g} -> Delta {elo['rating_delta']:+.2f} (New: {elo['new_elo']})")
    print(f"[KELLY SIZING] Full Kelly: {kel['full_kelly_pct']}% | Safer Half-Kelly: {kel['half_kelly_pct']}%")


if __name__ == "__main__":
    main()
