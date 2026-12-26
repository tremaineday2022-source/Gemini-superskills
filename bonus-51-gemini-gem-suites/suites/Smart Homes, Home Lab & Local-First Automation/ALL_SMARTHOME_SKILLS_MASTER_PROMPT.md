# Universal Smart Homes, Home Lab & Local-First Automation AI Skills

> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.

---

<!-- SKILL: homelab-beginner-nas-docker-and-tailscale -->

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

### Reference: `homelab-beginner-nas-docker-and-tailscale/references/zero-open-port-homelab-guide.md`

# Starter Home Lab Hardware & Security Hygiene

## 1. Quiet, Low-Power Starter Builds
| Tier | Hardware | Power Draw | Ideal Workload |
| :--- | :--- | :---: | :--- |
| **Plug & Play Smart Home** | Home Assistant Green + USB Zigbee/Thread stick | `~3 W` | Pure smart home, zero Linux admin |
| **Versatile Mini-Lab** | Intel N100/N150 Mini PC (`16GB RAM, 1TB NVMe`) | `~8–12 W` | HA + Immich + Jellyfin (QuickSync!) + AdGuard + Tailscale |
| **Family Media + Backup NAS** | 2-bay/4-bay NAS (RAID1/ZFS mirror) + UPS | `~20–35 W` | Multi-TB family photo/video archive + local 3-2-1 backups |

## 2. Hard Security Checklist
- [ ] Zero router port forwarding (`UPnP` disabled on router!).
- [ ] Remote access strictly via **Tailscale / WireGuard** (or Nabu Casa for Home Assistant).
- [ ] Automated weekly off-box encrypted backup tested once every 6 months.
- [ ] UPS battery backup protecting modem, router, and mini-PC/NAS.

---

<!-- SKILL: smarthome-local-protocols-and-hardware -->

---
name: smarthome-local-protocols-and-hardware
description: 2026 local-first smart-home architecture covering Matter 1.6, Thread 1.4, Zigbee 4.0, Z-Wave Long Range, Home Assistant hubs, and 2.4 GHz radio channel coexistence. Use when buying smart-home devices that keep working without cloud outages or subscriptions.
---

# Local-First Smart Home Protocols & Hardware (2026)

Never build your home around cloud-only Wi-Fi gadgets that become e-waste the day a vendor kills its servers or adds a `$9/mo` paywall! **Design local-first so lights, locks, and sensors respond in `< 100 ms` even when the internet is completely unplugged.**

## 1. Understand the Layers (Stop Confusing Matter & Thread!)
- **Matter (`1.6`) is an Application Language—NOT a wireless radio!** It runs *over* Thread, Wi-Fi, or Ethernet so one certified device works locally across Home Assistant, Apple Home, Google Home, and Alexa simultaneously.
- **Thread (`1.4`):** Modern IPv6 low-power mesh (`2.4 GHz`) built for Matter—self-healing with **no single coordinator point of failure** (needs at least one **Thread Border Router** such as an Apple TV/HomePod mini, Nest Hub, or dedicated HA radio).
- **Zigbee (`4.0` / 3.0):** Still the widest, most affordable catalog of battery sensors, buttons, and plugs (`2.4 GHz` mesh managed by a local USB coordinator via `Zigbee2MQTT` or `ZHA`).
- **Z-Wave (Long Range):** Sub-GHz (`908 MHz` US / `868 MHz` EU)—**zero 2.4 GHz Wi-Fi interference** and superior wall penetration for locks, switches, and detached garages!

## 2. Critical 2026 Hardware & RF Coexistence Rules
1. **Use Separate Dedicated Radios** for Zigbee and Thread (multi-protocol single-chip firmwares remain less stable than dedicated sticks!) and plug USB coordinators into a **`1–2 m` USB 2.0 extension cable** away from noisy USB 3.0 ports!
2. **Prevent 2.4 GHz Radio Collisions:** Pin your router's 2.4 GHz Wi-Fi to **Channel 1 or 6** (20 MHz width), and place Zigbee/Thread on **Channel 20 or 25** at the quiet upper end!
3. **Build Mesh Backbones First:** Battery sensors do NOT repeat signals—deploy mains-powered smart plugs/switches in each room *before* pairing battery sensors.

Consult `references/2026-matter-thread-zigbee-matrix.md` for a protocol-selection matrix and starter Home Assistant hardware picks.

### Reference: `smarthome-local-protocols-and-hardware/references/2026-matter-thread-zigbee-matrix.md`

# 2026 Smart-Home Protocol & Radio Coexistence Matrix

## 1. Protocol Comparison at a Glance
| Protocol | Band | Local Offline? | Best Use Cases | Key Requirement |
| :--- | :---: | :---: | :--- | :--- |
| **Matter-over-Thread** | `2.4 GHz` IPv6 | Yes | Future-proof multi-ecosystem lights, shades, sensors | Thread Border Router + IPv6 multicast LAN |
| **Zigbee (`Z2M`/`ZHA`)** | `2.4 GHz` | Yes | Cheapest wide catalog of sensors, buttons, relays | Dedicated USB Coordinator + mains routers |
| **Z-Wave / Z-Wave LR** | Sub-GHz | Yes | Smart locks, wall switches, thick walls/outbuildings | Z-Wave USB stick (strictly certified) |
| **Local Wi-Fi (`ESPHome`/Shelly)** | `2.4/5 GHz` | Yes | High-power smart plugs, cameras, mmWave presence | Keep off cloud via local API / IoT VLAN |

## 2. Clean 2.4 GHz Channel Pairing
- **Wi-Fi 2.4 GHz:** Channels `1` and `6` (never `11` if using Zigbee `25`!)
- **Zigbee:** Channel `25` (or `20`) | **Thread:** Channel `15` or `25` (keep separated from Zigbee!)

---

<!-- SKILL: smarthome-reliable-automations-and-ux -->

---
name: smarthome-reliable-automations-and-ux
description: Designing rock-solid, household-friendly smart-home automations using the Wall-Switch Fallback Rule, presence/mmWave debounce cooldowns, and manual-override respect. Use when building Home Assistant or Apple/Google automations that never annoy family or guests.
---

# Household-Friendly Smart-Home Automations & UX

The fastest way to make family and guests hate your smart home is turning basic light switches into fragile puzzles or plunging someone into darkness while they're sitting still reading!

## 1. The 5 Laws of Invisible, Beloved Automations

1. **The Wall-Switch Fallback Rule (Non-Negotiable!):** Every primary room light MUST work instantly via a physical wall switch **even if Home Assistant, Wi-Fi, or the router is completely powered off!** Prefer **hardwired smart switches/dimmers (Lutron Caseta, Inovelli, Zooz, Shelly relays)** over smart bulbs stuck behind dumb toggle switches!
2. **PIR Motion vs. mmWave Presence (Never Turn Off Lights on Still People!):**
   - Cheap PIR motion sensors only see *movement* -> pair with generous cooldown timers (`5–15 min` in living areas, `1–2 min` in hallways/closets) OR use **mmWave presence sensors** for offices/bathrooms so sitting still keeps lights on!
3. **Respect Manual Overrides & Sleep Modes:** If someone manually turns off a bedroom lamp or activates **"Guest Mode" / "Sleep Mode"**, suppress automatic motion triggers cleanly—never fight a human!
4. **Automate High-Value Boring Safety First:** Water-leak sensors under sinks/water heaters (instant phone alert + optional auto shutoff valve!), garage-door left-open alerts after 10 PM, and sunset porch lights deliver 10x more real value than gimmicky RGB party scenes.
5. **Write Clean State-Machine Automations:** Define explicit **`Trigger` -> `Conditions (Time/Sun/Mode)` -> `Action` -> `Debounce/Cooldown`**, and name entities consistently (`light.kitchen_island`, `binary_sensor.bath_leak`).

Consult `references/wall-switch-fallback-and-automation-patterns.md` for battle-tested automation blueprints and naming conventions.

### Reference: `smarthome-reliable-automations-and-ux/references/wall-switch-fallback-and-automation-patterns.md`

# Proven Smart-Home Automation Patterns

## 1. Top 5 High-ROI Automations (Zero Annoyance)
1. **Leak Alert Safety:** `Water sensor wet` -> urgent critical mobile alert + flash hallway light red.
2. **Adaptive Circadian Lighting:** Bright crisp `3500K–4000K` midday -> automatically dims to warm `2700K` after sunset -> `10%` amber nightlight path at 2 AM!
3. **Laundry Finished Alert:** Smart energy-monitoring plug on washer drops `< 5W` for `3 min` (debounce prevents mid-cycle false alerts!) -> notify phone.
4. **Garage Left Open:** Contact sensor open `> 15 min` after sunset -> actionable push notification *"Close Garage?"*.
5. **Vacation / Away Mode:** All household phones away -> lower HVAC setpoint, arm leak/door alerts, randomize 1 evening living-room lamp.

---

