
import sqlite3
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from datetime import date

from flask import Flask, render_template

app = Flask(__name__)

DATABASE = Path(__file__).parent / "finance_tracker.db"


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():
    connection = get_db_connection()

    connection.executescript("""
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            type TEXT NOT NULL CHECK (type IN ('income', 'expense')),
            UNIQUE(name, type)
        );

        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL CHECK (type IN ('income', 'expense')),
            amount_paisa INTEGER NOT NULL CHECK (amount_paisa > 0),
            category_id INTEGER NOT NULL,
            description TEXT DEFAULT '',
            transaction_date TEXT NOT NULL,
            FOREIGN KEY (category_id) REFERENCES categories(id)
        );
    """)

    default_categories = [
        ("Salary", "income"),
        ("Business", "income"),
        ("Freelance", "income"),
        ("Gift", "income"),
        ("Other", "income"),
        ("Food", "expense"),
        ("Groceries", "expense"),
        ("Transport", "expense"),
        ("Bills", "expense"),
        ("Education", "expense"),
        ("Healthcare", "expense"),
        ("Entertainment", "expense"),
        ("Shopping", "expense"),
        ("Other", "expense")
    ]

    connection.executemany(
        "INSERT OR IGNORE INTO categories (name, type) VALUES (?, ?)",
        default_categories
    )

    connection.commit()
    connection.close()


def convert_to_paisa(amount):
    """Convert a PKR amount into integer paisa."""

    try:
        value = Decimal(str(amount))
    except (InvalidOperation, ValueError):
        raise ValueError("Enter a valid amount.")

    if not value.is_finite() or value <= 0:
        raise ValueError("Amount must be greater than zero.")

    if value.as_tuple().exponent < -2:
        raise ValueError("Amount cannot have more than two decimal places.")

    return int(
        (value * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    )


def add_transaction(transaction_type, amount, category_id,
                    transaction_date=None, description=""):
    """Add an income or expense transaction."""

    if transaction_type not in ("income", "expense"):
        raise ValueError("Invalid transaction type.")

    amount_paisa = convert_to_paisa(amount)

    try:
        category_id = int(category_id)
    except (TypeError, ValueError):
        raise ValueError("Select a valid category.")

    if transaction_date is None:
        transaction_date = date.today().isoformat()

    try:
        date.fromisoformat(transaction_date)
    except (TypeError, ValueError):
        raise ValueError("Enter a valid transaction date.")

    description = str(description).strip()

    connection = get_db_connection()

    category = connection.execute(
        "SELECT id FROM categories WHERE id = ? AND type = ?",
        (category_id, transaction_type)
    ).fetchone()

    if category is None:
        connection.close()
        raise ValueError("Category does not match transaction type.")

    try:
        connection.execute("""
            INSERT INTO transactions
            (type, amount_paisa, category_id, description, transaction_date)
            VALUES (?, ?, ?, ?, ?)
        """, (
            transaction_type,
            amount_paisa,
            category_id,
            description,
            transaction_date
        ))

        connection.commit()
    finally:
        connection.close()


def get_transactions(search=None):
    """Retrieve transaction history, optionally filtered by search."""

    connection = get_db_connection()

    query = """
        SELECT
            transactions.id,
            transactions.type,
            transactions.amount_paisa,
            categories.name AS category,
            transactions.description,
            transactions.transaction_date
        FROM transactions
        JOIN categories
            ON transactions.category_id = categories.id
    """

    parameters = ()

    if search:
        query += """
            WHERE categories.name LIKE ?
               OR transactions.description LIKE ?
               OR transactions.type LIKE ?
        """
        term = f"%{search.strip()}%"
        parameters = (term, term, term)

    query += " ORDER BY transactions.transaction_date DESC, transactions.id DESC"

    transactions = connection.execute(
        query, parameters
    ).fetchall()

    connection.close()

    return transactions



def get_categories(category_type=None):
    """Retrieve all categories or filter by income/expense."""

    connection = get_db_connection()

    if category_type:
        if category_type not in ("income", "expense"):
            connection.close()
            raise ValueError("Invalid category type.")

        categories = connection.execute(
            "SELECT id, name, type FROM categories WHERE type = ? ORDER BY name",
            (category_type,)
        ).fetchall()
    else:
        categories = connection.execute(
            "SELECT id, name, type FROM categories ORDER BY type, name"
        ).fetchall()

    connection.close()

    return categories



def calculate_balance():
    """Calculate current balance in paisa."""

    connection = get_db_connection()

    result = connection.execute("""
        SELECT COALESCE(
            SUM(
                CASE
                    WHEN type = 'income' THEN amount_paisa
                    ELSE -amount_paisa
                END
            ), 0
        ) AS balance
        FROM transactions
    """).fetchone()

    connection.close()

    return result["balance"]


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
