# Grok Agent Engineering Framework (`grok-framework`)

[![CI](./assets/badges/ci.svg)](./.github/workflows/ci.yml)
![Python 3.11+](./assets/badges/python.svg)
[![License: MIT](./assets/badges/license.svg)](./LICENSE)
![Zero Dependencies](./assets/badges/deps.svg)
![Evals 6/6 Passing](./assets/badges/evals.svg)
[![Agent Skill](./assets/badges/skill.svg)](./SKILL.md)

Standalone, zero-dependency implementation of the 4-step AI-agent engineering loop: **keep instructions lean -> build deterministic verification gates -> enforce autonomous build/verify/fix loops -> ship verified software**.

## Install & Use

### Option 1: As an AI Agent Skill (Claude Code, Gemini CLI, Cursor, Codex)
```bash
npx skills add Chethankumar443/grok-framework
```
Or copy `SKILL.md` into your agent's local skills directory.

### Option 2: As a Local Python CLI (Python 3.11+, zero external dependencies)
```bash
pip install git+https://github.com/Chethankumar443/grok-framework.git
# Or from a local clone:
pip install -e .
```

## Quickstart

```bash
# Audit any repository for bloated instructions or missing verification gates
grok-framework audit --project .

# Scaffold a lean AGENTS.md + deterministic verification gate in a repo
grok-framework init --project ./my-repo

# Run deterministic compile + AST typing/hygiene + unittest verification
grok-framework verify --project .

# Run self-verification gate & 6-case golden eval suite from source
python scripts/verify.py
python evals/run_evals.py
```

## Real Measured Benchmarks (Windows 11, Python 3.13.17)

Measured live via `python scripts/verify.py` and `python evals/run_evals.py` (`6/6` golden cases passing, self-audit `100/100`):

| Metric | Measured Result |
| --- | --- |
| Golden Eval Pass Rate (`G1`–`G6`) | **6/6 PASS** |
| Repo Audit Latency (200 runs, p50 / p95) | **0.4383 ms** / **1.034 ms** |
| Full Self-Verification Gate (`verify.py`) | **259.67 ms** (`exit 0`, score `100/100`) |

## Documentation

- `SKILL.md` — Agent skill instructions (root-level for `skills.sh` auto-discovery)
- `AGENTS.md` — Lean contributor/agent entry point
- `docs/PRD.md`, `docs/TRD.md`, `docs/ARCHITECTURE.md` — Product and technical specifications

## License

MIT — see [LICENSE](LICENSE).
