#!/usr/bin/env python3
"""
finance_planner_calc.py — Zero-dependency Deterministic Personal Finance Calculator.

Eliminates LLM mental-math errors for everyday financial literacy:
  1. Debt Payoff Comparator: Avalanche (highest APR) vs. Snowball (smallest balance)
  2. Fixed Loan Amortization Summary (monthly payment, total interest, payoff check)
  3. Compound Savings & Emergency-Fund Runway Calculator
"""

from __future__ import annotations

import argparse
from typing import Dict, List, Tuple


def simulate_debt_payoff(
    debts: List[Dict[str, float]], extra_monthly: float, strategy: str = "avalanche"
) -> Tuple[int, float, List[Tuple[str, int]]]:
    items = [dict(d) for d in debts]
    months = 0
    total_interest = 0.0
    payoff_log: List[Tuple[str, int]] = []
    paid_names = set()

    while any(d["balance"] > 0.005 for d in items) and months < 600:
        months += 1
        # Accrue monthly interest
        for d in items:
            if d["balance"] > 0.005:
                interest = d["balance"] * (d["apr"] / 100.0 / 12.0)
                d["balance"] += interest
                total_interest += interest

        # Pay minimums first; freed minimums roll into extra snowball/avalanche pool
        pool = extra_monthly
        for d in items:
            if d["balance"] <= 0.005:
                pool += d["min_pay"]
                continue
            pay = min(d["balance"], d["min_pay"])
            d["balance"] -= pay
            pool += (d["min_pay"] - pay)

        # Target active debts by chosen strategy
        active = [d for d in items if d["balance"] > 0.005]
        if strategy == "avalanche":
            active.sort(key=lambda x: (-x["apr"], x["balance"]))
        else:
            active.sort(key=lambda x: (x["balance"], -x["apr"]))

        for d in active:
            if pool <= 0.005:
                break
            extra_pay = min(d["balance"], pool)
            d["balance"] -= extra_pay
            pool -= extra_pay

        for d in items:
            if d["balance"] <= 0.005 and d["name"] not in paid_names:
                d["balance"] = 0.0
                paid_names.add(d["name"])
                payoff_log.append((d["name"], months))

    return months, round(total_interest, 2), payoff_log


def loan_amortization(principal: float, apr: float, months: int) -> Tuple[float, float, float]:
    r = apr / 100.0 / 12.0
    if r == 0:
        pmt = principal / months
    else:
        pmt = principal * (r * (1 + r) ** months) / ((1 + r) ** months - 1)
    bal = principal
    tot_int = 0.0
    for _ in range(months):
        interest = bal * r
        tot_int += interest
        bal = max(0.0, bal + interest - pmt)
    return round(pmt, 2), round(tot_int, 2), round(bal, 2)


def compound_savings(initial: float, monthly: float, apy: float, years: int) -> Tuple[float, float, float]:
    r = apy / 100.0 / 12.0
    bal = initial
    contrib = initial
    for _ in range(years * 12):
        bal = bal * (1.0 + r) + monthly
        contrib += monthly
    return round(bal, 2), round(contrib, 2), round(bal - contrib, 2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Deterministic Personal Finance Calculator")
    parser.add_argument("--extra", type=float, default=250.0, help="Extra monthly debt payoff budget ($)")
    args = parser.parse_args()

    sample_debts = [
        {"name": "Personal Loan", "balance": 1400.0, "apr": 9.5, "min_pay": 55.0},
        {"name": "Credit Card A", "balance": 5200.0, "apr": 26.9, "min_pay": 145.0},
        {"name": "Auto Loan", "balance": 9800.0, "apr": 6.8, "min_pay": 240.0},
    ]
    av_m, av_int, _ = simulate_debt_payoff(sample_debts, args.extra, "avalanche")
    sn_m, sn_int, _ = simulate_debt_payoff(sample_debts, args.extra, "snowball")
    print(f"[DEBT PAYOFF | +${args.extra:.0f}/mo extra]")
    print(f"  Avalanche: {av_m} months | Total Interest: ${av_int:,.2f}")
    print(f"  Snowball:  {sn_m} months | Total Interest: ${sn_int:,.2f} (Diff: +${sn_int - av_int:,.2f})")

    pmt, l_int, end_bal = loan_amortization(22000.0, 6.5, 60)
    print(f"[AUTO LOAN | $22,000 @ 6.5% / 60mo] Monthly: ${pmt:,.2f} | Total Interest: ${l_int:,.2f} | End Bal: ${end_bal:.2f}")

    fv, contrib, earned = compound_savings(2000.0, 400.0, 4.5, 5)
    print(f"[HYSA SAVINGS | $2,000 + $400/mo @ 4.5% / 5yr] Final: ${fv:,.2f} (Contributed: ${contrib:,.2f}, Interest: ${earned:,.2f})")


if __name__ == "__main__":
    main()
