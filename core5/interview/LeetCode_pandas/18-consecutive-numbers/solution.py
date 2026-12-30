"""LeetCode 180: Consecutive Numbers"""
import pandas as pd


def consecutive_numbers(logs: pd.DataFrame) -> pd.DataFrame:
    condition1 = logs["num"] == logs["num"].shift(1)
    condition2 = logs["num"] == logs["num"].shift(2)
    condition = condition1 & condition2
    results = logs.loc[condition]
    results = results[["num"]].drop_duplicates()
    results = results.rename(columns={"num": "ConsecutiveNums"})
    return results


if __name__ == "__main__":
    logs = pd.DataFrame({"id": [1, 2, 3, 4, 5, 6, 7], "num": [1, 1, 1, 1, 2, 1, 2]})
    print(consecutive_numbers(logs))
