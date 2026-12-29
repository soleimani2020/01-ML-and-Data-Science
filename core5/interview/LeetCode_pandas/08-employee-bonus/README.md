# Employee Bonus

**LeetCode 577** · [Read the full problem](https://leetcode.com/problems/employee-bonus/) · **Key idea:** Left join and two conditions

Show the name and bonus of every employee with a bonus below 1000. Employees without a bonus count too.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@9a5e4910e1e61fbff06e1872e90bd7bbc44c2c48/leetcode/08-employee-bonus.mp4) (about 2 minutes)

## Steps

1. `merge` with `how="left"` keeps every employee, even without a bonus.
2. `loc` keeps the rows where the bonus is below 1000 or empty. `|` means "or", and each condition needs its own brackets.
3. Two brackets select `name` and `bonus`.

## Solution in pandas

```python
def employee_bonus(employee, bonus):
    results = employee.merge(bonus, on="empId", how="left")
    results = results.loc[(results["bonus"] < 1000) | (results["bonus"].isna())]
    results = results[["name", "bonus"]]
    return results
```

## Solution in SQL

```sql
SELECT e.name, b.bonus
FROM Employee e
LEFT JOIN Bonus b ON e.empId = b.empId
WHERE b.bonus < 1000 OR b.bonus IS NULL;
```

**Remember:** `NaN < 1000` is `False`, so you need `isna()` to keep employees without a bonus.
