import pandas as pd
import numpy as np

# Simulate some attack data
def get_attack_data():
    # Simulated data for demonstration
    num_attacks = np.random.randint(5, 15)
    df = pd.DataFrame({
        "source_ip": [f"192.168.1.{i}" for i in range(num_attacks)],
        "dest_ip": ["10.0.0.1"]*num_attacks,
        "latitude": np.random.uniform(20.0, 30.0, num_attacks),
        "longitude": np.random.uniform(75.0, 85.0, num_attacks),
        "attack_type": np.random.choice(["DDoS", "SQLi", "XSS"], num_attacks)
    })
    return df

# Detect attacks
def detect_ddos(df):
    df["detected"] = True  # mark all as detected
    return df

# Summarize mitigation
def mitigate_ddos(df):
    mitigation_summary = df.groupby("attack_type").size().reset_index(name="count")
    return mitigation_summary