from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "bank.db"




def setup_database():
    conn = None
    cur = None
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("PRAGMA foreign_keys = ON;")

        cur.execute("""
            CREATE TABLE IF NOT EXISTS Customers (
                customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                phone TEXT,
                address TEXT
            )
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS Accounts (
                account_no INTEGER PRIMARY KEY,
                customer_id INTEGER NOT NULL,
                account_type TEXT NOT NULL,
                balance REAL NOT NULL DEFAULT 0.0,
                FOREIGN KEY (customer_id) REFERENCES Customers (customer_id)
            )
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS BankTransactions (
                transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                account_no INTEGER NOT NULL,
                transaction_type TEXT NOT NULL,
                amount REAL NOT NULL,
                transaction_date TEXT NOT NULL,
                FOREIGN KEY (account_no) REFERENCES Accounts (account_no)
            )
        """)

        cur.execute("SELECT COUNT(*) FROM Customers")
        if cur.fetchone()[0] == 0:
            cur.executemany(
                """
                INSERT INTO Customers (first_name, last_name, phone, address)
                VALUES (?, ?, ?, ?)
                """,
                [
                    ("John", "Smith", "1234567890", "New York"),
                    ("Emma", "Johnson", "2345678901", "Chicago"),
                    ("Michael", "Brown", "3456789012", "Los Angeles"),
                ],
            )

            cur.executemany(
                """
                INSERT INTO Accounts (account_no, customer_id, account_type, balance)
                VALUES (?, ?, ?, ?)
                """,
                [
                    (10001, 1, "Savings", 5000.0),
                    (10002, 2, "Current", 12000.0),
                    (10003, 3, "Savings", 8000.0),
                ],
            )

            cur.executemany(
                """
                INSERT INTO BankTransactions
                    (account_no, transaction_type, amount, transaction_date)
                VALUES (?, ?, ?, datetime('now'))
                """,
                [
                    (10001, "Deposit", 5000.0),
                    (10002, "Deposit", 12000.0),
                    (10003, "Deposit", 8000.0),
                ],
            )
            conn.commit()
            print("Sample Data Inserted Successfully")
        else:
            print("Sample Data Already Exists; Skipping Duplicate Insert")

        cur.execute(
            "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;"
        )
        print("\nTables in bank.db:")
        for (table_name,) in cur.fetchall():
            print(" -", table_name)

        for tbl in ["Customers", "Accounts", "BankTransactions"]:
            cur.execute(f"SELECT * FROM {tbl}")
            print(f"\n{tbl}:")
            for row in cur.fetchall():
                print(row)

    except sqlite3.Error as err:
        print("SQLite Error:", err)
        if conn:
            conn.rollback()
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


if __name__ == "__main__":
    setup_database()