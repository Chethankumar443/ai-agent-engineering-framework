"""Steps 2 & 3: Deterministic compile, AST static typing/hygiene, and unittest runner."""

from __future__ import annotations

import ast
import os
import py_compile
import subprocess
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any


@dataclass(slots=True)
class VerificationResult:
    """Structured outcome of a deterministic verification run."""

    project_dir: str
    compiled_files: int = 0
    ast_violations: list[str] = field(default_factory=list)
    tests_passed: bool = False
    test_output: str = ""
    exit_code: int = 1

    def to_dict(self) -> dict[str, Any]:
        """Serialize verification result to a JSON-compatible dictionary."""
        return asdict(self)


def run_verification(project_dir: Path) -> VerificationResult:
    """Run compile, AST typing/hygiene, and unittest discovery on a Python project."""
    result = VerificationResult(project_dir=str(project_dir))
    src_dir = project_dir / "src"
    tests_dir = project_dir / "tests"

    py_files: list[Path] = []
    if src_dir.is_dir():
        py_files.extend(sorted(src_dir.rglob("*.py")))
    if tests_dir.is_dir():
        py_files.extend(sorted(tests_dir.rglob("*.py")))

    # 1. Compile gate
    for path in py_files:
        try:
            py_compile.compile(str(path), doraise=True)
            result.compiled_files += 1
        except py_compile.PyCompileError as exc:
            result.ast_violations.append(f"Syntax error in {path.name}: {exc}")
            result.exit_code = 1
            return result

    # 2. AST static typing & hygiene gate on src/
    if src_dir.is_dir():
        for path in sorted(src_dir.rglob("*.py")):
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            for node in ast.walk(tree):
                if isinstance(node, ast.ExceptHandler) and node.type is None:
                    result.ast_violations.append(f"{path.name}:{node.lineno}: bare `except:` forbidden")
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    if not node.name.startswith("_") and node.returns is None:
                        result.ast_violations.append(
                            f"{path.name}:{node.lineno}: public function `{node.name}` missing return type annotation"
                        )

    if result.ast_violations:
        result.exit_code = 1
        return result

    # 3. Automated unittest suite
    if tests_dir.is_dir():
        env = os.environ.copy()
        if src_dir.is_dir():
            env["PYTHONPATH"] = str(src_dir)
        proc = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", str(tests_dir), "-v"],
            cwd=str(project_dir),
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        result.test_output = (proc.stdout + "\n" + proc.stderr).strip()
        result.tests_passed = proc.returncode == 0
        result.exit_code = proc.returncode
    else:
        result.tests_passed = True
        result.exit_code = 0

    return result
