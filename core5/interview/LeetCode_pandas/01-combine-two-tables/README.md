# Combine Two Tables

**LeetCode 175** · [Read the full problem](https://leetcode.com/problems/combine-two-tables/) · **Key idea:** Left join

Show the name, city and state of every person. People without an address must stay in the result.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@21a65b03acee1a092cab546f41dc563d40c83ee1/core5/interview/LeetCode_pandas/01-combine-two-tables/video.mp4) (about 2 minutes)

## Steps

1. `merge` with `how="left"` keeps every person, even without an address.
2. Two brackets select the four columns and return a DataFrame.

## Solution in pandas

```python
def combine_two_tables(person, address):
    results = person.merge(address, on="personId", how="left")
    return results[["firstName", "lastName", "city", "state"]]
```

## Solution in SQL

```sql
SELECT p.firstName, p.lastName, a.city, a.state
FROM Person p
LEFT JOIN Address a ON p.personId = a.personId;
```

**Remember:** "Every person" in the question is the signal for a left join.
