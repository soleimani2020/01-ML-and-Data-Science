"""LeetCode 584: Find Customer Referee"""
import pandas as pd


def find_customer_referee(customer: pd.DataFrame) -> pd.DataFrame:
    customer = customer.loc[
        (customer["referee_id"] != 2) | (customer["referee_id"].isna())
    ]
    return customer[["name"]]


if __name__ == "__main__":
    customer = pd.DataFrame({
        "id": [1, 2, 3, 4, 5, 6],
        "name": ["Will", "Jane", "Alex", "Bill", "Zack", "Mark"],
        "referee_id": [None, None, 2, None, 1, 2],
    }).astype({"referee_id": "Int64"})
    print(find_customer_referee(customer))
