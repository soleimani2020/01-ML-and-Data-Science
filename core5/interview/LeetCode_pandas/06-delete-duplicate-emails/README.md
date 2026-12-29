# Delete Duplicate Emails

**LeetCode 196** · [Read the full problem](https://leetcode.com/problems/delete-duplicate-emails/) · **Key idea:** Sort, then drop duplicates

Delete the repeated emails and keep only the row with the smallest id. The original table must be changed in place.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@fa3ce26e83a7370ecb27896ad1a67cb456a0a45e/core5/interview/LeetCode_pandas/06-delete-duplicate-emails/video.mp4) (about 2 minutes)

## Steps

1. `sort_values` puts the smallest id first.
2. `drop_duplicates` with `subset="email"` compares only the emails, and `keep="first"` keeps the first row of each one.

## Solution in pandas

```python
def delete_duplicate_emails(person):
    person.sort_values(by="id", ascending=True, inplace=True)
    person.drop_duplicates(subset="email", keep="first", inplace=True)
```

## Solution in SQL

```sql
DELETE FROM Person
WHERE id NOT IN (
    SELECT id FROM (
        SELECT MIN(id) AS id
        FROM Person
        GROUP BY email
    ) AS keep_ids
);
```

**Remember:** "Modify in place" means `inplace=True`, no `person =` in front, and no `return`.
