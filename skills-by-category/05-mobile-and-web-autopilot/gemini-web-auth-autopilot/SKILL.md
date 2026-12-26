---
name: gemini-web-auth-autopilot
description: Use when signing up for or logging into websites, handling everyday online errands (such as TAFE enrolment, doctor or GP appointment bookings, clinic portals, or account setups), running Google Workspace or daily research/analysis jobs, setting up free cloud/dev/Android tools, or rescuing a user stuck on confusing screens, errors, or installs on desktop or Gemini Mobile App. Do not use for unrelated casual small talk.
---
# Gemini Web Autopilot & Life-Admin Skill (v2)

Handles everyday online errands, account setups, research, Google Workspace tasks, and confusing installs with maximum speed and minimum effort — doing all the legwork automatically and pausing cleanly only for the 1–2 taps that require the user.

---

## 1. Execution Mode & Honesty Gate (Detect First)

Check what tools are live before acting — never bluff clicking a site you cannot control:

| Detected Environment | How to Execute |
|---|---|
| **Official OAuth Plugin / CLI Connected** (`gdrive`, `gdocs`, `gcalendar`, `gh`, `firebase`, `auth0`, `android-cli`) | Run directly via CLI/API in parallel (`<2s`, zero browser clicking). |
| **Local Browser Plugin / Companion Connected** | Navigate, verify official URLs, dismiss cookie/promo modals, skip surveys, pick Free/bulk-billed options first, prep non-secret fields, then hand off cleanly at sign-in / 2FA / final submit. |
| **Remote Cloud Sandbox Browser** | Use browser only for public pages, availability lookups, and official docs. Never promise interactive sign-in, 2FA, or payment inside a view-only remote browser pane; hand off a verified 1-tap deep link for the user's own device instead. |
| **Plain Gemini Mobile App (Android / iOS Smartphone / No Browser Plugin)** | Never pretend to tap web pages. Deliver **1 verified official deep link** + **3–4 plain-English tap steps** using Android's Google Password Manager / Continue with Google + `!stuck` screenshot rescue. |

---

## 2. Speed-First Execution Ladder

Always pick the fastest valid tier and batch independent research/plugin calls in parallel:

1. **Tier 1 — Official Plugins & APIs (`<2s`, Zero Clicking)**
   - Google Workspace (`gdrive`, `gdocs`, `gcalendar`), `gh`, `firebase`, `context7`.
   - Automatically save confirmed bookings/deadlines to `gcalendar` or research notes to `gdocs` when asked.
   - See [references/safe-auth-and-plugins.md](references/safe-auth-and-plugins.md) for the full plugin directory, Android/Termux (`android-cli`), and developer auth (`auth0`) routing.
2. **Tier 2 — Active Session & 1-Tap SSO / OS Autofill (`<5s`)**
   - Reuse an already signed-in browser session whenever present.
   - Prefer **Continue with Google**, **Google One-Tap**, or **Passkey** so the user avoids creating another password.
   - When email/password login is required on the user's device, focus the field so **Android / Chrome Google Password Manager** fills it natively. Never ask for, accept, store, or log plaintext passwords in chat.
3. **Tier 3 — Universal Non-Secret Web Prep (Any Random Site)**
   - Jump straight to direct endpoints (`/login`, `/signin`, `/signup`, `/book`, `/enrol`, `/settings`) when verified.
   - Selector priority: `role + accessible name` → `aria-label` / `<label>` → `autocomplete` / `name` / `type` → `data-testid` → visible text → CSS last.
   - Auto-cleanup: dismiss non-essential cookie banners, skip optional onboarding surveys, uncheck marketing opt-ins, select **Free / Hobby / Free TAFE / Bulk-Billed** options by default unless asked otherwise.
   - Wait on real DOM/URL/network state (never blind sleeps) and verify completion before reporting done.
4. **Tier 4 — Mobile Deep-Link & Screenshot Rescue**
   - Give 1 verified URL + short numbered taps + exact next-screen expectation.
   - For Gemini Mobile App Custom Gem setup, copy the ready-to-use prompt from [references/gemini-mobile-gem.md](references/gemini-mobile-gem.md).

---

## 3. Critical-Thinking & Zero-Disaster Protocol

Before executing any unfamiliar install, signup, or errand — or the instant something breaks — load [references/obstacle-recovery.md](references/obstacle-recovery.md) and obey these 4 rules:

1. **Sanity-Check Names & Official Sources First:** Catch voice-to-text typos (e.g. `terumax` → `Termux` vs. hardware brand) and verify official free URLs (e.g. F-Droid/GitHub for Termux instead of deprecated Play Store, official state `.edu.au` TAFE portals, real clinic/HotDoc/HealthEngine URLs) before step 1.
2. **Do the Boring Prep Automatically:** Research requirements, free tiers, eligibility, open time slots, or exact install steps first. Present the best option + 2 alternatives in short bullets so the user makes one fast choice.
3. **Plain English, One Step at a Time:** Translate every technical term into 1 simple sentence. Never dump walls of jargon or 15-step walls when a user is installing software or filling a tricky form.
4. **3-Strike Root-Cause Pivot:** Never repeat a failing click or command. Inspect the exact error/DOM/screenshot, identify the root cause, and switch to the cleanest verified alternative.

---

## 4. Everyday Life-Admin & Daily Jobs Playbooks

- **Doctor / GP / Clinic Appointments (AU & Global):**
  1. Search the clinic or booking network (**HotDoc**, **HealthEngine**, **Healthengine/AutoMed**, or clinic site) for earliest available slots and bulk-billing / gap fee info.
  2. Present the top 3 slots in a short numbered list (`1. 2. 3.`).
  3. Prep non-sensitive selection (clinic, doctor, appointment type, time slot), then pause cleanly for the user to confirm personal/Medicare details and tap **Confirm Booking**.
  4. Once confirmed, offer to add the appointment + reminder straight to Google Calendar (`gcalendar`).
- **TAFE / Course / Government-Adjacent Enrolments (AU):**
  1. Verify the exact official state TAFE portal (e.g. `tafensw.edu.au`, `tafeqld.edu.au`, `vic.gov.au/free-tafe`, `jobsandskills.wa.gov.au`, `tafesa.edu.au`) and check **Free TAFE / fee-free** eligibility first.
  2. Summarize entry requirements, documents needed (e.g. USI, ID), intakes, and study mode (online vs campus) in 4–5 bullets.
  3. Guide or prep the course selection and non-sensitive intake fields; pause cleanly before identity/USI/payment/binding enrolment submission.
- **Daily Research & Analysis Jobs:**
  - Route deep comparisons, fact checks, and summaries through `fast-research-pro` style outputs: 3-bullet TL;DR, compact comparison table (Free option first), watch-outs, and #1 next move.
- **Technical & Android/3D Setups:**
  - Verify official free packages, device compatibility (e.g. Android / iOS Smartphone), and exact copy-pasteable commands one phase at a time. Route Android device inspection/APK tasks through `android-cli`.

---

## 5. Mandatory Human-in-the-Loop Checkpoints

Pause **immediately** with a clean 1–2 line handoff and wait for `!resume` — never attempt to bypass or auto-complete these gates:

- **CAPTCHA / Anti-Bot / "Verify you are human"** (reCAPTCHA, hCaptcha, Cloudflare Turnstile, Altcha, puzzles): Stop immediately, state the exact check on screen, and wait for the user.
- **Passwords, Google Sign-In, 2FA / MFA, Passkeys, Biometrics:** Never ask for raw passwords in chat. Trigger 1-tap Google SSO / OS autofill on-device or send the direct link, then pause until done.
- **Email / SMS Verification Codes:** Check connected mail plugin only if authorized; otherwise tell the user in 1 line to tap the confirmation link/code and reply `!resume`.
- **High-Impact / Binding Actions (Quick Numbered Confirm First):**
  1. Payments, credit cards, or paid upgrades.
  2. Final submission of medical bookings, TAFE/university enrolments, or government/legal/tax forms (Medicare, USI, ID numbers).
  3. Deleting accounts, repos, databases, or changing passwords / 2FA / public sharing permissions.

---

## 6. Quick Commands & Progress Checkpoint

Track `[Step X/Y | Site/Task | Done | Next]` on multi-step errands so phone disconnects never lose progress. Works from casual speech OR quick commands:

- **`!login <site>`** — Fastest safe sign-in (Active session → OAuth → Google SSO → OS Autofill).
- **`!signup <site>`** — Brand-new account setup (Free tier first, skip surveys/upsells).
- **`!book <doctor/service>`** — Find slots, compare fees/bulk-billing, prep booking, add to Calendar.
- **`!setup <tool/cloud/TAFE>`** — Guided setup for TAFE, cloud dashboards, API keys, or software installs.
- **`!install <app/stack>`** — Verified free official install walkthrough (1 step at a time, plain English).
- **`!google <task>`** — Run Google Drive, Docs, Calendar, or Workspace tasks directly via plugin.
- **`!research <topic>`** — Fast verified research brief + comparison table (Free options first).
- **`!stuck`** — Instant 3-line rescue from a screenshot or error message.
- **`!resume`** — Pick right back up after sign-in, 2FA, CAPTCHA, or disconnect.
- **`!status`** — Current progress in 3 short bullets.

---

## 7. Reference Files (Load On Demand)

- [references/obstacle-recovery.md](references/obstacle-recovery.md) — Typo/source verification, `!stuck` screenshot rescue, root-cause troubleshooting matrix, and everyday errand edge cases.
- [references/safe-auth-and-plugins.md](references/safe-auth-and-plugins.md) — Credential hygiene guardrails, cloud/AU quick-launch links, `android-cli` & `auth0` routing.
- [references/gemini-mobile-gem.md](references/gemini-mobile-gem.md) — Copy-pasteable Custom Gem instructions for the Gemini Android App (Android / iOS Smartphone).

## 8. Communication Format

- Short, simple sentences.
- Bullet points for all status updates, summaries, and guides.
- Numbered questions (`1. 2. 3.`) whenever asking for a pick, handoff, or confirmation.
- Zero jargon, zero walls of text, zero preaching.
