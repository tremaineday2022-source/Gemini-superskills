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
