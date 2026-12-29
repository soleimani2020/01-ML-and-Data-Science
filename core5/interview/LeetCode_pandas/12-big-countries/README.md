# Big Countries

**LeetCode 595** · [Read the full problem](https://leetcode.com/problems/big-countries/) · **Key idea:** Two conditions with "or"

Find all countries with an area of at least 3 million km² or a population of at least 25 million.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@5ab58c34d67da454d070c2eb47a3ddcb077885c9/leetcode/12-big-countries.mp4) (about 2 minutes)

## Steps

1. `>=` checks "at least" for the area and for the population.
2. `|` means "or", so one true condition is enough. Each condition needs its own brackets.
3. Two brackets select the columns in the order that the task wants.

## Solution in pandas

```python
def big_countries(world):
    world = world.loc[(world["area"] >= 3000000) | (world["population"] >= 25000000)]
    return world[["name", "population", "area"]]
```

## Solution in SQL

```sql
SELECT name, population, area
FROM World
WHERE area >= 3000000 OR population >= 25000000;
```

**Remember:** Use `|` for "or" and `&` for "and".
