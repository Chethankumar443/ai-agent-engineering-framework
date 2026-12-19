"""Standalone unit and integration tests for grok-framework."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from grok_framework.auditor import audit_project
from grok_framework.runner import run_verification
from grok_framework.scaffold import init_grok_harness


class TestGrokFramework(unittest.TestCase):
    def test_auditor_flags_instruction_bloat_and_missing_gates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            bloated = "\n".join(["Always use 4 spaces and never forget types."] * 160)
            (repo / "AGENTS.md").write_text(bloated, encoding="utf-8")
            report = audit_project(repo)
            self.assertEqual(report.status, "WARN")
            self.assertGreaterEqual(len(report.bloat_warnings), 2)
            self.assertGreaterEqual(len(report.missing_gates), 2)

    def test_scaffold_and_verify_clean_project(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            created = init_grok_harness(repo)
            self.assertEqual(len(created), 2)
            (repo / "src").mkdir()
            (repo / "src" / "math_util.py").write_text(
                "def add(a: int, b: int) -> int:\n    return a + b\n",
                encoding="utf-8",
            )
            (repo / "tests").mkdir()
            (repo / "tests" / "test_math.py").write_text(
                "import unittest\nfrom math_util import add\n"
                "class T(unittest.TestCase):\n"
                "    def test_add(self) -> None:\n"
                "        self.assertEqual(add(2, 3), 5)\n",
                encoding="utf-8",
            )
            audit = audit_project(repo)
            self.assertEqual(audit.status, "PASS")
            res = run_verification(repo)
            self.assertEqual(res.exit_code, 0)
            self.assertTrue(res.tests_passed)

    def test_runner_catches_missing_return_type_annotation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "src").mkdir()
            (repo / "src" / "bad.py").write_text("def untyped(x):\n    return x\n", encoding="utf-8")
            res = run_verification(repo)
            self.assertEqual(res.exit_code, 1)
            self.assertTrue(any("missing return type annotation" in v for v in res.ast_violations))
