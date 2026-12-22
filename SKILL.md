---
name: ai-agent-engineering-framework
description: Production AI Agent Engineering Framework enforcing the 4-step autonomous software engineering loop: lean agent instructions, deterministic verification gates, self-checking build-verify-fix loops, and evidence-backed completion. Use when designing agent harnesses, auditing or trimming bloated AGENTS.md/rules files, setting up automated verification gates, or shipping production code with AI agents.
---
# AI Agent Engineering Framework

Ship reliable software with AI agents by replacing bloated prose instructions with **lean rules + hard deterministic verification gates + autonomous self-checking loops**. Works **100% standalone as a stack-agnostic skill** with zero Python setup required.

## Core Principle

> **Prose instructions are suggestions; compilers, type checkers, linters, and tests are law.**

Every mechanical rule that can be checked by a script belongs in a verification gate—not in a 500-line rules file that degrades attention and gets ignored mid-session.

## The 4-Step Engineering Loop

### Step 1 — Keep Agent Instructions Lean (`AGENTS.md` Budget)
- Keep `AGENTS.md` concise (**<= 60 lines / <= 3,000 characters**).
- Include only:
  1. One-sentence project architecture & entry point.
  2. Exact verification command(s) (e.g., `python scripts/verify.py`, `npm run verify`).
  3. High-signal non-obvious constraints (security boundaries, invariants, forbidden directories).
- **Remove from prose**: formatting preferences, style lectures, naming reminders, and historical changelogs. Move mechanical checks to linters/AST scripts.

### Step 2 — Build a Single Deterministic Verification Gate
Every repository must expose **one** non-interactive, exit-code-driven verification command (`0` = pass, non-zero = fail) that an agent can run in seconds:

| Stack | Required Gate Checks | Recommended Single Entry Point |
| --- | --- | --- |
| **Python** | `py_compile` / AST static typing & hygiene (`no bare except`, typed public APIs) + `unittest`/`pytest` + CLI smoke check | `python scripts/verify.py` |
| **TypeScript / Node** | `tsc --noEmit` + `eslint` + `vitest`/`jest` + `npm run build` | `npm run verify` |
| **Go** | `go vet ./...` + `go test -race ./...` + `go build ./...` | `make verify` |
| **Rust** | `cargo clippy -- -D warnings` + `cargo test` + `cargo check` | `make verify` |

### Step 3 — Enforce the Autonomous Build -> Verify -> Fix Loop
Never stop after writing code. Execute this strict loop:
1. **Plan atomically**: Identify the exact files to change and the invariant each change must satisfy.
2. **Implement**: Make minimal, surgical edits without unrelated refactors.
3. **Run the gate**: Execute the repo's single verification command and inspect full stdout/stderr.
4. **Fix root causes**: If any check fails, fix the underlying defect (never weaken tests, silence linters with blanket ignores, or skip checks).
5. **Circuit breaker**: If the same failure persists after **3 consecutive attempts**, stop, report the exact failing output, and surface the blocker to the user.

### Step 4 — Evidence-Backed Completion Contract
An agent may claim a task is complete **only** when:
- The verification gate ran **after the final edit** and exited with code `0`.
- All reported test counts, metrics, and file paths come directly from the latest live tool output.
- No untracked scratch files, debug prints, or secrets remain in the working tree.

## Anti-Patterns to Eliminate Immediately

- **Instruction Bloat**: Multi-hundred-line `AGENTS.md` / `rules.md` files repeating what a linter already enforces.
- **"Looks Good" Completion**: Claiming code works without executing the build/test gate after the last edit.
- **Test Weakening**: Deleting assertions, loosening types to `Any`, or adding bare `except:` to force a green build.
- **Silent Fallbacks**: Swallowing errors instead of failing fast with actionable diagnostics.

## Optional Python CLI (`agent-framework`)

If the companion Python CLI is installed (`pip install`), you can also run automated audits and Python verification directly (add `--json` for machine-readable output):

```bash
agent-framework audit --project .
agent-framework init --project ./my-repo
agent-framework verify --project .
```
