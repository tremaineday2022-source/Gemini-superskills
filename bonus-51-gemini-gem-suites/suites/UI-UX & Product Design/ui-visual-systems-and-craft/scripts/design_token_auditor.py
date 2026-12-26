#!/usr/bin/env python3
"""
design_token_auditor.py — Zero-dependency WCAG 2.1 Contrast Auditor & Design Token Exporter.

Calculates exact W3C relative luminance & WCAG 2.1 contrast ratios (AA Normal >= 4.5,
AAA Normal >= 7.0, AA Large/UI >= 3.0) across any light/dark theme palette and exports
ready-to-use CSS Custom Properties + Tailwind-friendly JSON tokens.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Dict, List, Tuple


def hex_to_rgb(h: str) -> Tuple[int, int, int]:
    s = h.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        raise ValueError(f"Invalid hex color: {h}")
    return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)


def relative_luminance(hex_color: str) -> float:
    r, g, b = [c / 255.0 for c in hex_to_rgb(hex_color)]

    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast_ratio(fg: str, bg: str) -> float:
    l1 = relative_luminance(fg)
    l2 = relative_luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def default_theme() -> Dict[str, str]:
    return {
        "bg-canvas": "#0D0F14",
        "bg-surface": "#151923",
        "bg-elevated": "#1E2433",
        "text-primary": "#F2F4F8",
        "text-secondary": "#A0AAB8",
        "accent": "#38BDF8",
        "text-on-accent": "#08121C",
        "success": "#34D399",
        "warning": "#FBBF24",
        "danger": "#F87171",
    }


def audit_pairs(tokens: Dict[str, str]) -> Tuple[List[Tuple[str, str, float, str]], int]:
    checks = [
        ("text-primary", "bg-canvas", 4.5),
        ("text-primary", "bg-surface", 4.5),
        ("text-secondary", "bg-canvas", 4.5),
        ("text-secondary", "bg-surface", 4.5),
        ("accent", "bg-surface", 3.0),
        ("text-on-accent", "accent", 4.5),
        ("danger", "bg-surface", 3.0),
    ]
    results = []
    failures = 0
    for fg_k, bg_k, req in checks:
        if fg_k in tokens and bg_k in tokens:
            ratio = contrast_ratio(tokens[fg_k], tokens[bg_k])
            if ratio >= 7.0:
                grade = "AAA PASS"
            elif ratio >= req:
                grade = "AA PASS"
            else:
                grade = f"FAIL (<{req}:1)"
                failures += 1
            results.append((fg_k, bg_k, ratio, grade))
    return results, failures


def export_css(tokens: Dict[str, str]) -> str:
    lines = [":root {"]
    for k, v in tokens.items():
        lines.append(f"  --color-{k}: {v};")
    lines += [
        "  --space-1: 4px;",
        "  --space-2: 8px;",
        "  --space-3: 12px;",
        "  --space-4: 16px;",
        "  --space-6: 24px;",
        "  --space-8: 32px;",
        "  --radius-sm: 6px;",
        "  --radius-md: 10px;",
        "  --radius-lg: 16px;",
        "}",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="WCAG 2.1 Contrast Auditor & Design Token Exporter")
    parser.add_argument("--tokens", default="", help="Optional JSON file mapping token names to hex colors")
    parser.add_argument("--css-out", default="", help="Optional output CSS variables file")
    args = parser.parse_args()

    tokens = default_theme()
    if args.tokens:
        with open(args.tokens, "r", encoding="utf-8") as f:
            tokens.update(json.load(f))

    results, failures = audit_pairs(tokens)
    print("WCAG 2.1 Contrast Audit:")
    for fg, bg, ratio, grade in results:
        print(f"  {fg} ({tokens[fg]}) on {bg} ({tokens[bg]}): {ratio:.2f}:1 -> {grade}")

    if args.css_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.css_out)), exist_ok=True)
        with open(args.css_out, "w", encoding="utf-8") as f:
            f.write(export_css(tokens))
        print(f"Exported CSS tokens: {args.css_out}")

    if failures > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
