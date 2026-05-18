import streamlit as st
import datetime

# --- 1. SET UP THE MEMORY ---
# We use a list to store all transactions as dictionaries
if "transactions" not in st.session_state:
    st.session_state.transactions = []

# --- 2. SIDEBAR NAVIGATION ---
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to:", ["Home", "Add Transaction", "View Transactions", "Summary"])

# --- 3. HOME PAGE ---
if page == "Home":
    st.title("Personal Expense Tracker")
    st.write("Welcome to your simple expense tracking app!")
    st.write("""
    **Purpose of the application:**
    Managing daily income and expenses manually can be difficult and unorganized. 
    This application helps you record income and expenses, view transaction history, 
    and calculate your remaining balance so you know exactly where your money is going.
    """)

# --- 4. ADD TRANSACTION PAGE ---
elif page == "Add Transaction":
    st.title("Add a New Transaction")
    
    # Let the user choose between Income and Expense
    transaction_type = st.radio("Is this an Income or Expense?", ["Income", "Expense"])
    
    # Feature 1: Add Income Form
    if transaction_type == "Income":
        st.subheader("Add Income Details")
        with st.form("income_form", clear_on_submit=True):
            source = st.text_input("Income Source (e.g., Salary)")
            amount = st.number_input("Amount", min_value=0.0, step=100.0)
            date = st.date_input("Date", datetime.date.today())
            description = st.text_input("Description")
            
            submit = st.form_submit_button("Save Income")
            if submit:
                # Save the data to our memory list
                st.session_state.transactions.append({
                    "Type": "Income",
                    "Category / Source": source,
                    "Amount": amount,
                    "Date": str(date),
                    "Description": description
                })
                st.success(f"Income of ₹{amount} added successfully!")

    # Feature 2: Add Expense Form
    elif transaction_type == "Expense":
        st.subheader("Add Expense Details")
        with st.form("expense_form", clear_on_submit=True):
            # The exact categories from the project requirements
            categories = ["Food", "Travel", "Shopping", "Bills", "Education", "Medical", "Others"]
            category = st.selectbox("Expense Category", categories)
            amount = st.number_input("Amount", min_value=0.0, step=10.0)
            date = st.date_input("Date", datetime.date.today())
            description = st.text_input("Description")
            
            submit = st.form_submit_button("Save Expense")
            if submit:
                # Save the data to our memory list
                st.session_state.transactions.append({
                    "Type": "Expense",
                    "Category / Source": category,
                    "Amount": amount,
                    "Date": str(date),
                    "Description": description
                })
                st.success(f"Expense of ₹{amount} added successfully!")

# --- 5. VIEW TRANSACTIONS PAGE ---
elif page == "View Transactions":
    # Feature 3: View Transaction History
    st.title("Transaction History")
    
    if len(st.session_state.transactions) == 0:
        st.info("No transactions recorded yet. Go to 'Add Transaction' to get started!")
    else:
        # Streamlit can automatically turn a list of dictionaries into a nice table
        st.dataframe(st.session_state.transactions, use_container_width=True)

# --- 6. SUMMARY PAGE ---
elif page == "Summary":
    st.title("Financial Summary")
    
    if len(st.session_state.transactions) == 0:
        st.info("No data to summarize yet.")
    else:
        # Feature 4, 5, 6: Calculate Totals using standard Python loops
        total_income = 0.0
        total_expense = 0.0
        
        for t in st.session_state.transactions:
            if t["Type"] == "Income":
                total_income += t["Amount"]
            elif t["Type"] == "Expense":
                total_expense += t["Amount"]
                
        # Formula: Balance = Total Income - Total Expenses
        balance = total_income - total_expense
        
        # Display the results in columns
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Income", f"₹{total_income}")
        col2.metric("Total Expenses", f"₹{total_expense}")
        col3.metric("Remaining Balance", f"₹{balance}")
        
        st.divider()
        
        # Feature 7: Category-wise Expense Summary
        st.subheader("Category-wise Spending")
        
        # Create a dictionary to hold the sum for each category
        category_totals = {}
        
        for t in st.session_state.transactions:
            if t["Type"] == "Expense":
                cat = t["Category / Source"]
                # Add the amount to the specific category
                if cat in category_totals:
                    category_totals[cat] += t["Amount"]
                else:
                    category_totals[cat] = t["Amount"]
        
        if len(category_totals) == 0:
            st.write("No expenses recorded yet.")
        else:
            # Convert our dictionary into a simple list of dictionaries for the table
            summary_list = [{"Category": k, "Total Spent": v} for k, v in category_totals.items()]
            st.dataframe(summary_list, use_container_width=True)