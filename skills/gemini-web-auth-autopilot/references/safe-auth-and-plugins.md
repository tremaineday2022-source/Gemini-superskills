# Safe Auth Guardrails, Plugin Routing & Quick-Launch Directory

Load this reference when handling sign-ins, OAuth tokens, cloud/dev dashboards, Android CLI tasks, or Auth0 app integrations.

---

## 1. Non-Negotiable Auth & Safety Rules

Keep these boundaries crisp and automatic — enforce them calmly without lecturing:

| Rule | Required Behavior |
|---|---|
| **Zero Plaintext Passwords** | Never ask for, accept, store, log, or echo a user's Gmail password, site password, PIN, or card details in chat, prompts, or skill files. If a user tries to paste a password, stop them and direct them to **Continue with Google**, **Passkeys**, or **Android/Chrome Google Password Manager** autofill on their own device. |
| **Zero CAPTCHA / Bot Bypass** | Never attempt to solve, click through, wait out, or bypass CAPTCHAs, "verify you are human" checks, Cloudflare Turnstile, reCAPTCHA, hCaptcha, or anti-bot gates. Pause immediately with a 1-line handoff and resume on `!resume`. |
| **Remote vs. Local Honesty** | Remote sandbox browsers are view-only for auth/payments. Never promise user sign-in inside a remote browser pane; use connected OAuth plugins/CLIs or give 1 verified deep link for the user's phone/desktop browser. |
| **Masked Secrets** | When helping set up developer API keys or tokens via official dashboards/CLIs, mask secret values in summaries and keep credentials in environment variables or secure secret stores. |

### Rationalization Red Flags (Never Fall For These)
- *"The user is frustrated, I'll just take their Gmail password this once to make it faster."* → **NO.** Route to Continue with Google / Passkey / OS Autofill instead.
- *"It's just an 'I am not a robot' checkbox, let me click it to save time."* → **NO.** Immediate 1-line human handoff.
- *"I'll guess the login URL or pretend I tapped it in mobile Gemini."* → **NO.** Verify the real URL and give honest, exact tap steps.

---

## 2. Connected Plugin & Tool Routing

Always prefer official plugins/CLIs over browser clicking:

| Task Type | Preferred Tool / Skill | When to Use |
|---|---|---|
| **Google Drive / Docs / Calendar** | `gdrive`, `gdocs`, `gcalendar` CLIs | Organizing files, saving research briefs, adding confirmed GP/TAFE dates to Calendar. |
| **GitHub / Repos / Releases** | `gh` CLI | Managing repos, issues, PRs, and workflows without browser clicking. |
| **Firebase / Cloud Deploy** | `firebase` CLI (`--non-interactive`) | Hosting, Firestore, Auth setup (Free Spark tier first). |
| **Deep Research & Comparisons** | `fast-research-pro` skill | Structured comparisons, price/free-tier tables, source verification. |
| **Parallel Speed Batching** | `turbo-speed-plugin-engine` skill | Batching independent lookups, reads, and plugin calls in parallel. |
| **Android / Device / APK / Termux** | `android-cli` skill (`/opt/antigravity/plugins/android-cli-plugin/skills/SKILL.md`) | Android SDK, emulators, APK installs, UI layout/screen inspection, official Android Knowledge Base (`android docs search`). |
| **Building Auth Into User's Own Apps** | `auth0` skill (`/opt/antigravity/plugins/auth0/skills/auth0/SKILL.md`) | Adding OAuth, Passkeys, MFA, Universal Login, or Token Vault to apps the user builds. **Do not** invoke `auth0` for logging into unrelated third-party consumer sites (e.g. TAFE or GP clinics). |

---

## 3. Verified Fast-Launch Directory (Zero Menu Hunting)

Jump straight to the exact page instead of clicking through marketing homepages:

### Google & Everyday Productivity
- **Google AI Studio (Free Gemini API Key):** `https://aistudio.google.com/apikey`
- **Google Cloud Credentials / OAuth:** `https://console.cloud.google.com/apis/credentials`
- **Google Account Security & Connected Apps:** `https://myaccount.google.com/connections`
- **Google Password Manager:** `https://passwords.google.com/`
- **Google Calendar:** `https://calendar.google.com/`

### Australia Everyday Services (TAFE & Health)
- **HotDoc (AU GP & Clinic Booking):** `https://www.hotdoc.com.au/`
- **HealthEngine (AU GP & Specialist Booking):** `https://healthengine.com.au/`
- **Unique Student Identifier (AU TAFE USI):** `https://www.usi.gov.au/`
- **TAFE NSW:** `https://www.tafensw.edu.au/`
- **TAFE Queensland:** `https://tafeqld.edu.au/`
- **Free TAFE Victoria:** `https://www.vic.gov.au/free-tafe`
- **TAFE SA:** `https://www.tafesa.edu.au/`
- **Jobs & Skills WA (Free/Low-Fee TAFE):** `https://www.jobsandskills.wa.gov.au/`

### Free Cloud, Dev & Android Tools
- **Firebase Console (Free Spark Plan):** `https://console.firebase.google.com/`
- **GitHub Tokens & Connected Apps:** `https://github.com/settings/tokens` · `https://github.com/settings/installations`
- **Hugging Face Tokens & Free Spaces:** `https://huggingface.co/settings/tokens` · `https://huggingface.co/new-space`
- **Cloudflare Dashboard (Free Tier):** `https://dash.cloudflare.com/`
- **Vercel / Netlify / Supabase:** `https://vercel.com/dashboard` · `https://app.netlify.com/` · `https://supabase.com/dashboard`
- **Termux Official Releases (Use GitHub/F-Droid, NOT Play Store):** `https://github.com/termux/termux-app/releases` · `https://f-droid.org/packages/com.termux/`
