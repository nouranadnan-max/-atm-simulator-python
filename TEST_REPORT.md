# ATM Simulator - Test Report

Result: **21/21 scenarios passed** (Python 3.12.3).

Each scenario was run on a fresh program with scripted input; outputs below are the actual program output.

## Summary

| # | Scenario | Expected | Result |
|---|---|---|---|
| 1 | Three incorrect PINs | Access denied; program ends. | PASS |
| 2 | PIN 1111, then 1234 | Access granted on attempt 2. | PASS |
| 3 | Menu: 0, abc, blank | Error; menu displayed again. | PASS |
| 4 | Deposit 500, confirm Y | Balance 1500; deposit count 1. | PASS |
| 5 | Deposit 0 | Rejected; unchanged. | PASS |
| 6 | Deposit -50 | Rejected; unchanged. | PASS |
| 7 | Deposit abc | Rejected; unchanged. | PASS |
| 8 | Deposit 10001 | Rejected; unchanged. | PASS |
| 9 | Withdraw 350, confirm Y | Balance 650; one note of each. | PASS |
| 10 | Withdraw 1050 | Rejected: insufficient funds. | PASS |
| 11 | Withdraw 75 | Rejected: invalid denomination. | PASS |
| 12 | Allowance: deposit 2000, withdraw 1500, request 550 | Last request rejected; 500 remains. | PASS |
| 13 | Valid transaction, confirm N | No change. | PASS |
| 14 | Change PIN 1234->0456; old PIN rejected | PIN updated; old PIN rejected. | PASS |
| 15 | Change PIN mismatched | First attempt unchanged (old PIN still works). | PASS |
| 16 | History before any transaction | Empty-history message. | PASS |
| 17 | Deposit 500; withdraw 350; history | Two records in order. | PASS |
| 18 | Filter withdrawals | One record, number 2; total 350. | PASS |
| 19 | Summary, then exit | Correct totals/maximums; program ends. | PASS |
| 20 | Invalid confirmation re-prompt | Re-asks, then accepts. | PASS |
| 21 | Invalid filter choice / empty filter | Handled. | PASS |

## Actual outputs

### 1. Three incorrect PINs - PASS
Input: `1 | 2 | 3`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Incorrect or invalid PIN. Attempts remaining: 2
Enter PIN: Incorrect or invalid PIN. Attempts remaining: 1
Enter PIN: Incorrect or invalid PIN. No attempts remaining.
Access denied. Too many failed attempts. Goodbye.
```

### 2. PIN 1111, then 1234 - PASS
Input: `1111 | 1234 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Incorrect or invalid PIN. Attempts remaining: 2
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 3. Menu: 0, abc, blank - PASS
Input: `1234 | 0 | abc | <blank> | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Error: invalid choice. Please enter a number from 1 to 8.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Error: invalid choice. Please enter a number from 1 to 8.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Error: invalid choice. Please enter a number from 1 to 8.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 4. Deposit 500, confirm Y - PASS
Input: `1234 | 2 | 500 | Y | 7 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter deposit amount (EGP 1 - 10000): You are about to deposit EGP 500.
Confirm (Y/N): Deposit successful.
------------- RECEIPT -------------
Deposited: EGP 500
Balance:   EGP 1500
-----------------------------------

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    1 transaction(s), total EGP 500
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1500
Remaining withdrawal allowance: EGP 2000
Largest deposit: EGP 500
Largest withdrawal: none
Reconciliation check: OK
=========================================

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    1 transaction(s), total EGP 500
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1500
Remaining withdrawal allowance: EGP 2000
Largest deposit: EGP 500
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 5. Deposit 0 - PASS
Input: `1234 | 2 | 0 | 1 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter deposit amount (EGP 1 - 10000): Error: deposit must be between EGP 1 and EGP 10000.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Current balance: EGP 1000

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 6. Deposit -50 - PASS
Input: `1234 | 2 | -50 | 1 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter deposit amount (EGP 1 - 10000): Error: invalid amount. Enter a whole number using 1-5 digits only.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Current balance: EGP 1000

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 7. Deposit abc - PASS
Input: `1234 | 2 | abc | 1 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter deposit amount (EGP 1 - 10000): Error: invalid amount. Enter a whole number using 1-5 digits only.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Current balance: EGP 1000

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 8. Deposit 10001 - PASS
Input: `1234 | 2 | 10001 | 1 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter deposit amount (EGP 1 - 10000): Error: deposit must be between EGP 1 and EGP 10000.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Current balance: EGP 1000

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 9. Withdraw 350, confirm Y - PASS
Input: `1234 | 3 | 350 | Y | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter withdrawal amount (multiples of EGP 50): You are about to withdraw EGP 350.
Confirm (Y/N): Withdrawal successful.
------------- RECEIPT -------------
Withdrawn: EGP 350
Cash: 200 x 1, 100 x 1, 50 x 1
Balance: EGP 650
Remaining withdrawal allowance: EGP 1650
-----------------------------------

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 1 transaction(s), total EGP 350
Current balance: EGP 650
Remaining withdrawal allowance: EGP 1650
Largest deposit: none
Largest withdrawal: EGP 350
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 10. Withdraw 1050 - PASS
Input: `1234 | 3 | 1050 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter withdrawal amount (multiples of EGP 50): Error: insufficient balance.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 11. Withdraw 75 - PASS
Input: `1234 | 3 | 75 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter withdrawal amount (multiples of EGP 50): Error: amount must be a positive multiple of EGP 50.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 12. Allowance: deposit 2000, withdraw 1500, request 550 - PASS
Input: `1234 | 2 | 2000 | Y | 3 | 1500 | Y | 3 | 550 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter deposit amount (EGP 1 - 10000): You are about to deposit EGP 2000.
Confirm (Y/N): Deposit successful.
------------- RECEIPT -------------
Deposited: EGP 2000
Balance:   EGP 3000
-----------------------------------

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter withdrawal amount (multiples of EGP 50): You are about to withdraw EGP 1500.
Confirm (Y/N): Withdrawal successful.
------------- RECEIPT -------------
Withdrawn: EGP 1500
Cash: 200 x 7, 100 x 1
Balance: EGP 1500
Remaining withdrawal allowance: EGP 500
-----------------------------------

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter withdrawal amount (multiples of EGP 50): Error: exceeds session withdrawal limit. Remaining allowance: EGP 500

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    1 transaction(s), total EGP 2000
Withdrawals: 1 transaction(s), total EGP 1500
Current balance: EGP 1500
Remaining withdrawal allowance: EGP 500
Largest deposit: EGP 2000
Largest withdrawal: EGP 1500
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 13. Valid transaction, confirm N - PASS
Input: `1234 | 2 | 500 | N | 3 | 200 | n | 7 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter deposit amount (EGP 1 - 10000): You are about to deposit EGP 500.
Confirm (Y/N): Deposit cancelled.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter withdrawal amount (multiples of EGP 50): You are about to withdraw EGP 200.
Confirm (Y/N): Withdrawal cancelled.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 14. Change PIN 1234->0456; old PIN rejected - PASS
Input: `1234 | 4 | 1234 | 0456 | 0456 | 4 | 1234 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter current PIN: Enter new 4-digit PIN: Re-enter new PIN: PIN changed successfully.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter current PIN: Error: incorrect current PIN. PIN not changed.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 15. Change PIN mismatched - PASS
Input: `1234 | 4 | 1234 | 0456 | 0457 | 4 | 1234 | 1111 | 1111 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter current PIN: Enter new 4-digit PIN: Re-enter new PIN: Error: the two entries do not match. PIN not changed.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter current PIN: Enter new 4-digit PIN: Re-enter new PIN: PIN changed successfully.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 16. History before any transaction - PASS
Input: `1234 | 5 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ========== TRANSACTION HISTORY ==========
No transactions have been made yet.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 17. Deposit 500; withdraw 350; history - PASS
Input: `1234 | 2 | 500 | Y | 3 | 350 | Y | 5 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter deposit amount (EGP 1 - 10000): You are about to deposit EGP 500.
Confirm (Y/N): Deposit successful.
------------- RECEIPT -------------
Deposited: EGP 500
Balance:   EGP 1500
-----------------------------------

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter withdrawal amount (multiples of EGP 50): You are about to withdraw EGP 350.
Confirm (Y/N): Withdrawal successful.
------------- RECEIPT -------------
Withdrawn: EGP 350
Cash: 200 x 1, 100 x 1, 50 x 1
Balance: EGP 1150
Remaining withdrawal allowance: EGP 1650
-----------------------------------

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ========== TRANSACTION HISTORY ==========
1 | Deposit | 500 | Balance: 1500
2 | Withdrawal | 350 | Balance: 1150

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    1 transaction(s), total EGP 500
Withdrawals: 1 transaction(s), total EGP 350
Current balance: EGP 1150
Remaining withdrawal allowance: EGP 1650
Largest deposit: EGP 500
Largest withdrawal: EGP 350
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 18. Filter withdrawals - PASS
Input: `1234 | 2 | 500 | Y | 3 | 350 | Y | 6 | 2 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter deposit amount (EGP 1 - 10000): You are about to deposit EGP 500.
Confirm (Y/N): Deposit successful.
------------- RECEIPT -------------
Deposited: EGP 500
Balance:   EGP 1500
-----------------------------------

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter withdrawal amount (multiples of EGP 50): You are about to withdraw EGP 350.
Confirm (Y/N): Withdrawal successful.
------------- RECEIPT -------------
Withdrawn: EGP 350
Cash: 200 x 1, 100 x 1, 50 x 1
Balance: EGP 1150
Remaining withdrawal allowance: EGP 1650
-----------------------------------

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Filter by: 1. Deposits only   2. Withdrawals only
Select filter (1-2): ========== WITHDRAWAL RECORDS ==========
2 | Withdrawal | 350 | Balance: 1150
Count: 1 | Total amount: EGP 350

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    1 transaction(s), total EGP 500
Withdrawals: 1 transaction(s), total EGP 350
Current balance: EGP 1150
Remaining withdrawal allowance: EGP 1650
Largest deposit: EGP 500
Largest withdrawal: EGP 350
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 19. Summary, then exit - PASS
Input: `1234 | 2 | 500 | Y | 3 | 350 | Y | 7 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter deposit amount (EGP 1 - 10000): You are about to deposit EGP 500.
Confirm (Y/N): Deposit successful.
------------- RECEIPT -------------
Deposited: EGP 500
Balance:   EGP 1500
-----------------------------------

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter withdrawal amount (multiples of EGP 50): You are about to withdraw EGP 350.
Confirm (Y/N): Withdrawal successful.
------------- RECEIPT -------------
Withdrawn: EGP 350
Cash: 200 x 1, 100 x 1, 50 x 1
Balance: EGP 1150
Remaining withdrawal allowance: EGP 1650
-----------------------------------

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    1 transaction(s), total EGP 500
Withdrawals: 1 transaction(s), total EGP 350
Current balance: EGP 1150
Remaining withdrawal allowance: EGP 1650
Largest deposit: EGP 500
Largest withdrawal: EGP 350
Reconciliation check: OK
=========================================

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    1 transaction(s), total EGP 500
Withdrawals: 1 transaction(s), total EGP 350
Current balance: EGP 1150
Remaining withdrawal allowance: EGP 1650
Largest deposit: EGP 500
Largest withdrawal: EGP 350
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 20. Invalid confirmation re-prompt - PASS
Input: `1234 | 2 | 100 | maybe | y | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Enter deposit amount (EGP 1 - 10000): You are about to deposit EGP 100.
Confirm (Y/N): Please enter Y or N.
Confirm (Y/N): Deposit successful.
------------- RECEIPT -------------
Deposited: EGP 100
Balance:   EGP 1100
-----------------------------------

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    1 transaction(s), total EGP 100
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1100
Remaining withdrawal allowance: EGP 2000
Largest deposit: EGP 100
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```

### 21. Invalid filter choice / empty filter - PASS
Input: `1234 | 6 | 9 | 6 | 1 | 8`

```text
=====================================
   WELCOME TO THE PYTHON ATM
=====================================
Enter PIN: Login successful.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Filter by: 1. Deposits only   2. Withdrawals only
Select filter (1-2): Error: invalid filter choice.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): Filter by: 1. Deposits only   2. Withdrawals only
Select filter (1-2): ========== DEPOSIT RECORDS ==========
No deposit records found.

========== ATM MAIN MENU ==========
1. Check balance        5. Transaction history
2. Deposit cash         6. Filter transactions
3. Withdraw cash        7. Session summary
4. Change PIN           8. Exit
Select an option (1-8): ============ SESSION SUMMARY ============
Opening balance: EGP 1000
Deposits:    0 transaction(s), total EGP 0
Withdrawals: 0 transaction(s), total EGP 0
Current balance: EGP 1000
Remaining withdrawal allowance: EGP 2000
Largest deposit: none
Largest withdrawal: none
Reconciliation check: OK
=========================================
Thank you for using the Python ATM. Goodbye!
```
