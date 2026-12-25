# Python Bank - Account Management System

A menu-driven command-line banking application built with object-oriented programming in Python. It lets a user create an account, deposit and withdraw money, check the balance and view a transaction history, using custom exceptions for clean error handling.

---

## Features

- Create an account with the account holder's name
- Deposit money
- Withdraw money, with a check for insufficient balance
- Check the current balance
- View a numbered transaction history
- Custom exceptions for banking errors
- Input validation for empty names, non-numeric amounts and zero or negative amounts

---

## Concepts Practiced

- Classes and objects (`BankAccount`)
- The `__init__` constructor and instance attributes
- Instance methods that change object state
- Custom exception classes (`InsufficientBalanceError`, `InvalidAmountError`) that inherit from `Exception`
- Raising exceptions with `raise`
- Exception handling with `try` / `except` / `finally`
- Handling multiple exception types separately
- Default parameter values (`initial_balance=0`)
- Storing history in a list
- Formatted strings with f-strings (`:.2f`)
- `if __name__ == "__main__":` entry point
- `while True` menu loop with `break`

---

## Menu Options

| Choice | Action |
|--------|--------|
| 1 | Deposit Money |
| 2 | Withdraw Money |
| 3 | Check Balance |
| 4 | Transaction History |
| 5 | Exit |

---

## Custom Exceptions

| Exception | Raised when |
|-----------|-------------|
| `InvalidAmountError` | The amount is zero or negative |
| `InsufficientBalanceError` | A withdrawal is larger than the available balance |

---

## How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone this repository or download the file.
3. Run the program:
   ```bash
   python bank_account.py
   ```
   *(Replace the filename with whatever you saved the script as.)*

No external libraries are required.

---

## Sample Output

**Starting and depositing**

```
===== WELCOME TO PYTHON BANK =====
Enter account holder name: Rahul Sharma

========== BANK MENU ==========
1. Deposit Money
2. Withdraw Money
3. Check Balance
4. Transaction History
5. Exit

Enter your choice: 1
Enter amount: 5000
Money deposited successfully!

Thank you for banking with us.
```

**Insufficient balance**

```
Enter your choice: 2
Enter amount: 8000
Bank Error: Insufficient bank balance!

Thank you for banking with us.
```

**Checking the balance**

```
Enter your choice: 3

Account Holder: Rahul Sharma
Available Balance: Rs. 5000.0
```

**Transaction history**

```
===== TRANSACTION HISTORY =====
1 . Account created with Rs. 0.00
2 . Deposited Rs. 5000.00
```

**Invalid input**

```
Enter amount: abc
Invalid input! Enter a numeric amount.

Enter amount: -100
Error: Amount must be greater than zero.
```

---

## Notes

- The `finally` block runs after every menu action, so the line "Thank you for banking with us." is printed each time, including when the user exits
- Amounts are validated twice: once when the amount is entered, and again inside the `deposit()` and `withdraw()` methods

---

## Known Limitations

- Data is stored in memory only, so the account and its history are lost when the program exits
- Only one account is supported per run, and there is no PIN or login
- Transactions do not include dates or times
- Balances use floating-point numbers, which can cause tiny rounding differences

---

## Possible Improvements

- Save accounts and history to a JSON file
- Support multiple accounts with account numbers and a PIN
- Add a money transfer feature between accounts
- Add timestamps to transactions
- Move the `finally` message so it prints only on exit
- Use the `decimal` module for accurate money calculations
- Build a GUI or web version

---

## Tech

- **Language:** Python 3
- **Paradigm:** Object-oriented programming
- **Type:** Command-line application

---

## Author

**Dhruv Mahajan**
- GitHub: [Dhruv0450](https://github.com/Dhruv0450)
- LinkedIn: [Dhruv Mahajan](https://www.linkedin.com/in/dhruv-mahajan-0a15213a0/)

---

If you found this useful, consider giving the repo a star.
