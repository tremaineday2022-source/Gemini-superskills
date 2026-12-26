#!/usr/bin/env python3
"""Zero-dependency multi-AI skill packager and exporter.

Exports validated Agent Skills to:
  - skill-archive   Portable .skill zip archive (Claude Code / Cowork / backup)
  - lmm-json  1-tap JSON entry or library pack for Multi-Model LMM Apps
  - system-prompt   Clean XML-wrapped <skill> prompt block for DeepSeek / Qwen / Gemini Gems
  - router-line     Compact <150-token routing line for SKILL_ROUTER_CHEATSHEET.md

Usage:
  python3 export_skill.py <skill_dir_or_parent_dir> --format <fmt> [--out <path>] [options]
"""

from __future__ import annotations

import argparse
import json
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import validate_skill  # noqa: E402

EXCLUDED_PARTS = {".git", "__pycache__", ".DS_Store", "node_modules", ".venv", "venv"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".swp", ".tmp"}
MAX_ROUTER_LINE_CHARS = 480  # ~120 tokens, comfortably below the <150-token router budget


def _iter_packable_files(skill_dir: Path) -> list[Path]:
    files: list[Path] = []
    for p in sorted(skill_dir.rglob("*")):
        if not p.is_file():
            continue
        rel_parts = p.relative_to(skill_dir).parts
        if any(part in EXCLUDED_PARTS or part.endswith("-workspace") for part in rel_parts):
            continue
        if p.suffix.lower() in EXCLUDED_SUFFIXES:
            continue
        files.append(p)
    return files


def _infer_category(audit: validate_skill.SkillAuditResult) -> str:
    if audit.metadata.get("category"):
        return audit.metadata["category"]
    text = f"{audit.name} {audit.description}".lower()
    if any(k in text for k in ("security", "devsecops", "red-team", "osint")):
        return "security"
    if any(k in text for k in ("skill", "router", "learning", "master-rules", "brain")):
        return "meta-agent"
    if any(k in text for k in ("research", "search", "docs")):
        return "research"
    if any(k in text for k in ("android", "apk", "code", "coding", "github", "huggingface", "app")):
        return "engineering"
    return "general"


def build_lmm_json_entry(skill_dir: Path, category_override: str | None = None) -> dict[str, Any]:
    audit = validate_skill.validate_skill_dir(skill_dir)
    raw_text = (skill_dir / "SKILL.md").read_text(encoding="utf-8", errors="replace")
    _, body, _, _ = validate_skill.parse_frontmatter(raw_text)

    resources: list[dict[str, Any]] = []
    for fpath in _iter_packable_files(skill_dir):
        rel = fpath.relative_to(skill_dir).as_posix()
        if rel == "SKILL.md":
            continue
        is_binary = fpath.suffix.lower() in validate_skill.BINARY_SUFFIXES
        entry: dict[str, Any] = {
            "path": rel,
            "kind": rel.split("/", 1)[0] if "/" in rel else "file",
            "bytes": fpath.stat().st_size,
        }
        if not is_binary:
            entry["content"] = fpath.read_text(encoding="utf-8", errors="replace")
        resources.append(entry)

    return {
        "name": audit.name or skill_dir.name,
        "category": category_override or _infer_category(audit),
        "description": audit.description,
        "content": body,
        "resources": resources,
        "metadata": {
            **audit.metadata,
            "quality_score": audit.total_score,
            "quality_grade": audit.grade,
        },
    }


def export_skill_archive(skill_dir: Path, out_path: Path) -> Path:
    audit = validate_skill.validate_skill_dir(skill_dir)
    root_name = audit.name or skill_dir.name
    target = out_path.expanduser().resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fpath in _iter_packable_files(skill_dir):
            rel = fpath.relative_to(skill_dir).as_posix()
            zf.write(fpath, arcname=f"{root_name}/{rel}")
    return target


def build_system_prompt_block(skill_dir: Path, include_references: bool = False) -> str:
    audit = validate_skill.validate_skill_dir(skill_dir)
    raw_text = (skill_dir / "SKILL.md").read_text(encoding="utf-8", errors="replace")
    _, body, _, _ = validate_skill.parse_frontmatter(raw_text)
    sname = audit.name or skill_dir.name
    parts = [
        f'<skill name="{sname}" description="{audit.description}">',
        body.strip(),
    ]
    if include_references:
        refs_dir = skill_dir / "references"
        if refs_dir.is_dir():
            for rf in sorted(refs_dir.glob("*.md")):
                rel = rf.relative_to(skill_dir).as_posix()
                parts.append(f'\n<reference path="{rel}">')
                parts.append(rf.read_text(encoding="utf-8", errors="replace").strip())
                parts.append("</reference>")
    parts.append("</skill>")
    return "\n".join(parts) + "\n"


def build_router_line(skill_dir: Path) -> str:
    audit = validate_skill.validate_skill_dir(skill_dir)
    sname = audit.name or skill_dir.name
    cat = _infer_category(audit)
    desc = " ".join(audit.description.split())
    prefix = f"- `{sname}` [{cat}]: "
    budget = MAX_ROUTER_LINE_CHARS - len(prefix)
    if len(desc) > budget:
        desc = desc[: max(20, budget - 3)].rstrip(" ,;:") + "..."
    return prefix + desc


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Export validated Agent Skills into .skill archives, LMM JSON Skill Pack, system prompts, or router lines."
    )
    parser.add_argument("target", help="Skill directory (or parent skills/ directory when using --all).")
    parser.add_argument(
        "--format",
        required=True,
        choices=("skill-archive", "lmm-json", "system-prompt", "router-line"),
        help="Output export format.",
    )
    parser.add_argument("--out", help="Output file path (prints to stdout for text/JSON formats if omitted).")
    parser.add_argument("--all", action="store_true", help="Export all skills inside a parent directory.")
    parser.add_argument("--category", help="Override category field for lmm-json exports.")
    parser.add_argument(
        "--include-references",
        action="store_true",
        help="Inline references/*.md inside system-prompt exports.",
    )
    parser.add_argument(
        "--skip-validate",
        action="store_true",
        help="Skip preflight validation error gate (for draft snapshots only).",
    )
    return parser


def main(argv: list[str]) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv[1:])

    target_path = Path(args.target).expanduser().resolve()
    if args.all:
        skill_dirs = validate_skill.discover_skill_dirs([str(target_path)])
    else:
        if not (target_path / "SKILL.md").is_file():
            print(f"ERROR: Missing SKILL.md in {target_path} (pass --all for a parent directory).", file=sys.stderr)
            return 1
        skill_dirs = [target_path]

    if not skill_dirs:
        print("ERROR: No valid skill folders discovered.", file=sys.stderr)
        return 1

    if not args.skip_validate:
        bad = []
        for sd in skill_dirs:
            au = validate_skill.validate_skill_dir(sd)
            if au.errors:
                bad.append((au.name or sd.name, au.errors))
        if bad:
            print("ERROR: Preflight validation failed; fix errors or pass --skip-validate:", file=sys.stderr)
            for sname, errs in bad:
                for e in errs:
                    print(f"  {sname}: {e}", file=sys.stderr)
            return 1

    if args.format == "skill-archive":
        if len(skill_dirs) > 1:
            out_dir = Path(args.out).expanduser().resolve() if args.out else Path.cwd()
            out_dir.mkdir(parents=True, exist_ok=True)
            for sd in skill_dirs:
                dest = export_skill_archive(sd, out_dir / f"{sd.name}.skill")
                print(f"Packaged: {dest}")
            return 0
        sd = skill_dirs[0]
        out_file = Path(args.out) if args.out else Path.cwd() / f"{sd.name}.skill"
        dest = export_skill_archive(sd, out_file)
        print(f"Packaged: {dest}")
        return 0

    if args.format == "lmm-json":
        if args.all:
            payload: Any = {
                "schema_version": "lmm-skill-pack/1.0",
                "exported_at": datetime.now(timezone.utc).isoformat(),
                "count": len(skill_dirs),
                "skills": [build_lmm_json_entry(sd, args.category) for sd in skill_dirs],
            }
        else:
            payload = build_lmm_json_entry(skill_dirs[0], args.category)
        rendered = json.dumps(payload, indent=2) + "\n"
    elif args.format == "system-prompt":
        rendered = "\n".join(
            build_system_prompt_block(sd, include_references=args.include_references)
            for sd in skill_dirs
        )
    else:  # router-line
        rendered = "\n".join(build_router_line(sd) for sd in skill_dirs) + "\n"

    if args.out:
        out_p = Path(args.out).expanduser().resolve()
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(rendered, encoding="utf-8")
        print(f"Exported ({args.format}) to {out_p}")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
