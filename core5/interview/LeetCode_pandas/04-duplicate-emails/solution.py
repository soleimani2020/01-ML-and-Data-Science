"""LeetCode 182: Duplicate Emails"""
import pandas as pd


def duplicate_emails(person: pd.DataFrame) -> pd.DataFrame:
    results = person.groupby("email").size().reset_index(name="count")
    results = results.loc[results["count"] > 1]
    return results[["email"]].rename(columns={"email": "Email"})


if __name__ == "__main__":
    person = pd.DataFrame({
        "id": [1, 2, 3, 4, 5, 6],
        "email": ["a@b.com", "c@d.com", "a@b.com", "d@e.com", "c@d.com", "f@g.com"],
    })
    print(duplicate_emails(person))
