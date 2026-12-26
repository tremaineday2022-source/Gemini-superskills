#!/usr/bin/env python3
"""
unit_economics_calc.py — Zero-dependency Business Break-Even, LTV:CAC & Churn Simulator.

Computes contribution margin, break-even customers/units, gross margin, LTV, LTV:CAC ratio,
CAC payback months, and sensitivity to churn reductions.
"""

from __future__ import annotations

import argparse
import math
from typing import Dict


def compute_economics(
    price: float, var_cost: float, fixed_monthly: float, cac: float, monthly_churn: float
) -> Dict[str, float]:
    contrib = price - var_cost
    if contrib <= 0:
        raise ValueError(f"Negative/zero contribution margin (${contrib:.2f}); price must exceed variable cost!")
    gross_margin = contrib / price
    breakeven_units = math.ceil(fixed_monthly / contrib)
    ltv = contrib / max(monthly_churn, 1e-6)
    ltv_cac = ltv / max(cac, 1e-6)
    payback_months = cac / contrib
    return {
        "contrib": round(contrib, 2),
        "gross_margin_pct": round(gross_margin * 100.0, 1),
        "breakeven_units": breakeven_units,
        "ltv": round(ltv, 2),
        "ltv_cac": round(ltv_cac, 2),
        "payback_months": round(payback_months, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Deterministic Business Unit Economics Calculator")
    parser.add_argument("--price", type=float, default=29.0, help="Monthly ARPU / Unit price ($)")
    parser.add_argument("--var-cost", type=float, default=5.5, help="Variable cost per user/unit ($)")
    parser.add_argument("--fixed", type=float, default=3500.0, help="Fixed monthly overhead ($)")
    parser.add_argument("--cac", type=float, default=90.0, help="Customer Acquisition Cost ($)")
    parser.add_argument("--churn", type=float, default=0.05, help="Monthly churn rate (e.g. 0.05 = 5%)")
    args = parser.parse_args()

    res = compute_economics(args.price, args.var_cost, args.fixed, args.cac, args.churn)
    status = "HEALTHY (>=3:1)" if res["ltv_cac"] >= 3.0 else ("WATCH (1.5-3:1)" if res["ltv_cac"] >= 1.5 else "DANGER (<1.5:1)")
    print(f"[UNIT ECONOMICS | Price=${args.price:.2f}, Var=${args.var_cost:.2f}, Churn={args.churn:.1%}]")
    print(f"  Contribution Margin: ${res['contrib']:.2f}/mo ({res['gross_margin_pct']}% gross margin)")
    print(f"  Break-Even Volume:   {res['breakeven_units']:,d} active customers/units to cover ${args.fixed:,.0f}/mo fixed")
    print(f"  Customer LTV:        ${res['ltv']:,.2f} | LTV:CAC = {res['ltv_cac']:.2f}:1 [{status}]")
    print(f"  CAC Payback Period:  {res['payback_months']:.1f} months")

    better = compute_economics(args.price, args.var_cost, args.fixed, args.cac, args.churn * 0.6)
    print(f"[CHURN SENSITIVITY | -40% churn -> {args.churn*0.6:.1%}] LTV jumps to ${better['ltv']:,.2f} ({better['ltv_cac']:.2f}:1)")


if __name__ == "__main__":
    main()
