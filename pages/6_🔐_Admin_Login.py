import streamlit as st

st.title("🔐 Admin Login")

# Simple session system
if "logged" not in st.session_state:
    st.session_state.logged = False

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    if username == "admin" and password == "1234":
        st.session_state.logged = True
        st.success("Login successful!")
    else:
        st.error("Invalid credentials")

if st.session_state.logged:
    st.success("Welcome Admin!")
    st.write("You now have access to all pages.")