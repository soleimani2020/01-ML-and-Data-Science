"""LeetCode 586: Customer Placing the Largest Number of Orders"""
import pandas as pd


def largest_orders(orders: pd.DataFrame) -> pd.DataFrame:
    results = orders.groupby("customer_number").size()
    results = results.reset_index(name="count")
    max_count = results["count"].max()
    results = results.loc[results["count"] == max_count]
    return results[["customer_number"]]


if __name__ == "__main__":
    orders = pd.DataFrame({
        "order_number": [1, 2, 3, 4],
        "customer_number": [1, 2, 3, 3],
    })
    print(largest_orders(orders))
