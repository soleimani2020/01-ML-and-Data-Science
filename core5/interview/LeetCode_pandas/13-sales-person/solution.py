"""LeetCode 607: Sales Person"""
import pandas as pd


def sales_person(
    sales_person: pd.DataFrame, company: pd.DataFrame, orders: pd.DataFrame
) -> pd.DataFrame:
    red_company = company.loc[company["name"] == "RED"]
    red_orders = orders.merge(red_company, on="com_id", how="inner")
    red_salespeople = red_orders["sales_id"].unique()
    results = sales_person.loc[~sales_person["sales_id"].isin(red_salespeople)]
    return results[["name"]]


if __name__ == "__main__":
    people = pd.DataFrame({
        "sales_id": [1, 2, 3, 4, 5],
        "name": ["John", "Amy", "Mark", "Pam", "Alex"],
    })
    company = pd.DataFrame({
        "com_id": [1, 2, 3, 4],
        "name": ["RED", "ORANGE", "YELLOW", "GREEN"],
    })
    orders = pd.DataFrame({
        "order_id": [1, 2, 3, 4, 5],
        "com_id": [3, 4, 1, 1, 1],
        "sales_id": [4, 5, 1, 4, 4],
    })
    print(sales_person(people, company, orders))
