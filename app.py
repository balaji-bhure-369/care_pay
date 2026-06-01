"""
CARE-PAY: Personal Expense Tracker
Author: Balaji
"""

import streamlit as st
import pandas as pd
import database as db

# Initialize the database on startup
db.init_db()

# Configure the Streamlit page
st.set_page_config(page_title="CARE-PAY", page_icon="💸", layout="centered")

st.title("💸 CARE-PAY")
st.subheader("Your Personal Expense Tracker")

# Create tabs for navigation
tab1, tab2, tab3 = st.tabs(["Add Expense", "Dashboard", "Manage Records"])

# --- TAB 1: ADD EXPENSE ---
with tab1:
    st.write("### Log a New Expense")
    with st.form("expense_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            date = st.date_input("Date")
            category = st.selectbox("Category", ["Food", "Transport", "Utilities", "Entertainment", "Shopping", "Other"])
        
        with col2:
            amount = st.number_input("Amount (₹)", min_value=0.01, format="%f")
            description = st.text_input("Description (Optional)")
            
        submitted = st.form_submit_button("Save Expense")
        
        if submitted:
            # Convert date to string for SQLite storage
            db.add_expense(str(date), amount, category, description)
            st.success("Expense added successfully!")

# --- TAB 2: DASHBOARD ---
with tab2:
    st.write("### Spending Overview")
    df = db.get_all_expenses()
    
    if df.empty:
        st.info("No expenses logged yet. Add some data to see your dashboard!")
    else:
        # Top-level metrics
        total_spent = df['amount'].sum()
        st.metric(label="Total Expenses", value=f"₹{total_spent:,.2f}")
        
        st.markdown("---")
        
        # Spending by Category (Bar Chart)
        st.write("**Spending by Category**")
        category_group = df.groupby('category')['amount'].sum().reset_index()
        st.bar_chart(category_group.set_index('category'))
        
        # Daily Spending Trend (Line Chart)
        st.write("**Daily Spending Trend**")
        daily_group = df.groupby('date')['amount'].sum().reset_index()
        st.line_chart(daily_group.set_index('date'))

# --- TAB 3: MANAGE RECORDS ---
with tab3:
    st.write("### Expense History")
    df = db.get_all_expenses()
    
    if df.empty:
        st.info("No records to manage.")
    else:
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        st.markdown("---")
        st.write("### Delete a Record")
        record_to_delete = st.selectbox("Select Record ID to delete", df['id'].tolist())
        
        if st.button("Delete Record", type="primary"):
            db.delete_expense(record_to_delete)
            st.success(f"Record {record_to_delete} deleted!")
            st.rerun() # Refresh the app to update the tables