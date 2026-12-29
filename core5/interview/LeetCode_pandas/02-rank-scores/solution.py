"""LeetCode 178: Rank Scores"""
import pandas as pd


def order_scores(scores: pd.DataFrame) -> pd.DataFrame:
    scores = scores.sort_values(by="score", ascending=False)
    scores["rank"] = scores["score"].rank(method="dense", ascending=False).astype(int)
    return scores[["score", "rank"]]


if __name__ == "__main__":
    scores = pd.DataFrame({
        "id": [1, 2, 3, 4],
        "score": [3.65, 4.00, 3.85, 4.00],
    })
    print(order_scores(scores))
