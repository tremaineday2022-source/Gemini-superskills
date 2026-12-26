#!/usr/bin/env python3
"""
validate_skill_pack.py — Zero-dependency Agent Skill Suite Validator & Universal Packager.

Checks any AI skill suite directory for:
  1. Valid YAML frontmatter (`name` kebab-case, `description` non-empty) in every SKILL.md
  2. Every referenced `references/...` and `scripts/...` path actually exists on disk
  3. Token budget compliance on QUICK_START prompts (warns/fails if > max_quick_tokens)
  4. Optional compilation of ALL_<PREFIX>_SKILLS_MASTER_PROMPT.md + portable .zip bundle
     with automatic zipfile.testzip() integrity verification!
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import zipfile
from typing import List, Tuple

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
REF_PATH_RE = re.compile(r"`((?:references|scripts)/[A-Za-z0-9_./-]+)`")


def estimate_tokens(text: str) -> int:
    return max(1, (len(text) + 3) // 4)


def validate_suite(suite_dir: str, max_quick_tokens: int = 700) -> Tuple[List[str], List[str], List[str]]:
    suite_dir = os.path.abspath(suite_dir)
    errors: List[str] = []
    warnings: List[str] = []
    skills_found: List[str] = []

    if not os.path.isdir(suite_dir):
        return [f"Directory does not exist: {suite_dir}"], warnings, skills_found

    for entry in sorted(os.listdir(suite_dir)):
        spath = os.path.join(suite_dir, entry)
        sk_md = os.path.join(spath, "SKILL.md")
        if os.path.isdir(spath) and os.path.isfile(sk_md):
            skills_found.append(entry)
            with open(sk_md, "r", encoding="utf-8") as f:
                content = f.read()

            fm = FRONTMATTER_RE.match(content)
            if not fm:
                errors.append(f"{entry}/SKILL.md: missing YAML frontmatter (--- ... ---)")
            else:
                body = fm.group(1)
                m_name = re.search(r"^name:\s*([a-z0-9][a-z0-9_-]*)\s*$", body, re.MULTILINE)
                m_desc = re.search(r"^description:\s*(.+)$", body, re.MULTILINE)
                if not m_name:
                    errors.append(f"{entry}/SKILL.md: missing or invalid kebab-case 'name:'")
                elif m_name.group(1) != entry:
                    warnings.append(f"{entry}/SKILL.md: name '{m_name.group(1)}' differs from folder '{entry}'")
                if not m_desc or len(m_desc.group(1).strip()) < 25:
                    errors.append(f"{entry}/SKILL.md: missing or too-short 'description:'")

            # Verify every referenced local path exists
            for rel_ref in set(REF_PATH_RE.findall(content)):
                target = os.path.join(spath, rel_ref)
                if not os.path.isfile(target):
                    errors.append(f"{entry}/SKILL.md: broken reference `{rel_ref}`")

            line_count = content.count("\n") + 1
            if line_count > 260:
                warnings.append(f"{entry}/SKILL.md: {line_count} lines (consider moving lookup detail to references/)")

    if not skills_found:
        errors.append(f"No modular skill folders (containing SKILL.md) found in {suite_dir}")

    # Validate QUICK_START prompt token count if present
    for fname in sorted(os.listdir(suite_dir)):
        if fname.startswith("QUICK_START") and fname.endswith(".md"):
            with open(os.path.join(suite_dir, fname), "r", encoding="utf-8") as f:
                toks = estimate_tokens(f.read())
            if toks > max_quick_tokens:
                warnings.append(f"{fname}: ~{toks} tokens exceeds recommended <= {max_quick_tokens} budget")

    return errors, warnings, skills_found


def package_suite(suite_dir: str, title: str, master_out: str, zip_out: str) -> Tuple[int, int]:
    suite_dir = os.path.abspath(suite_dir)
    skills = sorted(
        d for d in os.listdir(suite_dir)
        if os.path.isdir(os.path.join(suite_dir, d)) and os.path.isfile(os.path.join(suite_dir, d, "SKILL.md"))
    )

    parts = [
        f"# {title}\n\n",
        "> **Universal AI Drop-In Skill Pack:** Upload or attach this file to any AI assistant (Gemini, Claude, ChatGPT, DeepSeek, Grok, Cursor, or local LLMs) as Project/Gem Knowledge or in chat to activate all modular skills below. For fast everyday chats or small context windows, paste the companion `QUICK_START_*.md` prompt instead.\n\n",
        "---\n\n",
    ]
    for sk in skills:
        with open(os.path.join(suite_dir, sk, "SKILL.md"), "r", encoding="utf-8") as f:
            parts.append(f"<!-- SKILL: {sk} -->\n\n{f.read().strip()}\n\n")
        ref_dir = os.path.join(suite_dir, sk, "references")
        if os.path.isdir(ref_dir):
            for rname in sorted(os.listdir(ref_dir)):
                rpath = os.path.join(ref_dir, rname)
                if os.path.isfile(rpath):
                    with open(rpath, "r", encoding="utf-8") as f:
                        parts.append(f"### Reference: `{sk}/references/{rname}`\n\n{f.read().strip()}\n\n")
        parts.append("---\n\n")

    os.makedirs(os.path.dirname(os.path.abspath(master_out)), exist_ok=True)
    with open(master_out, "w", encoding="utf-8") as f:
        f.write("".join(parts))

    os.makedirs(os.path.dirname(os.path.abspath(zip_out)), exist_ok=True)
    with zipfile.ZipFile(zip_out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(master_out, os.path.basename(master_out))
        for root, _, files in os.walk(suite_dir):
            for fname in sorted(files):
                full = os.path.join(root, fname)
                rel = os.path.relpath(full, suite_dir)
                zf.write(full, rel)

    with zipfile.ZipFile(zip_out, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            raise RuntimeError(f"ZIP integrity check failed on {bad}")

    return os.path.getsize(master_out), os.path.getsize(zip_out)


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate and optionally package a universal AI Skill Suite")
    parser.add_argument("suite_dir", help="Path to the skill suite directory")
    parser.add_argument("--max-quick-tokens", type=int, default=750)
    parser.add_argument("--package-title", default="", help="If set, also build master prompt and zip")
    parser.add_argument("--master-out", default="")
    parser.add_argument("--zip-out", default="")
    args = parser.parse_args()

    errors, warnings, skills = validate_suite(args.suite_dir, args.max_quick_tokens)
    print(f"Suite: {os.path.basename(os.path.abspath(args.suite_dir))} | Skills found: {len(skills)} ({', '.join(skills)})")
    for w in warnings:
        print(f"  [WARN] {w}")
    for e in errors:
        print(f"  [ERROR] {e}")
    if errors:
        sys.exit(1)
    print("  [PASS] Frontmatter, links, and structure validated!")

    if args.package_title and args.master_out and args.zip_out:
        msize, zsize = package_suite(args.suite_dir, args.package_title, args.master_out, args.zip_out)
        print(f"  [PACKAGED] Master: {msize:,} bytes | ZIP (verified): {zsize:,} bytes")


if __name__ == "__main__":
    main()
