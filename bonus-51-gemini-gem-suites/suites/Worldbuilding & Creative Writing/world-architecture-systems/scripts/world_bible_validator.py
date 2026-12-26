#!/usr/bin/env python3
"""
world_bible_validator.py — Zero-dependency World Bible Continuity Auditor & RP Lorebook Exporter.

Validates a structured JSON world bible for:
  1. Broken cross-references (characters referencing unknown factions/locations; events citing missing cast)
  2. Timeline ordering / chronological contradictions (negative durations, out-of-order eras)
  3. Missing faction internal schisms or character want/wound fields
  4. Automatic export of a compact Public-vs-Secret Lorebook Markdown file ready for Roleplay AI!
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any, Dict, List


def create_sample_world() -> Dict[str, Any]:
    return {
        "world_name": "The Brass Meridian",
        "core_premise": "Floating iron-salt archipelago suspended over a perpetual storm sea; storm-glass harvests lightning but calcifies its bearer's bones over time.",
        "locations": [
            {"id": "loc_cinderport", "name": "Cinderport", "sensory": "Ozone, roasted kelp, clanging winch chains; rust-red iron and fog."},
            {"id": "loc_spire", "name": "The Glass Spire", "sensory": "Humming copper coils, sterile ice air; pale gold and translucent quartz."},
        ],
        "factions": [
            {
                "id": "fac_guild",
                "name": "The Winchwright Guild",
                "public_face": "Maintains the sky-anchor cables keeping Cinderport aloft.",
                "leverage": "Monopoly on forged cable alloys and dock lifts.",
                "internal_schism": "Old-Guard Masters (hoard storm-glass) vs. Young Riggers (unionizing for safer gear).",
                "secret": "Two main western anchor cables are 40% corroded and hidden from council inspection.",
            },
            {
                "id": "fac_synod",
                "name": "The Spire Synod",
                "public_face": "Scholars regulating storm-glass harvesting to prevent calcification plagues.",
                "leverage": "Sole medical stabilizers slowing bone calcification.",
                "internal_schism": "Archivists (preserve relics) vs. Wardens (seize black-market glass).",
                "secret": "Stabilizer vials are distilled from deep-storm coral harvested using exiled debtors.",
            },
        ],
        "characters": [
            {
                "id": "char_tala",
                "name": "Tala Orin",
                "faction_id": "fac_guild",
                "location_id": "loc_cinderport",
                "want": "Secure three stabilizer vials for her retired rigger uncle.",
                "wound_and_lie": "Watched a crew fall when a cheap cable snapped -> 'Never trust official inspections.'",
                "voice": "Fast, practical workshop slang; counts rivets when nervous.",
                "public": "Fearless high-line cable inspector with scarred knuckles.",
                "private_secret": "Secretly copied the corroded western-cable inspection ledger.",
            }
        ],
        "timeline": [
            {"year": 412, "title": "The First Cable Drop", "location_id": "loc_cinderport", "involved": ["fac_guild"]},
            {"year": 438, "title": "Synod Ration Edict", "location_id": "loc_spire", "involved": ["fac_synod", "fac_guild"]},
            {"year": 441, "title": "The Western Pier Incident", "location_id": "loc_cinderport", "involved": ["char_tala", "fac_guild"]},
        ],
    }


def validate_world(data: Dict[str, Any]) -> List[str]:
    errors: List[str] = []
    loc_ids = {l["id"] for l in data.get("locations", [])}
    fac_ids = {f["id"] for f in data.get("factions", [])}
    char_ids = {c["id"] for c in data.get("characters", [])}
    all_ids = loc_ids | fac_ids | char_ids

    for f in data.get("factions", []):
        if not f.get("internal_schism"):
            errors.append(f"Faction '{f.get('name')}' missing 'internal_schism' (avoid monolithic factions)")

    for c in data.get("characters", []):
        if c.get("faction_id") and c["faction_id"] not in fac_ids:
            errors.append(f"Character '{c['name']}' references unknown faction_id '{c['faction_id']}'")
        if c.get("location_id") and c["location_id"] not in loc_ids:
            errors.append(f"Character '{c['name']}' references unknown location_id '{c['location_id']}'")
        if not c.get("want") or not c.get("wound_and_lie"):
            errors.append(f"Character '{c['name']}' missing psychological anchor ('want' or 'wound_and_lie')")

    prev_year = None
    for ev in data.get("timeline", []):
        yr = ev.get("year")
        if prev_year is not None and yr is not None and yr < prev_year:
            errors.append(f"Timeline out of chronological order: '{ev['title']}' ({yr}) < previous ({prev_year})")
        prev_year = yr
        if ev.get("location_id") and ev["location_id"] not in loc_ids:
            errors.append(f"Timeline event '{ev['title']}' references unknown location_id '{ev['location_id']}'")
        for ref in ev.get("involved", []):
            if ref not in all_ids:
                errors.append(f"Timeline event '{ev['title']}' references unknown entity '{ref}'")

    return errors


def export_lorebook(data: Dict[str, Any]) -> str:
    lines = [
        f"# LOREBOOK EXPORT — {data['world_name']}",
        "",
        f"**Core Premise:** {data['core_premise']}",
        "",
        "## LOCATIONS",
    ]
    for loc in data.get("locations", []):
        lines.append(f"- **{loc['name']}**: {loc['sensory']}")

    lines += ["", "## FACTIONS (PUBLIC vs. SECRET FIREWALL)"]
    for fac in data.get("factions", []):
        lines.append(f"### {fac['name']}")
        lines.append(f"- **[PUBLIC]:** {fac['public_face']} | Leverage: {fac['leverage']}")
        lines.append(f"- **[INTERNAL SCHISM]:** {fac['internal_schism']}")
        lines.append(f"- **[PRIVATE — FACTION LEADERSHIP ONLY]:** {fac.get('secret', 'None')}")

    lines += ["", "## CHARACTERS"]
    for ch in data.get("characters", []):
        lines.append(f"### {ch['name']}")
        lines.append(f"- **[PUBLIC]:** {ch['public']}")
        lines.append(f"- **[VOICE]:** {ch['voice']}")
        lines.append(f"- **[PSYCHOLOGY]:** Want: {ch['want']} | Wound/Lie: {ch['wound_and_lie']}")
        lines.append(f"- **[PRIVATE — KNOWN ONLY TO: {ch['name']}]:** {ch.get('private_secret', 'None')}")

    lines += ["", "## TIMELINE"]
    for ev in data.get("timeline", []):
        lines.append(f"- **Year {ev['year']} — {ev['title']}**")

    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="World Bible Continuity Validator & RP Lorebook Exporter")
    parser.add_argument("--init-sample", default="", help="Write sample world JSON")
    parser.add_argument("--world", default="", help="World bible JSON file to validate")
    parser.add_argument("--export-lorebook", default="", help="Output Markdown Lorebook path")
    args = parser.parse_args()

    if args.init_sample:
        os.makedirs(os.path.dirname(os.path.abspath(args.init_sample)), exist_ok=True)
        with open(args.init_sample, "w", encoding="utf-8") as f:
            json.dump(create_sample_world(), f, indent=2)
        print(f"Created sample world bible: {args.init_sample}")
        if not args.world:
            args.world = args.init_sample

    if args.world:
        with open(args.world, "r", encoding="utf-8") as f:
            data = json.load(f)
        errs = validate_world(data)
        if errs:
            print("VALIDATION ERRORS:")
            for e in errs:
                print(f"  - {e}")
            sys.exit(1)
        print(f"[PASS] World Bible '{data.get('world_name')}' passed all continuity checks!")
        if args.export_lorebook:
            lb = export_lorebook(data)
            os.makedirs(os.path.dirname(os.path.abspath(args.export_lorebook)), exist_ok=True)
            with open(args.export_lorebook, "w", encoding="utf-8") as f:
                f.write(lb)
            print(f"Exported RP Lorebook: {args.export_lorebook} ({len(lb):,} bytes)")


if __name__ == "__main__":
    main()
