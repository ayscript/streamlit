import streamlit as st

st.title("📱 USSD Service Simulation")

ussd_code = "*419#"

# --- Initialize session state ---
if "screen" not in st.session_state:
    st.session_state.screen = "start"
if "user_data" not in st.session_state:
    st.session_state.user_data = {}
if "message" not in st.session_state:
    st.session_state.message = ""
if "phone_number" not in st.session_state:
    st.session_state.phone_number = ""
if "amount" not in st.session_state:
    st.session_state.amount = 0


# --- Function to reset to menu after any transaction ---
def go_to_menu():
    st.session_state.screen = "menu"
    st.session_state.message = ""


# --- Start Screen ---
if st.session_state.screen == "start":
    code = st.text_input("Dial *419# to get started:", key="dial_code")
    if st.button("Proceed"):
        if code == ussd_code:
            st.session_state.screen = "register"
            st.rerun()
        else:
            st.error("❌ You entered a wrong code")


# --- Registration ---
elif st.session_state.screen == "register":
    st.subheader("🔐 Registration Required")
    name = st.text_input("Enter your name", key="reg_name")
    password = st.text_input("Set your password", type="password", key="reg_pass")
    confirm = st.text_input("Confirm your password", type="password", key="reg_confirm")

    if st.button("Register"):
        if not name or not password:
            st.error("⚠️ Name and password cannot be empty")
        elif password != confirm:
            st.error("❌ Passwords do not match")
        else:
            st.session_state.user_data = {
                "name": name,
                "password": password,
                "account_balance": 5000,
            }
            st.success(
                f"✅ Welcome {name}, you have been credited with {st.session_state.user_data['account_balance']} Naira."
            )
            st.session_state.screen = "menu"
            st.rerun()


# --- Main Menu ---
elif st.session_state.screen == "menu":
    st.subheader("📋 Main Menu")
    st.write("1. Check Balance\n2. Buy Airtime\n3. Exit")

    choice = st.text_input("Enter choice (1,2,3):", key="menu_choice")
    if st.button("Submit Choice"):
        if choice == "1":
            st.session_state.screen = "check_balance"
            st.rerun()
        elif choice == "2":
            st.session_state.screen = "buy_airtime"
            st.rerun()
        elif choice == "3":
            st.session_state.screen = "exit"
            st.rerun()
        else:
            st.error("Invalid option ❌")


# --- Check Balance ---
elif st.session_state.screen == "check_balance":
    st.subheader("💳 Check Balance")
    password = st.text_input("Enter your password", type="password", key="bal_pass")
    if st.button("Check Balance"):
        if password == st.session_state.user_data["password"]:
            st.success(f"Your balance is {st.session_state.user_data['account_balance']} Naira")
            go_to_menu()
            st.rerun()
        else:
            st.error("❌ Wrong password")


# --- Buy Airtime ---
elif st.session_state.screen == "buy_airtime":
    st.subheader("📲 Buy Airtime")
    password = st.text_input("Enter your password", type="password", key="airtime_pass")
    phone = st.text_input("Enter phone number", key="airtime_phone")
    amount = st.number_input("Enter amount", min_value=0, step=100, key="airtime_amt")

    if st.button("Buy"):
        if password != st.session_state.user_data["password"]:
            st.error("❌ Wrong password")
        elif amount <= 0:
            st.error("⚠️ Enter a valid amount")
        elif amount > st.session_state.user_data["account_balance"]:
            st.error("❌ Insufficient balance")
        else:
            st.session_state.user_data["account_balance"] -= amount
            st.success(
                f"✅ {amount} Naira airtime sent to {phone}. "
                f"New balance: {st.session_state.user_data['account_balance']} Naira"
            )
            go_to_menu()
            st.rerun()


# --- Exit Screen ---
elif st.session_state.screen == "exit":
    st.success(f"🙏 Thank you for using our service, {st.session_state.user_data['name']}!")
