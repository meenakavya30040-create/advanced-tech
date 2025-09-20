import streamlit as st
import streamlit.components.v1 as components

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
if "exit_page" not in st.session_state:
    st.session_state.exit_page = False

# --- Login Page ---
def show_login():
    st.title("🎧 EchoVerse – AI-Powered Audiobook Creation Tool")
    st.subheader("Login to Continue")

    # User input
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

    text_input = st.text_area("Enter text to transform...", max_chars=1000)
    voices = ["Voice 1", "Voice 2", "Voice 3"]
    voice_choice = st.selectbox("Select Voice", voices)
    speed = st.slider("Speed", min_value=0.5, max_value=2.0, value=1.0, step=0.1)

    if st.button("🎤 Transform to Audio"):
        if text_input.strip() == "":
            st.warning("⚠️ Please enter some text first!")
        else:
            st.success(f"✅ Transforming text into audio with {voice_choice} at speed {speed}x!")

    # Redirect to exit page
    if st.button("Logout / Exit"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.session_state.exit_page = True

# --- Exit Page ---
def show_exit():
    st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #6a11cb 0%, #2575fc 100%);
        color: white;
        font-family: 'Segoe UI', sans-serif;
        text-align: center;
    }
    .exit-container {
        background: rgba(0,0,0,0.3);
        border-radius: 20px;
        padding: 50px;
        margin-top: 50px;
    }
    h1 { font-size: 48px; margin-bottom: 10px; }
    p { font-size: 18px; margin-bottom: 30px; }
    .btn {
        display:inline-block;
        padding: 12px 25px;
        margin: 5px;
        border-radius: 12px;
        background: linear-gradient(90deg, #ff416c, #ff4b2b);
        color: white;
        text-decoration: none;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("<div class='exit-container'>", unsafe_allow_html=True)
    st.markdown("<h1>Goodbye from EchoVerse 🎧</h1>", unsafe_allow_html=True)
    st.markdown("<p>Thanks for using EchoVerse – your AI audiobook companion.<br>You can exit the tool or go back to continue creating your audiobook.</p>", unsafe_allow_html=True)

    exit_js = """
    <script>
    try { window.open('','_self'); window.close(); } 
    catch(e) { alert('Please close this tab manually'); }
    </script>
    """
    if st.button("Exit EchoVerse"):
        components.html(exit_js)

    st.markdown("<a href='/' class='btn'>Back to Editor</a>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# --- Main logic ---
if st.session_state.exit_page:
    show_exit()
elif st.session_state.logged_in:
    show_tts()
else:
    show_login()
