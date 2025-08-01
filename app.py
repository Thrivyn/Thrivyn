import streamlit as st
from auth import login_user, register_user, reset_password
from user_dashboard import run as user_dashboard
from task_generator import generate_tasks  # ✅ Make sure this matches the function name

st.set_page_config(page_title="Team Simulator", layout="centered")

# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.role = ""
    st.session_state.task = None  # Store AI-generated task

# If already logged in, go to dashboard
if st.session_state.logged_in:
    user_dashboard(st.session_state.username, st.session_state.task)
    st.stop()

# Login / Sign Up / Reset
choice = st.radio("Choose an option:", ("Login", "Sign Up", "Forgot Password"), key="main_choice")

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if choice == "Login":
    if st.button("Login"):
        success, role = login_user(username, password)
        if success:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.session_state.role = role
            st.session_state.task = generate_tasks(role)  # ✅ Correct function

            st.success(f"Welcome, {username}!")
            st.rerun()
        else:
            st.error("Invalid username or password.")

elif choice == "Sign Up":
    role = st.selectbox("Select your role", ["copywriter", "graphic_designer", "ethical_hacker"])
    if st.button("Sign Up"):
        ok, msg = register_user(username, password, role)
        if ok:
            st.success(msg + " You can now log in.")
        else:
            st.error(msg)

elif choice == "Forgot Password":
    new_pass = st.text_input("Enter new password", type="password", key="reset_pass")
    if st.button("Reset Password"):
        ok, msg = reset_password(username, new_pass)
        if ok:
            st.success("Password reset successful. Please log in.")
        else:
            st.error(msg)



