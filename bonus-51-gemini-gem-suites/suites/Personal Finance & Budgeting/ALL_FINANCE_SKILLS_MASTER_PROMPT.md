# Universal Personal Finance & Budgeting Mastery Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: finance-budgeting-and-cashflow -->

---
name: finance-budgeting-and-cashflow
description: Zero-judgment personal budgeting, cash-flow systems (50/30/20, zero-based, pay-yourself-first), emergency-fund runway sizing, and recurring subscription/bill audits. Use when helping someone organize monthly income, cut silent money leaks, or build a realistic savings cushion. (Educational literacy, not licensed financial advice.)
---

# Personal Budgeting, Cash Flow & Emergency Runway

Build simple, sustainable money systems that fit real human habits—never guilt-driven spreadsheets people abandon in two weeks. *(Educational financial literacy; consult a licensed CFP/CPA for regulated tax or investment advice.)*

## 1. Pick the Right Budgeting System for the Person

- **50 / 30 / 20 Baseline (Easiest Start)**: `50%` Fixed Needs (housing, utilities, groceries, minimum debt) | `30%` Flexible Wants | `20%` Savings & Extra Debt Payoff. Adjust ratios honestly in high-cost cities (e.g., `60/20/20`).
- **Pay-Yourself-First Automation (Lowest Friction)**: Auto-transfer savings + fixed bills on payday into separate accounts; spend the remaining checking balance guilt-free!
- **Zero-Based Budgeting (Tight Cash Flow / Variable Income)**: Assign every dollar a concrete job (including irregular *Sinking Funds*: car repairs, annual insurance, medical copays, gifts) so "surprise" bills stop causing credit-card spirals.

## 2. Emergency Fund Ladder

1. **Starter Buffer (`$1,000–$1,500` or 1 month of bare essentials)**: Stops minor car/dental hiccups from turning into `24% APR` debt.
2. **Core Runway (`3–6 months` of essential living costs)**: Held in a liquid, FDIC/NCUA-insured High-Yield Savings Account (HYSA)—never locked in volatile assets!
3. **Self-Employed / Single-Income Target**: Aim closer to `6–9 months`.

## 3. 15-Minute Silent-Leak Audit

Review the last 90 days of bank/card statements to flag: unused subscriptions, auto-renewed free trials, sneaky bank/overdraft fees, out-of-network ATM charges, and negotiable recurring bills (internet, phone, car insurance—shop quotes annually!).

Consult `references/budgeting-templates-and-runway.md` for zero-based templates and bill-negotiation scripts.

### Reference: `finance-budgeting-and-cashflow/references/budgeting-templates-and-runway.md`

# Budgeting Templates & Bill-Negotiation Reference

## 1. Monthly Sinking-Fund Categories (Stop "Surprise" Expenses)
Divide annual costs by 12 and auto-stash monthly:
- Car maintenance & tires (`$60–$120/mo`)
- Medical / dental / prescriptions out-of-pocket buffer
- Annual renewals (registrations, domain/software, insurance)
- Gifts, travel, and home appliance replacement

## 2. 30-Second Internet / Phone Bill Retention Script
> *"Hi, I've been a loyal customer for [X] years and noticed my rate went up to `$[current]`. Competitor [Y] is offering `$[lower]` for comparable speed. Before I switch, can your retention team match a lower promotional rate?"*

---

<!-- SKILL: finance-debt-and-credit-strategy -->

---
name: finance-debt-and-credit-strategy
description: Strategic debt payoff (Avalanche vs. Snowball math), APR/compounding mechanics, credit-score utilization optimization, and avoiding refinancing/balance-transfer traps. Use when structuring debt repayment plans or improving credit health.
---

# Debt Payoff Strategy & Credit Mechanics

Eliminate high-interest debt systematically using real math—never guessing which balance to attack first.

## 1. Avalanche vs. Snowball (Always Compute Both!)

Pay minimums on **every** account first, then throw every extra dollar at one target:
- **Debt Avalanche (Highest APR First)**: Mathematically minimizes total interest paid and finishes fastest. Best for high-APR credit cards (`20–30%`).
- **Debt Snowball (Smallest Balance First)**: Frees up cash flow and creates rapid psychological wins—great when juggling 5+ small nagging balances.
- **Verify Deterministically**: Run `scripts/finance_planner_calc.py` to compare exact payoff months and total interest saved between Avalanche and Snowball!

## 2. Credit Score Levers (What Actually Moves the Needle)

- **Payment History (`~35%`)**: Zero missed 30-day late marks—put every card on Auto-Pay for at least the statement minimum as a safety net.
- **Utilization (`~30%`)**: Keep reported statement balances under `30%` (ideally `1–9%`) of credit limits; paying down *before* the statement closing date lowers reported utilization immediately.
- **Trap Watch**: Deferred-interest "0% for 12 months" store promos charge retroactive `29%` interest on the *entire original purchase* if even `$1` remains after month 12!

Consult `references/debt-payoff-and-credit-guide.md` for balance-transfer math and prioritization rules.

### Reference: `finance-debt-and-credit-strategy/references/debt-payoff-and-credit-guide.md`

# Debt Payoff & Credit Hygiene Reference

## 1. Priority Order for Extra Cash (General Literacy Rule of Thumb)
1. Essential living expenses + minimum debt payments
2. Starter emergency buffer (`$1,000+`)
3. Employer retirement match (if available — immediate `50–100%` return)
4. High-interest debt (`>8–10% APR`, especially credit cards)
5. Full `3–6 month` emergency fund + medium-interest debt + long-term diversified investing

## 2. Balance-Transfer Sanity Math
A `0% APR` transfer with a `3–5%` transfer fee only wins if:
- You divide the balance by `(promo_months - 1)` and auto-pay it to `$0` before the promo ends, AND
- You stop adding new unpaid charges to the card.

---

<!-- SKILL: finance-major-purchases-and-tco -->

---
name: finance-major-purchases-and-tco
description: Total Cost of Ownership (TCO) analysis for major everyday purchases including vehicles, rent-vs-buy housing comparisons, insurance deductibles, warranties, and hidden recurring ownership fees. Use before committing to large multi-year purchases or loans.
---

# Major Purchases & Total Cost of Ownership (TCO)

Sticker price lies—real affordability is **5-year Total Cost of Ownership** (depreciation, financing interest, insurance, maintenance, fuel/energy, and taxes).

## 1. Car Buying Without Dealer Traps

- **Negotiate Out-the-Door (OTD) Price Only**: Never negotiate by *"monthly payment"*—dealers stretch loans to `72–84` months at inflated APRs to hide thousands in extra cost!
- **Get Pre-Approved First**: Bring a credit union / bank pre-approval quote so you know your real baseline APR before stepping onto the lot.
- **Line-Item Junk Fee Audit**: Challenge dealer add-ons (*nitrogen tires, fabric protection, VIN etching, inflated doc fees, overpriced extended warranties*).
- **True Monthly Car Cost**: Loan payment + full-coverage insurance + fuel/charging + `$100/mo` maintenance reserve + registration.

## 2. Rent vs. Buy Ground Truth

Never compare *"rent payment"* directly against *"mortgage principal + interest"* alone! Add **unrecoverable homeownership costs**:
- Property taxes + homeowners insurance + HOA fees + PMI + `1–2%` of home value/year in repairs + `6–10%` round-trip buying/selling closing costs + opportunity cost of the down payment.
- Buying generally outperforms renting only when you plan to stay **`>= 5–7 years`** and still retain an intact emergency fund after closing.

Consult `references/tco-checklists.md` for car OTD and housing cost worksheets.

### Reference: `finance-major-purchases-and-tco/references/tco-checklists.md`

# Major Purchase TCO Checklists

## 1. Car Out-the-Door (OTD) Email Template
> *"I'm ready to purchase [Year/Make/Model/Trim, Stock #] this week. Please send an itemized Out-the-Door quote including vehicle price, doc fee, tax, title/registration, and any dealer add-ons. I already have financing pre-approved."*

## 2. Extended Warranty Sanity Rule
Skip extended warranties on consumer electronics and high-reliability appliances unless replacement would cause genuine financial hardship—put that premium into your personal emergency/replacement fund instead.

---

<!-- SKILL: finance-scam-and-predatory-defense -->

---
name: finance-scam-and-predatory-defense
description: Protecting everyday consumers from financial scams, phishing, fake investment/crypto schemes, pig-butchering traps, predatory payday/BNPL loans, and deceptive recurring fees. Use when evaluating suspicious offers, messages, or high-pressure financial pitches.
---

# Scam Defense & Predatory Offer Detection

Spotting modern financial scams takes **30 seconds of calm structural checks**—because almost every scam relies on the exact same psychological levers.

## 1. The 5 Instant Scam Red Flags

1. **Manufactured Urgency / Fear**: *"Act within 2 hours or your account/warrant/shipment is canceled!"* — Legitimate banks, courts, and utilities never force rushed transfers over phone/SMS.
2. **Irreversible Payment Rail Demands**: Requests for **gift cards, crypto/USDT, wire transfers, Zelle/CashApp to strangers, or cash couriers** = `99.9%` scam!
3. **Guaranteed High / Risk-Free Returns**: *"Guaranteed 5% weekly returns"* or *"secret AI trading bot"* = mathematically impossible Ponzi/pig-butchering scheme.
4. **Inbound Contact Asking for Codes or Remote Access**: Never read a 2FA/OTP code aloud to an inbound caller, and never install AnyDesk/TeamViewer for "tech support" or "bank fraud reps."
5. **Independent Callback Verification**: Hang up immediately and call the official number printed on the back of your physical card or official `.gov`/bank website—never the number inside the text or email!

## 2. Predatory Credit & Fee Traps

- Avoid payday loans (`300–600% APR`), title loans, rent-to-own furniture/appliances (`2–3x` retail), and stacking multiple overlapping Buy-Now-Pay-Later (BNPL) installments that mask true monthly obligations.

Consult `references/scam-response-playbook.md` for immediate recovery steps if compromised.

### Reference: `finance-scam-and-predatory-defense/references/scam-response-playbook.md`

# Scam Triage & Immediate Recovery Playbook

If money, card details, or personal info was exposed:
1. **Freeze/Lock Cards & Bank Accounts Immediately** via the official app or back-of-card number.
2. **Change Passwords + Enable App-Based 2FA** (starting with primary email, then banking).
3. **Freeze Credit Files Free** at all major credit bureaus (Equifax, Experian, TransUnion in the US) so nobody can open new accounts in your name.
4. **Document Everything** (timestamps, usernames, transaction IDs, screenshots) and file a formal fraud/dispute report immediately—credit cards carry far stronger statutory fraud protection than debit/wire transfers.

---

