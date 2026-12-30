"""LeetCode 176: Second Highest Salary"""
import pandas as pd


def second_highest_salary(employee: pd.DataFrame) -> pd.DataFrame:
    results = employee["salary"].drop_duplicates()
    results = results.sort_values(ascending=False)

    if len(results) >= 2:
        second_salary = results.iloc[1]
        return pd.DataFrame({"SecondHighestSalary": [second_salary]})
    else:
        return pd.DataFrame({"SecondHighestSalary": [None]})


if __name__ == "__main__":
    print(second_highest_salary(pd.DataFrame({"id": [1, 2, 3, 4], "salary": [100, 300, 200, 300]})))
    print(second_highest_salary(pd.DataFrame({"id": [1, 2], "salary": [100, 100]})))
