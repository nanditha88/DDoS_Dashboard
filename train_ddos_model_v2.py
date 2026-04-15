import numpy as np
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier

# -----------------------------
# MATCH DASHBOARD FEATURES
# -----------------------------
FEATURES = [
    "src_ip", "dst_ip", "src_port", "dst_port", "protocol",
    "duration", "packet_size", "flag"
]

def generate_sample():
    return {
        "src_ip": np.random.randint(1, 255),
        "dst_ip": np.random.randint(1, 255),
        "src_port": np.random.randint(1024, 65535),
        "dst_port": np.random.randint(1024, 65535),
        "protocol": np.random.randint(1, 4),  # 1=TCP,2=UDP,3=ICMP
        "duration": np.random.uniform(0.1, 5),
        "packet_size": np.random.randint(20, 1500),
        "flag": np.random.randint(0, 6)
    }

def generate_dataset(n=5000):
    rows = []
    for _ in range(n):
        sample = generate_sample()
        # simple rule
        attack = 1 if sample["packet_size"] > 1200 or sample["duration"] < 0.2 else 0
        sample["attack"] = attack
        rows.append(sample)
    return pd.DataFrame(rows)

df = generate_dataset()

X = df[FEATURES]
y = df["attack"]

model = RandomForestClassifier()
model.fit(X, y)

joblib.dump(model, "ddos_model.pkl")
print("✅ Model saved with correct DASHBOARD features:")
print(FEATURES)