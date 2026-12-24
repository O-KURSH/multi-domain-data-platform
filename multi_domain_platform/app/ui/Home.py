import streamlit as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # -> multi_domain_platform/
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from auth import hash_password, verify_password

st.set_page_config(
    page_title="Login / Register",
    page_icon="🔑",
    layout="centered"
)

# ---------- Initialise session state ----------
if "users" not in st.session_state:
    # Demo accounts only live for this browser session.
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

st.title("🔐 Welcome")

# ---------- If already logged in ----------
if st.session_state.logged_in:
    st.success(f"Already logged in as **{st.session_state.username}**.")

    if st.button("Go to dashboard"):
        st.switch_page("pages/1_Dashboard.py")

    st.stop()  # Stop rendering login/register UI


# ---------- Tabs: Login / Register ----------
tab_login, tab_register = st.tabs(["Login", "Register"])


# ================= LOGIN TAB =================
with tab_login, st.form("login", clear_on_submit=True):
    st.subheader("Login")

    login_username = st.text_input(
        "Username",
        key="login_username"
    )

    login_password = st.text_input(
        "Password",
        type="password",
        key="login_password"
    )

    if st.form_submit_button("Log in", type="primary"):
        users = st.session_state.users
        login_username = login_username.strip()

        if login_username in users and verify_password(login_password, users[login_username]):
            st.session_state.logged_in = True
            st.session_state.username = login_username
            st.success(f"Welcome back, {login_username}! 🎉")

            # Redirect to dashboard
            st.switch_page("pages/1_Dashboard.py")
        else:
            st.error("Invalid username or password.")


# ================= REGISTER TAB =================
with tab_register, st.form("register", clear_on_submit=True):
    st.subheader("Register")

    new_username = st.text_input(
        "Choose a username",
        key="register_username"
    )

    new_password = st.text_input(
        "Choose a password",
        type="password",
        key="register_password"
    )

    confirm_password = st.text_input(
        "Confirm password",
        type="password",
        key="register_confirm"
    )

    if st.form_submit_button("Create account"):
        new_username = new_username.strip()
        if not new_username or not new_password:
            st.warning("Please fill in all fields.")
        elif len(new_password.encode("utf-8")) > 72:
            st.warning("Password exceeds the bcrypt limit of 72 bytes.")
        elif new_password != confirm_password:
            st.error("Passwords do not match.")
        elif new_username in st.session_state.users:
            st.error("Username already exists. Choose another one.")
        else:
            # Save user in memory
            st.session_state.users[new_username] = hash_password(new_password)
            st.success("Account created! You can now log in.")
            st.info("Tip: go to the Login tab and sign in.")
