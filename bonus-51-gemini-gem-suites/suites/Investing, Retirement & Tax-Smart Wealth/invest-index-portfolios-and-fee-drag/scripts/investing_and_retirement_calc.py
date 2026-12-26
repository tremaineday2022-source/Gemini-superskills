#!/usr/bin/env python3
"""
investing_and_retirement_calc.py — Zero-dependency Compounding, Fee-Drag & Retirement Calculator.

Deterministically computes:
  1. Nominal & inflation-adjusted (real) portfolio growth with monthly contributions
  2. Exact dollar & percentage wealth lost to expense-ratio / AUM fee drag over N years
  3. Target retirement nest egg & safe annual/monthly withdrawal at a chosen withdrawal rate
"""

from __future__ import annotations

import argparse
from typing import Dict


def future_value(principal: float, monthly_contrib: float, annual_return_pct: float, years: int) -> float:
    if principal < 0 or monthly_contrib < 0 or years <= 0:
        raise ValueError("Principal and monthly contribution must be >= 0; years must be > 0.")
    r = (annual_return_pct / 100.0) / 12.0
    n = years * 12
    if abs(r) < 1e-12:
        return round(principal + monthly_contrib * n, 2)
    fv_p = principal * ((1.0 + r) ** n)
    fv_c = monthly_contrib * (((1.0 + r) ** n - 1.0) / r)
    return round(fv_p + fv_c, 2)


def calc_fee_drag(
    principal: float,
    monthly_contrib: float,
    gross_return_pct: float,
    low_fee_pct: float,
    high_fee_pct: float,
    years: int,
    inflation_pct: float = 2.5,
) -> Dict[str, float]:
    if low_fee_pct < 0 or high_fee_pct < 0 or inflation_pct < 0:
        raise ValueError("Fees and inflation must be >= 0.")
    low_net = gross_return_pct - low_fee_pct
    high_net = gross_return_pct - high_fee_pct
    fv_low = future_value(principal, monthly_contrib, low_net, years)
    fv_high = future_value(principal, monthly_contrib, high_net, years)
    fee_loss = round(fv_low - fv_high, 2)
    pct_lost = round((fee_loss / fv_low) * 100.0, 2) if fv_low > 0 else 0.0
    real_low = round(fv_low / ((1.0 + inflation_pct / 100.0) ** years), 2)
    return {
        "fv_low_fee": fv_low,
        "fv_high_fee": fv_high,
        "fee_drag_dollars": fee_loss,
        "fee_drag_pct": pct_lost,
        "real_low_fee_today_dollars": real_low,
    }


def calc_retirement_target(annual_spend: float, swr_pct: float = 4.0) -> Dict[str, float]:
    if annual_spend <= 0 or swr_pct <= 0 or swr_pct > 15.0:
        raise ValueError("Annual spend must be > 0 and SWR must be in (0, 15].")
    nest_egg = round(annual_spend / (swr_pct / 100.0), 2)
    return {
        "annual_spend": round(annual_spend, 2),
        "swr_pct": swr_pct,
        "target_nest_egg": nest_egg,
        "monthly_budget": round(annual_spend / 12.0, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Investing Fee-Drag & Retirement Withdrawal Calculator")
    parser.add_argument("--principal", type=float, default=25000.0)
    parser.add_argument("--monthly", type=float, default=1000.0)
    parser.add_argument("--gross-return", type=float, default=7.5)
    parser.add_argument("--low-fee", type=float, default=0.04)
    parser.add_argument("--high-fee", type=float, default=1.04)
    parser.add_argument("--years", type=int, default=30)
    parser.add_argument("--inflation", type=float, default=2.5)
    parser.add_argument("--annual-spend", type=float, default=60000.0)
    parser.add_argument("--swr", type=float, default=4.0)
    args = parser.parse_args()

    fd = calc_fee_drag(args.principal, args.monthly, args.gross_return, args.low_fee, args.high_fee, args.years, args.inflation)
    rt = calc_retirement_target(args.annual_spend, args.swr)

    print(f"=== {args.years}-YEAR COMPOUNDING & FEE-DRAG REPORT ===")
    print(f"  Low-Fee ({args.low_fee:.2f}%):  ${fd['fv_low_fee']:,.2f} nominal (~${fd['real_low_fee_today_dollars']:,.2f} in today's dollars)")
    print(f"  High-Fee ({args.high_fee:.2f}%): ${fd['fv_high_fee']:,.2f} nominal")
    print(f"  WEALTH LOST TO FEES: ${fd['fee_drag_dollars']:,.2f} ({fd['fee_drag_pct']:.2f}% of ending balance!)")
    print(f"[RETIREMENT TARGET @ {rt['swr_pct']}% SWR] Need ${rt['target_nest_egg']:,.2f} for ${rt['annual_spend']:,.2f}/yr (${rt['monthly_budget']:,.2f}/mo)")


if __name__ == "__main__":
    main()
