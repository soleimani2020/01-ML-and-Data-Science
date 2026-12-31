import matplotlib.pyplot as plt
import pandas as pd

# Compare the charging curves of the same battery, new and old
for name, color in [("new_battery", "green"), ("old_battery", "red")]:
    curve = pd.read_csv(f"examples/{name}.csv")
    plt.plot(curve["time"] / 60, curve["voltage"], color=color, label=name.replace("_", " "))

plt.axhline(4.2, color="grey", linestyle="--", linewidth=1)
plt.xlabel("Time (minutes)")
plt.ylabel("Voltage (V)")
plt.title("An old battery reaches 4.2 V much earlier")
plt.legend()
plt.savefig("figures/charging_curves.png", dpi=150)
plt.show()
