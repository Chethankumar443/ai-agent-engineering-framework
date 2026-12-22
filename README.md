# AI Agent Engineering Framework

[![CI](./assets/badges/ci.svg)](./.github/workflows/ci.yml)
![Python 3.11+](./assets/badges/python.svg)
[![License: MIT](./assets/badges/license.svg)](./LICENSE)
![Zero Dependencies](./assets/badges/deps.svg)
![Evals 6/6 Passing](./assets/badges/evals.svg)
[![Agent Skill](./assets/badges/skill.svg)](./SKILL.md)

Standalone, zero-dependency implementation of the **4-Step AI Agent Engineering Framework**: keep agent instructions lean, enforce deterministic verification gates, run autonomous build-verify-fix loops, and ship evidence-backed software.

- **Stack-Agnostic Agent Skill (`SKILL.md`)**: Works across Python, TypeScript/Node, Go, Rust, or any codebase with zero Python setup required.
- **Optional Python-First CLI (`agent-framework`)**: Zero-dependency Python 3.11+ CLI for instruction-bloat auditing, harness scaffolding, and Python compile/AST/unittest verification.

## Install & Use

### Option 1: As an AI Agent Skill (Recommended — Zero Dependencies)
```bash
npx skills add Chethankumar443/grok-framework
```
Or copy `SKILL.md` into your agent's local skills directory.

### Option 2: As a Local Python CLI (`agent-framework`)
```bash
pip install git+https://github.com/Chethankumar443/grok-framework.git
# Or from a local clone:
pip install -e .
```

## Quickstart

```bash
# Audit any repository for instruction bloat or missing verification gates (add --json for CI/agents)
agent-framework audit --project .

# Scaffold a lean AGENTS.md + deterministic verification gate in a repo
agent-framework init --project ./my-repo

# Run deterministic Python compile + AST typing/hygiene + unittest verification
agent-framework verify --project .

# Run self-verification gate & 6-case golden eval suite from source
python scripts/verify.py
python evals/run_evals.py
```

## Real Measured Benchmarks (Windows 11, Python 3.13.17)

Measured live via `python scripts/verify.py` and `python evals/run_evals.py` (`6/6` golden cases passing, self-audit `100/100`):

| Metric | Measured Result |
| --- | --- |
| Golden Eval Pass Rate (`G1`–`G6`) | **6/6 PASS** |
| Repo Audit Latency (200 runs, p50 / p95) | **0.4193 ms** / **1.0599 ms** |
| Full Self-Verification Gate (`verify.py`) | **353.41 ms** (`exit 0`, score `100/100`) |

## License

MIT — see [LICENSE](LICENSE).
