import streamlit as st
import joblib
import pandas as pd
import asyncio
import websockets
import json

st.set_page_config(page_title="DDoS Detection Dashboard", layout="wide")
st.title("🚨 Real-Time DDoS Detection Dashboard")

# Load model
model = joblib.load("ddos_model.pkl")

# Session state
if "latest_prediction" not in st.session_state:
    st.session_state.latest_prediction = "Waiting..."

output_box = st.empty()

async def listen():
    uri = "ws://localhost:8765"

    async with websockets.connect(uri) as ws:
        while True:
            message = await ws.recv()
            data = json.loads(message)

            # 🔥 FIX → MODEL FEATURE MATCH
            df = pd.DataFrame([{
                "src_ip": data.get("src_ip", 0),
                "dst_ip": data.get("dst_ip", 0),
                "src_port": data.get("src_port", 0),
                "dst_port": data.get("dst_port", 0),
                "protocol": data.get("protocol", 0),
                "duration": data.get("duration", 0),
                "packet_size": data.get("packet_size", 0),
                "flag": data.get("flag", 0)
            }])

            pred = model.predict(df)[0]

            st.session_state.latest_prediction = "🚨 ATTACK" if pred == 1 else "✅ NORMAL"
            st.rerun()

asyncio.run(listen())

# Display
output_box.markdown(
    f"""
    <h2 style='color: {"red" if st.session_state.latest_prediction=="🚨 ATTACK" else "green"}'>
        {st.session_state.latest_prediction}
    </h2>
    """,
    unsafe_allow_html=True
)