"""LeetCode 570: Managers with at Least 5 Direct Reports"""
import pandas as pd


def find_managers(employee: pd.DataFrame) -> pd.DataFrame:
    counts = employee.groupby("managerId").size().reset_index(name="freq")
    managers = counts.loc[counts["freq"] >= 5]
    results = employee.merge(
        right=managers, left_on="id",
        right_on="managerId", how="inner"
    )
    results = results[["name"]]
    return results


if __name__ == "__main__":
    employee = pd.DataFrame({
        "id": [101, 102, 103, 104, 105, 106, 107],
        "name": ["John", "Dan", "James", "Amy", "Anne", "Ron", "Tom"],
        "department": ["A", "A", "A", "A", "A", "B", "B"],
        "managerId": [None, 101, 101, 101, 101, 101, 102],
    })
    print(find_managers(employee))
