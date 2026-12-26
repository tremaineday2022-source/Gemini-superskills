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
