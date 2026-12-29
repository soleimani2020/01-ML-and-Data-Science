"""LeetCode 183: Customers Who Never Order"""
import pandas as pd


def find_customers(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    results = customers.merge(orders, left_on="id", right_on="customerId", how="left")
    results = results.loc[results["customerId"].isna()]
    return results[["name"]].rename(columns={"name": "Customers"})


if __name__ == "__main__":
    customers = pd.DataFrame({
        "id": [1, 2, 3, 4],
        "name": ["Joe", "Henry", "Sam", "Max"],
    })
    orders = pd.DataFrame({
        "id": [1, 2],
        "customerId": [3, 1],
    })
    print(find_customers(customers, orders))
