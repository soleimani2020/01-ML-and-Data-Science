# Consecutive Numbers

**LeetCode 180** · **Medium** · [Read the full problem](https://leetcode.com/problems/consecutive-numbers/) · **Key idea:** Compare rows with `shift`

Find all numbers that appear at least three times in a row.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@94e2e107107299d8bed49fab004412a6b812f830/leetcode/18-consecutive-numbers.mp4) (about 2 minutes)

## Steps

1. `shift(1)` shows the number one row above, and `shift(2)` the number two rows above.
2. If all three numbers are equal, the number appears three times in a row. `&` means both conditions must be true.
3. `drop_duplicates` keeps each number only once.
4. `rename` gives the column the requested name.

## Solution in pandas

```python
def consecutive_numbers(logs):
    condition1 = logs["num"] == logs["num"].shift(1)
    condition2 = logs["num"] == logs["num"].shift(2)
    condition = condition1 & condition2
    results = logs.loc[condition]
    results = results[["num"]].drop_duplicates()
    results = results.rename(columns={"num": "ConsecutiveNums"})
    return results
```

## Solution in SQL

```sql
SELECT DISTINCT num AS ConsecutiveNums
FROM (
    SELECT num,
           LAG(num, 1) OVER (ORDER BY id) AS one_above,
           LAG(num, 2) OVER (ORDER BY id) AS two_above
    FROM Logs
) AS previous
WHERE num = one_above AND num = two_above;
```

**Remember:** `shift` uses the order of the rows. If the table is not sorted by `id`, sort it first. `shift` in pandas is `LAG` in SQL.
