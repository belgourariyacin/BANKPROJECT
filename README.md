# Bank Management System (Python & SQLite)

A simple command-line Bank Management System built with **Python** and **SQLite** (`sqlite3`) with no external database server required.

## Features

- **Database & Schema Setup (`setup_bank_sqlite.py`)**: Creates the local `bank.db` SQLite database and initializes the `Customers`, `Accounts`, and `BankTransactions` tables with foreign key constraints and optional sample data.
- **Account Creation (`create_account`)**: Supports creating accounts for existing customers or adding a new customer first, prevents duplicate account numbers, and records an opening deposit transaction if the initial balance is greater than zero.
- **Deposits (`deposit_money`)**: Verifies the account number, validates the deposit amount, updates the account balance, and logs a `Deposit` entry in `BankTransactions`.
- **Withdrawals (`withdraw_money`)**: Checks account existence, validates withdrawal amount and available balance, updates the balance, and logs a `Withdrawal` entry in `BankTransactions`.
- **Portable File Path**: Uses `pathlib.Path(__file__).resolve().parent` so `bank.db` resolves consistently relative to the script location regardless of where the command is run from.

## Project Structure

```text
bank-management-system/
├── .gitignore
├── README.md
├── setup_bank_sqlite.py
└── bank_system_sqlite.py