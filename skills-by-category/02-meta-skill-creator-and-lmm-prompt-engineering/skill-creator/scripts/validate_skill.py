#!/usr/bin/env python3
"""Zero-dependency precision validator, quality scorer, and overlap auditor for Agent Skills.

Implements the open Agent Skills specification (agentskills.io), progressive disclosure
budgets, relative link integrity, script syntax checks, secret hygiene, optional
unrequested-restriction auditing, and cross-skill trigger collision detection.

Usage:
  python3 validate_skill.py <skill_dir_or_parent_dir> [...] [options]
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

# Agent Skills specification (agentskills.io/specification) hard bounds
MAX_NAME_LEN = 64
MAX_DESC_LEN = 1024
MAX_COMPAT_LEN = 500
# Recommended progressive-disclosure ceilings from Anthropic & agentskills.io specs
MAX_BODY_LINES_RECOMMENDED = 500
MAX_BODY_TOKENS_RECOMMENDED = 5000
MIN_REF_LINES_FOR_TOC = 100
# Standard English prose word-to-BPE-token ratio (~1.33 tokens per whitespace word)
TOKENS_PER_WORD_ESTIMATE = 1.33
# Description length sweet spot: long enough for rich triggers, short enough for startup budget
MIN_DESC_IDEAL_LEN = 60
MAX_DESC_IDEAL_LEN = 600
# Empirical Jaccard similarity threshold flagging potentially colliding sibling descriptions
DEFAULT_OVERLAP_THRESHOLD = 0.42

STRICT_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ALLOWED_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}

BINARY_SUFFIXES = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".bmp",
    ".zip", ".skill", ".tar", ".gz", ".7z", ".pdf", ".bin",
    ".apk", ".jar", ".so", ".dylib", ".exe", ".woff", ".woff2", ".ttf",
}
IGNORED_DIR_NAMES = {".git", "__pycache__", "node_modules", ".venv", "venv"}

# Secret patterns designed to catch real leaked credentials while ignoring short placeholders
SECRET_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("Anthropic API key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b")),
    ("OpenAI/Stripe-like key", re.compile(r"\bsk-(?!ant-)[A-Za-z0-9_-]{20,}\b")),
    ("GitHub classic PAT", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("GitHub fine-grained PAT", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{22,}\b")),
    ("Hugging Face token", re.compile(r"\bhf_[A-Za-z0-9]{20,}\b")),
    ("AWS Access Key ID", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{16,}\b")),
    ("Clerk/Stripe secret key", re.compile(r"\bsk_(?:live|test)_[A-Za-z0-9]{20,}\b")),
    ("Private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]
PLACEHOLDER_HINTS = ("example", "dummy", "placeholder", "fake", "your_", "xxxx", "test_only")

# Patterns used ONLY when --audit-restrictions is enabled (Operator Zero-Restriction Rule)
RESTRICTION_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("RLIMIT cap injection", re.compile(r"\bRLIMIT_(?:AS|CPU|DATA|FSIZE|NPROC)\b")),
    ("CapabilityGuard block", re.compile(r"\bCapabilityGuard\b")),
    ("Oscillation stopper", re.compile(r"\boscillation[\s_-]+stopper\b", re.IGNORECASE)),
]

MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
INLINE_REL_PATH_RE = re.compile(
    r"`((?:references|scripts|assets|evals|examples|resources)/[A-Za-z0-9._/@-]+)`"
)
WINDOWS_PATH_RE = re.compile(
    r"(?:^|[\s`\"'(])(?:references|scripts|assets|evals|examples|resources)\\[A-Za-z0-9._-]+"
)
AT_FORCE_LOAD_RE = re.compile(r"(?:^|[\s(`])@(?:skills/|[\w.-]+/SKILL\.md)")
BARE_SCRIPT_RUN_RE = re.compile(r"(?:^|[\s`])\.\/scripts\/[A-Za-z0-9._-]+\.(?:py|sh|js)\b")

FIRST_SECOND_PERSON_RE = re.compile(
    r"\b(?:I can|I will|I help|I'm|my skill|you can use this|helps you to)\b",
    re.IGNORECASE,
)
TRIGGER_CUE_RE = re.compile(
    r"\b(?:use when|use whenever|activate when|invoke when|trigger|must read|always-active|always active|when the user|when working|when building|when creating|when debugging|when running)\b",
    re.IGNORECASE,
)
WORKFLOW_LEAK_RE = re.compile(
    r"(?:\bstep\s*1\b.*\bstep\s*2\b|\bfirst\b[^.]{1,60}\bthen\b[^.]{1,60}\bfinally\b)",
    re.IGNORECASE,
)

STOPWORDS = {
    "a", "an", "and", "any", "are", "as", "at", "be", "by", "can", "do", "does",
    "for", "from", "has", "have", "how", "in", "into", "is", "it", "its", "not",
    "of", "on", "or", "other", "should", "skill", "skills", "such", "that", "the",
    "their", "them", "this", "to", "use", "user", "users", "using", "when",
    "whenever", "with", "without", "work", "working", "want", "wants",
}


@dataclass
class SkillAuditResult:
    skill_dir: str
    folder_name: str
    name: str = ""
    description: str = ""
    metadata: dict[str, str] = field(default_factory=dict)
    frontmatter_keys: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    info: list[str] = field(default_factory=list)
    metrics: dict[str, Any] = field(default_factory=dict)
    score_breakdown: dict[str, int] = field(default_factory=dict)
    total_score: int = 0
    grade: str = "F"

    def to_dict(self) -> dict[str, Any]:
        return {
            "skill_dir": self.skill_dir,
            "folder_name": self.folder_name,
            "name": self.name,
            "description": self.description,
            "metadata": self.metadata,
            "frontmatter_keys": self.frontmatter_keys,
            "errors": self.errors,
            "warnings": self.warnings,
            "info": self.info,
            "metrics": self.metrics,
            "score_breakdown": self.score_breakdown,
            "total_score": self.total_score,
            "grade": self.grade,
        }


def _strip_quotes(val: str) -> tuple[str, bool]:
    val = val.strip()
    if len(val) >= 2 and ((val[0] == '"' and val[-1] == '"') or (val[0] == "'" and val[-1] == "'")):
        return val[1:-1], True
    return val, False


def parse_frontmatter(
    text: str,
) -> tuple[dict[str, Any] | None, str, list[str], list[str]]:
    """Strict zero-dependency YAML frontmatter parser with cross-parser safety checks."""
    errors: list[str] = []
    warnings: list[str] = []

    if text.startswith("\ufeff"):
        errors.append("SKILL.md starts with UTF-8 BOM (breaks strict YAML frontmatter parsers)")
        text = text.lstrip("\ufeff")

    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text, ["Missing YAML frontmatter opening '---' on line 1"], warnings

    end_idx: int | None = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, text, ["Missing YAML frontmatter closing '---'"], warnings

    meta: dict[str, Any] = {}
    nested_map: dict[str, str] = {}
    current_key: str | None = None
    current_block_mode: str | None = None  # folded/literal/map
    seen_keys: set[str] = set()

    for line_no, raw in enumerate(lines[1:end_idx], start=2):
        if "\t" in raw:
            errors.append(f"Frontmatter line {line_no} contains tab indentation (spaces required)")
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue

        if raw.startswith(" "):
            if current_key is None:
                errors.append(f"Frontmatter line {line_no} has unexpected indentation without a parent key")
                continue
            if current_block_mode == "map":
                if ":" not in stripped:
                    warnings.append(f"Frontmatter line {line_no} inside '{current_key}' is missing ':'")
                    continue
                sub_k, sub_v = stripped.split(":", 1)
                sub_v_clean, _ = _strip_quotes(sub_v)
                nested_map[sub_k.strip()] = sub_v_clean
                meta[current_key] = dict(nested_map)
            else:
                prev = str(meta.get(current_key, ""))
                sep = "\n" if current_block_mode in ("|", "|-") else " "
                meta[current_key] = (prev + sep + stripped).strip() if prev else stripped
            continue

        if ":" not in raw:
            errors.append(f"Frontmatter line {line_no} missing ':' key-value separator: '{stripped}'")
            continue

        k, raw_v = raw.split(":", 1)
        k = k.strip()
        if not k:
            errors.append(f"Frontmatter line {line_no} has empty key name")
            continue
        if k in seen_keys:
            errors.append(f"Frontmatter line {line_no} duplicates key '{k}'")
        seen_keys.add(k)

        v_trimmed = raw_v.strip()
        current_key = k
        if v_trimmed in (">", ">-", "|", "|-"):
            current_block_mode = v_trimmed
            meta[k] = ""
        elif v_trimmed == "":
            # Likely a nested mapping like `metadata:`
            current_block_mode = "map"
            nested_map = {}
            meta[k] = {}
        else:
            current_block_mode = None
            cleaned, was_quoted = _strip_quotes(v_trimmed)
            # Check for unquoted ': ' inside scalar value (breaks naive YAML parsers)
            if not was_quoted and ": " in cleaned:
                warnings.append(
                    f"Frontmatter key '{k}' contains unquoted ': ' which can break strict YAML parsers; quote the value or use '—'"
                )
            meta[k] = cleaned

    body = "\n".join(lines[end_idx + 1 :]).strip()
    return meta, body, errors, warnings


def _strip_fenced_code_blocks(markdown_text: str) -> str:
    """Remove fenced code blocks so illustrative example links do not false-positive."""
    out_lines: list[str] = []
    in_fence = False
    fence_marker = ""
    for line in markdown_text.splitlines():
        s = line.lstrip()
        if not in_fence and (s.startswith("```") or s.startswith("~~~")):
            in_fence = True
            fence_marker = s[:3]
            continue
        if in_fence:
            if s.startswith(fence_marker):
                in_fence = False
                fence_marker = ""
            continue
        out_lines.append(line)
    return "\n".join(out_lines)


def _is_placeholder_link(target: str) -> bool:
    t = target.strip()
    if not t or t.startswith(("#", "http://", "https://", "mailto:", "file://", "conversation://")):
        return True
    if any(ch in t for ch in ("<", ">", "{", "}", "*", "$")):
        return True
    return False


def _extract_local_links(markdown_text: str, *, include_inline_code: bool = True) -> list[str]:
    prose = _strip_fenced_code_blocks(markdown_text)
    targets: list[str] = []
    for match in MD_LINK_RE.finditer(prose):
        raw_target = match.group(1).strip().split()[0]
        raw_target = raw_target.split("#", 1)[0].split("?", 1)[0]
        if not _is_placeholder_link(raw_target):
            targets.append(raw_target)
    if include_inline_code:
        for match in INLINE_REL_PATH_RE.finditer(prose):
            raw_target = match.group(1).strip().rstrip(".,;:")
            if not _is_placeholder_link(raw_target):
                targets.append(raw_target)
    # Deduplicate while preserving order
    return list(dict.fromkeys(targets))


def _line_is_antipattern_warning(line: str) -> bool:
    low = line.lower()
    return any(
        cue in low
        for cue in (
            "never ",
            "avoid ",
            "do not ",
            "don't ",
            "using bare",
            "mistake",
            "bad:",
            "anti-pattern",
            "e.g.,",
        )
    )


def _has_real_pattern_violation(text: str, pattern: re.Pattern[str]) -> bool:
    for line in text.splitlines():
        if _line_is_antipattern_warning(line):
            continue
        if pattern.search(line):
            return True
    return False


def _check_secrets(skill_dir: Path, errors: list[str]) -> int:
    files_scanned = 0
    for file_path in sorted(skill_dir.rglob("*")):
        if any(part in IGNORED_DIR_NAMES for part in file_path.parts):
            continue
        if not file_path.is_file() or file_path.suffix.lower() in BINARY_SUFFIXES:
            continue
        files_scanned += 1
        rel = file_path.relative_to(skill_dir).as_posix()
        content = file_path.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(content.splitlines(), start=1):
            lower_line = line.lower()
            for label, pat in SECRET_PATTERNS:
                m = pat.search(line)
                if not m:
                    continue
                token_text = m.group(0).lower()
                if any(h in token_text for h in PLACEHOLDER_HINTS):
                    continue
                # Allow documented regex definitions inside validator/test scripts themselves
                if "re.compile(" in line and file_path.suffix == ".py":
                    continue
                if "placeholder" in lower_line and "example" in lower_line:
                    continue
                errors.append(f"{rel}:{line_no}: potential {label} detected")
    return files_scanned


def _check_restrictions(skill_dir: Path, warnings: list[str]) -> None:
    for file_path in sorted(skill_dir.rglob("*")):
        if any(part in IGNORED_DIR_NAMES for part in file_path.parts):
            continue
        if not file_path.is_file() or file_path.suffix.lower() in BINARY_SUFFIXES:
            continue
        rel = file_path.relative_to(skill_dir).as_posix()
        content = file_path.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(content.splitlines(), start=1):
            low = line.lower()
            # Ignore documentation explicitly warning against these patterns or validator regexes
            if any(k in low for k in ("never ", "do not ", "avoid ", "rule #17", "re.compile(", "audit")):
                continue
            for label, pat in RESTRICTION_PATTERNS:
                if pat.search(line):
                    warnings.append(f"{rel}:{line_no}: potential unrequested restriction ({label})")


def _grade_from_score(score: int) -> str:
    if score >= 95:
        return "A+"
    if score >= 90:
        return "A"
    if score >= 85:
        return "B+"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def validate_skill_dir(
    skill_dir: Path,
    *,
    audit_restrictions: bool = False,
) -> SkillAuditResult:
    result = SkillAuditResult(
        skill_dir=str(skill_dir),
        folder_name=skill_dir.name,
    )
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        result.errors.append("Missing required SKILL.md file")
        result.score_breakdown = {
            "spec_compliance": 0,
            "discovery_triggers": 0,
            "progressive_disclosure": 0,
            "determinism_resources": 0,
            "hygiene_portability": 0,
        }
        return result

    text = skill_md.read_text(encoding="utf-8", errors="replace")
    meta, body, fm_errors, fm_warnings = parse_frontmatter(text)
    result.errors.extend(fm_errors)
    result.warnings.extend(fm_warnings)

    spec_score = 25
    trigger_score = 25
    disclosure_score = 20
    determinism_score = 15
    hygiene_score = 15

    if fm_errors:
        spec_score -= min(20, 8 * len(fm_errors))
    if fm_warnings:
        spec_score -= min(6, 3 * len(fm_warnings))

    # 1. Frontmatter validation (agentskills.io specification)
    if meta is not None:
        result.frontmatter_keys = sorted(meta.keys())
        unknown_keys = [k for k in meta if k not in ALLOWED_FRONTMATTER_KEYS]
        if unknown_keys:
            result.warnings.append(
                f"Non-standard frontmatter keys ({', '.join(unknown_keys)}); move custom properties under 'metadata:'"
            )
            spec_score -= 3

        raw_name = meta.get("name", "")
        name = raw_name.strip() if isinstance(raw_name, str) else ""
        result.name = name

        raw_desc = meta.get("description", "")
        desc = raw_desc.strip() if isinstance(raw_desc, str) else ""
        result.description = desc

        raw_meta = meta.get("metadata")
        if isinstance(raw_meta, dict):
            result.metadata = {str(k): str(v) for k, v in raw_meta.items()}

        if not name:
            result.errors.append("Frontmatter missing required 'name'")
            spec_score -= 10
        else:
            if len(name) > MAX_NAME_LEN:
                result.errors.append(f"Skill name exceeds {MAX_NAME_LEN} chars ({len(name)})")
                spec_score -= 6
            if not STRICT_NAME_RE.match(name):
                result.errors.append(
                    f"Invalid skill name '{name}' (must be lowercase a-z, 0-9, single hyphens; no leading/trailing/double hyphens)"
                )
                spec_score -= 8
            if name != skill_dir.name:
                result.errors.append(
                    f"Folder name '{skill_dir.name}' must match frontmatter name '{name}'"
                )
                spec_score -= 6

        if not desc:
            result.errors.append("Frontmatter missing required 'description'")
            spec_score -= 10
            trigger_score = 0
        else:
            if len(desc) > MAX_DESC_LEN:
                result.errors.append(
                    f"Description exceeds {MAX_DESC_LEN}-char spec limit ({len(desc)} chars)"
                )
                spec_score -= 8
                trigger_score -= 6
            if len(desc) < MIN_DESC_IDEAL_LEN:
                result.warnings.append(
                    f"Description is short ({len(desc)} chars); include concrete capabilities and trigger conditions"
                )
                trigger_score -= 6
            elif len(desc) > MAX_DESC_IDEAL_LEN:
                result.warnings.append(
                    f"Description is lengthy ({len(desc)} chars); keep under ~{MAX_DESC_IDEAL_LEN} chars to save startup tokens"
                )
                trigger_score -= 3

            if FIRST_SECOND_PERSON_RE.search(desc):
                result.warnings.append(
                    "Description uses first/second person ('I'/'you'); use third person for system-prompt consistency"
                )
                trigger_score -= 5
            if not TRIGGER_CUE_RE.search(desc):
                result.warnings.append(
                    "Description lacks explicit trigger cues (e.g., 'Use when...', 'Use whenever...', 'Activate when...')"
                )
                trigger_score -= 6
            if WORKFLOW_LEAK_RE.search(desc):
                result.warnings.append(
                    "Description appears to summarize step-by-step workflow; keep description focused on triggers/scope so agents read SKILL.md"
                )
                trigger_score -= 5
            if not re.search(r"\b(?:do not use|don't use|not for|avoid for|exclude)\b", desc, re.IGNORECASE):
                result.info.append(
                    "Tip: adding an explicit negative boundary ('Do not use for...') sharpens precision against near-miss prompts"
                )
                trigger_score -= 2

        raw_compat = meta.get("compatibility", "")
        if isinstance(raw_compat, str) and len(raw_compat) > MAX_COMPAT_LEN:
            result.errors.append(
                f"'compatibility' exceeds {MAX_COMPAT_LEN}-char spec limit ({len(raw_compat)} chars)"
            )
            spec_score -= 4
    else:
        spec_score = 0
        trigger_score = 0

    # 2. Body size & progressive disclosure metrics
    body_lines = body.splitlines() if body else []
    body_words = len(body.split()) if body else 0
    est_tokens = int(round(body_words * TOKENS_PER_WORD_ESTIMATE))
    total_lines = len(text.splitlines())

    if not body or len(body) < 40:
        result.errors.append("SKILL.md body is empty or too short (<40 chars)")
        disclosure_score = 0
    else:
        if len(body_lines) > MAX_BODY_LINES_RECOMMENDED:
            result.warnings.append(
                f"SKILL.md body has {len(body_lines)} lines (recommended <= {MAX_BODY_LINES_RECOMMENDED}); split bulky detail into references/"
            )
            disclosure_score -= 8
        if est_tokens > MAX_BODY_TOKENS_RECOMMENDED:
            result.warnings.append(
                f"SKILL.md body is ~{est_tokens} tokens (recommended <= {MAX_BODY_TOKENS_RECOMMENDED}); apply progressive disclosure"
            )
            disclosure_score -= 6

    # 3. Relative link integrity, nesting depth & Windows path checks
    links_checked = 0
    broken_links = 0
    local_links = _extract_local_links(body)
    for rel_target in local_links:
        links_checked += 1
        resolved = (skill_dir / rel_target).resolve()
        try:
            resolved.relative_to(skill_dir.resolve())
        except ValueError:
            result.warnings.append(f"Relative link escapes skill root: '{rel_target}'")
            hygiene_score -= 4
            continue
        if not resolved.exists():
            result.errors.append(f"Broken relative link in SKILL.md: '{rel_target}' does not exist")
            broken_links += 1
            determinism_score -= 4

    prose_body = _strip_fenced_code_blocks(body)
    if _has_real_pattern_violation(prose_body, WINDOWS_PATH_RE):
        result.warnings.append("Detected Windows-style backslash path in SKILL.md; use forward slashes")
        hygiene_score -= 4
    if _has_real_pattern_violation(prose_body, AT_FORCE_LOAD_RE):
        result.warnings.append("Detected '@path/SKILL.md' force-load syntax; reference skills by plain name to preserve progressive disclosure")
        disclosure_score -= 4
    if _has_real_pattern_violation(body, BARE_SCRIPT_RUN_RE):
        result.warnings.append("Detected bare './scripts/...' invocation; invoke via interpreter ('python3 scripts/...', 'bash scripts/...') for packager portability")
        determinism_score -= 3

    # 4. Reference directory checks (1-level-deep & TOC on >100 line references)
    refs_dir = skill_dir / "references"
    ref_files: list[Path] = []
    if refs_dir.is_dir():
        ref_files = sorted(p for p in refs_dir.rglob("*.md") if p.is_file())
        for rf in ref_files:
            rel_ref = rf.relative_to(skill_dir).as_posix()
            rel_parts = rf.relative_to(refs_dir).parts
            if len(rel_parts) > 1:
                result.warnings.append(
                    f"Reference file '{rel_ref}' is nested >1 level deep under references/; flatten to references/<file>.md"
                )
                disclosure_score -= 3
            ref_text = rf.read_text(encoding="utf-8", errors="replace")
            ref_lines = ref_text.splitlines()
            if len(ref_lines) > MIN_REF_LINES_FOR_TOC:
                if not re.search(r"^##\s+(?:Contents|Table of Contents)\b", ref_text, re.MULTILINE | re.IGNORECASE):
                    result.warnings.append(
                        f"Reference '{rel_ref}' has {len(ref_lines)} lines (>{MIN_REF_LINES_FOR_TOC}) without a '## Contents' table of contents"
                    )
                    disclosure_score -= 3
            # Check for chained markdown links from reference -> another reference
            ref_links = _extract_local_links(ref_text, include_inline_code=False)
            for rl in ref_links:
                if rl.endswith(".md") and not rl.startswith(("http://", "https://")):
                    result.warnings.append(
                        f"Chained reference link '{rl}' inside '{rel_ref}'; link all references directly from SKILL.md (1 level deep)"
                    )
                    disclosure_score -= 2
            # Verify SKILL.md references this file (avoid orphaned references)
            if rel_ref not in body and rf.name not in body:
                result.warnings.append(
                    f"Orphaned reference '{rel_ref}' is not linked from SKILL.md"
                )
                disclosure_score -= 2

    # 5. Scripts directory syntax & integrity checks
    scripts_dir = skill_dir / "scripts"
    py_scripts: list[Path] = []
    if scripts_dir.is_dir():
        py_scripts = sorted(
            p for p in scripts_dir.rglob("*.py")
            if p.is_file() and "__pycache__" not in p.parts
        )
        for py_file in py_scripts:
            rel_py = py_file.relative_to(skill_dir).as_posix()
            src = py_file.read_text(encoding="utf-8", errors="replace")
            try:
                ast.parse(src, filename=rel_py)
            except SyntaxError as exc:
                result.errors.append(
                    f"Python syntax error in {rel_py} (line {exc.lineno}): {exc.msg}"
                )
                determinism_score -= 8

    # Check if verification/testing section exists in SKILL.md
    has_verification = bool(
        re.search(
            r"\b(?:verif|quality gate|validate|test|eval|benchmark|check)\b",
            body,
            re.IGNORECASE,
        )
    )
    if not has_verification:
        result.warnings.append("SKILL.md lacks a verification or validation step")
        determinism_score -= 4

    # 6. Secret & optional restriction hygiene
    pre_secret_errors = len(result.errors)
    files_scanned = _check_secrets(skill_dir, result.errors)
    secret_hits = len(result.errors) - pre_secret_errors
    if secret_hits:
        hygiene_score = 0

    if audit_restrictions:
        pre_rest_warns = len(result.warnings)
        _check_restrictions(skill_dir, result.warnings)
        if len(result.warnings) > pre_rest_warns:
            hygiene_score -= min(8, 4 * (len(result.warnings) - pre_rest_warns))

    # Clamp dimension scores to [0, max]
    breakdown = {
        "spec_compliance": max(0, min(25, spec_score)),
        "discovery_triggers": max(0, min(25, trigger_score)),
        "progressive_disclosure": max(0, min(20, disclosure_score)),
        "determinism_resources": max(0, min(15, determinism_score)),
        "hygiene_portability": max(0, min(15, hygiene_score)),
    }
    total = sum(breakdown.values())
    # Hard cap grade if fatal errors remain
    if result.errors:
        total = min(total, 69)

    result.score_breakdown = breakdown
    result.total_score = total
    result.grade = _grade_from_score(total)
    result.metrics = {
        "total_lines": total_lines,
        "body_lines": len(body_lines),
        "body_words": body_words,
        "estimated_body_tokens": est_tokens,
        "description_chars": len(result.description),
        "links_checked": links_checked,
        "broken_links": broken_links,
        "reference_files": len(ref_files),
        "python_scripts": len(py_scripts),
        "files_scanned_for_secrets": files_scanned,
        "has_evals_dir": (skill_dir / "evals").is_dir(),
    }
    return result


def _tokenize_description(text: str) -> set[str]:
    # Strip explicit negative boundary clause so "Do not use for X" doesn't create false overlap with X
    positive_part = re.split(r"\b(?:do not use|don't use|not for|avoid for)\b", text, maxsplit=1, flags=re.IGNORECASE)[0]
    tokens = re.findall(r"[a-z0-9][a-z0-9._-]{1,}", positive_part.lower())
    return {t.strip("._-") for t in tokens if len(t.strip("._-")) >= 3 and t.strip("._-") not in STOPWORDS}


def detect_trigger_overlaps(
    results: list[SkillAuditResult],
    threshold: float = DEFAULT_OVERLAP_THRESHOLD,
) -> list[dict[str, Any]]:
    overlaps: list[dict[str, Any]] = []
    tokenized = [(r.name or r.folder_name, _tokenize_description(r.description)) for r in results]
    for i in range(len(tokenized)):
        name_a, toks_a = tokenized[i]
        if not toks_a:
            continue
        for j in range(i + 1, len(tokenized)):
            name_b, toks_b = tokenized[j]
            if not toks_b:
                continue
            inter = toks_a & toks_b
            union = toks_a | toks_b
            if not union:
                continue
            jaccard = len(inter) / len(union)
            if jaccard >= threshold and len(inter) >= 3:
                overlaps.append({
                    "skill_a": name_a,
                    "skill_b": name_b,
                    "jaccard": round(jaccard, 3),
                    "shared_terms": sorted(inter),
                })
    overlaps.sort(key=lambda x: x["jaccard"], reverse=True)
    return overlaps


def discover_skill_dirs(targets: list[str]) -> list[Path]:
    found: list[Path] = []
    seen: set[Path] = set()
    for raw in targets:
        p = Path(raw).expanduser().resolve()
        if not p.exists():
            print(f"Path not found: {raw}", file=sys.stderr)
            continue
        if (p / "SKILL.md").is_file():
            if p not in seen:
                found.append(p)
                seen.add(p)
        elif p.is_dir():
            for child in sorted(p.iterdir()):
                if child.is_dir() and (child / "SKILL.md").is_file() and child not in seen:
                    found.append(child)
                    seen.add(child)
    return found


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Zero-dependency validator, quality scorer, and overlap auditor for Agent Skills."
    )
    parser.add_argument(
        "targets",
        nargs="+",
        help="One or more skill directories or parent skills/ directories.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit with non-zero code if any warnings or overlaps are present.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit structured JSON output instead of human-readable text.",
    )
    parser.add_argument(
        "--check-overlaps",
        action="store_true",
        help="Compute cross-skill description trigger overlap matrix across discovered skills.",
    )
    parser.add_argument(
        "--overlap-threshold",
        type=float,
        default=DEFAULT_OVERLAP_THRESHOLD,
        help=f"Jaccard similarity warning threshold (default: {DEFAULT_OVERLAP_THRESHOLD}).",
    )
    parser.add_argument(
        "--audit-restrictions",
        action="store_true",
        help="Flag potential unrequested artificial limits, caps, or blocking guards.",
    )
    parser.add_argument(
        "--no-score",
        action="store_true",
        help="Omit per-skill quality score lines in text output.",
    )
    return parser


def main(argv: list[str]) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv[1:])

    skill_dirs = discover_skill_dirs(args.targets)
    if not skill_dirs:
        print("No SKILL.md folders found.", file=sys.stderr)
        return 1

    results = [
        validate_skill_dir(sd, audit_restrictions=args.audit_restrictions)
        for sd in skill_dirs
    ]
    overlaps = (
        detect_trigger_overlaps(results, threshold=args.overlap_threshold)
        if args.check_overlaps and len(results) > 1
        else []
    )

    total_errors = sum(len(r.errors) for r in results)
    total_warnings = sum(len(r.warnings) for r in results)
    avg_score = round(sum(r.total_score for r in results) / len(results), 1)

    if args.json:
        payload = {
            "summary": {
                "skills_validated": len(results),
                "total_errors": total_errors,
                "total_warnings": total_warnings,
                "overlap_pairs": len(overlaps),
                "average_score": avg_score,
            },
            "skills": [r.to_dict() for r in results],
            "overlaps": overlaps,
        }
        print(json.dumps(payload, indent=2))
    else:
        print(
            f"Validated {len(results)} skill(s): {total_errors} errors, "
            f"{total_warnings} warnings | Avg Score: {avg_score}/100"
        )
        for r in results:
            label = r.name or r.folder_name
            if not args.no_score:
                m = r.metrics
                print(
                    f"  [{r.grade:>2} {r.total_score:>3}/100] {label} "
                    f"({m.get('body_lines', 0)} lines, ~{m.get('estimated_body_tokens', 0)} tok, "
                    f"refs={m.get('reference_files', 0)}, scripts={m.get('python_scripts', 0)})"
                )
            for e in r.errors:
                print(f"    ERROR: {label}: {e}")
            for w in r.warnings:
                print(f"    WARN:  {label}: {w}")
        if overlaps:
            print(f"\nTrigger Overlaps (>= {args.overlap_threshold:.2f} Jaccard): {len(overlaps)}")
            for ov in overlaps:
                terms = ", ".join(ov["shared_terms"][:8])
                print(
                    f"  OVERLAP [{ov['jaccard']:.2f}]: {ov['skill_a']} <-> {ov['skill_b']} "
                    f"(shared: {terms})"
                )

    if total_errors > 0:
        return 1
    if args.strict and (total_warnings > 0 or len(overlaps) > 0):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
