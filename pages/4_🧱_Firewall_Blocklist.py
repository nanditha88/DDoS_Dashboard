import streamlit as st
from db import add_to_blocklist, get_blocklist

st.title("🧱 Firewall Blocklist")

ip = st.text_input("Enter IP to block")
reason = st.text_input("Reason", "DDoS Attack")

if st.button("Block IP"):
    add_to_blocklist(ip, reason)
    st.success(f"IP {ip} blocked successfully!")

st.subheader("Blocked IP List")
st.dataframe(get_blocklist())