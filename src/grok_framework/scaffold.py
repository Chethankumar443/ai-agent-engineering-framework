"""Scaffold a lean Grok-compliant AGENTS.md and scripts/verify.py into any project."""

from __future__ import annotations

from pathlib import Path

AGENTS_TEMPLATE = """# AGENTS.md

## Mandatory Verification Gate (Run Before Every Completion)
```bash
python scripts/verify.py
```

## Decision Rules (Step 4 Only)
- Put mechanical checks (syntax, typing, tests) in `scripts/verify.py`, not in prose.
- Make small atomic changes and fix root causes directly.
"""

VERIFY_TEMPLATE = """#!/usr/bin/env python3
\"\"\"Deterministic project verification gate (Grok 4-Step Framework).\"\"\"

from __future__ import annotations

import os
import py_compile
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    for path in sorted(ROOT.rglob("*.py")):
        if "__pycache__" not in path.parts:
            py_compile.compile(str(path), doraise=True)
    tests_dir = ROOT / "tests"
    if tests_dir.is_dir():
        env = os.environ.copy()
        if (ROOT / "src").is_dir():
            env["PYTHONPATH"] = str(ROOT / "src")
        proc = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", str(tests_dir), "-v"],
            cwd=str(ROOT),
            env=env,
            check=False,
        )
        return proc.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
"""


def init_grok_harness(target_dir: Path, overwrite: bool = False) -> list[str]:
    """Create lean AGENTS.md and scripts/verify.py in target_dir."""
    created: list[str] = []
    target_dir.mkdir(parents=True, exist_ok=True)

    agents_path = target_dir / "AGENTS.md"
    if overwrite or not agents_path.exists():
        agents_path.write_text(AGENTS_TEMPLATE, encoding="utf-8")
        created.append(str(agents_path))

    verify_path = target_dir / "scripts" / "verify.py"
    if overwrite or not verify_path.exists():
        verify_path.parent.mkdir(parents=True, exist_ok=True)
        verify_path.write_text(VERIFY_TEMPLATE, encoding="utf-8")
        created.append(str(verify_path))

    return created
