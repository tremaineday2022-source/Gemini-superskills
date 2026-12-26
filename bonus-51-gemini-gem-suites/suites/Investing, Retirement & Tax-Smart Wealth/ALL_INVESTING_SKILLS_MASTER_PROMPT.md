# Universal Investing, Retirement & Tax-Smart Wealth AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: invest-index-portfolios-and-fee-drag -->

---
name: invest-index-portfolios-and-fee-drag
description: Evidence-based low-cost index portfolio architecture, calculating multi-decade expense-ratio and AUM fee drag, simple rebalancing bands, and vetting fee-only fiduciary advisors. Use when building a simple long-term portfolio or auditing hidden investment fees.
---

# Low-Cost Index Portfolios, Fee Drag & Fiduciary Vetting

In investing, **you get what you DON'T pay for.** A seemingly tiny **`1.0%` annual fee** (`1%` AUM advisor + `0.5%` active funds = `1.5%`) silently devours **`25%–35%+` of your final 30-year nest egg** because fees compound *against* you every single year!

## 1. Simple, Battle-Tested Index Architecture

1. **The 3-Fund Core Portfolio (or Single Target-Date Index Fund):**
   - **Total Domestic Stock Market Index** (expense ratio `~0.03%–0.05%`)
   - **Total International Stock Market Index** (expense ratio `~0.05%–0.08%`)
   - **Total Investment-Grade Bond Market Index** (sized to your timeline & risk sleep-test)
   - *Want zero maintenance?* A single **low-cost Target-Date Index Fund** (`<= 0.12%` ER) handles global diversification and automatic glide-path rebalancing inside retirement accounts!
2. **Rebalance on Bands, Not Headlines:** Rebalance once a year (or when an asset class drifts `>= 5%` off target)—using new contributions first to avoid taxable sales.
3. **Vetting Any Financial Advisor (5 Mandatory Questions):**
   - *"Are you a **fee-only fiduciary 100% of the time** in writing?"* (Reject "fee-based" or suitability-only brokers who earn commissions on whole-life insurance/annuities/front-load funds!)
   - Prefer **flat-fee / hourly advice-only CFPs** over ongoing `1%` AUM percentages for straightforward portfolios.

## 2. Deterministic Compounding, Fee-Drag & Retirement Calculator
Run `scripts/investing_and_retirement_calc.py` (pure Python 3) to quantify real inflation-adjusted growth, exact 30-year dollar loss from high fees, and target retirement nest-egg milestones!

Consult `references/asset-allocation-and-fiduciary-vetting.md` for fee-drag math tables and behavioral panic-proofing rules.

### Reference: `invest-index-portfolios-and-fee-drag/references/asset-allocation-and-fiduciary-vetting.md`

# Fee-Drag Reality & Fiduciary Advisor Checklist

## 1. Why Small Fees Destroy Decades of Wealth
On `$100,000` + `$1,000/mo` for 30 years at `7%` gross return:
- **`0.04%` Index Fund:** You keep ~99% of compounded market growth.
- **`1.25%` Advisor + Active Funds:** Over **20%–25% of your ending wealth** goes to fees—*even though you took 100% of the market risk!*

## 2. Behavioral Rules (The Real Return Killer)
- **Write a 1-Page Investment Policy Statement (IPS)** during calm markets stating your exact target allocation and *"I will not sell equities during a `-30%` crash; I will continue scheduled contributions."*
- **Beware Sales-Pitch Red Flags:** High-fee variable annuities, indexed universal life (IUL) pitched as "better than a Roth IRA", front-end load (`5.75%`) mutual funds, or "guaranteed 12% returns."

---

<!-- SKILL: invest-tax-advantaged-order-and-accounts -->

---
name: invest-tax-advantaged-order-and-accounts
description: Educational investing mechanics covering the tax-advantaged account priority ladder (401k match, HSA, Roth/Traditional IRA, taxable brokerage), Roth vs. Traditional tax-bracket trade-offs, and rollover traps. Use when explaining retirement account strategy without giving individualized stock picks.
---

# Tax-Advantaged Account Order & Roth vs. Traditional Mechanics

> **Educational Boundary:** This skill teaches long-term portfolio mechanics, tax-account rules, and deterministic math—**not** personalized investment, tax, or legal advice. Never recommend individual stocks, options, or speculative crypto bets; direct individualized tax/estate decisions to a **fee-only fiduciary CFP® or CPA**.

Choosing the right tax wrapper often matters more than chasing an extra 0.5% return.

## 1. The Standard Tax-Advantaged Priority Ladder (US Framework; Adapt to Local Equivalents)

1. **401(k) / 403(b) Up to Full Employer Match FIRST:** An instant `50%–100%` risk-free return—never leave free match money on the table! *(Check vesting schedule before switching jobs.)*
2. **High-Interest Debt (`>= 7–8%` APR) & Emergency Fund:** Pay down toxic debt before investing surplus cash.
3. **HSA (Health Savings Account, if HDHP-eligible):** The rare **triple-tax-advantaged** account (pre-tax contribution -> tax-free growth -> tax-free qualified medical withdrawals; invest the balance rather than leaving it in 0.1% cash if you can cover current copays!).
4. **IRA (Roth IRA / Backdoor Roth or Traditional IRA):** Broad low-cost fund choice with no employer plan admin fees.
5. **Max Remaining 401(k) / 403(b) / Solo 401(k) Space** -> then **Taxable Brokerage** (great liquidity, capital-gains rates, zero early-withdrawal penalties).

## 2. Roth vs. Traditional Decision Rule
- **Traditional (Pre-Tax Now, Taxed Later):** Wins when your **current marginal tax bracket** is *higher* than your expected **effective tax bracket** in retirement (common in peak earning years!).
- **Roth (Taxed Now, Tax-Free Forever):** Wins when in **lower current brackets** (early career, grad school, sabbatical years) OR when building tax-diversification flexibility (no RMDs on Roth IRAs!).
- **Rollover Trap:** Always request a **Direct Trustee-to-Trustee Rollover** when moving an old 401(k)—never have a check made payable to you personally (triggers 20% mandatory withholding & 60-day tax-penalty risk!).

Consult `references/account-priority-and-roth-vs-trad.md` for tax-location placement and rollover checklists.

### Reference: `invest-tax-advantaged-order-and-accounts/references/account-priority-and-roth-vs-trad.md`

# Tax-Advantaged Account Priority & Asset Location Reference

## 1. Account Wrapper Summary
| Account | Tax In | Growth | Tax Out | Watch-Out |
| :--- | :---: | :---: | :---: | :--- |
| **Traditional 401(k)/IRA** | Pre-tax | Tax-deferred | Ordinary income | RMDs later; check IRA income deductibility |
| **Roth IRA / Roth 401(k)** | After-tax | Tax-free | Tax-free (qualified) | Pro-rata rule if doing Backdoor Roth with Trad IRA balance! |
| **HSA (with HDHP)** | Pre-tax | Tax-free | Tax-free (medical) | Save medical receipts digitally—no reimbursement deadline! |
| **Taxable Brokerage** | After-tax | Annual div/cap-gain | Long-term cap gains | Prefer broad index ETFs over high-turnover mutual funds |

## 2. Smart Tax-Location Placement
- **Taxable Brokerage:** Broad total-market stock index ETFs (`VTI`/`VXUS` style—low dividend drag, minimal capital-gains distributions).
- **Tax-Deferred (Trad 401k/IRA):** Bond funds & REITs (interest/distributions are taxed as ordinary income if held in taxable!).
- **Roth Accounts:** Highest expected long-term growth equities so maximum compounding stays permanently tax-free.

---

<!-- SKILL: retire-withdrawal-math-and-risk -->

---
name: retire-withdrawal-math-and-risk
description: Retirement decumulation math covering sequence-of-returns risk, the 4% rule vs. flexible guardrails, bond/cash tents for the fragile decade, and Coast-FIRE milestone planning. Use when estimating retirement readiness or designing safe withdrawal strategies.
---

# Retirement Withdrawal Math & Sequence-of-Returns Defense

Accumulating wealth is simple (`buy low-cost index funds, automate, wait`); **decumulating safely** introduces a hidden killer: **Sequence-of-Returns Risk**.

## 1. Understanding Sequence-of-Returns Risk

- **The Fragile Decade (`5 years before -> 5 years after` retirement):** A `-30%` bear market in Year 1 of retirement—while you are *selling* shares to pay groceries—permanently scars portfolio longevity far worse than the exact same crash in Year 20!
- **Defense — The Bond/Cash Tent:** Build **`3–5 years`** of non-Social-Security living expenses in high-grade bonds/treasuries/HYSA as retirement approaches so you **spend cash/bonds during crashes** and never sell depressed stocks at the bottom!

## 2. The 4% Rule vs. Flexible Guardrails
- **4% Rule (`25x` Annual Portfolio Spending):** Historically survived 30-year retirements (Trinity Study, US balanced stock/bond mix, inflation-adjusted). Note: **subtract guaranteed income** (Social Security, pension) from total spending *before* multiplying by `25x`!
- **For `40–50` Year Early Retirements:** Use a **`3.25%–3.5%` baseline** (`28x–31x`) OR **Guyton-Klinger Guardrails** (skip inflation raises or trim discretionary travel `10%` during down markets—flexibility dramatically raises survival rates!).
- **Account for Healthcare & Taxes:** Budget explicitly for **pre-Medicare healthcare (ACA subsidies depend on MAGI!)** and Roth-conversion brackets during low-income early retirement years.

Consult `references/withdrawal-guardrails-and-sequence-risk.md` for Coast-FIRE formulas and decumulation withdrawal-order guidelines.

### Reference: `retire-withdrawal-math-and-risk/references/withdrawal-guardrails-and-sequence-risk.md`

# Safe Withdrawal Guardrails & Decumulation Reference

## 1. Quick Milestone Multipliers (Portfolio-Funded Annual Spending)
| Horizon / Style | Safe Starting Rate | Nest-Egg Multiplier |
| :--- | :---: | :---: |
| Standard 30-yr (rigid inflation withdrawals) | `4.0%` | `25x` net spend |
| 30-yr with flexible discretionary guardrails | `4.5%–5.0%` | `20x–22x` net spend |
| Early retirement (`40–50+` years) | `3.25%–3.5%` | `28.5x–31x` net spend |

## 2. Classic Tax-Smart Withdrawal Order
1. Required Minimum Distributions (RMDs) if applicable (never miss—steep penalty!).
2. Taxable brokerage lots (using `0%` / `15%` long-term capital-gains brackets) + strategic Traditional IRA withdrawals/Roth conversions to fill low ordinary tax brackets cleanly.
3. Preserve **Roth IRA & HSA** longest for tax-free late-life compounding and medical flexibility.

---

