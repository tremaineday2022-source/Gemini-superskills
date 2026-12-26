# Universal Smart Buying, Car Deals & Consumer Negotiation AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: buying-car-deals-otd-and-inspections -->

---
name: buying-car-deals-otd-and-inspections
description: Car-buying consumer defense covering Out-The-Door (OTD) email negotiation, dismantling the dealer four-square monthly-payment trap, spotting junk add-ons, financing pre-approval, and independent used-car Pre-Purchase Inspections (PPI). Use whenever shopping for a new or used vehicle.
---

# Smart Car Buying, OTD Math & Dealer Defense

Dealerships make far more profit in the **Finance & Insurance (F&I) office** and via **monthly-payment confusion** than on the sticker price. One simple rule saves thousands: **Negotiate ONLY the itemized Out-The-Door (OTD) price—never monthly payments!**

## 1. The 5-Step Bulletproof Car-Buying Sequence

1. **Get Financing Pre-Approved FIRST:** Visit your local credit union or bank *before* talking to dealers so you know your true APR benchmark. Never reveal you are paying cash upfront (dealers price higher when they lose finance kickbacks—agree on OTD price first!).
2. **Email 4–6 Dealers for Written Itemized OTD Quotes:** Ask for: `Vehicle Price + Doc Fee + Tax + Title/Registration = Total OTD`. Refuse vague "come on in to talk!" invites and pit competing written OTD quotes against each other calmly.
3. **Strip Out Junk Dealer Add-Ons:** Politely decline nitrogen tires, VIN etching, paint/fabric "protection", LoJack trackers, wheel locks, and inflated dealer GAP (your auto insurer or credit union sells GAP for a fraction of dealer price!).
4. **Separate the Trade-In Completely:** Get baseline instant buyout quotes (`CarMax` / `Carvana` / local dealers) so you know exact trade value—never let a dealer "give you $2,000 more for your trade" while hiding `$2,500` of fees in the new car!
5. **Used Cars — Mandatory Independent Pre-Purchase Inspection (PPI):** Pay an independent mechanic (`$120–$200`) to put the car on a lift BEFORE signing, check VIN history (`Carfax`/`AutoCheck` + `NMVTIS` salvage/flood check), and walk immediately if a seller refuses a PPI!

## 2. Deterministic Big-Ticket & Loan Deal Analyzer
Run `scripts/big_ticket_deal_analyzer.py` (pure Python 3) to calculate exact OTD totals, expose the hidden interest cost of 72- and 84-month loans, and test whether any extended warranty is mathematically worth buying!

Consult `references/dealer-trap-decoder-and-ppi.md` for copy-ready OTD dealer emails and a 15-point used-car inspection list.

### Reference: `buying-car-deals-otd-and-inspections/references/dealer-trap-decoder-and-ppi.md`

# Dealer OTD Email Script & Used-Car Red Flags

## 1. Copy-Ready Out-The-Door (OTD) Email Template
> *"Hi [Dealer Internet Sales], I am ready to buy a [Year/Make/Model/Trim, Stock # / VIN] this week and am requesting written Out-The-Door quotes from 5 local dealerships. Please email a complete itemized breakdown (Sale Price, Doc Fee, Taxes for ZIP [XXXXX], Title/Reg, and ZERO dealer add-ons) showing the exact OTD total. Best OTD quote earns my business."*

## 2. Instant Used-Car Walk-Away Red Flags
- Seller refuses an independent mechanic PPI or rushes you ("another buyer is coming in 1 hour!").
- Freshly painted bolts/overspray, mismatched panel gaps, musty mildew odor or rust under seat rails (flood damage!).
- **"Title jumping"** (private seller's name is NOT on the title) or rebuilt/salvage title priced near clean-title value.

---

<!-- SKILL: buying-fake-review-and-quality-forensics -->

---
name: buying-fake-review-and-quality-forensics
description: Consumer forensics for spotting fake/astroturfed Amazon and social-media reviews, diagnosing variant hijacking, checking real repairability and parts availability, and separating Buy-It-For-Life quality from marketing hype. Use before buying appliances, electronics, mattresses, or gear.
---

# Fake-Review Forensics & Repairability Audits

A `4.8-star` product with `2,400` reviews on Amazon or TikTok Shop is frequently **white-label dropshipped junk** using merged listings, rebate-farm reviews, and affiliate hype.

## 1. The 60-Second Fake-Review Detector

1. **Check for "Listing / Variant Hijacking":** Read the **1-star and 3-star reviews first!** If reviewers are talking about a completely different product (e.g., *"great yoga mat!"* on a blender listing), the seller hijacked an old ASIN's stars!
2. **Spot Review Bursts & Bot Phrasing:** Watch for dozens of unverified 5-star reviews posted in a single 3-day window using generic ad-speak (*"Exceeds expectations! Best purchase ever! High quality material!"*) with zero mention of minor flaws.
3. **Ignore Affiliate "Best X of 2026" SEO Farms:** Prioritize **repair technicians, independent lab testing, and long-term owner forums** (search `"<brand model> failure OR repair site:reddit.com"` or check iFixit repairability scores!).
4. **Check True Repairability & Simplicity (Especially Appliances!):**
   - Avoid unnecessary Wi-Fi screens, in-door ice makers (the #1 fridge failure point!), and proprietary sealed batteries.
   - Check if **replacement parts, filters, and service manuals** are actually sold 3+ years after launch!
5. **The Harbor-Freight Heuristic (Buy Cheap First, Upgrade What Breaks):** For an unfamiliar tool/hobby item, buy a solid budget version first—if you use it enough to wear it out, *then* invest in the lifetime pro grade!

Consult `references/review-forensics-and-repairability.md` for appliance/tech longevity rules and white-label dropship tells.

### Reference: `buying-fake-review-and-quality-forensics/references/review-forensics-and-repairability.md`

# Consumer Quality & White-Label Forensics Checklist

## 1. Spotting White-Label Dropshipped Products Instantly
- **Random ALL-CAPS gibberish brand name** (`XZYQPRO`, `VOKLMAX`) with identical stock photos across 7 listings at wildly different prices.
- **Fake "Was `$199`, Now `$39`!"** perpetual countdown timers (verify price history via `CamelCamelCamel` or `Keepa`!).
- **Missing UL / ETL / CSA Electrical Certification:** Never plug uncertified lithium chargers, space heaters, or power strips into wall outlets—real fire hazard!

## 2. High-Reliability Buying Rules by Category
- **Appliances:** Simpler mechanical/proven platforms beat gimmicky touchscreens; check local repair-tech availability before buying obscure brands.
- **Laptops & Electronics:** Check RAM/SSD upgradability, battery replacement cost, and published OS security-update lifespan.
- **Mattresses & Furniture:** Ignore "80% off holiday flash sales" (fake MSRP anchoring); check real foam density (`>= 1.8 lb/ft^3` polyfoam, `>= 4 lb/ft^3` memory foam) and kiln-dried hardwood vs. particleboard frames.

---

<!-- SKILL: buying-warranties-returns-and-resale -->

---
name: buying-warranties-returns-and-resale
description: Rational extended-warranty math, leveraging hidden credit-card extended warranty and purchase-protection perks, handling defective returns/chargebacks cleanly, and maximizing resale value. Use when offered protection plans or resolving defective big-ticket purchases.
---

# Extended Warranties, Credit-Card Perks & Consumer Remedies

Retailers push extended warranties so aggressively because they often carry **`50%–80%` profit margins**—meaning they are mathematically **negative expected value** for consumers almost every time!

## 1. The Insurance Rule for Extended Warranties
- **Insure Catastrophes; Self-Insure Inconveniences:** Never buy a `$40` protection plan on a `$180` blender or `$150` headphones—put that saved cash into a household repair sinking fund!
- **Only Rare Exceptions Make Sense:** Devices with **high accidental drop risk + brutal OEM repair cost** (e.g., fragile OLED phones/laptops if you frequently break screens, OR known high-repair-cost complex vehicles—and even then, buy ONLY manufacturer-backed exclusionary coverage at a negotiated price, never shady third-party call-center warranties!).

## 2. Unlock Hidden Credit-Card Protections (Usually Free!)
Before paying extra, check your credit card's **Guide to Benefits**:
- **Extended Warranty Protection:** Automatically adds **`+1 year`** onto manufacturer warranties (usually `<= 3 years`) when you pay with the card! Save the PDF receipt + original warranty card.
- **Purchase Protection:** Often covers theft or accidental damage for **`90–120 days`** from purchase.
- **Chargeback Leverage (Last Resort):** If a merchant delivers a broken/undelivered item and ghosts you, document **2 polite written resolution attempts + photos/tracking**, then file a clean **Fair Credit Billing Act (FCBA) dispute** within 60 days.

Consult `references/warranty-and-price-protection-playbook.md` for claim-file checklists and maximizing resale value.

### Reference: `buying-warranties-returns-and-resale/references/warranty-and-price-protection-playbook.md`

# Warranty Claims & High-Resale Habits

## 1. 3-Minute Purchase Archive (Saves Hundreds Later)
For any purchase `>= $200`, snap 2 photos into one cloud folder (`Receipts_Warranties/`):
1. Itemized receipt / invoice PDF (showing last 4 digits of credit card used!).
2. Photo of the **serial number / model sticker** on the back/bottom of the unit.

## 2. Maximizing Resale Value (Electronics, Gear, Cars)
- Keep original boxes/cables for high-resale tech (Apple, cameras, audio gear) and keep dated service/maintenance records for vehicles.
- Sell cleanly: bright natural daylight photos on a tidy background, honest disclosure of any cosmetic scratches, exact model/spec numbers, and safe cash/public-meetup handoff (police-station safe exchange zones!).

---

