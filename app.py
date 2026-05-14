import streamlit as st
from transactions_data import transactions

# -----------------------------------
# PAGE TITLE
# -----------------------------------

st.title("💰 Personal Expense Tracker")

# -----------------------------------
# SIDEBAR MENU
# -----------------------------------

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Home",
        "Add Transaction",
        "View Transactions",
        "Summary",
        "Delete Transaction"
    ]
)

# -----------------------------------
# HOME PAGE
# -----------------------------------

if menu == "Home":

    st.header("💰 Welcome")

    st.write(
        """
        Take control of your finances with a simple and organized expense
        tracking experience designed to help you manage your daily transactions
        effortlessly.

        Monitor your spending habits, keep track of your income, and gain better
        visibility into your financial activities through an interactive and
        user-friendly interface.

        Whether it’s food, travel, shopping, bills, or savings, this platform
        helps you stay financially organized and aware of where your money goes.

        📊 Track Smartly  
        💵 Manage Efficiently  
        📈 Understand Your Spending Better
        """
    )

    st.info("✨ A smarter way to organize your financial activities.")

# -----------------------------------
# ADD TRANSACTION
# -----------------------------------

elif menu == "Add Transaction":

    st.header("Add Transaction")

    # Transaction Type
    transaction_type = st.selectbox(
        "Transaction Type",
        ["Income", "Expense"]
    )

    # Category
    if transaction_type == "Income":

        category = st.text_input(
            "Income Source"
        )

    else:

        category = st.selectbox(
            "Expense Category",
            [
                "Food",
                "Travel",
                "Shopping",
                "Bills",
                "Education",
                "Medical",
                "Others"
            ]
        )

    # Amount
    amount = st.number_input(
        "Amount",
        min_value=0.0,
        format="%.2f"
    )

    # Date
    date = st.date_input("Date")

    # Description
    description = st.text_area(
        "Description"
    )

    # Add Button
    if st.button("Add Transaction"):

        # Validation
        if amount <= 0:

            st.warning(
                "Please Enter Valid Amount"
            )

        elif category == "":

            st.warning(
                "Please Enter Category"
            )

        else:

            # Create Dictionary
            transaction = {

                "id": len(transactions) + 1,

                "type": transaction_type,

                "category": category,

                "amount": amount,

                "date": str(date),

                "description": description
            }

            # Add Transaction
            transactions.append(transaction)

            # Save into Python File
            with open(
                "transactions_data.py",
                "w"
            ) as file:

                file.write(
                    f"transactions = {transactions}"
                )

            st.success(
                "Transaction Added Successfully"
            )

# -----------------------------------
# VIEW TRANSACTIONS
# -----------------------------------

elif menu == "View Transactions":

    st.header("Transaction History")

    if len(transactions) == 0:

        st.warning("No Transactions Found")

    else:

        table_data = []

        for transaction in transactions:

            table_data.append({

                "Transaction ID": transaction["id"],

                "Transaction Type": transaction["type"],

                "Category / Source": transaction["category"],

                "Amount (₹)": transaction["amount"],

                "Transaction Date": transaction["date"],

                "Description": transaction["description"]
            })

        st.dataframe(
            table_data,
            width="stretch"
        )

# -----------------------------------
# SUMMARY PAGE
# -----------------------------------

elif menu == "Summary":

    st.header("Expense Summary")

    total_income = 0
    total_expense = 0

    category_expense = {}

    # Loop Through Transactions
    for transaction in transactions:

        if transaction["type"] == "Income":

            total_income += transaction["amount"]

        else:

            total_expense += transaction["amount"]

            category = transaction["category"]

            if category in category_expense:

                category_expense[category] += transaction["amount"]

            else:

                category_expense[category] = transaction["amount"]

    # Balance
    balance = total_income - total_expense

    # Summary Cards
    st.subheader("Overall Summary")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Total Income",
            f"₹{total_income}"
        )

    with col2:

        st.metric(
            "Total Expense",
            f"₹{total_expense}"
        )

    with col3:

        st.metric(
            "Balance",
            f"₹{balance}"
        )

    # Category Wise Summary
    st.subheader("Category Wise Expenses")

    if len(category_expense) == 0:

        st.warning(
            "No Expense Transactions Found"
        )

    else:

        for category, amount in category_expense.items():

            st.write(
                f"{category} : ₹{amount}"
            )

# -----------------------------------
# DELETE TRANSACTION
# -----------------------------------

elif menu == "Delete Transaction":

    st.header("Delete Transaction")

    if len(transactions) == 0:

        st.warning("No Transactions Found")

    else:

        transaction_ids = []

        for transaction in transactions:

            transaction_ids.append(
                transaction["id"]
            )

        selected_id = st.selectbox(
            "Select Transaction ID",
            transaction_ids
        )

        if st.button("Delete Transaction"):

            for transaction in transactions:

                if transaction["id"] == selected_id:

                    transactions.remove(transaction)

                    break

            # Save Updated Data
            with open(
                "transactions_data.py",
                "w"
            ) as file:

                file.write(
                    f"transactions = {transactions}"
                )

            st.success(
                "Transaction Deleted Successfully"
            )