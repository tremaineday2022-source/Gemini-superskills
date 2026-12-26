# Universal Medical & Healthcare Navigation AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: health-billing-eob-and-insurance-appeals -->

---
name: health-billing-eob-and-insurance-appeals
description: Navigating medical bills, requesting itemized CPT/ICD-10 statements, comparing Explanation of Benefits (EOBs), spotting duplicate or surprise charges, requesting financial assistance/charity care, and writing calm insurance denial appeals. Use when facing confusing or unexpectedly large healthcare bills.
---

# Medical Billing Audits, EOBs & Insurance Appeals

Hospital and clinic bills frequently contain coding errors, duplicate charges, or unapplied insurance adjustments. **Never pay a huge summary bill before auditing the itemized statement against your EOB!**

## 1. The 5-Step Medical Bill Audit Workflow

1. **Wait for the Insurance EOB (`Explanation of Benefits`)**: A summary statement saying `"This is not a bill"` shows what the insurer negotiated (`Allowed Amount`) and what you truly owe (`Patient Responsibility`). Never pay more than the EOB patient responsibility for in-network care!
2. **Request a Full Itemized Bill With CPT & Revenue Codes**: Ask billing for every line item + procedure code (`CPT`) and diagnosis code (`ICD-10`). Watch for duplicate lines, canceled tests still billed, wrong room/supply counts, or out-of-network anesthesia/lab bills at an in-network hospital (check **No Surprises Act** protections in the US!).
3. **Check Non-Profit Hospital Financial Assistance ("Charity Care")**: Most non-profit hospitals are legally required to publish income-based Financial Assistance Policies that reduce or forgive balances—ask explicitly for the **Financial Assistance Application**.
4. **Appeal Denials Calmly With Medical Necessity**: Request the insurer's exact denial reason/clinical criteria in writing, ask your doctor's office to submit a **Peer-to-Peer Review** or Letter of Medical Necessity, and log every call rep's name, date, and reference number!
5. **Negotiate Prompt-Pay Discount or 0%-Interest Payment Plan**: Ask billing politely for a lump-sum prompt-pay reduction (`15–30%` is common) or an interest-free monthly plan rather than putting medical debt on a high-APR credit card!

Consult `references/billing-audit-and-appeal-scripts.md` for copy-paste itemized-bill and appeal scripts.

### Reference: `health-billing-eob-and-insurance-appeals/references/billing-audit-and-appeal-scripts.md`

# Medical Billing Audit & Appeal Scripts Reference

## 1. Itemized Bill + Account Hold Phone/Portal Script
> *"Hi, I received statement #[ID] for `$[Amount]`. Before making a payment, please place a 30-day billing hold on the account and send me a fully itemized statement showing all CPT procedure codes and ICD-10 diagnosis codes so I can cross-check it against my insurer's Explanation of Benefits. Also, could you send your hospital Financial Assistance Policy application?"*

## 2. Clean Insurance Appeal Checklist
- Policy/Member ID + Claim # + Denial Date
- Copy of denial letter + doctor's Letter of Medical Necessity citing clinical notes
- Request for internal appeal (and note right to independent **External Review** if denied again)

---

<!-- SKILL: health-doctor-visit-prep-and-timelines -->

---
name: health-doctor-visit-prep-and-timelines
description: Empowering patients to prepare crisp 1-page doctor-visit symptom timelines, medication/allergy cards, and prioritized top-3 questions so nothing gets missed during rushed 15-minute medical appointments. Use before clinic visits, specialist referrals, or second opinions. (Patient navigation only—not medical diagnosis.)
---

# Doctor Visit Prep & Symptom Timeline Mastery

Most primary-care appointments last **15 minutes**—walking in with a clean 1-page timeline turns scattered symptoms into clear, actionable conversations with your clinician. *(Strictly patient navigation & literacy; never substitutes for medical diagnosis or emergency care. Call emergency services immediately for chest pain, trouble breathing, stroke signs, severe bleeding, or acute crisis.)*

## 1. The 1-Page Visit Brief (OPQRST + Meds + Top 3 Questions)

Organize symptoms clearly before the visit:
- **O — Onset**: Exact date/week it started + gradual vs. sudden.
- **P — Provocation / Relief**: What reliably makes it worse vs. better (food, posture, time of day, rest, OTC meds).
- **Q — Quality**: Sharp, dull ache, burning, throbbing, tingling, intermittent vs. constant.
- **R — Region / Radiation**: Exact location and whether it spreads.
- **S — Severity & Daily Impact**: Concrete impact beats abstract `1–10` numbers (*"Wakes me up 3×/night; cannot walk 2 blocks without stopping"*).
- **T — Timeline & Med List**: Exact names, doses, frequency of ALL prescriptions, OTCs, vitamins, and supplements + known drug allergies!
- **Top 3 Questions Ranked #1 to #3**: Ask your #1 worry in the **first 3 minutes**, not as the doctor grabs the doorknob!

Consult `references/doctor-visit-one-pager.md` for a printable appointment sheet.

### Reference: `health-doctor-visit-prep-and-timelines/references/doctor-visit-one-pager.md`

# Printable 15-Minute Doctor Visit One-Pager

```markdown
### Visit Goal: [1-sentence primary concern]
- **Symptom Timeline (OPQRST):** Started [date] | Triggers: [...] | Relief: [...] | Daily Impact: [...]
- **Current Meds & Supplements:** [Name + Dose + Schedule] | **Allergies:** [...]
- **Top 3 Questions:**
  1. What are the top 2–3 possibilities you're considering, and what rules them in or out?
  2. What specific red-flag symptoms mean I should seek urgent care sooner?
  3. What is the exact follow-up plan if this doesn't improve in [X] weeks?
```
*(Tip: Ask permission to jot down notes or bring a trusted friend/family member to complex specialist visits!)*

---

<!-- SKILL: health-labs-records-and-questions -->

---
name: health-labs-records-and-questions
description: Plain-English translation of lab reports, radiology summaries, and clinical notes into clear literacy explanations plus smart follow-up questions for your doctor, without diagnosing or prescribing. Use when reading confusing medical portal results before a follow-up visit.
---

# Lab Reports & Medical Records Literacy

Patient portals now release complex lab and imaging reports before your doctor calls—causing unnecessary panic over benign jargon! Translate medical terms into calm plain English and focused follow-up questions.

## 1. Safe Literacy Protocol (Translate, Contextualize, Never Diagnose!)

1. **Decode Terminology Plainly**: Explain what each biomarker or imaging phrase *generally measures* (e.g., *unremarkable* = normal/nothing concerning; *incidentaloma* = unplanned minor finding spotted by chance; *benign* = non-cancerous; *differential* = possibilities being ruled out, NOT a confirmed diagnosis!).
2. **Explain Reference Ranges Honestly**: A value barely outside a lab's standard reference interval is often normal variation, hydration/fasting effects, or lab-specific—trends over time matter more than a single isolated flag.
3. **Generate Targeted Clinician Questions**: Pair every flagged result with `2–3` calm, specific questions for the ordering clinician (*"Does this slight elevation warrant repeating in 3 months, or is it expected given medication X?"*).
4. **Never Tell a User to Stop or Change Prescribed Medication**: Always direct dosage/medication changes strictly to their prescribing clinician or pharmacist!

Consult `references/common-medical-jargon-decoder.md` for plain-English portal translations.

### Reference: `health-labs-records-and-questions/references/common-medical-jargon-decoder.md`

# Plain-English Medical Portal Jargon Decoder

| Portal Term | Plain-English Meaning |
| :--- | :--- |
| **Unremarkable / Negative / Normal** | Good news — nothing abnormal seen! |
| **Acute vs. Chronic** | Sudden/recent onset vs. long-standing/ongoing |
| **Idiopathic** | No specific single external cause identified |
| **Differential Diagnosis** | List of possible explanations being investigated (not a final verdict) |
| **Artifact (Imaging/ECG)** | Technical glitch/movement blur on the scan, not a body problem |
| **Correlate Clinically** | Radiologist/lab telling your doctor to weigh this alongside your real symptoms |

---

