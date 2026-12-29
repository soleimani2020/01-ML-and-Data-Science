# Rank Scores

**LeetCode 178** · [Read the full problem](https://leetcode.com/problems/rank-scores/) · **Key idea:** Dense ranking

Rank the scores from high to low. Equal scores share a rank, and there are no gaps between ranks.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](video.mp4) (about 2 minutes)

## Steps

1. `sort_values` puts the highest score first.
2. `rank(method="dense")` gives equal scores the same rank, without gaps.
3. Two brackets select `score` and `rank`.

## Solution in pandas

```python
def order_scores(scores):
    scores = scores.sort_values(by="score", ascending=False)
    scores["rank"] = scores["score"].rank(method="dense", ascending=False).astype(int)
    return scores[["score", "rank"]]
```

## Solution in SQL

```sql
SELECT score, DENSE_RANK() OVER (ORDER BY score DESC) AS `rank`
FROM Scores
ORDER BY score DESC;
```

**Remember:** `dense` gives 1, 1, 2. `min` gives 1, 1, 3. `first` gives 1, 2, 3.
