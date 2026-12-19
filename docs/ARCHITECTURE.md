# ARCHITECTURE.md — Grok Framework

```text
grok-framework/
├── AGENTS.md                   # Lean verification-first entry point
├── SKILL.md                    # Portable Grok 4-step skill for any AI agent
├── PRD.md / TRD.md / MEMORY.md # Complete standalone documentation
├── src/grok_framework/
│   ├── auditor.py              # Step 1 & 4: Instruction bloat & gate detector
│   ├── runner.py               # Step 2 & 3: Deterministic compile/AST/test engine
│   ├── scaffold.py             # One-command harness generator for new repos
│   └── cli.py                  # Standalone CLI (`python -m grok_framework`)
├── scripts/verify.py           # Self-verification gate (dogfoods runner.py)
└── tests/test_grok_framework.py
```

## Design Principle: Dogfooding
`grok-framework` verifies **itself** using its own `runner.py` engine inside `scripts/verify.py`. Any violation of strict return typing, bare `except:`, or unit tests fails the build immediately.
