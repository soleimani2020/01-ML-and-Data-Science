# Employees Earning More Than Their Managers

**LeetCode 181** · [Read the full problem](https://leetcode.com/problems/employees-earning-more-than-their-managers/) · **Key idea:** Self join

Find all employees who earn more than their own manager. Managers are in the same table.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@21a65b03acee1a092cab546f41dc563d40c83ee1/core5/interview/LeetCode_pandas/03-employees-earning-more-than-managers/video.mp4) (about 2 minutes)

## Steps

1. `merge` joins the table with itself. `_x` is the employee, `_y` is the manager.
2. `loc` keeps the rows where the employee earns more.
3. `rename` gives the column the requested name.

## Solution in pandas

```python
def find_employees(employee):
    results = employee.merge(employee, left_on="managerId", right_on="id")
    results = results.loc[results["salary_x"] > results["salary_y"]]
    return results[["name_x"]].rename(columns={"name_x": "Employee"})
```

## Solution in SQL

```sql
SELECT e.name AS Employee
FROM Employee e
JOIN Employee m ON e.managerId = m.id
WHERE e.salary > m.salary;
```

**Remember:** People without a manager have no match, so the inner join drops them.
