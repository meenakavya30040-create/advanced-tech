import streamlit as st

# -------------------------------
# EchoVerse App
# -------------------------------
st.set_page_config(page_title="EchoVerse", page_icon="🎧", layout="centered")

# --- Hardcoded credentials ---
USERNAME = "admin"
PASSWORD = "password123"

# --- Initialize session state ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""

# --- Login Page ---
def show_login():
    st.title("🎧 EchoVerse – AI-Powered Audiobook Creation Tool")
    st.subheader("Login to Continue")

    # Get user input
    username_input = st.text_input("Username")
    password_input = st.text_input("Password", type="password")

    # Login button
    if st.button("Login"):
        if username_input == USERNAME and password_input == PASSWORD:
            st.session_state.logged_in = True
            st.session_state.username = username_input
        else:
            st.error("❌ Invalid username or password. Please try again.")

# --- TTS Page ---
def show_tts():
    st.title("🎧 EchoVerse – AI-Powered Audiobook Creation Tool")
    st.subheader(f"Welcome, {st.session_state.username}!")

    # Text input
    text_input = st.text_area("Enter text to transform...", max_chars=1000)

    # Voice selection
    voices = ["Voice 1", "Voice 2", "Voice 3"]
    voice_choice = st.selectbox("Select Voice", voices)

    # Speed slider
    speed = st.slider("Speed", min_value=0.5, max_value=2.0, value=1.0, step=0.1)

    # Transform button
    if st.button("🎤 Transform to Audio"):
        if text_input.strip() == "":
            st.warning("⚠️ Please enter some text first!")
        else:
            st.success(f"✅ Transforming text into audio with {voice_choice} at speed {speed}x!")

    # Logout button
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""

# --- Main logic ---
if st.session_state.logged_in:
    show_tts()
else:
    show_login()
