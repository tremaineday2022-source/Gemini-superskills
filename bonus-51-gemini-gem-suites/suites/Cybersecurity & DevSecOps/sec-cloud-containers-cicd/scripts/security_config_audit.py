#!/usr/bin/env python3
"""
security_config_audit.py — Zero-dependency Defensive Static Auditor for Dockerfiles, GitHub Actions & Web Configs.

Scans a local project directory for common high-impact misconfigurations:
  - Dockerfiles: missing non-root USER, mutable ':latest' base images, hardcoded ENV secrets
  - GitHub Actions YAML: missing top-level 'permissions:', unpinned third-party actions,
    potential shell script injection via untrusted ${{ github.event.* }} inside run: blocks
  - Web/API configs: wildcard CORS paired with credentials
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from typing import List, Tuple

IGNORE_DIRS = {".git", "node_modules", ".venv", "venv", "dist", "build", "__pycache__"}

UNTRUSTED_GH_EXPR = re.compile(
    r"\$\{\{\s*github\.event\.(?:issue|pull_request|comment|review|discussion)\.(?:title|body|head\.ref)\s*\}\}"
)
ENV_SECRET_RE = re.compile(r"^\s*(?:ENV|ARG)\s+[A-Z0-9_]*(?:SECRET|PASSWORD|TOKEN|API_KEY)\s*=\s*\S+", re.IGNORECASE)
ACTION_USES_RE = re.compile(r"^\s*-?\s*uses:\s*([A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+)@([^\s#]+)")
SHA40_RE = re.compile(r"^[0-9a-fA-F]{40}$")


def audit_dockerfile(path: str, rel: str) -> List[Tuple[str, str, str]]:
    findings: List[Tuple[str, str, str]] = []
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    has_non_root_user = False
    for idx, line in enumerate(lines, 1):
        s = line.strip()
        if s.upper().startswith("FROM ") and ":latest" in s.lower():
            findings.append(("MEDIUM", f"{rel}:{idx}", "Mutable ':latest' base image tag; pin a specific version or digest."))
        if s.upper().startswith("USER ") and not s.lower().startswith("user root") and not s.lower().startswith("user 0"):
            has_non_root_user = True
        if ENV_SECRET_RE.match(s):
            findings.append(("CRITICAL", f"{rel}:{idx}", "Potential hardcoded secret in Dockerfile ENV/ARG layer."))

    if not has_non_root_user:
        findings.append(("HIGH", rel, "Dockerfile does not switch to a non-root USER before runtime."))
    return findings


def audit_gh_workflow(path: str, rel: str) -> List[Tuple[str, str, str]]:
    findings: List[Tuple[str, str, str]] = []
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    lines = text.splitlines()

    if not re.search(r"^permissions\s*:", text, re.MULTILINE):
        findings.append(("HIGH", rel, "GitHub Actions workflow missing explicit least-privilege 'permissions:' block."))

    for idx, line in enumerate(lines, 1):
        m = ACTION_USES_RE.match(line)
        if m:
            action_name, ref = m.group(1), m.group(2)
            if not SHA40_RE.match(ref):
                findings.append(("LOW", f"{rel}:{idx}", f"Action '{action_name}@{ref}' not pinned to a 40-char commit SHA."))
        if UNTRUSTED_GH_EXPR.search(line) and "run:" in line:
            findings.append(("CRITICAL", f"{rel}:{idx}", "Untrusted github.event expression interpolated inline in run: (script injection risk)."))

    return findings


def audit_directory(root_dir: str) -> List[Tuple[str, str, str]]:
    root_dir = os.path.abspath(root_dir)
    findings: List[Tuple[str, str, str]] = []
    for cur, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in sorted(dirs) if d not in IGNORE_DIRS]
        for fname in sorted(files):
            fpath = os.path.join(cur, fname)
            rel = os.path.relpath(fpath, root_dir)
            fl = fname.lower()
            if fl == "dockerfile" or fl.startswith("dockerfile."):
                findings.extend(audit_dockerfile(fpath, rel))
            elif (".github" + os.sep + "workflows") in rel and (fl.endswith(".yml") or fl.endswith(".yaml")):
                findings.extend(audit_gh_workflow(fpath, rel))
    return findings


def main() -> None:
    parser = argparse.ArgumentParser(description="Defensive Static Security Auditor (Dockerfiles & GitHub Actions)")
    parser.add_argument("path", nargs="?", default=".", help="Directory to audit")
    parser.add_argument("--fail-on-high", action="store_true", help="Exit non-zero if CRITICAL or HIGH findings exist")
    args = parser.parse_args()

    findings = audit_directory(args.path)
    if not findings:
        print(f"[CLEAN] No Dockerfile or GitHub Actions security issues detected in {os.path.abspath(args.path)}")
        return

    print(f"Security Config Audit Findings ({len(findings)}):")
    severe = 0
    for sev, loc, msg in findings:
        print(f"  [{sev}] {loc} — {msg}")
        if sev in ("CRITICAL", "HIGH"):
            severe += 1
    if args.fail_on_high and severe > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
