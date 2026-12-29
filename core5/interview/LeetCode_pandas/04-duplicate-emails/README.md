# Duplicate Emails

**LeetCode 182** · [Read the full problem](https://leetcode.com/problems/duplicate-emails/) · **Key idea:** Group and count

Find every email address that appears more than once.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@21a65b03acee1a092cab546f41dc563d40c83ee1/core5/interview/LeetCode_pandas/04-duplicate-emails/video.mp4) (about 2 minutes)

## Steps

1. `groupby` and `size` count the rows for each email.
2. `loc` keeps the emails with a count above 1.
3. `rename` gives the column the requested name.

## Solution in pandas

```python
def duplicate_emails(person):
    results = person.groupby("email").size().reset_index(name="count")
    results = results.loc[results["count"] > 1]
    return results[["email"]].rename(columns={"email": "Email"})
```

## Solution in SQL

```sql
SELECT email AS Email
FROM Person
GROUP BY email
HAVING COUNT(*) > 1;
```

**Remember:** In SQL, `HAVING` filters after grouping, `WHERE` filters before.
