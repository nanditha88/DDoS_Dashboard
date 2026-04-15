import streamlit as st
from utils import get_attack_data, detect_ddos, mitigate_ddos

st.title("📄 Detection & Mitigation Panel")

df = get_attack_data()

if df.empty:
    st.warning("Waiting for attack data...")
else:
    # Detection Matrix
    detected_df = detect_ddos(df)
    st.subheader("Detection Matrix")
    st.dataframe(detected_df)

    # Mitigation Matrix
    mitigation_df = mitigate_ddos(detected_df)
    st.subheader("Mitigation Matrix")
    st.bar_chart(mitigation_df.set_index("attack_type")["count"])