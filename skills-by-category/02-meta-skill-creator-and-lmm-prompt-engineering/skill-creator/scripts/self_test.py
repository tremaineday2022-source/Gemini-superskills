#!/usr/bin/env python3
"""Zero-dependency regression test suite for skill-creator automation scripts.

Tests happy paths and intentional RED failure cases across:
  - validate_skill.py
  - scaffold_skill.py
  - eval_benchmark.py
  - export_skill.py

Usage:
  python3 scripts/self_test.py
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import eval_benchmark  # noqa: E402
import export_skill  # noqa: E402
import scaffold_skill  # noqa: E402
import validate_skill  # noqa: E402


class TestValidateSkill(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _make_skill(self, folder: str, content: str) -> Path:
        sd = self.tmp / folder
        sd.mkdir(parents=True, exist_ok=True)
        (sd / "SKILL.md").write_text(content, encoding="utf-8")
        return sd

    def test_valid_precision_skill_scores_high(self) -> None:
        sd = self._make_skill(
            "api-contract-checker",
            "---\n"
            "name: api-contract-checker\n"
            "description: Validates REST and JSON payload schemas between client and server builds. "
            "Use when auditing API contracts, fixing 422 payload mismatches, or verifying schema changes. "
            "Do not use for UI styling or general chat.\n"
            "metadata:\n"
            '  version: "1.0.0"\n'
            "---\n"
            "# API Contract Checker\n\n"
            "## 1. Protocol\n"
            "Run `python3 scripts/check.py` and read `references/spec.md` for edge cases.\n\n"
            "## 2. Verification Gate\n"
            "Confirm zero schema mismatches before shipping.\n",
        )
        (sd / "scripts").mkdir()
        (sd / "scripts" / "check.py").write_text("print('ok')\n", encoding="utf-8")
        (sd / "references").mkdir()
        (sd / "references" / "spec.md").write_text("# Spec\n\nConcise reference.\n", encoding="utf-8")

        res = validate_skill.validate_skill_dir(sd)
        self.assertEqual(res.errors, [])
        self.assertEqual(res.warnings, [])
        self.assertGreaterEqual(res.total_score, 95)
        self.assertEqual(res.grade, "A+")

    def test_catches_invalid_name_and_folder_mismatch(self) -> None:
        sd = self._make_skill(
            "bad-folder",
            "---\n"
            "name: Bad--Name\n"
            "description: Validates JSON payloads when testing endpoints.\n"
            "---\n"
            "# Bad Name\n\nBody text long enough to pass length check easily with verification.\n",
        )
        res = validate_skill.validate_skill_dir(sd)
        self.assertTrue(any("Invalid skill name" in e for e in res.errors))
        self.assertTrue(any("must match frontmatter name" in e for e in res.errors))

    def test_catches_broken_relative_link_and_windows_path(self) -> None:
        sd = self._make_skill(
            "link-test",
            "---\n"
            "name: link-test\n"
            "description: Checks links when auditing documentation. Do not use for unrelated chat.\n"
            "---\n"
            "# Link Test\n\n"
            "See [missing](references/does-not-exist.md) and scripts\\win_tool.py.\n"
            "Verify outputs via ./scripts/run.sh before finishing.\n",
        )
        res = validate_skill.validate_skill_dir(sd)
        self.assertTrue(any("Broken relative link" in e for e in res.errors))
        self.assertTrue(any("Windows-style backslash" in w for w in res.warnings))
        self.assertTrue(any("bare './scripts/..." in w for w in res.warnings))

    def test_catches_python_syntax_error_and_missing_toc(self) -> None:
        sd = self._make_skill(
            "syntax-toc-test",
            "---\n"
            "name: syntax-toc-test\n"
            "description: Validates scripts when building tooling. Do not use for prose.\n"
            "---\n"
            "# Syntax & TOC Test\n\n"
            "Read `references/long.md` and run `python3 scripts/broken.py` to verify.\n",
        )
        (sd / "scripts").mkdir()
        (sd / "scripts" / "broken.py").write_text("def broken(:\n    pass\n", encoding="utf-8")
        (sd / "references").mkdir()
        (sd / "references" / "long.md").write_text("# Long Doc\n" + ("line\n" * 115), encoding="utf-8")

        res = validate_skill.validate_skill_dir(sd)
        self.assertTrue(any("Python syntax error" in e for e in res.errors))
        self.assertTrue(any("without a '## Contents'" in w for w in res.warnings))

    def test_catches_chained_markdown_reference_link(self) -> None:
        sd = self._make_skill(
            "chained-ref-test",
            "---\n"
            "name: chained-ref-test\n"
            "description: Tests chained references when auditing skill layout. Do not use elsewhere.\n"
            "---\n"
            "# Chained Ref Test\n\n"
            "Read `references/first.md` and verify outputs.\n",
        )
        (sd / "references").mkdir()
        (sd / "references" / "first.md").write_text(
            "# First\n\nSee [deep guide](second.md) for more.\n",
            encoding="utf-8",
        )
        res = validate_skill.validate_skill_dir(sd)
        self.assertTrue(any("Chained reference link 'second.md'" in w for w in res.warnings))

    def test_catches_secret_leak_and_ignores_placeholder(self) -> None:
        # Build synthetic secret strings dynamically so this test file itself never triggers secret scanners
        fake_gh = "ghp_" + ("A1b2C3d4E5" * 3)
        sd = self._make_skill(
            "secret-leak-test",
            "---\n"
            "name: secret-leak-test\n"
            "description: Tests secret detection when validating skills. Do not use elsewhere.\n"
            "---\n"
            f"# Secret Leak\n\nVerify token hygiene: {fake_gh}\n",
        )
        res = validate_skill.validate_skill_dir(sd)
        self.assertTrue(any("GitHub classic PAT" in e for e in res.errors))

    def test_catches_unquoted_colon_first_person_and_workflow_leak(self) -> None:
        sd = self._make_skill(
            "desc-hygiene-test",
            "---\n"
            "name: desc-hygiene-test\n"
            "description: I can help you run Step 1 lint and Step 2 deploy: fast mode.\n"
            "---\n"
            "# Desc Hygiene\n\nRun verification before finishing every deployment task.\n",
        )
        res = validate_skill.validate_skill_dir(sd)
        self.assertTrue(any("unquoted ': '" in w for w in res.warnings))
        self.assertTrue(any("first/second person" in w for w in res.warnings))
        self.assertTrue(any("summarize step-by-step workflow" in w for w in res.warnings))

    def test_detects_cross_skill_trigger_overlap(self) -> None:
        a = self._make_skill(
            "alpha-pdf",
            "---\n"
            "name: alpha-pdf\n"
            "description: Extracts tables, text, and forms from PDF documents when processing invoices.\n"
            "---\n"
            "# Alpha PDF\n\nVerify extracted PDF tables before output.\n",
        )
        b = self._make_skill(
            "beta-pdf",
            "---\n"
            "name: beta-pdf\n"
            "description: Extracts tables, text, and forms from PDF documents when parsing invoices.\n"
            "---\n"
            "# Beta PDF\n\nVerify extracted PDF tables before output.\n",
        )
        audits = [validate_skill.validate_skill_dir(a), validate_skill.validate_skill_dir(b)]
        overlaps = validate_skill.detect_trigger_overlaps(audits, threshold=0.40)
        self.assertEqual(len(overlaps), 1)
        self.assertGreater(overlaps[0]["jaccard"], 0.6)


class TestScaffoldEvalAndExport(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_scaffold_all_archetypes_validate_cleanly(self) -> None:
        for arch in scaffold_skill.ARCHETYPES:
            sd = scaffold_skill.scaffold_skill(
                name=f"sample-{arch}",
                target_dir=self.tmp,
                archetype=arch,
                description=(
                    f"Executes {arch} workflows with verifiable precision. "
                    f"Use when running {arch} tasks or auditing {arch} quality. "
                    "Do not use for casual chat."
                ),
                with_scripts=True,
                with_references=True,
                with_assets=True,
                with_evals=True,
            )
            audit = validate_skill.validate_skill_dir(sd)
            self.assertEqual(audit.errors, [], f"{arch} had errors: {audit.errors}")
            self.assertGreaterEqual(audit.total_score, 90, f"{arch} score too low: {audit.total_score}")

    def test_trigger_scoring_and_benchmark_aggregation_and_html_report(self) -> None:
        sd = scaffold_skill.scaffold_skill(
            name="docker-compose-auditor",
            target_dir=self.tmp,
            archetype="technique",
            description=(
                "Audits Docker Compose YAML files for port conflicts, healthchecks, and volume leaks. "
                "Use when debugging docker-compose.yml, container networking, or compose deployment failures. "
                "Do not use for Kubernetes Helm charts or Terraform modules."
            ),
            with_scripts=True,
            with_references=True,
        )
        # Add sibling skill for competition
        scaffold_skill.scaffold_skill(
            name="terraform-plan-reviewer",
            target_dir=self.tmp,
            archetype="technique",
            description=(
                "Reviews Terraform HCL plans and cloud infrastructure state drifts. "
                "Use when auditing Terraform modules, state locks, or cloud IAM diffs. "
                "Do not use for local Docker Compose files."
            ),
        )

        queries = [
            {
                "query": "My docker-compose.yml keeps failing container networking with port conflicts and missing healthchecks",
                "should_trigger": True,
                "bucket": "positive_direct",
            },
            {
                "query": "Review my Terraform modules and state locks for cloud IAM diffs before apply",
                "should_trigger": False,
                "bucket": "negative_near_miss",
            },
        ]
        trig = eval_benchmark.score_trigger_set(sd, queries, skills_root=self.tmp)
        self.assertEqual(trig["summary"]["accuracy"], 1.0)
        self.assertEqual(trig["summary"]["f1"], 1.0)

        # Ensure a modified draft/snapshot with the same skill name isn't overwritten by skills_root
        snap_root = self.tmp / "snapshots"
        snap_sd = scaffold_skill.scaffold_skill(
            name="docker-compose-auditor",
            target_dir=snap_root,
            archetype="technique",
            description="Helps with generic stuff. Use when doing random unrelated tasks.",
        )
        snap_trig = eval_benchmark.score_trigger_set(snap_sd, queries, skills_root=self.tmp)
        self.assertLess(
            snap_trig["results"][0]["target_score"],
            trig["results"][0]["target_score"],
        )

        # Build synthetic iteration workspace for aggregate()
        it_dir = self.tmp / "workspace" / "iteration-1"
        for cfg, passed_1, passed_2, toks, dur in [
            ("with_skill", True, True, 4200, 5.1),
            ("without_skill", True, False, 3800, 4.9),
        ]:
            run_dir = it_dir / "eval-compose-ports" / cfg
            run_dir.mkdir(parents=True, exist_ok=True)
            (run_dir / "grading.json").write_text(
                json.dumps({
                    "run_id": f"eval-1-{cfg}",
                    "expectations": [
                        {"text": "Reads docker-compose.yml", "passed": passed_1, "evidence": "Opened file"},
                        {"text": "Detects port conflict on 8080", "passed": passed_2, "evidence": "Flagged line 12"},
                    ],
                }),
                encoding="utf-8",
            )
            (run_dir / "timing.json").write_text(
                json.dumps({"total_tokens": toks, "total_duration_seconds": dur}),
                encoding="utf-8",
            )

        bench = eval_benchmark.aggregate_benchmark(it_dir, "docker-compose-auditor")
        self.assertEqual(bench["delta"]["pass_rate_delta"], 0.5)
        self.assertTrue(
            any(f["code"] == "NON_DISCRIMINATING_ASSERTION" for f in bench["analyst_flags"])
        )
        self.assertTrue((it_dir / "benchmark.json").is_file())
        self.assertTrue((it_dir / "benchmark.md").is_file())

        html_out = eval_benchmark.render_html_report(
            sd,
            skills_root=self.tmp,
            trigger_results=trig,
            benchmark=bench,
            out_path=self.tmp / "report.html",
        )
        html_text = html_out.read_text(encoding="utf-8")
        self.assertIn("docker-compose-auditor", html_text)
        self.assertIn("NON_DISCRIMINATING_ASSERTION", html_text)

    def test_all_four_export_formats(self) -> None:
        sd = scaffold_skill.scaffold_skill(
            name="export-demo",
            target_dir=self.tmp,
            archetype="pattern",
            description=(
                "Standardizes API error envelopes across microservices. "
                "Use when designing error payloads or normalizing FastAPI exception responses. "
                "Do not use for frontend CSS layouts."
            ),
            with_references=True,
            with_scripts=True,
        )
        zip_path = export_skill.export_skill_archive(sd, self.tmp / "export-demo.skill")
        with zipfile.ZipFile(zip_path, "r") as zf:
            names = set(zf.namelist())
        self.assertIn("export-demo/SKILL.md", names)
        self.assertIn("export-demo/references/guide.md", names)
        self.assertIn("export-demo/scripts/helper.py", names)

        aegis = export_skill.build_lmm_json_entry(sd)
        for key in ("name", "category", "description", "content", "resources", "metadata"):
            self.assertIn(key, aegis)
        self.assertEqual(aegis["name"], "export-demo")

        prompt = export_skill.build_system_prompt_block(sd, include_references=True)
        self.assertIn('<skill name="export-demo"', prompt)
        self.assertIn('<reference path="references/guide.md">', prompt)

        router = export_skill.build_router_line(sd)
        self.assertLessEqual(len(router), export_skill.MAX_ROUTER_LINE_CHARS)
        self.assertTrue(router.startswith("- `export-demo`"))


class TestSkillCreatorItself(unittest.TestCase):
    def test_skill_creator_passes_strict_audit(self) -> None:
        audit = validate_skill.validate_skill_dir(SKILL_ROOT, audit_restrictions=True)
        self.assertEqual(audit.errors, [], f"skill-creator errors: {audit.errors}")
        self.assertEqual(audit.warnings, [], f"skill-creator warnings: {audit.warnings}")
        self.assertGreaterEqual(audit.total_score, 95, f"skill-creator score: {audit.total_score}")
        self.assertEqual(audit.grade, "A+")


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    runner = unittest.TextTestRunner(verbosity=2)
    res = runner.run(suite)
    raise SystemExit(0 if res.wasSuccessful() else 1)
