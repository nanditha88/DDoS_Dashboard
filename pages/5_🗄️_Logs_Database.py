import streamlit as st
from db import get_logs

st.title("🗄️ Traffic Logs Database")

logs = get_logs()

if logs.empty:
    st.warning("No logs recorded yet.")
else:
    st.dataframe(logs)