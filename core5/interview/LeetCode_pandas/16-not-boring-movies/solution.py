"""LeetCode 620: Not Boring Movies"""
import pandas as pd


def not_boring_movies(cinema: pd.DataFrame) -> pd.DataFrame:
    results = cinema.loc[
        (cinema["id"] % 2 == 1) &
        (cinema["description"] != "boring")
    ]
    results = results.sort_values(by="rating", ascending=False)
    return results


if __name__ == "__main__":
    cinema = pd.DataFrame({
        "id": [1, 2, 3, 4, 5],
        "movie": ["War", "Science", "Irish", "Ice song", "House card"],
        "description": ["great 3D", "fiction", "boring", "fantasy", "interesting"],
        "rating": [8.9, 8.5, 6.2, 8.6, 9.1],
    })
    print(not_boring_movies(cinema))
