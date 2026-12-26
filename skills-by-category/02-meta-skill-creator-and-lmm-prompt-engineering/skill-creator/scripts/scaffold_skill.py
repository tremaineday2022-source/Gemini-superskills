#!/usr/bin/env python3
"""Zero-dependency deterministic skill scaffolder for Agent Skills.

Generates a spec-compliant skill directory from precision archetypes (technique,
discipline, pattern, reference), checks for sibling collisions, optionally seeds
evals/scripts/references/assets, and validates the output immediately.

Usage:
  python3 scaffold_skill.py <skill-name> --archetype technique --description "..." [options]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPT_DIR.parent
ASSETS_DIR = SKILL_ROOT / "assets"

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import validate_skill  # noqa: E402

ARCHETYPES = ("technique", "discipline", "pattern", "reference")


def slug_to_title(slug: str) -> str:
    return " ".join(part.capitalize() for part in slug.split("-") if part)


def normalize_description(desc: str) -> str:
    cleaned = " ".join(desc.strip().split())
    # Quote if it contains ': ' or YAML control chars to preserve cross-parser safety
    if ": " in cleaned or cleaned.startswith(("[", "{", "*", "&", "!", "%", "@", "`")):
        escaped = cleaned.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return cleaned


def load_template(archetype: str) -> str:
    tpl_path = ASSETS_DIR / f"{archetype}-template.md"
    if tpl_path.is_file():
        return tpl_path.read_text(encoding="utf-8")
    return (
        "---\n"
        "name: {{SKILL_NAME}}\n"
        "description: {{DESCRIPTION}}\n"
        "---\n"
        "# {{SKILL_TITLE}}\n\n"
        "## 1. Core Protocol\n"
        "- State concrete deterministic steps here.\n\n"
        "## 2. Verification Gate\n"
        "- Verify outputs before finishing.\n"
    )


def seed_evals(skill_dir: Path, skill_name: str, title: str) -> None:
    evals_dir = skill_dir / "evals"
    evals_dir.mkdir(parents=True, exist_ok=True)

    evals_payload = {
        "skill_name": skill_name,
        "version": "1.0.0",
        "evals": [
            {
                "id": 1,
                "name": "core-happy-path",
                "prompt": f"Realistic multi-step user request that requires {title} with concrete files and clear success criteria.",
                "expected_output": "Complete, verified output matching the skill's structural contract.",
                "files": [],
                "assertions": [
                    "Output follows the skill's core operating protocol without skipping verification",
                    "Output matches the exact required format or artifact contract",
                ],
            },
            {
                "id": 2,
                "name": "messy-edge-case",
                "prompt": f"Informal or incomplete user request with edge cases that still needs {title}.",
                "expected_output": "Gracefully handles missing/messy inputs and recovers deterministically.",
                "files": [],
                "assertions": [
                    "Identifies and handles edge cases without silent failures",
                    "Produces verifiable proof of completion",
                ],
            },
        ],
    }
    (evals_dir / "evals.json").write_text(
        json.dumps(evals_payload, indent=2) + "\n", encoding="utf-8"
    )

    trigger_payload = [
        {
            "query": f"Help me apply {title} to a real multi-step production task in this repo",
            "should_trigger": True,
            "bucket": "positive_direct",
        },
        {
            "query": f"hey can u quickly fix this messy issue using {skill_name.replace('-', ' ')} patterns",
            "should_trigger": True,
            "bucket": "positive_edge",
        },
        {
            "query": f"Just explain in one sentence what {skill_name.replace('-', ' ')} means conceptually — don't edit any files",
            "should_trigger": False,
            "bucket": "negative_near_miss",
        },
    ]
    (evals_dir / "trigger_eval.json").write_text(
        json.dumps(trigger_payload, indent=2) + "\n", encoding="utf-8"
    )


def scaffold_skill(
    *,
    name: str,
    target_dir: Path,
    archetype: str,
    description: str,
    title: str | None = None,
    with_scripts: bool = False,
    with_references: bool = False,
    with_assets: bool = False,
    with_evals: bool = False,
    force: bool = False,
) -> Path:
    if not validate_skill.STRICT_NAME_RE.match(name) or len(name) > validate_skill.MAX_NAME_LEN:
        suggestion = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[: validate_skill.MAX_NAME_LEN]
        raise ValueError(
            f"Invalid skill name '{name}'. Must match ^[a-z0-9]+(?:-[a-z0-9]+)*$ (1-64 chars). "
            f"Suggested name: '{suggestion or 'my-skill'}'"
        )

    skill_dir = target_dir.expanduser().resolve() / name
    if skill_dir.exists() and not force:
        raise FileExistsError(
            f"Skill directory already exists: {skill_dir}. Use --force to overwrite or upgrade it surgically."
        )

    skill_title = title or slug_to_title(name)
    raw_template = load_template(archetype)
    rendered = (
        raw_template.replace("{{SKILL_NAME}}", name)
        .replace("{{SKILL_TITLE}}", skill_title)
        .replace("{{DESCRIPTION}}", normalize_description(description))
    )

    # Remove uncreated placeholder resource bullets if optional dirs were not requested
    skill_dir.mkdir(parents=True, exist_ok=True)
    extra_links: list[str] = []

    if with_scripts:
        scripts_dir = skill_dir / "scripts"
        scripts_dir.mkdir(parents=True, exist_ok=True)
        helper_path = scripts_dir / "helper.py"
        helper_path.write_text(
            "#!/usr/bin/env python3\n"
            f'"""Deterministic helper script for {name}."""\n\n'
            "from __future__ import annotations\n"
            "import argparse\n"
            "import sys\n\n\n"
            "def main(argv: list[str]) -> int:\n"
            f'    parser = argparse.ArgumentParser(description="Helper for {name}")\n'
            '    parser.add_argument("--check", action="store_true", help="Run health check")\n'
            "    args = parser.parse_args(argv[1:])\n"
            "    if args.check:\n"
            f'        print("{name}: OK")\n'
            "    return 0\n\n\n"
            'if __name__ == "__main__":\n'
            "    raise SystemExit(main(sys.argv))\n",
            encoding="utf-8",
        )
        extra_links.append("- `scripts/helper.py` — Execute via `python3 scripts/helper.py --check`.")

    if with_references:
        refs_dir = skill_dir / "references"
        refs_dir.mkdir(parents=True, exist_ok=True)
        (refs_dir / "guide.md").write_text(
            f"# {skill_title} — Reference Guide\n\n"
            "## Contents\n"
            "- [1. Detailed Specification](#1-detailed-specification)\n"
            "- [2. Edge Cases & Recovery](#2-edge-cases--recovery)\n\n"
            "## 1. Detailed Specification\n"
            "Place deep tables, schemas, and domain rules here so SKILL.md stays concise.\n\n"
            "## 2. Edge Cases & Recovery\n"
            "Document concrete failure modes and deterministic recovery commands here.\n",
            encoding="utf-8",
        )
        extra_links.append("- `references/guide.md` — Read on demand for deep specifications and edge cases.")

    if with_assets:
        assets_dir = skill_dir / "assets"
        assets_dir.mkdir(parents=True, exist_ok=True)
        (assets_dir / "template.json").write_text(
            json.dumps({"skill": name, "template_version": "1.0.0"}, indent=2) + "\n",
            encoding="utf-8",
        )
        extra_links.append("- `assets/template.json` — Starter output template.")

    if with_evals:
        seed_evals(skill_dir, name, skill_title)
        extra_links.append("- `evals/evals.json` & `evals/trigger_eval.json` — Regression and trigger eval suites.")

    # Clean template placeholder links if those dirs weren't created so validation passes immediately
    cleaned_lines: list[str] = []
    for line in rendered.splitlines():
        if not with_scripts and "scripts/<helper>.py" in line:
            continue
        if not with_references and ("references/<guide>.md" in line or "references/core-spec.md" in line or "references/operations.md" in line or "references/errors.md" in line):
            continue
        cleaned_lines.append(line)
    final_md = "\n".join(cleaned_lines).rstrip() + "\n"
    if extra_links and "## Bundled Resources" not in final_md and "## 5. Bundled Resources" not in final_md:
        final_md += "\n## Bundled Resources\n" + "\n".join(extra_links) + "\n"
    elif extra_links:
        final_md += "\n" + "\n".join(extra_links) + "\n"

    (skill_dir / "SKILL.md").write_text(final_md, encoding="utf-8")
    return skill_dir


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scaffold a spec-compliant Agent Skill from an archetype template."
    )
    parser.add_argument("name", help="Lowercase kebab-case skill name (e.g., api-contract-tester).")
    parser.add_argument(
        "--target-dir",
        default=".",
        help="Parent skills directory where <name>/ will be created (default: current directory).",
    )
    parser.add_argument(
        "--archetype",
        choices=ARCHETYPES,
        default="technique",
        help="Skill archetype template (default: technique).",
    )
    parser.add_argument(
        "--description",
        required=True,
        help="Third-person description stating capabilities, triggers ('Use when...'), and non-triggers.",
    )
    parser.add_argument("--title", help="Optional human-readable title (defaults to Title Case of name).")
    parser.add_argument("--with-scripts", action="store_true", help="Seed scripts/helper.py.")
    parser.add_argument("--with-references", action="store_true", help="Seed references/guide.md.")
    parser.add_argument("--with-assets", action="store_true", help="Seed assets/template.json.")
    parser.add_argument("--with-evals", action="store_true", help="Seed evals/evals.json and trigger_eval.json.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing directory if present.")
    return parser


def main(argv: list[str]) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv[1:])

    try:
        skill_dir = scaffold_skill(
            name=args.name,
            target_dir=Path(args.target_dir),
            archetype=args.archetype,
            description=args.description,
            title=args.title,
            with_scripts=args.with_scripts,
            with_references=args.with_references,
            with_assets=args.with_assets,
            with_evals=args.with_evals,
            force=args.force,
        )
    except (ValueError, FileExistsError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"Scaffolded '{args.name}' ({args.archetype}) at {skill_dir}")
    audit = validate_skill.validate_skill_dir(skill_dir)
    print(f"Preflight validation: [{audit.grade} {audit.total_score}/100] ({len(audit.errors)} errors, {len(audit.warnings)} warnings)")
    for e in audit.errors:
        print(f"  ERROR: {e}")
    for w in audit.warnings:
        print(f"  WARN:  {w}")

    # Check sibling overlap if other skills exist in target_dir
    siblings = validate_skill.discover_skill_dirs([str(skill_dir.parent)])
    if len(siblings) > 1:
        sibling_audits = [validate_skill.validate_skill_dir(s) for s in siblings]
        overlaps = [
            ov for ov in validate_skill.detect_trigger_overlaps(sibling_audits)
            if args.name in (ov["skill_a"], ov["skill_b"])
        ]
        for ov in overlaps:
            other = ov["skill_b"] if ov["skill_a"] == args.name else ov["skill_a"]
            print(
                f"  OVERLAP WARN [{ov['jaccard']:.2f}] with '{other}' "
                f"(shared: {', '.join(ov['shared_terms'][:6])})"
            )

    return 1 if audit.errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
