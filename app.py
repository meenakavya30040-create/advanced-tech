import streamlit as st

# -------------------------------
# EchoVerse Login Page
# -------------------------------
st.set_page_config(page_title="EchoVerse Login", page_icon="🎧", layout="centered")

st.title("🎧 EchoVerse – AI-Powered Audiobook Creation Tool")
<link rel="stylesheet" href="frontend.py"
st.subheader("Login to Continue")

# --- Hardcoded credentials (later can connect to DB) ---
USERNAME = "admin"
PASSWORD = "password123"

# --- Login form ---
with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    login_btn = st.form_submit_button("Login")

# --- Validation ---
if login_btn:
    if username == USERNAME and password == PASSWORD:
        st.success("✅ Login successful! Welcome to EchoVerse.")
        st.write("You can now start creating AI-powered audiobooks 🎧📚")
    else:
        st.error("❌ Invalid username or password. Please try again.")
