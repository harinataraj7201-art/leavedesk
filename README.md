# LeaveDesk

An employee leave management app. Day 1 contains the rules in plain Python.

## Setup (Windows)

Open a terminal in the `leavedesk` folder and run:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run the demo

```powershell
cd ..
python -m leavedesk.demo
```

## Files

- `SPEC.md`: requirements and edge cases
- `domain/`: leave rules, balances, policies, notifications and storage
- `demo.py`: successful flow and five edge cases