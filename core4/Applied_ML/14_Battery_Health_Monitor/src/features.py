import numpy as np
import pandas as pd
from scipy.io import loadmat

BATTERIES = ["B0005", "B0006", "B0007", "B0018"]
RATED_CAPACITY = 2.0  # Ah
MIN_CHARGE_TIME = 800  # seconds; a shorter charge did not start with an empty battery


def extract_features(time, voltage, current, temperature):
    """Turn one charging curve into four numbers."""
    # Phase 1 ends when the voltage reaches about 4.2 V
    full_voltage = np.flatnonzero(voltage >= 4.19)
    if len(full_voltage) == 0:
        return None
    i = full_voltage[0]

    # Phase 2: the current falls. We stop at 0.5 A
    low_current = np.flatnonzero(current[i:] <= 0.5)
    if len(low_current) == 0:
        return None
    j = i + low_current[0]

    return {
        "time_to_4_2V": time[i] - time[0],
        "time_current_falls": time[j] - time[i],
        "max_temperature": temperature[: j + 1].max(),
        "mean_temperature": temperature[: j + 1].mean(),
    }


def build_table():
    """Make one row for each charge and the discharge after it."""
    rows = []
    for name in BATTERIES:
        cycles = loadmat(f"data/{name}.mat", simplify_cells=True)[name]["cycle"]
        charge = None
        number = 0

        for cycle in cycles:
            if cycle["type"] == "charge":
                charge = cycle["data"]

            elif cycle["type"] == "discharge":
                number += 1
                if charge is None:
                    continue
                features = extract_features(
                    charge["Time"],
                    charge["Voltage_measured"],
                    charge["Current_measured"],
                    charge["Temperature_measured"],
                )
                charge = None
                if features is None:
                    continue
                health = cycle["data"]["Capacity"] / RATED_CAPACITY * 100
                rows.append({"battery": name, "cycle": number, **features, "health": health})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    table = build_table()
    print("Rows before cleaning:", len(table))

    # Remove charges that did not start with an empty battery
    table = table[table["time_to_4_2V"] > MIN_CHARGE_TIME]
    print("Rows after cleaning:", len(table))

    table.to_csv("data/features.csv", index=False)
    print(table.groupby("battery").size())
    print(table.describe().round(1).to_string())
    print("\nCorrelation with health:")
    print(table.drop(columns=["battery", "cycle"]).corr()["health"].round(2))
