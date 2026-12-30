# Second Highest Salary

**LeetCode 176** · **Medium** · [Read the full problem](https://leetcode.com/problems/second-highest-salary/) · **Key idea:** Remove duplicates, sort, take position 1

Find the second highest different salary. If there is none, return an empty value.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@58a1e30ed0636eb96b4b3ce794be7a3f580ce641/leetcode/17-second-highest-salary.mp4) (about 2 minutes)

## Steps

1. `drop_duplicates` keeps every salary only once.
2. `sort_values` with `ascending=False` puts the highest salary first.
3. `iloc[1]` takes the second one, because Python counts from 0.
4. If there are fewer than two different salaries, return `None`.

## Solution in pandas

```python
def second_highest_salary(employee):
    results = employee["salary"].drop_duplicates()
    results = results.sort_values(ascending=False)

    if len(results) >= 2:
        second_salary = results.iloc[1]
        return pd.DataFrame({"SecondHighestSalary": [second_salary]})
    else:
        return pd.DataFrame({"SecondHighestSalary": [None]})
```

## Solution in SQL

```sql
SELECT MAX(salary) AS SecondHighestSalary
FROM Employee
WHERE salary < (SELECT MAX(salary) FROM Employee);
```

**Remember:** Without `drop_duplicates`, the second place can be the highest salary again.
