"""Standalone CLI for `python -m grok_framework`."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from grok_framework.auditor import audit_project
from grok_framework.runner import run_verification
from grok_framework.scaffold import init_grok_harness


def build_parser() -> argparse.ArgumentParser:
    """Build argument parser for grok_framework CLI."""
    parser = argparse.ArgumentParser(
        prog="grok_framework",
        description="4-Step Grok Bot (xAI) AI-Agent Engineering Framework CLI",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_audit = sub.add_parser("audit", help="Audit a repo for instruction bloat and missing gates")
    p_audit.add_argument("--project", default=".", help="Target repository directory")

    p_verify = sub.add_parser("verify", help="Run deterministic compile, AST, and unittest checks")
    p_verify.add_argument("--project", default=".", help="Target repository directory")

    p_init = sub.add_parser("init", help="Scaffold lean AGENTS.md and scripts/verify.py")
    p_init.add_argument("--project", default=".", help="Target repository directory")
    p_init.add_argument("--overwrite", action="store_true", help="Overwrite existing files")

    return parser


def main(argv: list[str] | None = None) -> int:
    """Execute CLI subcommand and return POSIX exit code."""
    args = build_parser().parse_args(argv)

    if args.command == "audit":
        report = audit_project(Path(args.project))
        print(json.dumps(report.to_dict(), indent=2))
        return 0 if report.status == "PASS" else 1

    if args.command == "verify":
        result = run_verification(Path(args.project))
        print(json.dumps(result.to_dict(), indent=2))
        return result.exit_code

    if args.command == "init":
        created = init_grok_harness(Path(args.project), overwrite=args.overwrite)
        print(json.dumps({"created": created}, indent=2))
        return 0

    return 1
