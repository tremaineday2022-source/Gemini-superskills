---
name: biz-unit-economics-and-metrics
description: Core business unit economics covering gross margin, CAC (Customer Acquisition Cost), LTV (Lifetime Value), monthly churn impact, CAC payback period, and break-even modeling. Use when sanity-checking pricing, ad spend, or startup/freelance profitability.
---

# Business Unit Economics & Profitability Sanity Math

Revenue is vanity; **contribution margin and payback period** decide whether a business survives or bleeds cash on every sale.

## 1. The 5 Vital Business Numbers

1. **Gross Margin (%)**: `(Revenue - Direct Variable Costs [COGS, API/compute, payment fees, shipping]) / Revenue`. Healthy SaaS targets `70–85%`; e-commerce `45–65%`; services `50–70%`.
2. **Contribution Margin per Unit**: `Price - Variable Cost`. Every sale contributes this exact dollar amount toward covering Fixed Overhead (`rent, salaries, software`).
3. **Break-Even Units**: `Fixed Monthly Costs / Contribution Margin per Unit`.
4. **LTV (Lifetime Value)**: `(ARPU × Gross Margin %) / Monthly Churn Rate`. *(Cutting monthly churn from `8%` to `4%` DOUBLES your LTV automatically!)*
5. **LTV : CAC Ratio & Payback**: Healthy growth targets **`LTV : CAC >= 3 : 1`** and **CAC Payback `<= 12 months`** (`CAC / (ARPU × Gross Margin)`).

## 2. Bundled Deterministic Simulator

Run `scripts/unit_economics_calc.py` (pure Python 3) to compute exact break-even volume, LTV, LTV:CAC ratio, payback months, and pricing/churn sensitivity!

Consult `references/unit-economics-benchmarks.md` for quick margin & SaaS health benchmarks.
