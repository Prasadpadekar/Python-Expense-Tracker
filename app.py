
import streamlit as st
import pandas as pd

from database import create_table, add_expense, get_expenses

st.set_page_config(page_title="Expense Tracker", page_icon="💰")

create_table()

st.title("💰 Personal Expense Tracker")

st.subheader("Add Expense")

name = st.text_input("Expense Name")
amount = st.number_input("Amount (₹)", min_value=0.0)

category = st.selectbox(
    "Category",
    ["Food", "Travel", "Shopping", "Bills", "Other"]
)

if st.button("Save Expense"):
    if name.strip() and amount > 0:
        add_expense(name, amount, category)
        st.success("Expense saved successfully!")
        st.rerun()
    else:
        st.warning("Enter valid details.")

st.divider()

st.subheader("Expense History")

data = get_expenses()

if data:
    df = pd.DataFrame(
        data,
        columns=["ID", "Name", "Amount", "Category"]
    )

    st.dataframe(df, use_container_width=True)

    st.metric(
        "Total Expenses",
        f"₹{df['Amount'].sum():,.2f}"
    )
else:
    st.info("No expenses added yet.")
