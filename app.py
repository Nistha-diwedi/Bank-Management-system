import streamlit as st
from Main import Bank

bank = Bank()
st.title("🏦 Mini Banking System")

menu = st.sidebar.selectbox("Menu", [
    "Create Account", "Deposit", "Withdraw", "Show Details", "Update Details", "Delete Account"
])


if menu == "Create Account":
    st.header("Create Account")
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1)
    email = st.text_input("Email")
    pin = st.number_input("PIN (4 digits)", min_value=1000, max_value=9999)

    if st.button("Create"):
        ok, result = bank.create_account(name, age, email, pin)
        if ok:
            st.success("Account Created!")
            st.json(result)
        else:
            st.error(result)


if menu == "Deposit":
    st.header("Deposit")
    acc = st.text_input("Account No")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)
    amt = st.number_input("Amount", min_value=1, max_value=10000)

    if st.button("Deposit"):
        ok, msg = bank.deposit(acc, pin, amt)
        st.success(msg) if ok else st.error(msg)


if menu == "Withdraw":
    st.header("Withdraw")
    acc = st.text_input("Account No")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)
    amt = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        ok, msg = bank.withdraw(acc, pin, amt)
        st.success(msg) if ok else st.error(msg)


if menu == "Show Details":
    st.header("Show Details")
    acc = st.text_input("Account No")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)

    if st.button("Show"):
        user = bank.find_user(acc, pin)
        if user: st.json(user)
        else: st.error("User not found")


if menu == "Update Details":
    st.header("Update Details")
    acc = st.text_input("Account No")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)
    name = st.text_input("New Name (optional)")
    email = st.text_input("New Email (optional)")
    newpin = st.text_input("New PIN (optional)")

    if st.button("Update"):
        newpin = int(newpin) if newpin else None
        ok, msg = bank.update_details(acc, pin, name, email, newpin)
        st.success(msg) if ok else st.error(msg)


if menu == "Delete Account":
    st.header("Delete Account")
    acc = st.text_input("Account No")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)

    if st.button("Delete Account"):
        ok, msg = bank.delete(acc, pin)
        st.success(msg) if ok else st.error(msg)
