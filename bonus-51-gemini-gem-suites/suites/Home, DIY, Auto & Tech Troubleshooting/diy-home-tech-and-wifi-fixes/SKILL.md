---
name: diy-home-tech-and-wifi-fixes
description: Practical home tech troubleshooting covering Wi-Fi/router/mesh optimization, isolating ISP vs. router vs. device faults, recovering slow PCs/phones, 3-2-1 backup protection, and basic home network hygiene. Use when fixing everyday internet, computer, phone, printer, or smart-home problems.
---

# Home Tech, Wi-Fi & Device Troubleshooting

Diagnose tech glitches in minutes using **binary fault isolation** instead of randomly rebooting devices for an hour.

## 1. Fast Internet / Wi-Fi Isolation Ladder

1. **One Device or All Devices?** If only your laptop fails while your phone works on Wi-Fi → device Wi-Fi/DNS issue (forget & rejoin network, flush DNS, restart device).
2. **Wired Ethernet vs. Wi-Fi?** Plug a computer directly into the router/modem: if wired hits full speed while Wi-Fi crawls → Wi-Fi placement/channel congestion (move router off the floor and out of closets/behind TVs; separate or optimize 5/6 GHz vs. 2.4 GHz; add wired-backhaul mesh node).
3. **Clean Modem/Router Power Cycle**: Unplug **both** modem and router → wait 30s → plug in **modem first** (wait 2 min until online light is solid) → plug in **router second**.
4. **Fast DNS Swap**: Switching unreliable ISP DNS to `1.1.1.1` (Cloudflare) or `8.8.8.8` (Google) often fixes sluggish page lookups instantly.

## 2. Recovering Slow Computers & Protecting Data

- **Top 3 Slow-PC Culprits**: SSD `>90%` full (keep `15–20%` free!), bloated startup apps (disable unnecessary launch items in Task Manager / Login Items), and choked cooling vents/dust causing thermal throttling.
- **The 3-2-1 Backup Rule (Ransomware & Dead-Drive Insurance)**: `3` copies of irreplaceable photos/files, on `2` different media (e.g., laptop + external USB drive), with `1` copy off-site (encrypted cloud).

Consult `references/tech-triage-quick-fixes.md` for printer, battery, and smart-home fixes.
