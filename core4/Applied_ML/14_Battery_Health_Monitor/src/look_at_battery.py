from collections import Counter

from scipy.io import loadmat

# Open one battery
battery = loadmat("data/B0005.mat", simplify_cells=True)["B0005"]
cycles = battery["cycle"]

# How many cycles of each type?
print("All cycles:", len(cycles))
print(Counter(cycle["type"] for cycle in cycles))

# What is measured in the first charging cycle?
charge = [c for c in cycles if c["type"] == "charge"]
print("\nFirst charging cycle:")
for name, values in charge[0]["data"].items():
    print(" ", name, len(values), "values")

# Capacity of the first and the last discharge
discharge = [c for c in cycles if c["type"] == "discharge"]
print("\nFirst capacity:", round(discharge[0]["data"]["Capacity"], 2), "Ah")
print("Last capacity:", round(discharge[-1]["data"]["Capacity"], 2), "Ah")
