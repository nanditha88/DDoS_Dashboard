import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib

# ---------------------------------------------
# 1️⃣ FEATURE SET (MUST MATCH YOUR DASHBOARD)
# ---------------------------------------------
FEATURES = [
    "packet_size",
    "duration",
    "protocol",
    "src_port",
    "dst_port",
    "flag",
    "syn_count",
    "udp_count",
    "icmp_count",
    "packet_rate"
]

# ---------------------------------------------
# 2️⃣ SYNTHETIC DATASET GENERATOR
# ---------------------------------------------
def generate_synthetic_data(n=50000):
    data = {
        "packet_size": np.random.randint(40, 1500, n),
        "duration": np.random.uniform(0.001, 2.0, n),
        "protocol": np.random.choice([0, 1, 2], n),  # TCP, UDP, ICMP
        "src_port": np.random.randint(1024, 65535, n),
        "dst_port": np.random.choice([80, 443, 22, 53, 3389], n),
        "flag": np.random.choice([0, 1], n),  # normal or suspicious
        "syn_count": np.random.randint(0, 1000, n),
        "udp_count": np.random.randint(0, 1000, n),
        "icmp_count": np.random.randint(0, 1000, n),
        "packet_rate": np.random.uniform(10, 5000, n)
    }

    df = pd.DataFrame(data)

    # -------------------------------------
    # LABELS (0 = NORMAL, 1 = ATTACK)
    # -------------------------------------
    df["label"] = (
        (df["syn_count"] > 300) |
        (df["udp_count"] > 300) |
        (df["icmp_count"] > 300) |
        (df["packet_rate"] > 2500)
    ).astype(int)

    return df

# ---------------------------------------------
# 3️⃣ TRAIN MODEL
# ---------------------------------------------
def train_model():
    print("📌 Generating synthetic dataset...")
    df = generate_synthetic_data()

    X = df[FEATURES]
    y = df["label"]

    print("📌 Training RandomForest model...")
    model = RandomForestClassifier(n_estimators=200)
    model.fit(X, y)

    print("📌 Saving model as ddos_model.pkl")
    joblib.dump(model, "ddos_model.pkl")

    print("✅ Training complete! Model is ready.")

# ---------------------------------------------
# Run Training
# ---------------------------------------------
if __name__ == "__main__":
    train_model()