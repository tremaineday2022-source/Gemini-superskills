#!/usr/bin/env python3
"""
big_ticket_deal_analyzer.py — Zero-dependency Car OTD, Loan-Term Comparison & Warranty EV Analyzer.

Deterministically computes:
  1. True Out-The-Door (OTD) total price including tax, doc fee, and stripped/kept add-ons
  2. Exact monthly payment and total interest across competing loan terms (e.g. 48 vs 60 vs 84 months)
  3. Extended warranty Expected Value (EV) to expose negative-EV retail protection plans
"""

from __future__ import annotations

import argparse
from typing import Dict


def calc_otd(sale_price: float, tax_pct: float, doc_fee: float, title_reg: float, addons: float = 0.0) -> Dict[str, float]:
    if sale_price <= 0 or tax_pct < 0 or doc_fee < 0 or title_reg < 0 or addons < 0:
        raise ValueError("Sale price must be > 0 and fees/tax must be >= 0.")
    taxable = sale_price + doc_fee + addons
    tax_amt = round(taxable * (tax_pct / 100.0), 2)
    otd = round(taxable + tax_amt + title_reg, 2)
    return {"tax_amt": tax_amt, "otd_total": otd}


def calc_loan(principal: float, apr_pct: float, months: int) -> Dict[str, float]:
    if principal < 0 or apr_pct < 0 or months <= 0:
        raise ValueError("Principal and APR must be >= 0; months must be > 0.")
    if principal == 0:
        return {"monthly_payment": 0.0, "total_paid": 0.0, "total_interest": 0.0}
    r = (apr_pct / 100.0) / 12.0
    if abs(r) < 1e-12:
        pmt = principal / months
    else:
        pmt = principal * (r * (1.0 + r) ** months) / (((1.0 + r) ** months) - 1.0)
    total_paid = pmt * months
    total_interest = total_paid - principal
    return {
        "monthly_payment": round(pmt, 2),
        "total_paid": round(total_paid, 2),
        "total_interest": round(total_interest, 2),
    }


def calc_warranty_ev(warranty_cost: float, failure_prob_pct: float, avg_repair_cost: float, deductible: float = 0.0) -> Dict[str, float]:
    if warranty_cost <= 0 or not (0.0 <= failure_prob_pct <= 100.0) or avg_repair_cost < 0 or deductible < 0:
        raise ValueError("Invalid warranty parameters.")
    expected_payout = (failure_prob_pct / 100.0) * max(0.0, avg_repair_cost - deductible)
    net_ev = round(expected_payout - warranty_cost, 2)
    return {
        "expected_payout": round(expected_payout, 2),
        "net_ev": net_ev,
        "verdict": "POSITIVE EV (Consider)" if net_ev > 0 else "NEGATIVE EV (Self-insure instead)",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Big-Ticket OTD Car Deal & Extended Warranty EV Analyzer")
    parser.add_argument("--price", type=float, default=28000.0)
    parser.add_argument("--tax", type=float, default=7.5)
    parser.add_argument("--doc", type=float, default=350.0)
    parser.add_argument("--reg", type=float, default=400.0)
    parser.add_argument("--down", type=float, default=5000.0)
    parser.add_argument("--apr", type=float, default=6.5)
    parser.add_argument("--warranty-cost", type=float, default=2400.0)
    parser.add_argument("--fail-prob", type=float, default=20.0)
    parser.add_argument("--avg-repair", type=float, default=1800.0)
    args = parser.parse_args()

    otd = calc_otd(args.price, args.tax, args.doc, args.reg)
    financed = max(0.0, otd["otd_total"] - args.down)
    print(f"=== OTD CAR DEAL ANALYSIS (Sale ${args.price:,.2f} -> OTD ${otd['otd_total']:,.2f} | Financed ${financed:,.2f} @ {args.apr}%) ===")
    for m in (48, 60, 72, 84):
        ln = calc_loan(financed, args.apr, m)
        print(f"  {m:2d} mo: ${ln['monthly_payment']:7.2f}/mo | Total Interest: ${ln['total_interest']:8,.2f} | Total Paid: ${ln['total_paid']:10,.2f}")
    w = calc_warranty_ev(args.warranty_cost, args.fail_prob, args.avg_repair)
    print(f"[WARRANTY CHECK | Cost ${args.warranty_cost:,.2f}, {args.fail_prob}% x ${args.avg_repair:,.2f}] Expected Payout: ${w['expected_payout']:,.2f} | Net EV: ${w['net_ev']:+,.2f} -> {w['verdict']}")


if __name__ == "__main__":
    main()
