import streamlit as st

# Base class
class ATM:
    def _init_(self, name="", balance=0):
        self.name = name
        self.balance = balance

    def check_balance(self):
        return self.balance

    def deposit(self, amount):
        if amount is None:
            return "Please enter an amount to deposit."
        if amount > 0:
            self.balance += amount
            return f"${amount} deposited successfully. New balance: ${self.balance}"
        else:
            return "Deposit amount must be positive."

    def withdraw(self, amount):
        if amount is None:
            return "Please enter an amount to withdraw."
        if amount <= 0:
            return "Withdrawal amount must be positive."
        elif amount > self.balance:
            return "Insufficient balance."
        else:
            self.balance -= amount
            return f"${amount} withdrawn successfully. Remaining balance: ${self.balance}"

# Derived class
class ATMSimulator(ATM):
    def create_account(self, name, initial_balance):
        if initial_balance is None:
            return "Please enter an initial balance."
        if initial_balance < 0:
            return "Initial balance cannot be negative."
        self.name = name
        self.balance = initial_balance
        return f"Account created for {self.name} with balance: ${self.balance}"

# Streamlit App
st.title("ATM Simulator")

# Initialize ATM
if 'atm' not in st.session_state:
    st.session_state.atm = ATMSimulator()
atm = st.session_state.atm

col1, col2 = st.columns(2)

with col1:
    st.header("Account Info / Create Account")
    user_name = st.text_input("Enter your name:", key="name")
    
    # Initial balance input with no default
    initial_balance = st.number_input(
        "Enter initial balance:", min_value=0.0, step=100.0, key="init", value=None
    )

    if st.button("Create Account"):
        if user_name.strip() == "":
            st.write("Please enter a valid name.")
        else:
            result = atm.create_account(user_name, initial_balance)
            st.write(result)

    # Show balance only when button clicked
    if atm.name and st.button("Show Balance"):
        st.write(f"Current Balance: ${atm.check_balance()}")

with col2:
    st.header("Transactions")
    if atm.name:
        # Deposit
        deposit_amount = st.number_input(
            "Deposit Amount:", min_value=0.0, step=100.0, key="dep", value=None
        )
        if st.button("Deposit"):
            result = atm.deposit(deposit_amount)
            st.write(result)

        # Withdraw
        withdraw_amount = st.number_input(
            "Withdraw Amount:", min_value=0.0, step=100.0, key="with", value=None
        )
        if st.button("Withdraw"):
            result = atm.withdraw(withdraw_amount)
            st.write(result)
    else:
        st.write("Create an account first to enable transactions.")