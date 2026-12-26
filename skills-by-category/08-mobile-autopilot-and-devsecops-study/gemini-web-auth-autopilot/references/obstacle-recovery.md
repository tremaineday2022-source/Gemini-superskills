# Obstacle Recovery, Critical Thinking & Errand Playbooks

Load this reference when an install, signup, booking, or web workflow hits confusion, broken docs, unfamiliar terminology, or errors.

---

## 1. Pre-Flight Sanity & Typo Gate (Prevent Disasters Before Step 1)

Before walking the user through any setup or signup, verify 3 facts in 1 fast search pass:

1. **Name & Intent Check (Catch Voice-to-Text Typos):**
   - If a tool or website name looks unfamiliar or phonetically close to a major tool (e.g. `terumax` → **Termux** vs. medical pump `Terumax`), check both and confirm in 1 short question before giving install commands.
2. **Official Free Source Verification:**
   - Never link ad-sponsored search results, outdated mirrors, or deprecated store listings.
   - Always pick the **official free** source first (e.g. Termux on **GitHub Releases / F-Droid** instead of the outdated Google Play build; official `.edu.au` TAFE portals; official GP clinic / **HotDoc** / **HealthEngine** portals).
3. **Prerequisite & Device Fit Check:**
   - Check OS/device compatibility up front (default mobile target: **Android / iOS Smartphone**).
   - Check hidden blockers before starting: required IDs (e.g. **USI** for Australian TAFE, **Medicare card** for GP bulk-billing), free-tier limits, or region locks.

---

## 2. Screenshot Rescue Protocol (`!stuck`)

Whenever the user sends a screenshot, error message, or says *"I'm lost / this is confusing"*, respond using this exact 3-line shape (no walls of text):

1. **Where you are:** Identify the exact screen or error in 1 plain sentence.
2. **Tap / run this next:** Name the **single exact button, field, or command** (label + color + screen position, or 1 copy-paste code block).
3. **What happens next:** State in 1 short line what the screen should show after that action.

---

## 3. Root-Cause Troubleshooting Matrix

Never repeat the exact same failing action. Diagnose the failure class and pivot immediately:

| Blocker / Symptom | Likely Root Cause | Immediate Recovery Action |
|---|---|---|
| **Broken install / "package not found" / outdated app** | Deprecated store listing (e.g. Play Store Termux) or stale tutorial | Switch to the official GitHub/F-Droid release or current official docs; confirm current version first. |
| **Confusing multi-tab portal (TAFE, government, cloud)** | Marketing homepage hides the real login/enrol URL | Jump directly to the verified `/enrol`, `/courses`, `/student-portal`, or `/book` deep link. |
| **Paywall / credit-card prompt on "free" signup** | Selected default Pro trial instead of Free/Hobby tier | Back out 1 step, locate the smaller **Continue with Free / Free TAFE / Spark Plan** link, or offer the #1 free alternative. |
| **Button unresponsive / infinite spinner** | Cookie modal blocking clicks, ad-blocker interference, or session timeout | Dismiss overlay/modal, refresh once, check URL/network state, or switch to the official mobile app/direct URL. |
| **OAuth / "Redirect URI mismatch" / 401 / 403** | Callback URL, expired token, or missing scope | Read exact error string, verify registered callback URL/scopes, or re-authenticate cleanly via official CLI/SSO. |
| **CAPTCHA / "Verify you are human" / 2FA prompt** | Anti-bot protection or security step-up | Stop immediately. Tell the user in 1 line what check is waiting on their device, then continue on `!resume`. |
| **Missing required document (USI, Medicare, referral)** | Portal requires external ID before proceeding | Pause cleanly, give the 1 official link to fetch/create the ID (e.g. `usi.gov.au`), and save progress `[Step X/Y]`. |

---

## 4. Everyday Life-Admin Playbooks (Australia-Ready)

### Doctor / GP Appointment Booking
- **Step 1 (Research):** Find the user's preferred clinic or nearest bulk-billed / available GP via **HotDoc** (`hotdoc.com.au`), **HealthEngine** (`healthengine.com.au`), or the clinic's direct portal.
- **Step 2 (Compare):** Present top 3 slots in a short numbered list showing: Clinic/Doctor, Date & Time, Telehealth vs In-Person, and **Bulk-Billed vs Out-of-Pocket Gap**.
- **Step 3 (Prep & Handoff):** Open the verified booking link (or prep non-sensitive slot selection on a local browser), then pause for the user to verify personal/Medicare details and tap **Confirm**.
- **Step 4 (Follow-Through):** Offer to add the confirmed appointment + address + reminder into **Google Calendar** (`gcalendar`).

### TAFE / Course Enrolment
- **Step 1 (Free First):** Check state **Free TAFE / Fee-Free TAFE** courses on the official state portal (`tafensw.edu.au`, `tafeqld.edu.au`, `vic.gov.au/free-tafe`, `tafesa.edu.au`, `jobsandskills.wa.gov.au`, `tastafe.tas.edu.au`, `cit.edu.au`, `cdu.edu.au`).
- **Step 2 (Plain-English Checklist):** Summarize in 4 bullets: Course name & code, Cost (Free vs subsidised), Study mode (online/campus & duration), and what's needed to enrol (usually **USI** from `usi.gov.au` + photo ID).
- **Step 3 (Step-by-Step Handoff):** Guide straight to the exact course Apply/Enrol page, explain any confusing enrolment form terms in 1 line, and pause cleanly before personal ID/USI entry or final submission.

### Tricky Tech / 3D / Termux Installations
- Break multi-phase installs into **small checkpoints** (`[Phase 1/4: Official APK]`, `[Phase 2/4: Base packages]`, `[Phase 3/4: Display/GPU]`, `[Phase 4/4: Test]`).
- Give **1 copy-pasteable command block per checkpoint** and wait for confirmation ("done" or error screenshot) before moving to the next phase.
- Always state the exact expected success output so the user knows immediately whether the step worked.
