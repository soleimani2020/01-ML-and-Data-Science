import sys

import joblib
import pandas as pd

from src.features import MIN_CHARGE_TIME, extract_features

COLUMNS = ["time", "voltage", "current", "temperature"]


def predict(curve):
    """Take one charging curve and return the health and the status."""
    missing = [c for c in COLUMNS if c not in curve.columns]
    if missing:
        raise ValueError(f"Missing columns: {', '.join(missing)}")

    features = extract_features(*[curve[c].to_numpy() for c in COLUMNS])
    if features is None or features["time_to_4_2V"] <= MIN_CHARGE_TIME:
        raise ValueError("This is not a complete charge of an empty battery.")

    saved = joblib.load("models/model.joblib")
    row = pd.DataFrame([features])[saved["features"]]
    health = float(saved["model"].predict(row)[0])

    if health >= 80:
        status = "good"
    elif health >= 70:
        status = "ageing"
    else:
        status = "replace"
    return {"health": round(health, 1), "status": status}


if __name__ == "__main__":
    curve = pd.read_csv(sys.argv[1])
    print(predict(curve))
