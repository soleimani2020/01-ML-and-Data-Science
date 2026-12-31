import matplotlib.pyplot as plt
import pandas as pd
from scipy.io import loadmat

BATTERIES = ["B0005", "B0006", "B0007", "B0018"]
RATED_CAPACITY = 2.0  # Ah, when the battery is new

# Collect the capacity of every discharge cycle
rows = []
for name in BATTERIES:
    cycles = loadmat(f"data/{name}.mat", simplify_cells=True)[name]["cycle"]
    discharge = [c for c in cycles if c["type"] == "discharge"]

    for number, cycle in enumerate(discharge, start=1):
        capacity = cycle["data"]["Capacity"]
        rows.append({
            "battery": name,
            "cycle": number,
            "capacity": capacity,
            "health": capacity / RATED_CAPACITY * 100,
        })

# Make one table and save it
table = pd.DataFrame(rows)
table.to_csv("data/capacity.csv", index=False)
print(table.head())
print(table.groupby("battery")["capacity"].agg(["count", "max", "min"]).round(2))

# Draw the chart
for name, group in table.groupby("battery"):
    plt.plot(group["cycle"], group["capacity"], label=name)

plt.axhline(1.4, color="red", linestyle="--", label="End of life (1.4 Ah)")
plt.xlabel("Cycle number")
plt.ylabel("Capacity (Ah)")
plt.title("Battery capacity over time")
plt.legend()
plt.savefig("figures/capacity.png", dpi=150)
plt.show()
