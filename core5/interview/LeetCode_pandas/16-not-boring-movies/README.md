# Not Boring Movies

**LeetCode 620** · [Read the full problem](https://leetcode.com/problems/not-boring-movies/) · **Key idea:** Odd numbers, "not equal" and sorting

Find all movies with an odd id and a description that is not "boring". Show the best rating first.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@be75427988710fb79d3c2c599fb78f5505a41490/leetcode/16-not-boring-movies.mp4) (about 2 minutes)

## Steps

1. `id % 2 == 1` finds the odd ids. `%` gives the rest after dividing.
2. `!= "boring"` removes the boring movies. `&` means "and", and each condition needs its own brackets.
3. `sort_values` with `ascending=False` puts the best rating first.

## Solution in pandas

```python
def not_boring_movies(cinema):
    results = cinema.loc[
        (cinema["id"] % 2 == 1) &
        (cinema["description"] != "boring")
    ]
    results = results.sort_values(by="rating", ascending=False)
    return results
```

## Solution in SQL

```sql
SELECT *
FROM Cinema
WHERE id % 2 = 1 AND description != 'boring'
ORDER BY rating DESC;
```

**Remember:** `% 2 == 1` means odd, `% 2 == 0` means even.
