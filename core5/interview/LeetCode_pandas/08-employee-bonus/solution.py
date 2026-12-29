"""LeetCode 577: Employee Bonus"""
import pandas as pd


def employee_bonus(employee: pd.DataFrame, bonus: pd.DataFrame) -> pd.DataFrame:
    results = employee.merge(bonus, on="empId", how="left")
    results = results.loc[(results["bonus"] < 1000) | (results["bonus"].isna())]
    results = results[["name", "bonus"]]
    return results


if __name__ == "__main__":
    employee = pd.DataFrame({
        "empId": [3, 1, 2, 4],
        "name": ["Brad", "John", "Dan", "Thomas"],
        "supervisor": [None, 3, 3, 3],
        "salary": [4000, 1000, 2000, 4000],
    })
    bonus = pd.DataFrame({"empId": [2, 4], "bonus": [500, 2000]})
    print(employee_bonus(employee, bonus))
