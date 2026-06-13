import streamlit as st

# PAGE CONFIG
st.set_page_config(page_title="VOX TACTIC", layout="wide")

# CONFIRM IMAGE LOAD
import os

logo_path = "assets/vox_tactic_logo.png"

st.title("VOX TACTIC")

# CHECK IF IMAGE EXISTS
if os.path.exists(logo_path):
    st.success("✅ Logo loaded successfully!")
    st.image(logo_path, width=150)
else:
    st.error("❌ Logo not found. Check file path!")

# SIDEBAR MENU
st.sidebar.title("VOX TACTIC")

menu = st.sidebar.radio(
    "Navigate",
    ["Home", "Women Empowerment", "Mental Wellness", "Community", "About Vox Tactic"]
)

st.write("You selected:", menu)