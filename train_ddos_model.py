import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib

# Synthetic dataset generator
def generate_data(n=5000):
    data = {
        "src_ip": np.random.randint(1, 255, n),
        "dst_ip": np.random.randint(1, 255, n),
        "protocol": np.random.randint(1, 4, n),
        "packet_size": np.random.randint(40, 1500, n),
        "flag": np.random.randint(0, 6, n),
        "duration": np.random.uniform(0.001, 2.0, n),
        "src_port": np.random.randint(1024, 65535, n),
        "dst_port": np.random.randint(1024, 65535, n),
    }

    df = pd.DataFrame(data)

    # LABEL (0 = normal, 1 = attack)
    df["label"] = (
        (df["packet_size"] > 1200) |
        (df["protocol"] == 1) |   # ICMP-like
        (df["flag"] > 4) |
        (df["src_ip"] == df["dst_ip"])
    ).astype(int)

    return df

# Generate dataset
df = generate_data(8000)

# Train model
X = df.drop("label", axis=1)
y = df["label"]

model = RandomForestClassifier(n_estimators=200)
model.fit(X, y)

# Save model
joblib.dump(model, "ddos_model.pkl")

print("✅ NEW ddos_model.pkl created successfully!")