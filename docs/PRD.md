# PRD — Grok 4-Step Agent Engineering Framework (`grok-framework`)

## 1. Problem Statement
AI coding agents degrade when given massive, repetitive prose instruction files (`AGENTS.md`, `rules.md`, system prompts). Prose rules like "always check types" or "never leave syntax bugs" are frequently ignored under context pressure, leading to repeated mechanical defects.

## 2. Solution
A standalone, zero-dependency Python CLI and reusable `SKILL.md` that operationalizes the 4-step xAI Grok Bot engineering discipline:
- **Audit (`grok_framework audit`)**: Scans a repository's instruction files (`AGENTS.md`, `rules.md`, `GEMINI.md`) for prose bloat (line count thresholds, mechanical rules that belong in linters/tests) and checks whether deterministic verification gates exist.
- **Verify (`grok_framework verify`)**: Runs deterministic checks (`py_compile`, AST static return-type annotation check, bare `except:` ban, and `unittest` discovery) and exits non-zero on any violation.
- **Scaffold (`grok_framework init`)**: Stamps a minimal, Grok-compliant `AGENTS.md` and runnable `scripts/verify.py` into any repository in one command.

## 3. Target Users & Acceptance Criteria
- Solo developers and teams using Gemini, Claude Code, Cursor, Windsurf, or Antigravity IDE.
- **Acceptance Criteria**:
  1. Runs 100% independently from `grok-framework/` with Python 3.11+ standard library only.
  2. `audit` accurately flags bloated instruction files (>150 lines or mechanical formatting rules) and missing test harnesses.
  3. `verify` catches syntax errors, untyped public functions, bare `except:`, and failing unit tests with non-zero exit codes.
  4. `init` idempotently generates a working `AGENTS.md` and `scripts/verify.py` in any target directory.
