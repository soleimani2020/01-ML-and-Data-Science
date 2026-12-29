"""LeetCode 181: Employees Earning More Than Their Managers"""
import pandas as pd


def find_employees(employee: pd.DataFrame) -> pd.DataFrame:
    results = employee.merge(employee, left_on="managerId", right_on="id")
    results = results.loc[results["salary_x"] > results["salary_y"]]
    return results[["name_x"]].rename(columns={"name_x": "Employee"})


if __name__ == "__main__":
    employee = pd.DataFrame({
        "id": [1, 2, 3, 4],
        "name": ["Joe", "Henry", "Sam", "Max"],
        "salary": [70000, 80000, 60000, 90000],
        "managerId": [3, 4, None, None],
    })
    print(find_employees(employee))
