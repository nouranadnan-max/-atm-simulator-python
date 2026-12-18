# ATM Simulator - console application (Python 3, single file)
# Core concepts only: if/elif/else, for, while, lists, scalar variables.

# ---------------------------------------------------------------
# Initial account configuration
# ---------------------------------------------------------------
pin = "1234"
opening_balance = 1000
balance = 1000
deposit_limit = 10000
withdrawal_limit = 2000
total_withdrawn = 0          # running total used for the session allowance
history = []                 # records: [type, amount, balance_after]
denominations = [200, 100, 50]

# ---------------------------------------------------------------
# Login (maximum 3 attempts)
# ---------------------------------------------------------------
print("=====================================")
print("   WELCOME TO THE PYTHON ATM")
print("=====================================")

attempts = 0
logged_in = False
while attempts < 3 and not logged_in:
    entered = input("Enter PIN: ")
    if entered == pin:
        logged_in = True
        print("Login successful.")
    else:
        attempts = attempts + 1
        remaining = 3 - attempts
        if remaining > 0:
            print(f"Incorrect or invalid PIN. Attempts remaining: {remaining}")
        else:
            print("Incorrect or invalid PIN. No attempts remaining.")

if not logged_in:
    print("Access denied. Too many failed attempts. Goodbye.")

# ---------------------------------------------------------------
# Main menu loop
# ---------------------------------------------------------------
running = logged_in
while running:
    print()
    print("========== ATM MAIN MENU ==========")
    print("1. Check balance        5. Transaction history")
    print("2. Deposit cash         6. Filter transactions")
    print("3. Withdraw cash        7. Session summary")
    print("4. Change PIN           8. Exit")
    choice = input("Select an option (1-8): ")

    # ----- 1. Check balance -----
    if choice == "1":
        print(f"Current balance: EGP {balance}")

    # ----- 2. Deposit -----
    elif choice == "2":
        raw = input("Enter deposit amount (EGP 1 - 10000): ")
        valid = True
        if len(raw) < 1 or len(raw) > 5:
            valid = False
        for ch in raw:
            if ch < "0" or ch > "9":
                valid = False
        if not valid:
            print("Error: invalid amount. Enter a whole number using 1-5 digits only.")
        else:
            amount = int(raw)
            if amount < 1 or amount > deposit_limit:
                print("Error: deposit must be between EGP 1 and EGP 10000.")
            else:
                print(f"You are about to deposit EGP {amount}.")
                answer = ""
                asking = True
                while asking:
                    answer = input("Confirm (Y/N): ")
                    if answer == "Y" or answer == "y" or answer == "N" or answer == "n":
                        asking = False
                    else:
                        print("Please enter Y or N.")
                if answer == "Y" or answer == "y":
                    balance = balance + amount
                    history.append(["Deposit", amount, balance])
                    print("Deposit successful.")
                    print("------------- RECEIPT -------------")
                    print(f"Deposited: EGP {amount}")
                    print(f"Balance:   EGP {balance}")
                    print("-----------------------------------")
                else:
                    print("Deposit cancelled.")

    # ----- 3. Withdraw -----
    elif choice == "3":
        allowance = withdrawal_limit - total_withdrawn
        raw = input("Enter withdrawal amount (multiples of EGP 50): ")
        valid = True
        if len(raw) < 1 or len(raw) > 5:
            valid = False
        for ch in raw:
            if ch < "0" or ch > "9":
                valid = False
        if not valid:
            print("Error: invalid amount. Enter a whole number using 1-5 digits only.")
        else:
            amount = int(raw)
            if amount < 1 or amount % 50 != 0:
                print("Error: amount must be a positive multiple of EGP 50.")
            elif amount > balance:
                print("Error: insufficient balance.")
            elif amount > allowance:
                print(f"Error: exceeds session withdrawal limit. Remaining allowance: EGP {allowance}")
            else:
                print(f"You are about to withdraw EGP {amount}.")
                answer = ""
                asking = True
                while asking:
                    answer = input("Confirm (Y/N): ")
                    if answer == "Y" or answer == "y" or answer == "N" or answer == "n":
                        asking = False
                    else:
                        print("Please enter Y or N.")
                if answer == "Y" or answer == "y":
                    balance = balance - amount
                    total_withdrawn = total_withdrawn + amount
                    history.append(["Withdrawal", amount, balance])
                    print("Withdrawal successful.")
                    print("------------- RECEIPT -------------")
                    print(f"Withdrawn: EGP {amount}")
                    left = amount
                    notes_line = ""
                    for d in denominations:
                        notes = left // d
                        left = left - notes * d
                        if notes > 0:
                            if notes_line != "":
                                notes_line = notes_line + ", "
                            notes_line = notes_line + f"{d} x {notes}"
                    print(f"Cash: {notes_line}")
                    print(f"Balance: EGP {balance}")
                    print(f"Remaining withdrawal allowance: EGP {withdrawal_limit - total_withdrawn}")
                    print("-----------------------------------")
                else:
                    print("Withdrawal cancelled.")

    # ----- 4. Change PIN -----
    elif choice == "4":
        current = input("Enter current PIN: ")
        if current != pin:
            print("Error: incorrect current PIN. PIN not changed.")
        else:
            new_pin = input("Enter new 4-digit PIN: ")
            again = input("Re-enter new PIN: ")
            digits_ok = True
            if len(new_pin) != 4:
                digits_ok = False
            for ch in new_pin:
                if ch < "0" or ch > "9":
                    digits_ok = False
            if new_pin != again:
                print("Error: the two entries do not match. PIN not changed.")
            elif not digits_ok:
                print("Error: new PIN must contain exactly four digits (0-9). PIN not changed.")
            elif new_pin == pin:
                print("Error: new PIN must differ from the current PIN. PIN not changed.")
            else:
                pin = new_pin
                print("PIN changed successfully.")

    # ----- 5. Transaction history -----
    elif choice == "5":
        print("========== TRANSACTION HISTORY ==========")
        if len(history) == 0:
            print("No transactions have been made yet.")
        else:
            for i in range(len(history)):
                rec = history[i]
                print(f"{i + 1} | {rec[0]} | {rec[1]} | Balance: {rec[2]}")

    # ----- 6. Filter transactions -----
    elif choice == "6":
        print("Filter by: 1. Deposits only   2. Withdrawals only")
        f = input("Select filter (1-2): ")
        if f == "1" or f == "2":
            wanted = "Deposit"
            if f == "2":
                wanted = "Withdrawal"
            count = 0
            total = 0
            print(f"========== {wanted.upper()} RECORDS ==========")
            for i in range(len(history)):
                rec = history[i]
                if rec[0] == wanted:
                    count = count + 1
                    total = total + rec[1]
                    print(f"{i + 1} | {rec[0]} | {rec[1]} | Balance: {rec[2]}")
            if count == 0:
                print(f"No {wanted.lower()} records found.")
            else:
                print(f"Count: {count} | Total amount: EGP {total}")
        else:
            print("Error: invalid filter choice.")

    # ----- 7. Session summary / 8. Exit -----
    elif choice == "7" or choice == "8":
        dep_count = 0
        dep_total = 0
        wd_count = 0
        wd_total = 0
        max_dep = 0
        max_wd = 0
        for rec in history:
            if rec[0] == "Deposit":
                dep_count = dep_count + 1
                dep_total = dep_total + rec[1]
                if rec[1] > max_dep:
                    max_dep = rec[1]
            else:
                wd_count = wd_count + 1
                wd_total = wd_total + rec[1]
                if rec[1] > max_wd:
                    max_wd = rec[1]
        print("============ SESSION SUMMARY ============")
        print(f"Opening balance: EGP {opening_balance}")
        print(f"Deposits:    {dep_count} transaction(s), total EGP {dep_total}")
        print(f"Withdrawals: {wd_count} transaction(s), total EGP {wd_total}")
        print(f"Current balance: EGP {balance}")
        print(f"Remaining withdrawal allowance: EGP {withdrawal_limit - wd_total}")
        if dep_count == 0:
            print("Largest deposit: none")
        else:
            print(f"Largest deposit: EGP {max_dep}")
        if wd_count == 0:
            print("Largest withdrawal: none")
        else:
            print(f"Largest withdrawal: EGP {max_wd}")
        if balance == opening_balance + dep_total - wd_total:
            print("Reconciliation check: OK")
        else:
            print("Reconciliation check: MISMATCH")
        print("=========================================")
        if choice == "8":
            print("Thank you for using the Python ATM. Goodbye!")
            running = False

    # ----- Invalid menu choice -----
    else:
        print("Error: invalid choice. Please enter a number from 1 to 8.")
