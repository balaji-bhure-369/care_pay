import sqlite3
import pandas as pd

# Database file name
DB_NAME = "care_pay.db"

def init_db():
    """Creates the expenses table if it doesn't already exist."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            description TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_expense(date, amount, category, description):
    """Inserts a new expense record into the database."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO expenses (date, amount, category, description)
        VALUES (?, ?, ?, ?)
    ''', (date, amount, category, description))
    conn.commit()
    conn.close()

def get_all_expenses():
    """Retrieves all expenses and returns them as a Pandas DataFrame."""
    conn = sqlite3.connect(DB_NAME)
    # Using pandas to read SQL makes it perfectly formatted for Streamlit
    df = pd.read_sql_query("SELECT * FROM expenses ORDER BY date DESC", conn)
    conn.close()
    return df

def delete_expense(expense_id):
    """Deletes an expense record by its ID."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
    conn.commit()
    conn.close()