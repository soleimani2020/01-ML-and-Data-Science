"""LeetCode 175: Combine Two Tables"""
import pandas as pd


def combine_two_tables(person: pd.DataFrame, address: pd.DataFrame) -> pd.DataFrame:
    results = person.merge(address, on="personId", how="left")
    return results[["firstName", "lastName", "city", "state"]]


if __name__ == "__main__":
    person = pd.DataFrame({
        "personId": [1, 2],
        "lastName": ["Wang", "Alice"],
        "firstName": ["Allen", "Bob"],
    })
    address = pd.DataFrame({
        "addressId": [1, 2],
        "personId": [2, 3],
        "city": ["New York City", "Leetcode"],
        "state": ["New York", "California"],
    })
    print(combine_two_tables(person, address))
