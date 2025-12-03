import streamlit as st
import os
from utils.auth import signup_user, login_user
from utils.caption import extract_features, generate_caption
from datetime import datetime

st.set_page_config(page_title="Image Caption Generator", layout="centered")

# App directories
BASE_PATH = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(BASE_PATH, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Session state for login
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = None

# -------------------
# LOGIN / SIGNUP
# -------------------
st.title("🖼️ Image Captioning App")

if not st.session_state.logged_in:
    tab1, tab2 = st.tabs(["Login", "Sign Up"])

    with tab1:
        st.subheader("Login")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            user = login_user(username, password)
            if user:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.success(f"Welcome back, {username}!")
                st.rerun()
            else:
                st.error("Invalid credentials")

    with tab2:
        st.subheader("Create Account")
        new_user = st.text_input("New Username")
        new_pass = st.text_input("New Password", type="password")
        if st.button("Sign Up"):
            if signup_user(new_user, new_pass):
                st.success("Account created! Please login.")
            else:
                st.warning("Username already exists.")
else:
    st.sidebar.success(f"Logged in as {st.session_state.username}")
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = None
        st.rerun()

    # -------------------
    # IMAGE CAPTION SECTION
    # -------------------
    st.header("Generate Caption")
    uploaded_file = st.file_uploader("Upload an image...", type=["jpg", "jpeg", "png"])

    if uploaded_file:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = os.path.join(UPLOAD_DIR, f"{timestamp}_{uploaded_file.name}")
        with open(file_path, "wb") as f:
            f.write(uploaded_file.read())

        st.image(file_path, caption="Uploaded Image", use_container_width=True)
        st.write("🕐 Generating caption...")

        photo = extract_features(file_path)
        caption = generate_caption(photo)
        st.success("📝 Generated Caption:")
        st.write(f"**{caption}**")
