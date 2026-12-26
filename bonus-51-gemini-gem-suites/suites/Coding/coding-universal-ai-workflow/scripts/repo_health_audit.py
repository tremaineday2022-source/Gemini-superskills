#!/usr/bin/env python3
"""
repo_health_audit.py — Zero-dependency Repository Pre-Flight Auditor & AI Snapshot Generator.

Scans any local project directory to:
  1. Detect potential accidentally committed secrets / API keys (GitHub, Hugging Face, AWS, OpenAI, private keys).
  2. Flag oversized files (>5 MB) that bloat Git history.
  3. Check repo hygiene (.gitignore, README.md, tests, CI workflows, dependency lockfiles).
  4. Tally language breakdown, LOC, and TODO/FIXME hotspots.
  5. Export a compact PROJECT_SNAPSHOT.md (~400-600 tokens) ready to paste into ANY AI model.
"""

from __future__ import annotations

import argparse
import os
import re
from collections import Counter
from typing import Dict, List, Tuple

IGNORE_DIRS = {
    ".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build",
    ".next", ".nuxt", "target", ".dart_tool", ".gradle", "Pods", ".cache",
}

SECRET_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("GitHub Token", re.compile(r"\b(ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b")),
    ("Hugging Face Token", re.compile(r"\bhf_[A-Za-z0-9]{25,}\b")),
    ("OpenAI / Stripe-style Key", re.compile(r"\bsk-(?:proj-|live-|test-)?[A-Za-z0-9_-]{24,}\b")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Private Key Header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]

CODE_EXTS = {
    ".py": "Python", ".ts": "TypeScript", ".tsx": "TypeScript/JSX", ".js": "JavaScript",
    ".jsx": "JavaScript/JSX", ".go": "Go", ".rs": "Rust", ".dart": "Dart/Flutter",
    ".swift": "Swift", ".kt": "Kotlin", ".java": "Java", ".cs": "C#", ".cpp": "C++",
    ".c": "C", ".html": "HTML", ".css": "CSS", ".scss": "SCSS", ".sql": "SQL",
    ".sh": "Shell", ".yml": "YAML", ".yaml": "YAML", ".md": "Markdown", ".json": "JSON",
}


def audit_repo(root_dir: str, max_file_mb: float = 5.0) -> Dict[str, object]:
    root_dir = os.path.abspath(root_dir)
    lang_lines: Counter[str] = Counter()
    lang_files: Counter[str] = Counter()
    secret_hits: List[str] = []
    large_files: List[Tuple[str, float]] = []
    todos: List[str] = []
    top_entries = sorted(os.listdir(root_dir)) if os.path.isdir(root_dir) else []

    hygiene = {
        "has_gitignore": os.path.isfile(os.path.join(root_dir, ".gitignore")),
        "has_readme": any(f.lower().startswith("readme") for f in top_entries),
        "has_ci": os.path.isdir(os.path.join(root_dir, ".github", "workflows")),
        "has_env_file": os.path.isfile(os.path.join(root_dir, ".env")),
        "manifests": [
            f for f in ("package.json", "pnpm-lock.yaml", "package-lock.json", "yarn.lock",
                        "pyproject.toml", "requirements.txt", "Cargo.toml", "go.mod",
                        "pubspec.yaml", "Dockerfile", "docker-compose.yml")
            if os.path.isfile(os.path.join(root_dir, f))
        ],
    }

    total_files = 0
    for cur, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in sorted(dirs) if d not in IGNORE_DIRS]
        for fname in sorted(files):
            fpath = os.path.join(cur, fname)
            rel = os.path.relpath(fpath, root_dir)
            total_files += 1
            try:
                size_bytes = os.path.getsize(fpath)
            except OSError:
                continue

            size_mb = size_bytes / (1024.0 * 1024.0)
            if size_mb >= max_file_mb:
                large_files.append((rel, round(size_mb, 2)))

            _, ext = os.path.splitext(fname)
            ext_l = ext.lower()
            if ext_l in CODE_EXTS and size_bytes <= 1_000_000:
                try:
                    with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                        lines = f.readlines()
                except OSError:
                    continue
                lang = CODE_EXTS[ext_l]
                lang_files[lang] += 1
                lang_lines[lang] += len(lines)

                for idx, line in enumerate(lines, 1):
                    for label, pat in SECRET_PATTERNS:
                        if pat.search(line):
                            secret_hits.append(f"{rel}:{idx} ({label})")
                    if ("TODO" in line or "FIXME" in line) and len(todos) < 25:
                        todos.append(f"{rel}:{idx}: {line.strip()[:90]}")

    return {
        "root": root_dir,
        "name": os.path.basename(root_dir),
        "total_files": total_files,
        "top_entries": [e for e in top_entries if e not in IGNORE_DIRS][:25],
        "hygiene": hygiene,
        "lang_lines": dict(lang_lines.most_common(10)),
        "lang_files": dict(lang_files.most_common(10)),
        "secret_hits": secret_hits,
        "large_files": large_files,
        "todos": todos,
    }


def format_snapshot(report: Dict[str, object]) -> str:
    h = report["hygiene"]
    lines = [
        f"# PROJECT SNAPSHOT — {report['name']}",
        "",
        f"- **Scanned Files:** {report['total_files']}",
        f"- **Detected Manifests:** {', '.join(h['manifests']) or 'None'}",
        f"- **Top-Level Structure:** {', '.join(report['top_entries'])}",
        f"- **Hygiene Checks:** `.gitignore`={'YES' if h['has_gitignore'] else 'MISSING'} | "
        f"`README`={'YES' if h['has_readme'] else 'MISSING'} | "
        f"`GitHub Actions CI`={'YES' if h['has_ci'] else 'MISSING'} | "
        f"`.env present`={'YES (ensure gitignored!)' if h['has_env_file'] else 'No'}",
        "",
        "## Language Breakdown (LOC)",
    ]
    for lang, loc in report["lang_lines"].items():
        cnt = report["lang_files"].get(lang, 0)
        lines.append(f"- **{lang}:** {loc:,} lines across {cnt} files")

    lines += ["", "## Pre-Flight Security & Bloat Findings"]
    if report["secret_hits"]:
        lines.append(f"- **WARNING — Potential Secrets ({len(report['secret_hits'])}):**")
        for hit in report["secret_hits"][:10]:
            lines.append(f"  - `{hit}`")
    else:
        lines.append("- **Secret Scan:** Clean (0 hardcoded token patterns detected)")

    if report["large_files"]:
        lines.append(f"- **Large Files (>threshold):** {', '.join(f'{p} ({s} MB)' for p, s in report['large_files'][:8])}")
    else:
        lines.append("- **Large Files:** None")

    if report["todos"]:
        lines += ["", f"## Active TODO/FIXME Hotspots (showing {len(report['todos'])})"]
        for t in report["todos"][:10]:
            lines.append(f"- `{t}`")

    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Repo Pre-Flight Health Auditor & AI Snapshot Generator")
    parser.add_argument("path", nargs="?", default=".", help="Directory to audit")
    parser.add_argument("--out", default="", help="Optional output markdown snapshot path")
    parser.add_argument("--max-mb", type=float, default=5.0, help="Large file warning threshold in MB")
    args = parser.parse_args()

    report = audit_repo(args.path, max_file_mb=args.max_mb)
    snap = format_snapshot(report)
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(snap)
        print(f"Wrote snapshot to {args.out}")
    else:
        print(snap)


if __name__ == "__main__":
    main()
