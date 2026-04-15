import streamlit as st
import pydeck as pdk
from utils import get_attack_data

st.title("🌍 Real-Time Attack Map")

# Fetch attack data
df = get_attack_data()

if not df.empty:
    attack_map = pdk.Deck(
        map_style="mapbox://styles/mapbox/light-v9",
        initial_view_state=pdk.ViewState(
            latitude=df["latitude"].mean(),
            longitude=df["longitude"].mean(),
            zoom=4
        ),
        layers=[
            pdk.Layer(
                "ScatterplotLayer",
                data=df,
                get_position=["longitude", "latitude"],
                get_color=[255, 0, 0],
                get_radius=50000,
                pickable=True,
            )
        ],
        tooltip={"text": "IP: {source_ip}\nAttack: {attack_type}"}
    )
    st.pydeck_chart(attack_map)
else:
    st.warning("Waiting for attack data...")