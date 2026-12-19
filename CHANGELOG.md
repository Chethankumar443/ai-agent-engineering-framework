# Changelog — grok-framework

## v1.0.0 (2026-12-19)

First production release of **grok-framework** — a standalone, zero-dependency implementation of the 4-step AI-agent engineering loop: keep agent instructions lean, enforce deterministic verification gates, run autonomous build-verify-fix loops, and ship verified software.

### What's Included
- **Agent Skill (`SKILL.md`)**: Root-level skill compatible with `skills.sh`, Claude Code, Gemini CLI, Cursor, and Codex.
- **Instruction-Bloat Auditor (`grok-framework audit`)**: Flags oversized `AGENTS.md` / rules files, prose-only mechanical rules, and missing automated verification gates with a 0–100 score.
- **Repo Scaffolder (`grok-framework init`)**: Generates a lean `AGENTS.md` and deterministic verification gate template.
- **Deterministic Runner (`grok-framework verify`)**: Runs `py_compile`, AST static typing & hygiene checks (no untyped public functions or bare `except`), and `unittest` discovery.
- **CI & Eval Harness**: GitHub Actions matrix (Python 3.11–3.13) + 6-case golden evaluation suite (`evals/run_evals.py`).

### Verified Benchmarks (Windows 11, Python 3.13.17)
- **Golden Evals (`G1`–`G6`):** 6/6 PASS
- **Self-Audit Score:** 100/100 (`exit 0`)
- **Audit Latency (200 runs):** p50 `0.4383 ms` / p95 `1.034 ms`
- **Full Self-Verification (`scripts/verify.py`):** `259.67 ms`

### Install
```bash
npx skills add Chethankumar443/grok-framework
pip install git+https://github.com/Chethankumar443/grok-framework.git
```
