# Game Play Analysis I

**LeetCode 511** · [Read the full problem](https://leetcode.com/problems/game-play-analysis-i/) · **Key idea:** Group and take the minimum

Find the date of the first login for each player.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@193cba5ec7f8c665217df4300298df2f25dc9618/leetcode/07-game-play-analysis-1.mp4) (about 2 minutes)

## Steps

1. `groupby` makes one group per player.
2. `min` takes the smallest date in each group, which is the first login.
3. `reset_index` makes a normal table again and names the new column.

## Solution in pandas

```python
def game_analysis(activity):
    results = activity.groupby("player_id")["event_date"].min()
    return results.reset_index(name="first_login")
```

## A second way with transform

```python
def game_analysis_transform(activity):
    results = activity.copy()
    results["first_login"] = results.groupby("player_id")["event_date"].transform("min")
    results = results.drop_duplicates(subset="player_id", keep="first")
    return results[["player_id", "first_login"]]
```

`transform` keeps all rows, so the extra rows must be deleted afterwards.

## Solution in SQL

```sql
SELECT player_id, MIN(event_date) AS first_login
FROM Activity
GROUP BY player_id;
```

**Remember:** `min()` gives one row per group. `transform("min")` keeps all rows.
