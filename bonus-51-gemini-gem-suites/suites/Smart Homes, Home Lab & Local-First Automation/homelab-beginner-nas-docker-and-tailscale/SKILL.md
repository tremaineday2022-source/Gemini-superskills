---
name: homelab-beginner-nas-docker-and-tailscale
description: Safe, low-power beginner Home Lab architecture covering mini-PCs/NAS hardware, Docker Compose self-hosting (Home Assistant, Immich, Pi-hole), UPS battery backups, and zero-open-port remote access via Tailscale/WireGuard. Use when starting a personal home server safely.
---

# Safe Beginner Home Lab, Docker & Zero-Open-Port Access

You do **NOT** need a loud `$2,000` rackmount server drawing 250 watts! A quiet **`$150–$250` N100/N150 mini PC** (or Home Assistant Green + compact 2-bay NAS) idles at **`6–12 watts`** (`~$1/mo` electricity) and handles almost everything a household needs!

## 1. Five Golden Rules for a Stress-Free Home Lab

1. **ZERO Open Router Ports (Use Tailscale or WireGuard!):** NEVER port-forward SSH (`22`), Home Assistant (`8123`), or NAS admin panels directly to the public internet—automated bots scan and attack exposed ports within minutes! Install **Tailscale** (WireGuard mesh VPN) to reach every home service securely from your phone anywhere on Earth with **zero open firewall ports**!
2. **Plug Your Server & Router Into a `$60` UPS Battery Backup:** Sudden power flickers corrupt SQLite/PostgreSQL databases and NAS RAID arrays—configure graceful auto-shutdown on battery!
3. **Run Services via Declarative `docker-compose.yml`:** Keep all compose files in one Git-backed folder (`/srv/homelab/`) with pinned image tags (never blind `:latest` auto-updates that break breaking-change apps overnight!).
4. **High-Value Beginner Self-Hosted Stack:**
   - **Home Assistant:** Local smart-home brain
   - **AdGuard Home / Pi-hole:** Network-wide ad & tracker DNS blocking (keep secondary DNS fallback so internet doesn't break if server reboots!)
   - **Immich / Jellyfin:** Private Google-Photos-grade photo backup & local media streaming
5. **Automate Off-Box Backups FIRST:** Before tweaking anything, schedule automated encrypted backups of Home Assistant snapshots & Docker volumes to a separate drive/cloud (remember: **RAID is uptime redundancy, NOT a backup!**).

Consult `references/zero-open-port-homelab-guide.md` for a clean starter hardware budget and safe Docker Compose hygiene checklist.
