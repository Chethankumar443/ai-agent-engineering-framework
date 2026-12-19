---
name: grok-agent-engineering
description: Apply the 4-step Grok Bot (xAI) AI-agent engineering framework when building software, designing agent harnesses, structuring AGENTS.md or rules.md, or shipping code with AI agents.
---
# Grok Agent Engineering

1. **Stop giving AI more instructions** - Remove formatting, syntax, and mechanical rules from prose prompts. Keep `AGENTS.md` under 150 lines.
2. **Give AI tools that can catch mistakes** - Wire compilers, linters, static type checks, schema validators, and automated tests behind `python scripts/verify.py`.
3. **Make AI check its own work** - Run `python scripts/verify.py` after every change, inspect real exit codes, fix root causes directly, and re-run until green.
4. **Use instructions only when AI needs help making decisions** - Reserve `AGENTS.md`, `rules.md`, and `SKILL.md` strictly for judgment calls, architecture, and domain tradeoffs.
