# AI Usage Notes (Day 1)

## Prompts used
- Guide me step by step, as a beginner, to build the LeaveDesk workshop project using the workshop PDF.

## What AI generated
- SPEC.md, domain code, demo.py, check scripts, README.md and .gitignore

## How it was checked
- Ran check_balance.py, check_notifier.py, check_services.py and the demo
- All five edge cases raised the expected errors

## Problems found and fixed
- The older services.py counted weekends and had no balance or overlap checks. It was replaced.
- check_notifier.py failed with ImportError because notifier.py did not contain the new code. The file was replaced and saved.

## Known issues in the AI code (not yet fixed)
- Security: approve and reject do not check that the person is a manager.
- Correctness: a new request with an existing ID overwrites the old one.
- Pending requests do not reserve balance; it is checked again at approval.