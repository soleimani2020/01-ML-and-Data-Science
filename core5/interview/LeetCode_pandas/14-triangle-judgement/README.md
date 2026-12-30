# Triangle Judgement

**LeetCode 610** · [Read the full problem](https://leetcode.com/problems/triangle-judgement/) · **Key idea:** Three conditions and `np.where`

Each row has three side lengths. Decide for every row whether they can form a triangle.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@25d3aa7d051ab3491636d28aa287551b6895c576/leetcode/14-triangle-judgement.mp4) (about 2 minutes)

## Steps

1. Two sides together must be longer than the third side. Check this for all three pairs.
2. `&` means "and", so all three conditions must be true. Each condition needs its own brackets.
3. `np.where` writes "Yes" or "No" in a new column.

## Solution in pandas

```python
def triangle_judgement(triangle):
    condition = (
        (triangle["x"] + triangle["y"] > triangle["z"]) &
        (triangle["x"] + triangle["z"] > triangle["y"]) &
        (triangle["y"] + triangle["z"] > triangle["x"])
    )
    triangle["triangle"] = np.where(condition, "Yes", "No")
    return triangle
```

## Solution in SQL

```sql
SELECT x, y, z,
       CASE WHEN x + y > z AND x + z > y AND y + z > x
            THEN 'Yes' ELSE 'No' END AS triangle
FROM Triangle;
```

**Remember:** `np.where(condition, value if True, value if False)` is the pandas version of `CASE WHEN` in SQL.
