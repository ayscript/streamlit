import streamlit as st

st.title("📱 USSD Service Simulation")

ussd_code = "*419#"

# Initialize session state
if "user_data" not in st.session_state:
    st.session_state.user_data = {}
if "step" not in st.session_state:
    st.session_state.step = "start"
if "amount" not in st.session_state:
    st.session_state.amount = 0


# Step 1: Enter USSD Code
if st.session_state.step == "start":
    enter_code = st.text_input("Dial *419# to get started:", key="dial_code")
    if st.button("Proceed"):
        if enter_code == ussd_code:
            st.session_state.step = "register"
            st.rerun()
        else:
            st.error("❌ You entered a wrong code")


# Step 2: Registration
elif st.session_state.step == "register":
    st.subheader("🔐 Registration Required")
    name = st.text_input("Enter your name")
    password = st.text_input("Set your password", type="password")
    confirm_password = st.text_input("Confirm your password", type="password")

    if st.button("Register"):
        if password != confirm_password:
            st.error("Passwords do not match ❌")
        elif name and password:
            st.session_state.user_data = {
                "name": name,
                "password": password,
                "account_balance": 5000
            }
            st.success(f"✅ Registration complete! You have been given {st.session_state.user_data['account_balance']} Naira as welcome balance.")
            st.session_state.step = "menu"
            st.rerun()


# Step 3: Main Menu
elif st.session_state.step == "menu":
    st.subheader("📋 Select a Service")
    choice = st.radio("Choose an option:", ["Check Balance", "Buy Airtime", "Exit"])

    if choice == "Check Balance":
        st.session_state.step = "check_balance"
        st.rerun()
    elif choice == "Buy Airtime":
        st.session_state.step = "buy_airtime"
        st.rerun()
    elif choice == "Exit":
        st.session_state.step = "exit"
        st.rerun()


# Step 4: Check Balance
elif st.session_state.step == "check_balance":
    st.subheader("💳 Check Balance")
    password = st.text_input("Enter your password", type="password")
    if st.button("Submit Balance Check"):
        if password == st.session_state.user_data["password"]:
            st.success(f"Your balance is {st.session_state.user_data['account_balance']} Naira")
            st.session_state.step = "menu"
            st.rerun()
        else:
            st.error("❌ Wrong password, try again")


# Step 5: Buy Airtime
elif st.session_state.step == "buy_airtime":
    st.subheader("📲 Buy Airtime")
    password = st.text_input("Enter your password", type="password")
    phone_number = st.text_input("Enter phone number")
    amount = st.number_input("Enter amount", min_value=0, step=100)

    if st.button("Buy Airtime"):
        if password != st.session_state.user_data["password"]:
            st.error("❌ Wrong password")
        elif amount == 0:
            st.error("Invalid amount entered")
        elif amount > st.session_state.user_data["account_balance"]:
            st.error("❌ Insufficient funds")
        else:
            st.session_state.user_data["account_balance"] -= amount
            st.success(f"✅ {amount} Naira airtime has been added to {phone_number}. Remaining balance: {st.session_state.user_data['account_balance']} Naira")
            st.session_state.step = "menu"
            st.rerun()


# Step 6: Exit
elif st.session_state.step == "exit":
    st.success(f"🙏 Thank you for using our service, {st.session_state.user_data['name']}!")
