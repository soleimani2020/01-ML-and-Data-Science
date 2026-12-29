"""LeetCode 596: Classes With at Least 5 Students"""
import pandas as pd


def find_classes(courses: pd.DataFrame) -> pd.DataFrame:
    results = courses.groupby("class").size()
    results = results.reset_index(name="count")
    results = results.loc[results["count"] >= 5]
    return results[["class"]]


if __name__ == "__main__":
    courses = pd.DataFrame({
        "student": list("ABCDEFGHI"),
        "class": ["Math", "English", "Math", "Biology", "Math", "Computer", "Math", "Math", "Math"],
    })
    print(find_classes(courses))
