#!/usr/bin/env python3
"""
research_triage_helper.py — Zero-dependency Research Signal-vs-Noise Triage & Evidence Matrix Builder.

Helps AI agents and researchers quickly classify collected web/Reddit/wiki/visual snippets:
  - Scores source domain tier (Tier 1 Primary -> Tier 4 Aggregator/Lead Only)
  - Flags Reddit banter/sarcasm cues, stealth marketing/astroturfing tells,
    stale fandom.com mirrors, and Pinterest aggregator URLs
  - Deduplicates sources and outputs a clean, structured EVIDENCE_MATRIX.md
"""

from __future__ import annotations

import argparse
import json
import os
import re
from typing import Any, Dict, List, Tuple
from urllib.parse import urlparse


TIER1_DOMAINS = (
    "github.com", "arxiv.org", "doi.org", "nih.gov", "pubmed.ncbi.nlm.nih.gov",
    "huggingface.co", "developer.mozilla.org", "docs.python.org", "w3.org",
    "ietf.org", "sec.gov", "europa.eu", "nature.com", "science.org",
)
INDEPENDENT_WIKIS = (
    "wiki.gg", "miraheze.org", "uesp.net", "bulbapedia.bulbagarden.net",
    "lexicanum.com", "minecraft.wiki", "runescape.wiki", "bg3.wiki",
    "hollowknight.wiki", "stardewvalleywiki.com", "zeldawiki.wiki",
)
VISUAL_PRIMARY = ("artstation.com", "behance.net", "pixiv.net", "sketchfab.com", "commons.wikimedia.org", "metmuseum.org")

BANTER_RE = re.compile(
    r"(\/s\b|lol\b|lmao\b|rofl\b|bruh\b|literally unusable|threaten the ai|delete system32|skill issue|touch grass|ratio\b|copium)",
    re.IGNORECASE,
)
PROMO_RE = re.compile(
    r"(stealth advertising|switched to [A-Z][a-zA-Z0-9]+ and it solved|use my code|affiliate|100% free tool|game changer! check out)",
    re.IGNORECASE,
)
TECHNICAL_RE = re.compile(
    r"(v\d+\.\d+|benchmark|tested on|reproduc|stack trace|issue #\d+|commit|changelog|measured|latency|ms\b|gb\b|chapter \d+|episode \d+)",
    re.IGNORECASE,
)
CORRECTION_RE = re.compile(
    r"(actually,|important caveat|careful\b|correction:|this changed in|outdated|no longer true|note that this breaks)",
    re.IGNORECASE,
)


def classify_item(item: Dict[str, Any]) -> Tuple[str, str, List[str]]:
    url = item.get("url", "")
    text = item.get("text", "")
    host = urlparse(url).netloc.lower().lstrip("www.")
    flags: List[str] = []

    # Source tiering
    if any(host == d or host.endswith("." + d) for d in TIER1_DOMAINS):
        tier = "Tier 1 (Primary)"
    elif any(host == d or host.endswith("." + d) for d in INDEPENDENT_WIKIS):
        tier = "Tier 2 (Independent Wiki)"
    elif any(host == d or host.endswith("." + d) for d in VISUAL_PRIMARY):
        tier = "Tier 2 (Primary Visual)"
    elif "reddit.com" in host:
        tier = "Tier 3 (Reddit Community)"
    elif "fandom.com" in host:
        tier = "Tier 4 (Fandom Wiki — Check Independent Mirror & Citations)"
        flags.append("FANDOM_VERIFY_CITATIONS")
    elif "pinterest." in host or host == "pin.it":
        tier = "Tier 4 (Pinterest Aggregator — Trace Original Source)"
        flags.append("PINTEREST_TRACE_ORIGINAL")
    else:
        tier = "Tier 2/3 (Web Secondary — Apply SIFT)"

    # Comment / snippet forensics
    signal = "STANDARD"
    if PROMO_RE.search(text):
        flags.append("POSSIBLE_STEALTH_PROMO")
        signal = "LOW / REJECT (Promo Risk)"
    if BANTER_RE.search(text) and not TECHNICAL_RE.search(text):
        flags.append("LIKELY_BANTER_OR_SATIRE")
        signal = "ZERO WEIGHT (Banter/Joke)"
    if CORRECTION_RE.search(text):
        flags.append("CORRECTIVE_COUNTER_COMMENT")
        signal = "HIGH (Corrective Counter-Signal)"
    if TECHNICAL_RE.search(text) and "POSSIBLE_STEALTH_PROMO" not in flags:
        flags.append("CONCRETE_EVIDENCE_MARKERS")
        if signal == "STANDARD":
            signal = "HIGH (Concrete Specifics)"

    return tier, signal, flags


def create_sample_notes() -> List[Dict[str, Any]]:
    return [
        {
            "claim": "huggingface-cli replaced by hf CLI in huggingface_hub",
            "url": "https://huggingface.co/docs/huggingface_hub/guides/cli",
            "date": "2026-10",
            "text": "Official CLI documentation: hf download, hf upload, hf repos create, hf cache prune; changelog v2.0.",
        },
        {
            "claim": "Threaten AI to code better",
            "url": "https://www.reddit.com/r/ClaudeAI/comments/example1",
            "date": "2026-01",
            "text": "3 pro tips lol: threaten the AI that you'll lose your job lmao!",
        },
        {
            "claim": "Disabling TLS check caveat",
            "url": "https://www.reddit.com/r/sysadmin/comments/example2",
            "date": "2026-08",
            "text": "Careful: this changed in v4.2 and breaks cert validation (see issue #1904). Tested on Ubuntu 24.04.",
        },
        {
            "claim": "Character backstory trivia",
            "url": "https://example.fandom.com/wiki/Character",
            "date": "2023-04",
            "text": "Trivia says he secretly hates rain (no citation).",
        },
        {
            "claim": "Gothic armor silhouette reference",
            "url": "https://www.pinterest.com/pin/123456789/",
            "date": "2026-05",
            "text": "Cool gothic armor concept photo (uncredited pin).",
        },
    ]


def build_matrix(items: List[Dict[str, Any]]) -> str:
    seen_urls = set()
    lines = [
        "# RESEARCH TRIAGE & EVIDENCE MATRIX",
        "",
        "| # | Claim / Topic | Source Tier | Signal Verdict | Forensic Flags | Date |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    idx = 0
    for item in items:
        url = item.get("url", "").strip()
        key = (url, item.get("claim", "").strip().lower())
        if key in seen_urls:
            continue
        seen_urls.add(key)
        idx += 1
        tier, signal, flags = classify_item(item)
        flag_str = ", ".join(flags) if flags else "None"
        claim = item.get("claim", "").replace("|", "\\|")
        date = item.get("date", "Unknown")
        lines.append(f"| {idx} | {claim} | {tier} | **{signal}** | `{flag_str}` | {date} |")

    lines += [
        "",
        "### Triage Summary Rules",
        "- Prioritize **Tier 1** and **HIGH (Corrective Counter-Signal / Concrete Specifics)** items.",
        "- Exclude **ZERO WEIGHT (Banter/Joke)** and **LOW / REJECT (Promo Risk)** items from factual conclusions.",
        "- Trace any `PINTEREST_TRACE_ORIGINAL` or `FANDOM_VERIFY_CITATIONS` leads to primary sources before citing.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Research Signal-vs-Noise Triage & Evidence Matrix Builder")
    parser.add_argument("--init-sample", default="", help="Write sample research notes JSON")
    parser.add_argument("--input", default="", help="Path to JSON array of research items")
    parser.add_argument("--out", default="", help="Output path for EVIDENCE_MATRIX.md")
    args = parser.parse_args()

    if args.init_sample:
        os.makedirs(os.path.dirname(os.path.abspath(args.init_sample)), exist_ok=True)
        with open(args.init_sample, "w", encoding="utf-8") as f:
            json.dump(create_sample_notes(), f, indent=2)
        print(f"Created sample notes: {args.init_sample}")
        if not args.input:
            args.input = args.init_sample

    if args.input:
        with open(args.input, "r", encoding="utf-8") as f:
            items = json.load(f)
        matrix = build_matrix(items)
        if args.out:
            os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(matrix)
            print(f"Wrote evidence matrix: {args.out} ({len(items)} items triaged)")
        else:
            print(matrix)


if __name__ == "__main__":
    main()
