# Managers with at Least 5 Direct Reports

**LeetCode 570** · **Medium** · [Read the full problem](https://leetcode.com/problems/managers-with-at-least-5-direct-reports/) · **Key idea:** Group, count and merge back

Find the names of all managers who have five or more people reporting to them. Managers are in the same table as the employees.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@f9ee398b87058b804f7a355262edb025e65a1fe5/leetcode/20-managers-with-5-direct-reports.mp4) (about 2 minutes)

## Steps

1. `groupby` and `size` count the people of each manager. Employees without a manager are left out.
2. `loc` keeps the managers with a count of 5 or more.
3. `merge` finds the row of the manager. The manager's number is an `id` in the employee table.
4. Two brackets select the `name` column.

## Solution in pandas

```python
def find_managers(employee):
    counts = employee.groupby("managerId").size().reset_index(name="freq")
    managers = counts.loc[counts["freq"] >= 5]
    results = employee.merge(
        right=managers, left_on="id",
        right_on="managerId", how="inner"
    )
    results = results[["name"]]
    return results
```

## Solution in SQL

```sql
SELECT name
FROM Employee
WHERE id IN (
    SELECT managerId
    FROM Employee
    GROUP BY managerId
    HAVING COUNT(*) >= 5
);
```

**Remember:** Merge `id` with `managerId`. If you merge `managerId` with `managerId`, you get the five employees and not their manager.
