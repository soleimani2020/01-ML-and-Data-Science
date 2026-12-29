# Classes With at Least 5 Students

**LeetCode 596** · [Read the full problem](https://leetcode.com/problems/classes-with-at-least-5-students/) · **Key idea:** Group, count and filter

Find all classes that have five or more students.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@f5d39524e10b336945b9c50e1e68f44b07043b0f/leetcode/09-classes-with-at-least-5-students.mp4) (about 2 minutes)

## Steps

1. `groupby` and `size` count the students in each class.
2. `reset_index` makes a normal table again and names the new column.
3. `loc` keeps the classes with a count of 5 or more.
4. Two brackets select the `class` column.

## Solution in pandas

```python
def find_classes(courses):
    results = courses.groupby("class").size()
    results = results.reset_index(name="count")
    results = results.loc[results["count"] >= 5]
    return results[["class"]]
```

## Solution in SQL

```sql
SELECT class
FROM Courses
GROUP BY class
HAVING COUNT(*) >= 5;
```

**Remember:** "At least 5" means `>= 5`. With `> 5`, a class with exactly five students is lost.
