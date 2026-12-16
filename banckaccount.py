
from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "bank.db"




def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def create_account(conn):
    cur = conn.cursor()
    try:
        account_no = int(input("Enter Account Number : "))
        cur.execute(
            "SELECT account_no FROM Accounts WHERE account_no = ?",
            (account_no,),
        )
        if cur.fetchone() is not None:
            print("\nAccount Number Already Exists.")
            return

        print("1. Existing Customer ID")
        print("2. New Customer")
        choice = input("Choose option (1 or 2) : ").strip()

        if choice == "2":
            first_name = input("Enter First Name : ").strip()
            last_name = input("Enter Last Name : ").strip()
            phone = input("Enter Phone Number : ").strip()
            address = input("Enter Address : ").strip()

            cur.execute(
                """
                INSERT INTO Customers (first_name, last_name, phone, address)
                VALUES (?, ?, ?, ?)
                """,
                (first_name, last_name, phone, address),
            )
            customer_id = cur.lastrowid
        else:
            customer_id = int(input("Enter Existing Customer ID : "))
            cur.execute(
                "SELECT customer_id FROM Customers WHERE customer_id = ?",
                (customer_id,),
            )
            if cur.fetchone() is None:
                print("\nCustomer ID Not Found.")
                return

        account_type = input("Enter Account Type (Savings/Current) : ").strip()
        balance = float(input("Enter Opening Balance : "))
        if balance < 0:
            print("\nOpening Balance Cannot Be Negative.")
            return

        cur.execute(
            """
            INSERT INTO Accounts (account_no, customer_id, account_type, balance)
            VALUES (?, ?, ?, ?)
            """,
            (account_no, customer_id, account_type, balance),
        )

        if balance > 0:
            cur.execute(
                """
                INSERT INTO BankTransactions
                    (account_no, transaction_type, amount, transaction_date)
                VALUES (?, ?, ?, datetime('now'))
                """,
                (account_no, "Deposit", balance),
            )

        conn.commit()
        print(f"\nAccount Created Successfully. Customer ID: {customer_id}")

    except ValueError:
        print("\nInvalid numeric input.")
    except sqlite3.Error as err:
        print("\nDatabase Error:", err)
        conn.rollback()
    finally:
        cur.close()


def deposit_money(conn):
    cur = conn.cursor()
    try:
        acc_no = int(input("Enter Account Number : "))
        cur.execute(
            "SELECT balance FROM Accounts WHERE account_no = ?",
            (acc_no,),
        )
        result = cur.fetchone()
        if not result:
            print("\nAccount Not Found.")
            return

        amount = float(input("Enter Deposit Amount : "))
        if amount <= 0:
            print("\nDeposit Amount Must Be Greater Than Zero.")
            return

        cur.execute(
            "UPDATE Accounts SET balance = balance + ? WHERE account_no = ?",
            (amount, acc_no),
        )
        cur.execute(
            """
            INSERT INTO BankTransactions
                (account_no, transaction_type, amount, transaction_date)
            VALUES (?, ?, ?, datetime('now'))
            """,
            (acc_no, "Deposit", amount),
        )
        conn.commit()
        print("\nAmount Deposited Successfully.")

    except ValueError:
        print("\nInvalid numeric input.")
    except sqlite3.Error as err:
        print("\nDatabase Error:", err)
        conn.rollback()
    finally:
        cur.close()


def withdraw_money(conn):
    cur = conn.cursor()
    try:
        acc_no = int(input("Enter Account Number : "))
        cur.execute(
            "SELECT balance FROM Accounts WHERE account_no = ?",
            (acc_no,),
        )
        result = cur.fetchone()
        if not result:
            print("\nAccount Not Found.")
            return

        balance = float(result[0])
        amount = float(input("Enter Withdrawal Amount : "))
        if amount <= 0:
            print("\nWithdrawal Amount Must Be Greater Than Zero.")
            return

        if amount > balance:
            print("\nInsufficient Balance.")
            return

        cur.execute(
            "UPDATE Accounts SET balance = balance - ? WHERE account_no = ?",
            (amount, acc_no),
        )
        cur.execute(
            """
            INSERT INTO BankTransactions
                (account_no, transaction_type, amount, transaction_date)
            VALUES (?, ?, ?, datetime('now'))
            """,
            (acc_no, "Withdrawal", amount),
        )
        conn.commit()
        print("\nAmount Withdrawn Successfully.")

    except ValueError:
        print("\nInvalid numeric input.")
    except sqlite3.Error as err:
        print("\nDatabase Error:", err)
        conn.rollback()
    finally:
        cur.close()


def main():
    conn = None
    try:
        conn = get_connection()
        while True:
            print("\n--- Bank Management System ---")
            print("1. Create Account")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")
            option = input("Select an option : ").strip()

            if option == "1":
                create_account(conn)
            elif option == "2":
                deposit_money(conn)
            elif option == "3":
                withdraw_money(conn)
            elif option == "4":
                print("Exiting...")
                break
            else:
                print("Invalid option.")
    except sqlite3.Error as err:
        print("Database Error:", err)
    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    main()