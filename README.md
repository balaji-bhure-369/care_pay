# 💸 CARE-PAY: Personal Expense Tracker

**CARE-PAY** is a lightweight, interactive personal expense tracking web application built with Python, Streamlit, and SQLite. It provides a simple and intuitive interface to log daily expenses, visualize spending habits, and manage financial records.

---

## ✨ Features

* **Add Expenses**: Easily log new expenses with details including Date, Category (Food, Transport, Utilities, Entertainment, Shopping, Other), Amount (₹), and an optional description.
* **Interactive Dashboard**:
  * View your **Total Expenses** at a glance.
  * Visualize your spending by category using dynamic **Bar Charts**.
  * Track your daily spending trends over time with **Line Charts**.
* **Manage Records**: 
  * View a complete, sortable history of all your logged expenses.
  * Easily select and delete incorrect or outdated records by their ID.

## 🛠️ Tech Stack

* **Frontend & Web Framework**: [Streamlit](https://streamlit.io/)
* **Data Manipulation**: [Pandas](https://pandas.pydata.org/)
* **Database**: SQLite3 (Built-in Python library)

## 📁 Project Structure

```plaintext
├── app.py           # Main Streamlit application file containing the UI and logic
├── database.py      # Database helper functions for SQLite operations
├── care_pay.db      # SQLite database file (auto-generated upon running)
└── README.md        # Project documentation
