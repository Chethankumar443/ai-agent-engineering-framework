# Golden Evaluation Suite — AI Agent Engineering Framework (`evals/golden-test-suite.md`)

Run via: `python evals/run_evals.py`

| Test ID | Scenario | Pass Criteria |
| --- | --- | --- |
| G1 | Bloated `AGENTS.md` (>150 lines) | `audit_project` returns `WARN` and flags line-count bloat |
| G2 | Mechanical prose rules (`4 spaces`, `never forget types`) | `audit_project` flags prose rules that belong in deterministic tools |
| G3 | Missing test harness & verify script | `audit_project` flags both missing gates |
| G4 | Fresh repo scaffold (`init_agent_harness`) + clean code | `audit` returns `PASS` (100/100) and `run_verification` exits `0` |
| G5 | Untyped public function | `run_verification` exits `1` and reports exact filename/line |
| G6 | Bare `except:` block | `run_verification` exits `1` and flags forbidden bare `except:` |
