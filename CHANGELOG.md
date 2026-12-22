# Changelog — AI Agent Engineering Framework

## v1.0.0 (2026-12-22)

Production release of **AI Agent Engineering Framework** — a standalone, zero-dependency agent skill and CLI enforcing lean instructions, deterministic verification gates, autonomous build-verify-fix loops, and evidence-backed completion.

### What's Included
- **Production Agent Skill (`SKILL.md`)**: Detailed 4-step engineering loop, multi-stack verification gate matrix (Python, TypeScript/Node, Go, Rust), 3-strike circuit breaker, and anti-pattern checklist.
- **Instruction-Bloat Auditor (`grok-framework audit`)**: Scores repositories 0–100 on instruction conciseness and deterministic gate coverage.
- **Repo Scaffolder (`grok-framework init`)**: Generates a lean `AGENTS.md` and deterministic verification gate.
- **Deterministic Verification Runner (`grok-framework verify`)**: Runs `py_compile`, AST static typing/hygiene checks, and `unittest` discovery.
- **CI & Eval Harness**: GitHub Actions matrix (Python 3.11–3.13) + 6-case golden evaluation suite (`evals/run_evals.py`).

### Install
```bash
npx skills add Chethankumar443/grok-framework
pip install git+https://github.com/Chethankumar443/grok-framework.git
```
