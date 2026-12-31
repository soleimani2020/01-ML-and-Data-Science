from pathlib import Path

import joblib
import pandas as pd
from scipy.io import loadmat
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# The two times gave the best results in compare_models.py
FEATURES = ["time_to_4_2V", "time_current_falls"]

# Train on all four batteries and save the model
table = pd.read_csv("data/features.csv")
model = make_pipeline(StandardScaler(), Ridge())
model.fit(table[FEATURES], table["health"])

Path("models").mkdir(exist_ok=True)
joblib.dump({"model": model, "features": FEATURES}, "models/model.joblib")
print("Saved: models/model.joblib")

# Save two charging curves as example files for the app
Path("examples").mkdir(exist_ok=True)
cycles = loadmat("data/B0005.mat", simplify_cells=True)["B0005"]["cycle"]
charge = [c["data"] for c in cycles if c["type"] == "charge"]

for name, number in [("new_battery", 10), ("old_battery", 160)]:
    data = charge[number]
    example = pd.DataFrame({
        "time": data["Time"],
        "voltage": data["Voltage_measured"],
        "current": data["Current_measured"],
        "temperature": data["Temperature_measured"],
    })
    example.to_csv(f"examples/{name}.csv", index=False)
    print(f"Saved: examples/{name}.csv")
