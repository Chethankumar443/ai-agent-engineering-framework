"""Standalone CLI for `agent-framework` / `python -m agent_engineering_framework`."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from agent_engineering_framework.auditor import audit_project
from agent_engineering_framework.runner import run_verification
from agent_engineering_framework.scaffold import init_agent_harness


def build_parser() -> argparse.ArgumentParser:
    """Build argument parser for AI Agent Engineering Framework CLI."""
    parser = argparse.ArgumentParser(
        prog="agent-framework",
        description="AI Agent Engineering Framework CLI (Python-first deterministic gate & instruction auditor)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_audit = sub.add_parser("audit", help="Audit a repo for instruction bloat and missing gates")
    p_audit.add_argument("--project", default=".", help="Target repository directory")
    p_audit.add_argument("--json", action="store_true", dest="as_json", help="Emit machine-readable JSON")

    p_verify = sub.add_parser("verify", help="Run deterministic Python compile, AST, and unittest checks")
    p_verify.add_argument("--project", default=".", help="Target repository directory")
    p_verify.add_argument("--json", action="store_true", dest="as_json", help="Emit machine-readable JSON")

    p_init = sub.add_parser("init", help="Scaffold lean AGENTS.md and scripts/verify.py")
    p_init.add_argument("--project", default=".", help="Target repository directory")
    p_init.add_argument("--overwrite", action="store_true", help="Overwrite existing files")
    p_init.add_argument("--json", action="store_true", dest="as_json", help="Emit machine-readable JSON")

    return parser


def main(argv: list[str] | None = None) -> int:
    """Execute CLI subcommand and return POSIX exit code."""
    args = build_parser().parse_args(argv)

    if args.command == "audit":
        report = audit_project(Path(args.project))
        if args.as_json:
            print(json.dumps(report.to_dict(), indent=2))
        else:
            print(f"[{report.status}] AI Agent Engineering Audit: {report.score}/100 ({report.project_dir})")
            if report.instruction_files:
                files_str = ", ".join(f"{k} ({v} lines)" for k, v in report.instruction_files.items())
                print(f"  Instruction files: {files_str}")
            for w in report.bloat_warnings:
                print(f"  [WARN] {w}")
            for m in report.missing_gates:
                print(f"  [MISSING] {m}")
        return 0 if report.status == "PASS" else 1

    if args.command == "verify":
        result = run_verification(Path(args.project))
        if args.as_json:
            print(json.dumps(result.to_dict(), indent=2))
        else:
            status = "PASS" if result.exit_code == 0 else "FAIL"
            print(f"[{status}] Compiled {result.compiled_files} files | AST violations: {len(result.ast_violations)}")
            for v in result.ast_violations:
                print(f"  [AST] {v}")
            if result.test_output:
                print(result.test_output)
        return result.exit_code

    if args.command == "init":
        created = init_agent_harness(Path(args.project), overwrite=args.overwrite)
        if args.as_json:
            print(json.dumps({"created": created}, indent=2))
        else:
            print("Scaffolded AI Agent Engineering harness:")
            for item in created:
                print(f"  + {item}")
            if not created:
                print("  (all target files already exist; pass --overwrite to replace)")
        return 0

    return 1
