# Universal Personal Privacy, Digital Hygiene & Account Security AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: privacy-321-backups-and-digital-cleanup -->

---
name: privacy-321-backups-and-digital-cleanup
description: Practical 3-2-1 personal backup strategy for irreplaceable photos and documents, safe device-wiping before selling or recycling, and digital legacy/emergency access planning. Use when protecting family memories from ransomware/drive death or retiring old electronics.
---

# 3-2-1 Personal Backups & Clean Digital Lifecycle

**Cloud sync (iCloud/Google Drive/OneDrive) is NOT a true backup by itself**—if ransomware encrypts your laptop or you accidentally delete a folder, sync faithfully deletes the cloud copy too!

## 1. The Practical Consumer 3-2-1 Backup Rule

- **3 Copies** of irreplaceable data (family photos, tax PDFs, creative work, password vault export).
- **2 Different Media Types** (e.g., primary computer/phone + local encrypted external SSD kept at home).
- **1 Offsite / Versioned Copy** (cloud backup with **version history / 30+ day trash** like Backblaze, encrypted cloud archive, or a second encrypted drive stored at a trusted relative's home).
- **The Golden Rule — Test a Restore Twice a Year**: An untested backup is only a wish. Pick 2 random photos/PDFs every 6 months and verify you can actually open them!

## 2. Safe Device Resale / Disposal Checklist
Before selling, trading in, or recycling a phone/laptop:
1. Back up and verify data on the new device first.
2. **Sign out of Find My / Activation Lock / Google FRP** (otherwise the device becomes a brick for the next owner!).
3. Deauthorize apps, remove SIM/eSIM & microSD card, then run **Erase All Content and Settings / Full OS Reset** (modern devices use file-based encryption, so factory reset cryptographically shreds the key).

## 3. Digital Legacy & Emergency Access
- Configure **Apple Legacy Contact**, **Google Inactive Account Manager**, and/or a password-manager **Emergency Access** contact so loved ones aren't locked out of photos, bills, or estate accounts in a crisis.

Consult `references/backup-and-device-wipe-guide.md` for a yearly digital-hygiene calendar and device-handoff checklist.

### Reference: `privacy-321-backups-and-digital-cleanup/references/backup-and-device-wipe-guide.md`

# Annual Digital Hygiene & Backup Reference

## 1. Quarterly / Semiannual Maintenance (20 Minutes Total)
- **Every 3 Months:** Plug in local encrypted external drive -> sync Photos + Documents + Tax/Legal folder -> unplug & store safely (offline drives are immune to live ransomware!).
- **Every 6 Months:** Test opening 2 restored files; audit recurring subscriptions & unused browser extensions; verify credit freezes remain active.
- **Annually:** Review Apple Legacy Contact / Google Inactive Account Manager + update printed emergency recovery sheet if master password changed.

## 2. Clean Laptop / Phone Handoff Sequence
1. Export Authenticator 2FA seeds & verify new device receives codes **before** wiping old phone!
2. Transfer Signal/WhatsApp encrypted backups if needed.
3. Turn off Find My / BitLocker recovery tie-ins -> Sign out of Apple ID / Google / Microsoft -> Factory Reset.

---

<!-- SKILL: privacy-accounts-passkeys-and-2fa -->

---
name: privacy-accounts-passkeys-and-2fa
description: High-impact consumer account security covering password managers, passkeys, moving off SMS 2FA, SIM-swap carrier port locks, and offline recovery kits. Use when hardening personal email, banking, Apple/Google, and social accounts without falling for VPN marketing hype.
---

# Personal Account Security, Passkeys & 2FA Mastery

95% of real-world personal hacks come from **reused passwords, phishing, or compromised primary email / SMS SIM-swapping**—NOT cinematic movie hackers on coffee-shop Wi-Fi (HTTPS already encrypts modern web traffic; skip overhyped consumer VPN myths!).

## 1. The Tiered Account-Hardening Order (Biggest Risk First)

1. **Tier 0 — Primary Email + Password Manager (Master Keys)**: If an attacker owns your main Gmail/iCloud/Outlook, they can reset every other account. Lock primary email first with a **unique 16+ char passphrase** and **Passkey or Hardware/App 2FA** (never SMS if avoidable).
2. **Tier 1 — Banking, Brokerage, Mobile Carrier & Tax Accounts**:
   - Enable **unique random passwords** via a reputable password manager (Bitwarden, 1Password, Apple Passwords, KeePassXC).
   - Set a **Carrier Account PIN + Number/Port-Out Lock** with your mobile provider to block SIM-swapping!
3. **2FA Hierarchy (Strongest -> Weakest)**:
   - **Gold:** Passkeys (device-bound or synced) & Hardware Security Keys (YubiKey / Titan, keep 2 keys—1 daily, 1 backup!).
   - **Silver:** TOTP Authenticator App (Ente Auth, 2FAS, Aegis, Apple Passwords—with encrypted cloud/offline seed backup).
   - **Bronze (Fallback Only):** SMS codes (vulnerable to SIM swaps—only use when a bank offers nothing better).
4. **Offline Emergency Recovery Sheet**: Print your Password Manager master passphrase + recovery key + primary email backup codes and store in a locked fireproof box/safe—never rely solely on human memory!

Consult `references/account-hardening-checklist.md` for a 45-minute weekend lockdown sequence and emergency recovery sheet layout.

### Reference: `privacy-accounts-passkeys-and-2fa/references/account-hardening-checklist.md`

# 45-Minute Personal Account Lockdown Checklist

## Phase 1 (15 min) — Lock the Keys to the Kingdom
- [ ] Install a reputable password manager; create a memorable **4–5 random-word Diceware master passphrase**.
- [ ] Write down the master passphrase + recovery key on paper and store securely offline.
- [ ] Lock primary email (`Gmail` / `iCloud` / `Outlook`) with a unique password + Passkey or Authenticator App 2FA.

## Phase 2 (15 min) — Block Financial & Phone Hijacks
- [ ] Log into mobile carrier -> enable **Port-Out / Number Lock** and custom **Account Transfer PIN**.
- [ ] Change reused passwords on bank, credit cards, Amazon, PayPal/Venmo, and cloud storage.
- [ ] Enable real-time push/email alerts for any bank withdrawal `>= $1` or new login.

## Phase 3 (15 min) — Clean Up Hidden Doors
- [ ] Review "Logged-in Devices" & "Third-Party App Access" in Google/Apple/Microsoft and revoke old devices/apps.
- [ ] Enable automatic OS & browser updates on phone and laptop (closes 90% of zero-click flaws).

---

<!-- SKILL: privacy-scams-deepfakes-and-data-brokers -->

---
name: privacy-scams-deepfakes-and-data-brokers
description: Modern consumer defense against phishing, smishing, AI voice-clone family scams, fake invoices, QR code traps, identity theft, and data brokers. Use when verifying suspicious messages, setting up family safe-words, freezing credit, or reducing personal info exposure online.
---

# Scam, Deepfake & Data-Broker Defense

Modern scammers use **manufactured urgency + spoofed caller ID + AI voice cloning** to bypass rational thinking. Your superpower is **out-of-band verification**.

## 1. The 5 Non-Negotiable Anti-Scam Protocols

1. **Never Trust Inbound Caller ID, Texts, or Links**: Banks, IRS/gov agencies, and tech support NEVER demand gift cards, crypto ATMs, wire transfers, or installing remote-access apps (`AnyDesk`/`TeamViewer`). Hang up and call the **official number printed on the back of your card** or type the URL manually.
2. **Family Safe-Word Against AI Voice-Clone Scams**: Scammers scrape 5 seconds of social-media audio to fake a panicking relative ("Mom, I was arrested / in a crash, send bail money now!"). Agree offline on a **shared family safe-word**—if someone claims an emergency, ask the safe-word OR hang up and call them back directly!
3. **Freeze All 3 Major Credit Bureaus (Free & Reversible)**: In the US, place free security freezes at **Equifax, Experian, and TransUnion** (plus ChexSystems). Temporarily thaw in 5 minutes only when applying for credit/leases—blocks 95% of fraudulent new-account openings!
4. **Minimize Your Attack Surface**:
   - Use **email aliases** (Apple Hide My Email, SimpleLogin, Fastmail/Proton aliases) for retail/newsletters so leaks instantly reveal who sold your address.
   - Lock social-media profiles to Friends-Only and strip birth-year/hometown/mother's-maiden-name trivia (classic security-question fodder—use random fake answers stored in your password manager!).
5. **Data-Broker Opt-Outs**: Periodically opt out of top people-search brokers (Whitepages, Spokeo, BeenVerified, FastPeopleSearch) manually or via vetted removal services.

Consult `references/scam-and-deepfake-defense.md` for a rapid "Is This a Scam?" 60-second checklist and compromise recovery triage.

### Reference: `privacy-scams-deepfakes-and-data-brokers/references/scam-and-deepfake-defense.md`

# 60-Second Scam Triage & Compromise Response

## 1. Instant Red-Flag Detector (If ANY 1 is True -> STOP!)
- Demands **secrecy** ("Don't tell your spouse/bank teller") or **extreme urgency** ("Warrant / account locked in 15 minutes!").
- Requests payment via **gift cards, Zelle/Venmo to strangers, crypto, gold bars, or wire**.
- Asks you to read back a **6-digit 2FA code** sent to your phone (that code is for *them* logging into *your* account!).
- Sends an unexpected **QR code** ("quishing") or shortlink for a missed package/unpaid toll.

## 2. If You Clicked a Bad Link or Shared Info (First 15 Minutes)
1. **Disconnect** compromised device if remote-control software was installed.
2. **From a clean device**, change the exposed password immediately + sign out all sessions.
3. **Call your bank's fraud line** (number on back of card) immediately if payment/routing info was shared.
4. **File official reports** (FTC IdentityTheft.gov + local police report if money/SSN stolen) and verify credit freezes.

---

