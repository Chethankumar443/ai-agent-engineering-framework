# TRD — Grok 4-Step Agent Engineering Framework (`grok-framework`)

## 1. Module Breakdown
- `src/grok_framework/auditor.py`:
  - `AuditReport` dataclass (`project_dir`, `instruction_files`, `bloat_warnings`, `missing_gates`, `score`, `status`).
  - Scans `AGENTS.md`, `rules.md`, and `GEMINI.md` for line-count bloat (>150 lines for `AGENTS.md`) and prose patterns that belong in deterministic tools (e.g., "use 4 spaces", "check syntax", "sort imports manually").
  - Checks for presence of automated tests (`tests/`) and a single-command verification gate (`scripts/verify.py`, `Makefile`, or `package.json` test script).
- `src/grok_framework/runner.py`:
  - `VerificationResult` dataclass (`compiled_files`, `ast_violations`, `tests_passed`, `exit_code`).
  - Runs `py_compile`, Python `ast` inspection (return annotations on public functions + zero bare `except:`), and `unittest discover`.
- `src/grok_framework/scaffold.py`:
  - `init_grok_harness(target_dir)` writes a lean `AGENTS.md` (if absent) and `scripts/verify.py` (if absent).
- `src/grok_framework/cli.py`:
  - Exposes `python -m grok_framework audit|verify|init` with JSON and human-readable output.

## 2. Zero-Dependency Constraint
Uses only Python standard library (`ast`, `dataclasses`, `json`, `pathlib`, `py_compile`, `re`, `subprocess`, `argparse`, `unittest`). Zero imports from sibling folders.
