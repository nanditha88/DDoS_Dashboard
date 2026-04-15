import streamlit as st

st.set_page_config(page_title="DDoS Dashboard", layout="wide")

st.sidebar.title("Dashboard Navigation")
page = st.sidebar.radio("Go to", ["Attack Map", "Detection & Mitigation"])

if page == "Attack Map":
    import pages.attack_map
elif page == "Detection & Mitigation":
    import pages.attack_reports