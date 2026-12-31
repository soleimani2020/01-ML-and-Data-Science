import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import LeaveOneGroupOut, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ALL = ["time_to_4_2V", "time_current_falls", "max_temperature", "mean_temperature"]
TIMES = ["time_to_4_2V", "time_current_falls"]

table = pd.read_csv("data/features.csv")

ridge = make_pipeline(StandardScaler(), Ridge())
forest = RandomForestRegressor(n_estimators=300, min_samples_leaf=5, random_state=42)

models = {
    "Ridge, 4 features": (ridge, ALL),
    "Ridge, 2 times": (ridge, TIMES),
    "Forest, 4 features": (forest, ALL),
    "Forest, 2 times": (forest, TIMES),
}

# Test every model on batteries it has never seen
errors = {}
for name, (model, columns) in models.items():
    table[name] = cross_val_predict(
        model, table[columns], table["health"],
        groups=table["battery"], cv=LeaveOneGroupOut(),
    )
    errors[name] = {
        battery: mean_absolute_error(group["health"], group[name])
        for battery, group in table.groupby("battery")
    }

errors = pd.DataFrame(errors).T
errors["mean"] = errors.mean(axis=1)
print("Mean error in percentage points:")
print(errors.round(2).to_string())

# Is the prediction usually too high (+) or too low (-)?
difference = table["Ridge, 2 times"] - table["health"]
print("\nRidge, prediction minus true health:")
print(difference.groupby(table["battery"]).mean().round(2).to_string())

# Do the batteries look alike at the same health (75 to 85 %)?
same_health = table[table["health"].between(75, 85)]
print("\nAverage features at 75 to 85 % health:")
print(same_health.groupby("battery")[ALL].mean().round(1).to_string())

# Chart: true and predicted health
figure, axes = plt.subplots(2, 2, figsize=(10, 7), sharey=True)
for axis, (battery, group) in zip(axes.flat, table.groupby("battery")):
    axis.plot(group["cycle"], group["health"], label="True health", color="black")
    axis.plot(group["cycle"], group["Ridge, 2 times"], label="Ridge")
    axis.plot(group["cycle"], group["Forest, 2 times"], label="Forest")
    axis.set_title(battery)
    axis.set_xlabel("Cycle number")
    axis.set_ylabel("Health (%)")
axes[0, 0].legend()
plt.tight_layout()
plt.savefig("figures/model_comparison.png", dpi=150)
plt.show()
