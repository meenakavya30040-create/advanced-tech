import streamlit as st
import streamlit.components.v1 as components

# Page configuration
st.set_page_config(page_title="EchoVerse – Goodbye", page_icon="🎧", layout="centered")

# CSS styling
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
h1 {
    font-size: 48px;
    margin-bottom: 10px;
}
p {
    font-size: 18px;
    margin-bottom: 30px;
}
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

# Page content
st.markdown("<div class='exit-container'>", unsafe_allow_html=True)
st.markdown("<h1>Goodbye from EchoVerse 🎧</h1>", unsafe_allow_html=True)
st.markdown("<p>Thanks for using EchoVerse – your AI audiobook companion.<br>You can exit the tool or go back to continue creating your audiobook.</p>", unsafe_allow_html=True)

# Buttons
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
