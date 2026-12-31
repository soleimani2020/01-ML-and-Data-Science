import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import LeaveOneGroupOut
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["time_to_4_2V", "time_current_falls", "max_temperature", "mean_temperature"]

table = pd.read_csv("data/features.csv")
X = table[FEATURES]
y = table["health"]
groups = table["battery"]

# Each round: train on three batteries, test on the fourth
results = []
for train, test in LeaveOneGroupOut().split(X, y, groups):
    model = make_pipeline(StandardScaler(), Ridge())
    model.fit(X.iloc[train], y.iloc[train])
    prediction = model.predict(X.iloc[test])

    # Simple comparison: always guess the average health
    average = [y.iloc[train].mean()] * len(test)

    results.append({
        "test_battery": groups.iloc[test].iloc[0],
        "ridge_error": mean_absolute_error(y.iloc[test], prediction),
        "average_error": mean_absolute_error(y.iloc[test], average),
    })

results = pd.DataFrame(results)
print(results.round(2).to_string(index=False))
print("\nMean error Ridge:  ", round(results["ridge_error"].mean(), 2))
print("Mean error average:", round(results["average_error"].mean(), 2))
