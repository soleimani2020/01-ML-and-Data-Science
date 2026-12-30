# Biggest Single Number

**LeetCode 619** · [Read the full problem](https://leetcode.com/problems/biggest-single-number/) · **Key idea:** Count, keep the ones, take the maximum

A single number appears only once in the table. Find the largest single number. If there is none, return an empty value.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@d7be82d851edca562e02aaeecc2c6248b4919ed0/leetcode/15-biggest-single-number.mp4) (about 2 minutes)

## Steps

1. `value_counts` counts how often each number appears.
2. `freq == 1` keeps the single numbers.
3. `max` finds the largest one.
4. If nothing is left, return one row with `None`.

## Solution in pandas

```python
def biggest_single_number(my_numbers):
    counts = my_numbers.value_counts().reset_index(name="freq")
    singles = counts[counts["freq"] == 1]
    largest = singles["num"].max()
    results = singles[singles["num"] == largest]

    if not results.empty:
        return results[["num"]]
    return pd.DataFrame({"num": [None]})
```

## Solution in SQL

```sql
SELECT MAX(num) AS num
FROM (
    SELECT num
    FROM MyNumbers
    GROUP BY num
    HAVING COUNT(*) = 1
) AS singles;
```

**Remember:** Always check what happens when the filter leaves no rows.
