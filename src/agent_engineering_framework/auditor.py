"""Steps 1 & 4: Audit instruction files for prose bloat and missing verification gates."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

MECHANICAL_PROSE_RULES: tuple[tuple[str, str], ...] = (
    (r"\b(4 spaces|2 spaces|indentation|trailing whitespace)\b", "Formatting rule in prose; delegate to a formatter/linter."),
    (r"\b(sort imports|alphabetical imports)\b", "Import sorting rule in prose; delegate to a linter (e.g. ruff)."),
    (r"\b(always check syntax|no syntax errors)\b", "Syntax check in prose; enforce with compiler / py_compile."),
    (r"\b(never forget types|remember type hints)\b", "Typing reminder in prose; enforce with static type checker / AST gate."),
)


@dataclass(slots=True)
class AuditReport:
    """Result of auditing a repository against the AI Agent Engineering Framework."""

    project_dir: str
    instruction_files: dict[str, int] = field(default_factory=dict)
    bloat_warnings: list[str] = field(default_factory=list)
    missing_gates: list[str] = field(default_factory=list)
    score: int = 100
    status: str = "PASS"

    def to_dict(self) -> dict[str, Any]:
        """Serialize audit report to a JSON-compatible dictionary."""
        return asdict(self)


def audit_project(project_dir: Path, max_agents_lines: int = 150) -> AuditReport:
    """Audit a repository's instruction files and deterministic verification setup."""
    report = AuditReport(project_dir=str(project_dir))
    score = 100

    for name in ("AGENTS.md", "rules.md", "GEMINI.md"):
        path = project_dir / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        line_count = len(text.splitlines())
        report.instruction_files[name] = line_count

        if name == "AGENTS.md" and line_count > max_agents_lines:
            score -= 20
            report.bloat_warnings.append(
                f"{name} has {line_count} lines (recommended <= {max_agents_lines}); prune mechanical rules."
            )

        for pattern, message in MECHANICAL_PROSE_RULES:
            if re.search(pattern, text, flags=re.IGNORECASE):
                score -= 10
                report.bloat_warnings.append(f"{name}: {message}")

    if not report.instruction_files:
        score -= 10
        report.missing_gates.append("No AGENTS.md / rules.md / GEMINI.md decision file found.")

    has_verify = (
        (project_dir / "scripts" / "verify.py").exists()
        or (project_dir / "scripts" / "verify.sh").exists()
        or (project_dir / "Makefile").exists()
    )
    if not has_verify:
        score -= 25
        report.missing_gates.append("No single-command verification gate (scripts/verify.py or Makefile) found.")

    has_tests = (project_dir / "tests").is_dir()
    if not has_tests:
        score -= 25
        report.missing_gates.append("No automated tests/ directory found.")

    report.score = max(0, min(100, score))
    report.status = "PASS" if report.score >= 80 and not report.missing_gates else "WARN"
    return report
