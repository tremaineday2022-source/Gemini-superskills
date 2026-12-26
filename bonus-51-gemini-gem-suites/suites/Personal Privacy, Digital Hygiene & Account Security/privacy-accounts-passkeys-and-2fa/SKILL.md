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
