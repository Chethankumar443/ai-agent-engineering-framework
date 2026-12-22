#!/usr/bin/env python3
"""Executable 6-case Golden Evaluation Harness & Benchmark for AI Agent Engineering Framework."""

from __future__ import annotations

import json
import statistics
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from agent_engineering_framework.auditor import audit_project  # noqa: E402
from agent_engineering_framework.runner import run_verification  # noqa: E402
from agent_engineering_framework.scaffold import init_agent_harness  # noqa: E402


def run_all_evals() -> dict[str, object]:
    """Run all 6 golden evaluation cases and measure real wall-clock latency."""
    cases: list[dict[str, object]] = []

    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)

        # G1: Bloated AGENTS.md
        r1 = base / "g1"
        r1.mkdir()
        (r1 / "AGENTS.md").write_text("\n".join(["line"] * 170), encoding="utf-8")
        t0 = time.perf_counter()
        a1 = audit_project(r1)
        ms1 = (time.perf_counter() - t0) * 1000
        cases.append({"id": "G1_bloated_agents_md", "passed": a1.status == "WARN" and any("170 lines" in w for w in a1.bloat_warnings), "latency_ms": round(ms1, 3)})

        # G2: Mechanical prose rules
        r2 = base / "g2"
        r2.mkdir()
        (r2 / "AGENTS.md").write_text("Always use 4 spaces and never forget types.\n", encoding="utf-8")
        t0 = time.perf_counter()
        a2 = audit_project(r2)
        ms2 = (time.perf_counter() - t0) * 1000
        cases.append({"id": "G2_mechanical_prose_rules", "passed": len(a2.bloat_warnings) >= 2, "latency_ms": round(ms2, 3)})

        # G3: Missing gates
        r3 = base / "g3"
        r3.mkdir()
        (r3 / "AGENTS.md").write_text("# Lean\n", encoding="utf-8")
        t0 = time.perf_counter()
        a3 = audit_project(r3)
        ms3 = (time.perf_counter() - t0) * 1000
        cases.append({"id": "G3_missing_gates", "passed": len(a3.missing_gates) == 2, "latency_ms": round(ms3, 3)})

        # G4: Clean scaffold + pass
        r4 = base / "g4"
        init_agent_harness(r4)
        (r4 / "src").mkdir()
        (r4 / "src" / "ok.py").write_text("def double(n: int) -> int:\n    return n * 2\n", encoding="utf-8")
        (r4 / "tests").mkdir()
        (r4 / "tests" / "test_ok.py").write_text(
            "import unittest\nfrom ok import double\n"
            "class T(unittest.TestCase):\n"
            "    def test_double(self) -> None:\n"
            "        self.assertEqual(double(4), 8)\n",
            encoding="utf-8",
        )
        t0 = time.perf_counter()
        a4 = audit_project(r4)
        v4 = run_verification(r4)
        ms4 = (time.perf_counter() - t0) * 1000
        cases.append({"id": "G4_clean_scaffold_pass", "passed": a4.status == "PASS" and a4.score == 100 and v4.exit_code == 0, "latency_ms": round(ms4, 3)})

        # G5: Untyped public function
        r5 = base / "g5"
        (r5 / "src").mkdir(parents=True)
        (r5 / "src" / "untyped.py").write_text("def nope(x):\n    return x\n", encoding="utf-8")
        t0 = time.perf_counter()
        v5 = run_verification(r5)
        ms5 = (time.perf_counter() - t0) * 1000
        cases.append({"id": "G5_catch_untyped_public_fn", "passed": v5.exit_code == 1 and any("missing return type" in v for v in v5.ast_violations), "latency_ms": round(ms5, 3)})

        # G6: Bare except
        r6 = base / "g6"
        (r6 / "src").mkdir(parents=True)
        (r6 / "src" / "bare.py").write_text("def bad() -> int:\n    try:\n        return 1\n    except:\n        return 0\n", encoding="utf-8")
        t0 = time.perf_counter()
        v6 = run_verification(r6)
        ms6 = (time.perf_counter() - t0) * 1000
        cases.append({"id": "G6_catch_bare_except", "passed": v6.exit_code == 1 and any("bare `except:`" in v for v in v6.ast_violations), "latency_ms": round(ms6, 3)})

    # Real benchmark: 200 audits on this repository
    audit_times: list[float] = []
    for _ in range(200):
        t_s = time.perf_counter()
        audit_project(ROOT)
        audit_times.append((time.perf_counter() - t_s) * 1000)

    t_v = time.perf_counter()
    self_ver = run_verification(ROOT)
    full_verify_ms = (time.perf_counter() - t_v) * 1000

    passed = sum(1 for c in cases if c["passed"])
    return {
        "project": "ai-agent-engineering-framework",
        "evals_passed": passed,
        "evals_total": len(cases),
        "cases": cases,
        "benchmark": {
            "audit_200_runs_p50_ms": round(statistics.median(audit_times), 4),
            "audit_200_runs_p95_ms": round(sorted(audit_times)[int(0.95 * len(audit_times))], 4),
            "full_self_verify_ms": round(full_verify_ms, 2),
            "self_verify_exit_code": self_ver.exit_code,
        },
    }


def main() -> int:
    """Execute golden evals and print JSON benchmark report."""
    report = run_all_evals()
    print(json.dumps(report, indent=2))
    return 0 if report["evals_passed"] == report["evals_total"] else 1


if __name__ == "__main__":
    sys.exit(main())
