# AGENTS.md — grok-framework

## Mandatory Verification Gate
```powershell
python scripts/verify.py
```
Do not report work complete unless `python scripts/verify.py` exits with status `0`.

## Decision Rules (Step 4)
- Keep this project 100% standalone with zero imports from sibling folders.
- Keep zero external runtime dependencies (Python 3.11+ standard library only).
- Put mechanical checks in `src/grok_framework/runner.py`, never in prose.
