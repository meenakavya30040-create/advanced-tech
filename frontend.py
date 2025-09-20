import streamlit as st

st.set_page_config(page_title="EchoVerse TTS", page_icon="🎧", layout="centered")

st.title("🎧 EchoVerse – AI-Powered Audiobook Creation Tool")
st.subheader("Type or paste your message below:")

text_input = st.text_area("Enter text to transform...", max_chars=1000)

voices = ["Voice 1", "Voice 2", "Voice 3"]
voice_choice = st.selectbox("Voice", voices)

speed = st.slider("Speed", 0.5, 2.0, 1.0, 0.1)

if st.button("🎤 Transform to Audio"):
    st.success("✅ Working fine!")
