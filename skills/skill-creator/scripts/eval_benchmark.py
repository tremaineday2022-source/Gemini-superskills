#!/usr/bin/env python3
"""Zero-dependency evaluation, trigger-scoring, benchmark aggregation, and HTML reporting engine.

Subcommands:
  init-evals      Scaffold evals/evals.json and evals/trigger_eval.json for a skill.
  score-triggers  Deterministically evaluate trigger precision/recall/F1 & sibling collisions.
  aggregate       Aggregate grading.json & timing.json runs into benchmark.json + benchmark.md.
  render-report   Generate a self-contained offline HTML Audit & Benchmark Dashboard.

Usage:
  python3 eval_benchmark.py <subcommand> [options]
"""

from __future__ import annotations

import argparse
import html
import json
import math
import re
import statistics
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import validate_skill  # noqa: E402

# Empirical BM25 parameters (standard Robertson/Walker defaults: k1=1.2, b=0.75)
BM25_K1 = 1.2
BM25_B = 0.75
# Default trigger threshold calibrated for normalized positive-cue match score
DEFAULT_TRIGGER_THRESHOLD = 0.24
# Pass-rate standard deviation above 0.25 indicates noisy/flaky instruction wording
HIGH_VARIANCE_STDDEV_THRESHOLD = 0.25
# Flag if skill adds >3x token overhead for <5% pass-rate improvement
MAX_TOKEN_OVERHEAD_MULTIPLIER = 3.0
MIN_PASS_GAIN_FOR_HEAVY_TOKENS = 0.05

TOKEN_STOPWORDS = (validate_skill.STOPWORDS - {"skill", "skills"}) | {
    "about", "all", "also", "been", "before", "being", "between", "both", "but",
    "could", "each", "file", "files", "from", "good", "help", "here", "just",
    "like", "make", "more", "need", "new", "only", "out", "please", "really",
    "same", "some", "still", "than", "then", "there", "these", "they", "thing",
    "things", "very", "well", "what", "where", "which", "while", "will", "would",
    "your", "you",
}


def _light_stem(token: str) -> str:
    """Deterministic suffix normalizer (zero external deps) for trigger recall."""
    t = token.lower().strip("._-")
    if len(t) <= 4:
        return t
    for suffix in ("ation", "izing", "ising", "ment", "ness", "ing", "ied", "ies", "ers", "ed", "es", "ly", "s"):
        if t.endswith(suffix) and len(t) - len(suffix) >= 3:
            if suffix == "ies":
                return t[:-3] + "y"
            if suffix == "ied":
                return t[:-3] + "y"
            return t[: -len(suffix)]
    return t


def _tokenize_terms(text: str) -> list[str]:
    raw = re.findall(r"[a-z0-9][a-z0-9_-]{1,}", text.lower())
    out: list[str] = []
    for tok in raw:
        parts = [p for p in re.split(r"[_-]+", tok) if len(p) >= 2]
        if len(parts) > 1:
            # Keep compound + sub-parts so "skill-creator" matches "skill" + "creator"
            stemmed_parts = [_light_stem(p) for p in parts if p not in TOKEN_STOPWORDS]
            out.extend(stemmed_parts)
            out.append("-".join(parts))
        else:
            if tok not in TOKEN_STOPWORDS:
                out.append(_light_stem(tok))
    return out


def _bigrams(tokens: list[str]) -> set[str]:
    return {f"{tokens[i]} {tokens[i + 1]}" for i in range(len(tokens) - 1)}


def _split_positive_negative_desc(description: str) -> tuple[str, str]:
    parts = re.split(
        r"\b(?:do not use|don't use|not for|avoid for|never use for)\b",
        description,
        maxsplit=1,
        flags=re.IGNORECASE,
    )
    pos = parts[0].strip()
    neg = parts[1].strip() if len(parts) > 1 else ""
    return pos, neg


def score_trigger_set(
    skill_dir: Path,
    eval_items: list[dict[str, Any]],
    *,
    skills_root: Path | None = None,
    threshold: float = DEFAULT_TRIGGER_THRESHOLD,
) -> dict[str, Any]:
    target_audit = validate_skill.validate_skill_dir(skill_dir)
    if not target_audit.description:
        raise ValueError(f"Skill at {skill_dir} has no valid description to score.")

    target_name = target_audit.name or skill_dir.name
    # Build skill corpus (target + optional siblings for IDF & collision competition)
    corpus_docs: dict[str, dict[str, Any]] = {}
    candidate_dirs: list[Path] = [skill_dir.resolve()]
    if skills_root is not None:
        for sd in validate_skill.discover_skill_dirs([str(skills_root)]):
            if sd.resolve() != skill_dir.resolve():
                candidate_dirs.append(sd.resolve())

    for sd in candidate_dirs:
        au = target_audit if sd == skill_dir.resolve() else validate_skill.validate_skill_dir(sd)
        sname = au.name or sd.name
        # Never let a live installed copy in skills_root overwrite a draft/snapshot target of the same skill
        if sd != skill_dir.resolve() and sname == target_name:
            continue
        pos_desc, neg_desc = _split_positive_negative_desc(au.description)
        pos_text = f"{sname.replace('-', ' ')} {sname.replace('-', ' ')} {pos_desc}"
        pos_tokens = _tokenize_terms(pos_text)
        name_tokens = set(_tokenize_terms(sname.replace("-", " ")))
        neg_raw_tokens = _tokenize_terms(neg_desc)
        # Only exclusively-negative terms penalize unigrams so shared anchor nouns (e.g. 'skill') never self-penalize
        neg_tokens = set(neg_raw_tokens) - set(pos_tokens)
        corpus_docs[sname] = {
            "name": sname,
            "name_tokens": name_tokens,
            "pos_tokens": pos_tokens,
            "pos_counts": Counter(pos_tokens),
            "pos_bigrams": _bigrams(pos_tokens),
            "neg_tokens": neg_tokens,
            "neg_bigrams": _bigrams(neg_raw_tokens),
            "len": max(1, len(pos_tokens)),
        }

    # Document frequency for IDF across corpus (smoothed so single-skill mode works cleanly)
    n_docs = len(corpus_docs)
    df: Counter[str] = Counter()
    for doc in corpus_docs.values():
        for term in set(doc["pos_tokens"]):
            df[term] += 1
    avg_dl = sum(d["len"] for d in corpus_docs.values()) / max(1, n_docs)

    def _idf(term: str) -> float:
        if n_docs == 1:
            return 1.0
        freq = df.get(term, 0)
        return math.log(1.0 + (n_docs - freq + 0.5) / (freq + 0.5))

    def _score_doc(doc: dict[str, Any], q_tokens: list[str], q_bigrams: set[str], raw_query: str) -> float:
        if not q_tokens:
            return 0.0
        q_unique = list(dict.fromkeys(q_tokens))
        q_set = set(q_unique)
        dl = doc["len"]
        bm25_raw = 0.0
        max_possible = 0.0
        matched_unigrams = 0
        for qt in q_unique:
            idf = _idf(qt)
            max_possible += idf * (BM25_K1 + 1.0)
            tf = doc["pos_counts"].get(qt, 0)
            if tf > 0:
                matched_unigrams += 1
                num = tf * (BM25_K1 + 1.0)
                den = tf + BM25_K1 * (1.0 - BM25_B + BM25_B * (dl / max(1.0, avg_dl)))
                bm25_raw += idf * (num / den)

        # Normalize into [0, 1] scale using capped query denominator so long realistic prompts aren't penalized
        denom = max(1.0, min(max_possible, 5.0 * (BM25_K1 + 1.0)))
        norm_score = min(1.0, bm25_raw / denom)

        # Bigram phrase bonus (+0.12 per matching bigram, capped at +0.25)
        shared_bi = len(q_bigrams & doc["pos_bigrams"])
        norm_score += min(0.25, 0.12 * shared_bi)

        # Dampen stray secondary-word hits when neither a core skill-name token nor any positive bigram matched
        has_name_anchor = bool(q_set & doc["name_tokens"])
        if not has_name_anchor and shared_bi == 0 and matched_unigrams <= 2:
            norm_score *= 0.55

        # Direct skill name mention bonus
        if doc["name"] in raw_query.lower() or doc["name"].replace("-", " ") in raw_query.lower():
            norm_score += 0.30

        # Negative boundary penalty when query matches the skill's "Do not use for..." terms or bigrams
        if doc["neg_tokens"] or doc["neg_bigrams"]:
            neg_hits = len(q_set & doc["neg_tokens"])
            neg_bi_hits = len(q_bigrams & doc["neg_bigrams"])
            if neg_hits >= 2 or neg_bi_hits >= 1:
                norm_score -= min(0.45, 0.14 * neg_hits + 0.22 * neg_bi_hits)

        return round(max(0.0, min(1.0, norm_score)), 4)

    details: list[dict[str, Any]] = []
    tp = tn = fp = fn = 0
    bucket_stats: dict[str, dict[str, int]] = {}
    collisions: Counter[str] = Counter()

    for idx, item in enumerate(eval_items, start=1):
        query = str(item.get("query", "")).strip()
        should_trigger = bool(item.get("should_trigger", False))
        bucket = str(item.get("bucket", "positive" if should_trigger else "negative"))

        q_tokens = _tokenize_terms(query)
        q_bigrams = _bigrams(q_tokens)

        scores = {
            sname: _score_doc(doc, q_tokens, q_bigrams, query)
            for sname, doc in corpus_docs.items()
        }
        target_score = scores[target_name]
        ranked = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
        top_skill, top_score = ranked[0]
        runner_up = ranked[1] if len(ranked) > 1 else (None, 0.0)

        # Trigger condition: exceeds threshold AND (if siblings exist) isn't decisively beaten by a sibling
        competitor_beats_target = (
            top_skill != target_name and (top_score - target_score) > 0.08
        )
        predicted = (target_score >= threshold) and not competitor_beats_target
        correct = predicted == should_trigger

        if should_trigger and predicted:
            tp += 1
        elif not should_trigger and not predicted:
            tn += 1
        elif not should_trigger and predicted:
            fp += 1
        else:
            fn += 1

        if should_trigger and top_skill != target_name:
            collisions[top_skill] += 1

        b = bucket_stats.setdefault(bucket, {"correct": 0, "total": 0})
        b["total"] += 1
        if correct:
            b["correct"] += 1

        details.append({
            "id": idx,
            "query": query,
            "bucket": bucket,
            "should_trigger": should_trigger,
            "predicted_trigger": predicted,
            "correct": correct,
            "target_score": target_score,
            "top_skill": top_skill,
            "top_score": top_score,
            "runner_up": runner_up[0],
            "runner_up_score": runner_up[1],
            "collision": top_skill if (should_trigger and top_skill != target_name) else None,
        })

    total = max(1, tp + tn + fp + fn)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 1.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 1.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0.0
    accuracy = (tp + tn) / total

    return {
        "skill_name": target_name,
        "skills_in_competition": len(corpus_docs),
        "threshold": threshold,
        "summary": {
            "total": tp + tn + fp + fn,
            "tp": tp,
            "tn": tn,
            "fp": fp,
            "fn": fn,
            "precision": round(precision, 4),
            "recall": round(recall, 4),
            "f1": round(f1, 4),
            "accuracy": round(accuracy, 4),
        },
        "buckets": {
            k: {
                "correct": v["correct"],
                "total": v["total"],
                "accuracy": round(v["correct"] / max(1, v["total"]), 4),
            }
            for k, v in sorted(bucket_stats.items())
        },
        "sibling_collisions": dict(collisions.most_common()),
        "results": details,
    }


def _stat_block(values: list[float]) -> dict[str, float]:
    if not values:
        return {"mean": 0.0, "stddev": 0.0, "min": 0.0, "max": 0.0}
    mean_v = statistics.mean(values)
    std_v = statistics.stdev(values) if len(values) > 1 else 0.0
    return {
        "mean": round(mean_v, 4),
        "stddev": round(std_v, 4),
        "min": round(min(values), 4),
        "max": round(max(values), 4),
    }


def aggregate_benchmark(iteration_dir: Path, skill_name: str, out_dir: Path | None = None) -> dict[str, Any]:
    """Aggregate Anthropic-compatible grading.json and timing.json across eval directories."""
    it_dir = iteration_dir.expanduser().resolve()
    if not it_dir.is_dir():
        raise FileNotFoundError(f"Iteration directory not found: {it_dir}")

    eval_dirs = sorted(p for p in it_dir.iterdir() if p.is_dir() and p.name.startswith("eval-"))
    if not eval_dirs:
        raise ValueError(f"No eval-* subdirectories found inside {it_dir}")

    config_order_priority = {"with_skill": 0, "old_skill": 1, "without_skill": 2}
    runs: list[dict[str, Any]] = []
    configs_seen: set[str] = set()
    assertion_outcomes: dict[str, dict[str, list[bool]]] = {}
    eval_pass_by_config: dict[tuple[str, str], list[float]] = {}

    for ed in eval_dirs:
        meta_path = ed / "eval_metadata.json"
        eval_meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {}
        eval_name = str(eval_meta.get("eval_name") or ed.name)
        eval_id = eval_meta.get("eval_id", ed.name)

        for cfg_dir in sorted(
            (p for p in ed.iterdir() if p.is_dir()),
            key=lambda p: (config_order_priority.get(p.name, 99), p.name),
        ):
            grading_path = cfg_dir / "grading.json"
            timing_path = cfg_dir / "timing.json"
            if not grading_path.is_file() and not timing_path.is_file():
                continue

            cfg_name = cfg_dir.name
            configs_seen.add(cfg_name)
            grading = json.loads(grading_path.read_text(encoding="utf-8")) if grading_path.is_file() else {}
            timing = json.loads(timing_path.read_text(encoding="utf-8")) if timing_path.is_file() else {}

            expectations = grading.get("expectations", [])
            if expectations:
                passed_cnt = sum(1 for ex in expectations if ex.get("passed") is True)
                total_cnt = len(expectations)
                pass_rate = passed_cnt / total_cnt
                for ex in expectations:
                    txt = str(ex.get("text", "")).strip()
                    if txt:
                        assertion_outcomes.setdefault(txt, {}).setdefault(cfg_name, []).append(
                            bool(ex.get("passed"))
                        )
            else:
                summary = grading.get("summary", {})
                pass_rate = float(summary.get("pass_rate", 0.0))
                passed_cnt = int(summary.get("passed", 0))
                total_cnt = int(summary.get("total", 0))

            duration_s = float(
                timing.get("total_duration_seconds")
                or (float(timing.get("duration_ms", 0.0)) / 1000.0)
            )
            tokens = float(timing.get("total_tokens", 0.0))

            eval_pass_by_config.setdefault((eval_name, cfg_name), []).append(pass_rate)
            runs.append({
                "eval_id": eval_id,
                "eval_name": eval_name,
                "configuration": cfg_name,
                "pass_rate": round(pass_rate, 4),
                "passed": passed_cnt,
                "total": total_cnt,
                "total_tokens": tokens,
                "duration_seconds": round(duration_s, 3),
                "expectations": expectations,
            })

    ordered_configs = sorted(
        configs_seen,
        key=lambda c: (config_order_priority.get(c, 99), c),
    )

    run_summary: dict[str, Any] = {}
    for cfg in ordered_configs:
        cfg_runs = [r for r in runs if r["configuration"] == cfg]
        run_summary[cfg] = {
            "run_count": len(cfg_runs),
            "pass_rate": _stat_block([r["pass_rate"] for r in cfg_runs]),
            "total_tokens": _stat_block([r["total_tokens"] for r in cfg_runs]),
            "duration_seconds": _stat_block([r["duration_seconds"] for r in cfg_runs]),
        }

    # Compute delta: with_skill minus baseline (old_skill or without_skill)
    baseline_cfg = next((c for c in ("old_skill", "without_skill") if c in run_summary), None)
    delta: dict[str, Any] = {}
    if "with_skill" in run_summary and baseline_cfg:
        ws = run_summary["with_skill"]
        bs = run_summary[baseline_cfg]
        delta = {
            "baseline_configuration": baseline_cfg,
            "pass_rate_delta": round(ws["pass_rate"]["mean"] - bs["pass_rate"]["mean"], 4),
            "tokens_delta": round(ws["total_tokens"]["mean"] - bs["total_tokens"]["mean"], 1),
            "duration_seconds_delta": round(
                ws["duration_seconds"]["mean"] - bs["duration_seconds"]["mean"], 3
            ),
        }

    # Automated Analyst Diagnostics
    analyst_flags: list[dict[str, str]] = []
    if "with_skill" in run_summary and baseline_cfg:
        for text, by_cfg in sorted(assertion_outcomes.items()):
            ws_vals = by_cfg.get("with_skill", [])
            bs_vals = by_cfg.get(baseline_cfg, [])
            if ws_vals and bs_vals:
                if all(ws_vals) and all(bs_vals):
                    analyst_flags.append({
                        "code": "NON_DISCRIMINATING_ASSERTION",
                        "message": f"Passed 100% in both with_skill and {baseline_cfg}: '{text}'",
                    })
                elif not any(ws_vals) and not any(bs_vals):
                    analyst_flags.append({
                        "code": "ALWAYS_FAILING_ASSERTION",
                        "message": f"Failed 100% in both with_skill and {baseline_cfg}: '{text}'",
                    })

        if delta.get("pass_rate_delta", 0.0) < 0:
            analyst_flags.append({
                "code": "REGRESSION_WARNING",
                "message": f"with_skill pass rate ({run_summary['with_skill']['pass_rate']['mean']:.1%}) dropped below {baseline_cfg} ({run_summary[baseline_cfg]['pass_rate']['mean']:.1%})",
            })

        bs_tok = run_summary[baseline_cfg]["total_tokens"]["mean"]
        ws_tok = run_summary["with_skill"]["total_tokens"]["mean"]
        if (
            bs_tok > 0
            and (ws_tok / bs_tok) > MAX_TOKEN_OVERHEAD_MULTIPLIER
            and delta.get("pass_rate_delta", 0.0) < MIN_PASS_GAIN_FOR_HEAVY_TOKENS
        ):
            analyst_flags.append({
                "code": "TOKEN_EFFICIENCY_WARNING",
                "message": f"with_skill uses {ws_tok / bs_tok:.1f}x tokens for <{MIN_PASS_GAIN_FOR_HEAVY_TOKENS:.0%} pass-rate gain; prune SKILL.md",
            })

    for (ename, cfg), vals in sorted(eval_pass_by_config.items()):
        if len(vals) > 1 and statistics.stdev(vals) > HIGH_VARIANCE_STDDEV_THRESHOLD:
            analyst_flags.append({
                "code": "HIGH_VARIANCE_EVAL",
                "message": f"{ename} ({cfg}) pass_rate stddev={statistics.stdev(vals):.2f} (flaky wording)",
            })

    benchmark = {
        "metadata": {
            "skill_name": skill_name,
            "iteration": it_dir.name,
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "eval_count": len(eval_dirs),
            "configurations": ordered_configs,
        },
        "run_summary": run_summary,
        "delta": delta,
        "analyst_flags": analyst_flags,
        "runs": runs,
    }

    target_out = out_dir.expanduser().resolve() if out_dir else it_dir
    target_out.mkdir(parents=True, exist_ok=True)
    (target_out / "benchmark.json").write_text(json.dumps(benchmark, indent=2) + "\n", encoding="utf-8")

    # Also render concise benchmark.md
    md_lines = [
        f"# Benchmark Report — `{skill_name}` ({it_dir.name})",
        "",
        "| Configuration | Runs | Pass Rate (mean ± sd) | Tokens (mean ± sd) | Duration s (mean ± sd) |",
        "|---|---:|---:|---:|---:|",
    ]
    for cfg in ordered_configs:
        s = run_summary[cfg]
        md_lines.append(
            f"| `{cfg}` | {s['run_count']} | "
            f"{s['pass_rate']['mean']:.1%} ± {s['pass_rate']['stddev']:.1%} | "
            f"{s['total_tokens']['mean']:.0f} ± {s['total_tokens']['stddev']:.0f} | "
            f"{s['duration_seconds']['mean']:.2f} ± {s['duration_seconds']['stddev']:.2f} |"
        )
    if delta:
        md_lines.extend([
            "",
            f"**Delta (`with_skill` vs `{delta['baseline_configuration']}`):** "
            f"Pass Rate `{delta['pass_rate_delta']:+.1%}` | "
            f"Tokens `{delta['tokens_delta']:+.0f}` | "
            f"Duration `{delta['duration_seconds_delta']:+.2f}s`",
        ])
    if analyst_flags:
        md_lines.extend(["", "## Analyst Diagnostics"])
        for fl in analyst_flags:
            md_lines.append(f"- **`{fl['code']}`:** {fl['message']}")
    (target_out / "benchmark.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    return benchmark


def render_html_report(
    skill_dir: Path,
    *,
    skills_root: Path | None = None,
    baseline_dir: Path | None = None,
    trigger_results: dict[str, Any] | None = None,
    benchmark: dict[str, Any] | None = None,
    out_path: Path,
) -> Path:
    """Render a sleek, zero-dependency, offline standalone HTML Audit & Benchmark Dashboard."""
    audit = validate_skill.validate_skill_dir(skill_dir, audit_restrictions=True)
    baseline_audit = (
        validate_skill.validate_skill_dir(baseline_dir, audit_restrictions=True)
        if baseline_dir and baseline_dir.is_dir()
        else None
    )

    overlaps: list[dict[str, Any]] = []
    if skills_root and skills_root.is_dir():
        all_dirs = validate_skill.discover_skill_dirs([str(skills_root)])
        all_audits = [validate_skill.validate_skill_dir(d) for d in all_dirs]
        target_name = audit.name or skill_dir.name
        overlaps = [
            ov for ov in validate_skill.detect_trigger_overlaps(all_audits)
            if target_name in (ov["skill_a"], ov["skill_b"])
        ]

    esc = html.escape
    name_label = esc(audit.name or skill_dir.name)
    score_color = "#10b981" if audit.total_score >= 90 else ("#f59e0b" if audit.total_score >= 75 else "#ef4444")

    # Dimension bars
    dim_max = {
        "spec_compliance": ("Spec Compliance (agentskills.io)", 25),
        "discovery_triggers": ("Discovery & Triggers (SDO)", 25),
        "progressive_disclosure": ("Progressive Disclosure & Budget", 20),
        "determinism_resources": ("Determinism, Scripts & Links", 15),
        "hygiene_portability": ("Security Hygiene & Portability", 15),
    }
    bars_html = []
    for key, (label, mx) in dim_max.items():
        val = audit.score_breakdown.get(key, 0)
        pct = int(round((val / mx) * 100))
        bar_col = "#10b981" if pct >= 85 else ("#f59e0b" if pct >= 65 else "#ef4444")
        bars_html.append(
            f'<div class="bar-row">'
            f'<div class="bar-head"><span>{esc(label)}</span><strong>{val}/{mx}</strong></div>'
            f'<div class="bar-track"><div class="bar-fill" style="width:{pct}%;background:{bar_col}"></div></div>'
            f'</div>'
        )

    # Before vs After comparison card
    compare_html = ""
    if baseline_audit is not None:
        b_m = baseline_audit.metrics
        n_m = audit.metrics
        score_delta = audit.total_score - baseline_audit.total_score
        delta_badge = f"+{score_delta}" if score_delta >= 0 else str(score_delta)
        compare_html = f"""
        <section class="card">
          <h2>Before vs. After Upgrade Comparison</h2>
          <table>
            <thead><tr><th>Metric</th><th>Baseline (Old)</th><th>Upgraded (New)</th><th>Delta</th></tr></thead>
            <tbody>
              <tr><td>Quality Score</td><td>{baseline_audit.total_score}/100 ({esc(baseline_audit.grade)})</td><td><strong>{audit.total_score}/100 ({esc(audit.grade)})</strong></td><td><span class="pill ok">{esc(delta_badge)} pts</span></td></tr>
              <tr><td>Errors / Warnings</td><td>{len(baseline_audit.errors)} / {len(baseline_audit.warnings)}</td><td>{len(audit.errors)} / {len(audit.warnings)}</td><td>{len(audit.errors)-len(baseline_audit.errors):+d} err / {len(audit.warnings)-len(baseline_audit.warnings):+d} warn</td></tr>
              <tr><td>SKILL.md Body Lines / ~Tokens</td><td>{b_m.get('body_lines',0)} lines (~{b_m.get('estimated_body_tokens',0)} tok)</td><td>{n_m.get('body_lines',0)} lines (~{n_m.get('estimated_body_tokens',0)} tok)</td><td>{n_m.get('body_lines',0)-b_m.get('body_lines',0):+d} lines</td></tr>
              <tr><td>Reference Docs (1-Level Deep)</td><td>{b_m.get('reference_files',0)}</td><td>{n_m.get('reference_files',0)}</td><td>{n_m.get('reference_files',0)-b_m.get('reference_files',0):+d}</td></tr>
              <tr><td>Python Automation Scripts</td><td>{b_m.get('python_scripts',0)}</td><td>{n_m.get('python_scripts',0)}</td><td>{n_m.get('python_scripts',0)-b_m.get('python_scripts',0):+d}</td></tr>
              <tr><td>Links Verified / Broken</td><td>{b_m.get('links_checked',0)} / {b_m.get('broken_links',0)}</td><td>{n_m.get('links_checked',0)} / {n_m.get('broken_links',0)}</td><td>{n_m.get('links_checked',0)-b_m.get('links_checked',0):+d} checked</td></tr>
            </tbody>
          </table>
        </section>
        """

    # Trigger evaluation section
    trigger_html = ""
    if trigger_results:
        ts = trigger_results.get("summary", {})
        rows = []
        for r in trigger_results.get("results", []):
            status_cls = "ok" if r.get("correct") else "bad"
            status_txt = "PASS" if r.get("correct") else "MISS"
            rows.append(
                f"<tr>"
                f"<td><span class='pill {status_cls}'>{status_txt}</span></td>"
                f"<td><code>{esc(str(r.get('bucket','')))}</code></td>"
                f"<td>{esc(str(r.get('query','')))}</td>"
                f"<td>{'YES' if r.get('should_trigger') else 'NO'}</td>"
                f"<td>{'YES' if r.get('predicted_trigger') else 'NO'} ({r.get('target_score',0):.2f})</td>"
                f"<td><code>{esc(str(r.get('top_skill','')))}</code> ({r.get('top_score',0):.2f})</td>"
                f"</tr>"
            )
        trigger_html = f"""
        <section class="card">
          <h2>Trigger Precision &amp; Collision Eval ({ts.get('total',0)} Queries vs {trigger_results.get('skills_in_competition',1)} Skills)</h2>
          <div class="kpis">
            <div class="kpi"><div class="kpi-val">{ts.get('f1',0)*100:.1f}%</div><div class="kpi-lbl">F1 Score</div></div>
            <div class="kpi"><div class="kpi-val">{ts.get('precision',0)*100:.1f}%</div><div class="kpi-lbl">Precision</div></div>
            <div class="kpi"><div class="kpi-val">{ts.get('recall',0)*100:.1f}%</div><div class="kpi-lbl">Recall</div></div>
            <div class="kpi"><div class="kpi-val">{ts.get('accuracy',0)*100:.1f}%</div><div class="kpi-lbl">Accuracy ({ts.get('tp',0)} TP / {ts.get('tn',0)} TN / {ts.get('fp',0)} FP / {ts.get('fn',0)} FN)</div></div>
          </div>
          <table>
            <thead><tr><th>Status</th><th>Bucket</th><th>Query</th><th>Expected</th><th>Predicted</th><th>Top Competing Skill</th></tr></thead>
            <tbody>{''.join(rows)}</tbody>
          </table>
        </section>
        """

    # Quantitative benchmark section
    bench_html = ""
    if benchmark:
        b_rows = []
        for cfg in benchmark.get("metadata", {}).get("configurations", []):
            s = benchmark.get("run_summary", {}).get(cfg, {})
            b_rows.append(
                f"<tr><td><code>{esc(cfg)}</code></td><td>{s.get('run_count',0)}</td>"
                f"<td>{s.get('pass_rate',{}).get('mean',0)*100:.1f}% ± {s.get('pass_rate',{}).get('stddev',0)*100:.1f}%</td>"
                f"<td>{s.get('total_tokens',{}).get('mean',0):.0f} ± {s.get('total_tokens',{}).get('stddev',0):.0f}</td>"
                f"<td>{s.get('duration_seconds',{}).get('mean',0):.2f}s ± {s.get('duration_seconds',{}).get('stddev',0):.2f}s</td></tr>"
            )
        flags_html = "".join(
            f"<li><code>{esc(f.get('code',''))}</code>: {esc(f.get('message',''))}</li>"
            for f in benchmark.get("analyst_flags", [])
        ) or "<li>No analyst anomalies detected.</li>"
        bench_html = f"""
        <section class="card">
          <h2>Quantitative Benchmark ({esc(str(benchmark.get('metadata',{}).get('iteration','')))})</h2>
          <table>
            <thead><tr><th>Config</th><th>Runs</th><th>Pass Rate</th><th>Tokens</th><th>Duration</th></tr></thead>
            <tbody>{''.join(b_rows)}</tbody>
          </table>
          <h3>Analyst Diagnostics</h3>
          <ul>{flags_html}</ul>
        </section>
        """

    issues_li = (
        "".join(f"<li class='err'><strong>ERROR:</strong> {esc(e)}</li>" for e in audit.errors)
        + "".join(f"<li class='warn'><strong>WARN:</strong> {esc(w)}</li>" for w in audit.warnings)
        + "".join(f"<li class='info'><strong>INFO:</strong> {esc(i)}</li>" for i in audit.info)
    ) or "<li class='ok-txt'>Zero errors, zero warnings — clean spec compliance!</li>"

    overlaps_li = "".join(
        f"<li><code>{esc(ov['skill_a'])}</code> ↔ <code>{esc(ov['skill_b'])}</code> "
        f"(Jaccard {ov['jaccard']:.2f} — shared: {esc(', '.join(ov['shared_terms'][:8]))})</li>"
        for ov in overlaps
    ) or "<li class='ok-txt'>No sibling trigger collisions detected above threshold.</li>"

    doc_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Skill Audit &amp; Benchmark — {name_label}</title>
<style>
  :root {{ --bg:#0b0f17; --card:#121826; --border:#1f2a40; --fg:#e6edf7; --muted:#94a3b8; --accent:#38bdf8; --ok:#10b981; --warn:#f59e0b; --bad:#ef4444; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; padding:24px; background:var(--bg); color:var(--fg); font:14px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; }}
  .wrap {{ max-width:1100px; margin:0 auto; display:grid; gap:18px; }}
  .hero {{ display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:16px; background:linear-gradient(135deg,#111a2e,#162038); border:1px solid var(--border); border-radius:14px; padding:22px; }}
  .hero h1 {{ margin:0 0 6px; font-size:22px; }}
  .hero p {{ margin:0; color:var(--muted); max-width:740px; }}
  .badge {{ text-align:center; min-width:118px; padding:12px 18px; border-radius:12px; background:#0b1220; border:2px solid {score_color}; }}
  .badge .grade {{ font-size:32px; font-weight:800; color:{score_color}; line-height:1.1; }}
  .badge .pts {{ font-size:13px; color:var(--muted); }}
  .card {{ background:var(--card); border:1px solid var(--border); border-radius:12px; padding:18px; }}
  .card h2 {{ margin:0 0 12px; font-size:16px; color:#f8fafc; }}
  .card h3 {{ margin:14px 0 8px; font-size:14px; color:var(--muted); }}
  .kpis {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:10px; margin-bottom:14px; }}
  .kpi {{ background:#0d1422; border:1px solid var(--border); border-radius:10px; padding:12px; }}
  .kpi-val {{ font-size:20px; font-weight:700; color:var(--accent); }}
  .kpi-lbl {{ font-size:12px; color:var(--muted); }}
  .bar-row {{ margin-bottom:10px; }}
  .bar-head {{ display:flex; justify-content:space-between; font-size:13px; margin-bottom:4px; }}
  .bar-track {{ height:8px; background:#1e293b; border-radius:999px; overflow:hidden; }}
  .bar-fill {{ height:100%; border-radius:999px; }}
  table {{ width:100%; border-collapse:collapse; font-size:13px; }}
  th, td {{ text-align:left; padding:8px 10px; border-bottom:1px solid var(--border); vertical-align:top; }}
  th {{ color:var(--muted); font-weight:600; }}
  code {{ background:#0b1220; padding:2px 6px; border-radius:5px; font-size:12px; color:#7dd3fc; }}
  .pill {{ display:inline-block; padding:2px 8px; border-radius:999px; font-size:11px; font-weight:700; }}
  .pill.ok {{ background:rgba(16,185,129,.16); color:var(--ok); }}
  .pill.bad {{ background:rgba(239,68,68,.18); color:var(--bad); }}
  ul {{ margin:0; padding-left:20px; }}
  li {{ margin-bottom:5px; }}
  .err {{ color:#fca5a5; }} .warn {{ color:#fcd34d; }} .info {{ color:#93c5fd; }} .ok-txt {{ color:var(--ok); }}
  footer {{ text-align:center; color:var(--muted); font-size:12px; padding-top:4px; }}
</style>
</head>
<body>
<div class="wrap">
  <header class="hero">
    <div>
      <h1>Skill Audit &amp; Benchmark — <code>{name_label}</code></h1>
      <p>{esc(audit.description)}</p>
    </div>
    <div class="badge">
      <div class="grade">{esc(audit.grade)}</div>
      <div class="pts">{audit.total_score} / 100</div>
    </div>
  </header>

  <section class="card">
    <h2>100-Point Precision Scorecard &amp; Context Metrics</h2>
    <div class="kpis">
      <div class="kpi"><div class="kpi-val">{audit.metrics.get('body_lines',0)}</div><div class="kpi-lbl">SKILL.md Body Lines (max 500)</div></div>
      <div class="kpi"><div class="kpi-val">~{audit.metrics.get('estimated_body_tokens',0)}</div><div class="kpi-lbl">Est. Body Tokens (max 5000)</div></div>
      <div class="kpi"><div class="kpi-val">{audit.metrics.get('description_chars',0)}</div><div class="kpi-lbl">Description Chars (max 1024)</div></div>
      <div class="kpi"><div class="kpi-val">{audit.metrics.get('reference_files',0)} refs / {audit.metrics.get('python_scripts',0)} py</div><div class="kpi-lbl">Modular Resources</div></div>
      <div class="kpi"><div class="kpi-val">{audit.metrics.get('links_checked',0)} / {audit.metrics.get('broken_links',0)}</div><div class="kpi-lbl">Links Checked / Broken</div></div>
    </div>
    {''.join(bars_html)}
  </section>

  {compare_html}
  {trigger_html}
  {bench_html}

  <section class="card">
    <h2>Validation Findings &amp; Sibling Trigger Overlaps</h2>
    <h3>Validation Notes</h3>
    <ul>{issues_li}</ul>
    <h3>Sibling Collision Scan</h3>
    <ul>{overlaps_li}</ul>
  </section>

  <footer>Generated by skill-creator/scripts/eval_benchmark.py &middot; {esc(datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC'))}</footer>
</div>
</body>
</html>
"""
    target = out_path.expanduser().resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(doc_html, encoding="utf-8")
    return target


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Evaluation, trigger-scoring, benchmark aggregation, and HTML reporting for Agent Skills."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init-evals", help="Seed evals/evals.json and evals/trigger_eval.json.")
    p_init.add_argument("skill_dir", help="Target skill directory.")
    p_init.add_argument("--force", action="store_true", help="Overwrite existing eval files.")

    p_trig = sub.add_parser("score-triggers", help="Score trigger eval queries with sibling competition.")
    p_trig.add_argument("skill_dir", help="Target skill directory.")
    p_trig.add_argument("--eval-set", required=True, help="Path to trigger_eval.json.")
    p_trig.add_argument("--skills-root", help="Optional parent skills directory for competitive collision testing.")
    p_trig.add_argument("--threshold", type=float, default=DEFAULT_TRIGGER_THRESHOLD)
    p_trig.add_argument("--out", help="Optional path to save JSON results.")
    p_trig.add_argument("--json", action="store_true", help="Print JSON output.")

    p_agg = sub.add_parser("aggregate", help="Aggregate grading.json & timing.json into benchmark.json + benchmark.md.")
    p_agg.add_argument("iteration_dir", help="Path to workspace/iteration-N directory.")
    p_agg.add_argument("--skill-name", required=True, help="Skill name for benchmark metadata.")
    p_agg.add_argument("--out-dir", help="Optional output directory (defaults to iteration_dir).")

    p_rep = sub.add_parser("render-report", help="Render standalone offline HTML audit & benchmark report.")
    p_rep.add_argument("skill_dir", help="Target skill directory.")
    p_rep.add_argument("--skills-root", help="Optional parent skills directory for overlap scan.")
    p_rep.add_argument("--baseline-dir", help="Optional baseline/old skill directory for Before vs After comparison.")
    p_rep.add_argument("--trigger-results", help="Optional JSON output from score-triggers.")
    p_rep.add_argument("--benchmark", help="Optional benchmark.json output from aggregate.")
    p_rep.add_argument("--out", required=True, help="Output HTML file path.")

    args = parser.parse_args(argv[1:])

    if args.command == "init-evals":
        sd = Path(args.skill_dir).expanduser().resolve()
        if not (sd / "SKILL.md").is_file():
            print(f"ERROR: Missing SKILL.md in {sd}", file=sys.stderr)
            return 1
        evals_dir = sd / "evals"
        if evals_dir.exists() and not args.force and (evals_dir / "evals.json").is_file():
            print(f"Evals already exist in {evals_dir} (use --force to overwrite).")
            return 0
        import scaffold_skill

        au = validate_skill.validate_skill_dir(sd)
        sname = au.name or sd.name
        scaffold_skill.seed_evals(sd, sname, scaffold_skill.slug_to_title(sname))
        print(f"Seeded evals/evals.json and evals/trigger_eval.json in {evals_dir}")
        return 0

    if args.command == "score-triggers":
        sd = Path(args.skill_dir).expanduser().resolve()
        eval_path = Path(args.eval_set).expanduser().resolve()
        if not eval_path.is_file():
            print(f"ERROR: Eval set not found: {eval_path}", file=sys.stderr)
            return 1
        eval_items = json.loads(eval_path.read_text(encoding="utf-8"))
        skills_root = Path(args.skills_root).expanduser().resolve() if args.skills_root else None
        res = score_trigger_set(sd, eval_items, skills_root=skills_root, threshold=args.threshold)
        if args.out:
            out_p = Path(args.out).expanduser().resolve()
            out_p.parent.mkdir(parents=True, exist_ok=True)
            out_p.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            s = res["summary"]
            print(
                f"Trigger Score [{res['skill_name']}] vs {res['skills_in_competition']} skill(s): "
                f"F1={s['f1']:.1%} | Precision={s['precision']:.1%} | Recall={s['recall']:.1%} | "
                f"Acc={s['accuracy']:.1%} (TP={s['tp']} TN={s['tn']} FP={s['fp']} FN={s['fn']})"
            )
            for r in res["results"]:
                if not r["correct"]:
                    print(
                        f"  MISS #{r['id']} [{r['bucket']}]: expected={r['should_trigger']} "
                        f"got={r['predicted_trigger']} (score={r['target_score']:.2f}, top={r['top_skill']}:{r['top_score']:.2f}) "
                        f"| {r['query'][:90]}"
                    )
            if res["sibling_collisions"]:
                print(f"  Sibling Collisions: {res['sibling_collisions']}")
        return 0 if (res["summary"]["fp"] == 0 and res["summary"]["fn"] == 0) else 1

    if args.command == "aggregate":
        bench = aggregate_benchmark(
            Path(args.iteration_dir),
            args.skill_name,
            Path(args.out_dir) if args.out_dir else None,
        )
        print(f"Wrote benchmark.json and benchmark.md for '{args.skill_name}'")
        for cfg in bench["metadata"]["configurations"]:
            s = bench["run_summary"][cfg]
            print(
                f"  {cfg}: pass_rate={s['pass_rate']['mean']:.1%} ± {s['pass_rate']['stddev']:.1%}, "
                f"tokens={s['total_tokens']['mean']:.0f}, duration={s['duration_seconds']['mean']:.2f}s"
            )
        if bench["delta"]:
            d = bench["delta"]
            print(
                f"  delta vs {d['baseline_configuration']}: pass_rate={d['pass_rate_delta']:+.1%}, "
                f"tokens={d['tokens_delta']:+.0f}, duration={d['duration_seconds_delta']:+.2f}s"
            )
        for fl in bench["analyst_flags"]:
            print(f"  FLAG [{fl['code']}]: {fl['message']}")
        return 0

    if args.command == "render-report":
        trig = (
            json.loads(Path(args.trigger_results).read_text(encoding="utf-8"))
            if args.trigger_results
            else None
        )
        bench = (
            json.loads(Path(args.benchmark).read_text(encoding="utf-8"))
            if args.benchmark
            else None
        )
        out = render_html_report(
            Path(args.skill_dir).expanduser().resolve(),
            skills_root=Path(args.skills_root).expanduser().resolve() if args.skills_root else None,
            baseline_dir=Path(args.baseline_dir).expanduser().resolve() if args.baseline_dir else None,
            trigger_results=trig,
            benchmark=bench,
            out_path=Path(args.out),
        )
        print(f"Rendered HTML report: {out}")
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
