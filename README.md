# ATM Simulator (Python)

A console-based Automated Teller Machine simulator written in plain Python 3. It is a standalone simulation, not a real banking system. All data resets when the program restarts.

## Features
- PIN login with a maximum of 3 attempts (initial PIN `1234`)
- Check balance (opening balance EGP 1,000)
- Deposit (EGP 1-10,000 per transaction) with Y/N confirmation and receipt
- Withdraw (multiples of EGP 50, EGP 2,000 total per session) with confirmation, receipt, and a minimum-note breakdown (200 / 100 / 50)
- Change PIN (current PIN check, double entry, exactly four digits, must differ from current PIN)
- Transaction history, filter by deposits or withdrawals, and session summary (counts, totals, largest deposit/withdrawal, reconciliation check)
- Strict input validation using character-by-character digit checks

## Implementation rules followed
Single file; only `if/elif/else`, `for`, `while`, lists and scalar variables. No functions, classes, tuples, dictionaries, sets, imports, `try/except`, recursion, file handling, list comprehensions, or `sum()/min()/max()`.

Transactions are stored as nested lists: `["Deposit", 500, 1500]` (type, amount, balance after).

## How to run
```bash
python3 atm_simulator.py
```
No libraries or setup required.

## Files
- `atm_simulator.py` - the program
- `TEST_REPORT.md` - results of all mandatory test scenarios with actual output
