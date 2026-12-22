#!/usr/bin/env python3
"""Self-verification gate for AI Agent Engineering Framework (dogfoods runner.py)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from agent_engineering_framework.auditor import audit_project  # noqa: E402
from agent_engineering_framework.runner import run_verification  # noqa: E402


def main() -> int:
    """Run deterministic verification and self-audit."""
    res = run_verification(ROOT)
    print(f"[COMPILE] {res.compiled_files} files compiled")
    if res.ast_violations:
        for v in res.ast_violations:
            print(f"[FAIL] {v}")
        return 1
    print("[PASS] AST static typing & hygiene gate")
    print(res.test_output)
    if res.exit_code != 0:
        return res.exit_code

    audit = audit_project(ROOT)
    print(f"[AUDIT] status={audit.status} score={audit.score}/100")
    if audit.status != "PASS":
        print(f"[FAIL] Audit warnings: {audit.bloat_warnings} {audit.missing_gates}")
        return 1

    print("\nAI AGENT ENGINEERING FRAMEWORK VERIFICATION PASSED (exit 0)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
