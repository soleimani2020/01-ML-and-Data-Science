"""LeetCode 619: Biggest Single Number"""
import pandas as pd


def biggest_single_number(my_numbers: pd.DataFrame) -> pd.DataFrame:
    counts = my_numbers.value_counts().reset_index(name="freq")
    singles = counts[counts["freq"] == 1]
    largest = singles["num"].max()
    results = singles[singles["num"] == largest]

    if not results.empty:
        return results[["num"]]
    return pd.DataFrame({"num": [None]})


if __name__ == "__main__":
    print(biggest_single_number(pd.DataFrame({"num": [8, 8, 3, 3, 1, 4, 5, 6]})))
    print(biggest_single_number(pd.DataFrame({"num": [8, 8, 7, 7, 3, 3, 3]})))
