#!/usr/bin/env python3
"""
memory_compactor.py — Portable Roleplay Memory, Lorebook & Cross-Model Resume Generator.

Zero external dependencies (Python 3 standard library only).
Helps players, game masters, and AI agents:
  - Maintain a compact JSON campaign file (State Ledger + Episodic Cards + Public/Secret Lorebook)
  - Retrieve only keyword-matched Lorebook entries for token efficiency
  - Estimate prompt token usage
  - Export a clean, model-agnostic RESUME_PROMPT.md to migrate a campaign across
    Gemini, Claude, ChatGPT, DeepSeek, Grok, or local LLMs with zero amnesia.
"""

from __future__ import annotations

import argparse
import json
import os
import re
from typing import Any, Dict, List


def estimate_tokens(text: str) -> int:
    """Fast heuristic (~4 chars/token) for budgeting across LLM families."""
    return max(1, (len(text) + 3) // 4)


def create_sample_campaign() -> Dict[str, Any]:
    return {
        "campaign_title": "Ashen Harbor Chronicles",
        "genre_and_tone": "Gritty maritime low-fantasy; grounded consequences, dry humor, slow-burn trust.",
        "user_character": {
            "name": "Rowan",
            "public_profile": "Ex-cartographer carrying a water-damaged brass astrolabe; observant, cautious.",
            "inventory": ["Brass Astrolabe", "Forged Harbor Papers", "Damp Wool Cloak", "Short Knife"],
            "conditions": ["Mild fatigue", "Dry boots"],
        },
        "live_state": {
            "time": "Day 14, Late Afternoon (Storm rolling in)",
            "location": "Sunken Belltower, 2nd Floor (stairs blocked below; north window overlooks harbor)",
            "present_cast": [
                {"name": "Rowan", "position": "By north window", "holding": "Short Knife", "status": "Alert"},
                {"name": "Kael Voss", "position": "Kneeling beside iron chest", "holding": "Dagger (right hand)", "status": "Left shoulder bleeding, wrapped hastily"},
            ],
            "active_tension": "Footsteps climbing exterior ivy; iron chest requires brass sigil key.",
        },
        "episodes": [
            {
                "id": 1,
                "title": "The Double-Cross at Redbridge",
                "when_where": "Day 14, Noon — Redbridge Market",
                "cast": ["Rowan", "Kael Voss", "Broker Vess", "Pip"],
                "summary": "Rowan traded the silver compass for forged harbor papers. Vess spotted Kael's guild scar and silently doubled the fee. Kael resents owing Rowan and suspects Vess alerted the harbor watch.",
                "consequences": ["Harbor Watch Alert: High", "Kael Trust +1 (pride bruised)", "-1 Silver Compass", "+Forged Harbor Papers"],
                "keywords": ["redbridge", "vess", "compass", "papers", "guild scar", "pip", "harbor watch"],
            }
        ],
        "lorebook": [
            {
                "name": "Kael Voss",
                "keywords": ["kael", "voss", "courier", "sigil key", "sister"],
                "public": "Lean ex-courier in patched oilskin; dry sarcasm; never sits with his back to a door.",
                "voice": "Clipped maritime phrasing; deflects vulnerability with wry jabs.",
                "boundaries": "Refuses charity; will cut ties if anyone puts his younger sister at risk.",
                "private_known_only_to": ["Kael Voss"],
                "private_secret": "Stole the brass sigil key from Captain Maren three winters ago and fears Vess recognized him.",
                "relationship_to_user": "Wary ally (6/10) — respects competence, still testing loyalty.",
            },
            {
                "name": "Broker Vess",
                "keywords": ["vess", "broker", "redbridge", "forged", "harbor watch"],
                "public": "Immaculately dressed information broker operating out of a spice warehouse.",
                "voice": "Polite, transactional, speaks in polite conditional threats.",
                "boundaries": "Never forgives theft; always sells information twice.",
                "private_known_only_to": ["Broker Vess"],
                "private_secret": "Already dispatched two watch informants toward the Sunken Belltower.",
                "relationship_to_user": "Opportunistic neutral (4/10).",
            },
        ],
        "last_exchange_anchor": "Kael froze with his dagger half-wedged into the chest seam, eyes flicking toward the wet scrape of boots on the outer stonework. 'Tell me you didn't leave tracks on the pier,' he muttered.",
    }


def match_lorebook(campaign: Dict[str, Any], query_text: str, max_entries: int = 5) -> List[Dict[str, Any]]:
    """Keyword-triggered retrieval so only active entities consume prompt tokens."""
    haystack = query_text.lower()
    scored = []
    for entry in campaign.get("lorebook", []):
        kws = [k.lower() for k in entry.get("keywords", [])]
        name = entry.get("name", "").lower()
        hits = sum(1 for kw in kws if kw and re.search(r"\b" + re.escape(kw) + r"\b", haystack))
        if name and name in haystack:
            hits += 2
        if hits > 0:
            scored.append((hits, entry))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [e for _, e in scored[:max_entries]]


def build_resume_packet(campaign: Dict[str, Any], recent_episodes: int = 4, query_hint: str = "") -> str:
    st = campaign["live_state"]
    uc = campaign["user_character"]
    eps = campaign.get("episodes", [])[-recent_episodes:]

    # Auto-trigger lorebook based on present cast + active tension + last exchange + optional hint
    trigger_blob = " ".join([
        st.get("location", ""),
        st.get("active_tension", ""),
        campaign.get("last_exchange_anchor", ""),
        query_hint,
        " ".join(c["name"] for c in st.get("present_cast", [])),
    ])
    active_lore = match_lorebook(campaign, trigger_blob) or campaign.get("lorebook", [])[:3]

    lines = [
        f"# CAMPAIGN RESUME PACKET — {campaign['campaign_title']}",
        "",
        f"**Tone & Genre:** {campaign['genre_and_tone']}",
        f"**Player Character ({uc['name']}):** {uc['public_profile']}",
        f"- **Inventory:** {', '.join(uc.get('inventory', []))}",
        f"- **Conditions:** {', '.join(uc.get('conditions', []))}",
        "",
        "## TIER 1 — LIVE SCENE STATE",
        f"- **Time:** {st['time']}",
        f"- **Location:** {st['location']}",
        f"- **Active Tension:** {st['active_tension']}",
        "- **Present Cast:**",
    ]
    for c in st.get("present_cast", []):
        lines.append(f"  - **{c['name']}** | Pos: {c['position']} | Holding: {c['holding']} | Status: {c['status']}")

    lines += ["", "## TIER 2 — RECENT EPISODES"]
    for ep in eps:
        lines.append(f"### Ep {ep['id']}: {ep['title']} ({ep['when_where']})")
        lines.append(f"- **Cast:** {', '.join(ep['cast'])}")
        lines.append(f"- **Events & Subtext:** {ep['summary']}")
        lines.append(f"- **Consequences:** {'; '.join(ep['consequences'])}")

    lines += ["", "## TIER 3 — ACTIVE LOREBOOK (PUBLIC vs. PRIVATE FIREWALL)"]
    for entry in active_lore:
        lines.append(f"### {entry['name']}")
        lines.append(f"- **[PUBLIC]:** {entry['public']}")
        lines.append(f"- **[VOICE]:** {entry['voice']}")
        lines.append(f"- **[BOUNDARIES]:** {entry['boundaries']}")
        kn = ", ".join(entry.get("private_known_only_to", []))
        lines.append(f"- **[PRIVATE — KNOWN ONLY TO: {kn}]:** {entry['private_secret']}")
        lines.append(f"- **[RELATIONSHIP]:** {entry['relationship_to_user']}")

    lines += [
        "",
        "## EXACT RESUME ANCHOR",
        f"> {campaign.get('last_exchange_anchor', '')}",
        "",
        "*(Resume seamlessly from this exact moment. Control only NPCs and the world; stop cleanly for the player's next choice.)*",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Portable Roleplay Memory Compactor & Resume Packet Builder")
    parser.add_argument("--init-sample", default="", help="Write a sample campaign JSON to this path")
    parser.add_argument("--campaign", default="", help="Path to campaign JSON file")
    parser.add_argument("--export-resume", default="", help="Output path for RESUME_PROMPT.md")
    parser.add_argument("--query", default="", help="Optional context string to trigger relevant lorebook entries")
    args = parser.parse_args()

    if args.init_sample:
        data = create_sample_campaign()
        os.makedirs(os.path.dirname(os.path.abspath(args.init_sample)), exist_ok=True)
        with open(args.init_sample, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print(f"Created sample campaign JSON: {args.init_sample}")
        if not args.campaign:
            args.campaign = args.init_sample

    if args.campaign:
        with open(args.campaign, "r", encoding="utf-8") as f:
            campaign = json.load(f)
        packet = build_resume_packet(campaign, query_hint=args.query)
        toks = estimate_tokens(packet)
        if args.export_resume:
            os.makedirs(os.path.dirname(os.path.abspath(args.export_resume)), exist_ok=True)
            with open(args.export_resume, "w", encoding="utf-8") as f:
                f.write(packet)
            print(f"Exported resume packet: {args.export_resume} (~{toks} tokens)")
        else:
            print(packet)
            print(f"--- Estimated tokens: ~{toks} ---")


if __name__ == "__main__":
    main()
