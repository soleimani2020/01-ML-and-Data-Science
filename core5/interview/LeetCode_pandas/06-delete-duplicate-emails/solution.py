"""LeetCode 196: Delete Duplicate Emails"""
import pandas as pd


def delete_duplicate_emails(person: pd.DataFrame) -> None:
    person.sort_values(by="id", ascending=True, inplace=True)
    person.drop_duplicates(subset="email", keep="first", inplace=True)


if __name__ == "__main__":
    person = pd.DataFrame({
        "id": [3, 1, 2],
        "email": ["john@example.com", "john@example.com", "bob@example.com"],
    })
    delete_duplicate_emails(person)
    print(person)
