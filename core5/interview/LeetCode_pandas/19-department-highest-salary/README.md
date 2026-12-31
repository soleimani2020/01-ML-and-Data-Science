# Department Highest Salary

**LeetCode 184** · **Medium** · [Read the full problem](https://leetcode.com/problems/department-highest-salary/) · **Key idea:** Rank inside each group

Find the employees with the highest salary in each department. If several people share the first place, show all of them.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@fb1b113714844cbc29002acbf06b6e3f8144d409/leetcode/19-department-highest-salary.mp4) (about 2 minutes)

## Steps

1. `groupby` and `rank` give every department its own ranking. With `ascending=False`, the highest salary gets rank 1.
2. `merge` adds the department names.
3. `sal_rank == 1` keeps everyone in first place.
4. Rename the columns and select the three that the task wants.

## Solution in pandas

```python
def department_highest_salary(employee, department):
    employee["sal_rank"] = employee.groupby("departmentId")["salary"].rank(
        ascending=False,
        method="min",
    )

    employee_dept = pd.merge(
        employee, department,
        left_on="departmentId",
        right_on="id",
        how="left",
    )

    employee_dept_filtered = employee_dept[employee_dept["sal_rank"] == 1]
    employee_dept_filtered = employee_dept_filtered.rename(columns={
        "name_y": "Department",
        "name_x": "Employee",
        "salary": "Salary",
    })
    return employee_dept_filtered[["Department", "Employee", "Salary"]]
```

## A second way with max

```python
def department_highest_salary_max(employee, department):
    results = employee.groupby("departmentId")["salary"].max()
    results = results.reset_index(name="max_salary")

    output = employee.merge(
        results,
        left_on=["departmentId", "salary"],
        right_on=["departmentId", "max_salary"],
        how="inner",
    )
    output = output.merge(department, left_on="departmentId", right_on="id", how="inner")

    output = output[["name_y", "name_x", "salary"]]
    return output.rename(columns={
        "name_y": "Department",
        "name_x": "Employee",
        "salary": "Salary",
    })
```

## Solution in SQL

```sql
SELECT Department, Employee, Salary
FROM (
    SELECT d.name AS Department,
           e.name AS Employee,
           e.salary AS Salary,
           RANK() OVER (PARTITION BY e.departmentId ORDER BY e.salary DESC) AS sal_rank
    FROM Employee e
    JOIN Department d ON e.departmentId = d.id
) AS ranked
WHERE sal_rank = 1;
```

**Remember:** `method="min"` gives equal salaries the same rank, so nobody in first place is lost. `groupby` with `rank` in pandas is `RANK() OVER (PARTITION BY ...)` in SQL.
