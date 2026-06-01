# CARE-PAY: Personal Expense Tracker

CARE-PAY is a lightweight, interactive personal expense tracking web application built with Python, Streamlit, and SQLite. It provides a simple and intuitive interface to log daily expenses, visualize spending habits, and manage financial records.

---

## Features

* Add Expenses: Easily log new expenses with details including Date, Category (Food, Transport, Utilities, Entertainment, Shopping, Other), Amount, and an optional description.
* Interactive Dashboard:
  * View your Total Expenses at a glance.
  * Visualize your spending by category using dynamic Bar Charts.
  * Track your daily spending trends over time with Line Charts.
* Manage Records: 
  * View a complete, sortable history of all your logged expenses.
  * Easily select and delete incorrect or outdated records by their ID.

## Tech Stack

* Frontend & Web Framework: Streamlit
* Data Manipulation: Pandas
* Database: SQLite3 (Built-in Python library)

## Project Structure

├── app.py           # Main Streamlit application file containing the UI and logic
├── database.py      # Database helper functions for SQLite operations
├── care_pay.db      # SQLite database file (auto-generated upon running)
└── README.md        # Project documentation

## Installation & Setup

Follow these steps to run the application locally:

1. Clone the repository (or download the source code files):
   git clone <your-repository-url>
   cd care-pay

2. Ensure you have Python installed (Python 3.7+ is recommended).

3. Install the required dependencies:
   pip install streamlit pandas

4. Run the Streamlit app:
   streamlit run app.py

5. Open in Browser: The application will automatically open in your default web browser at http://localhost:8501.

## Usage

1. Navigate to the "Add Expense" tab to start logging your transactions.
2. Switch to the "Dashboard" tab to view your spending insights and charts.
3. If you make a mistake, go to the "Manage Records" tab to view the data table and delete specific rows using the record ID.

## Author

* Balaji
