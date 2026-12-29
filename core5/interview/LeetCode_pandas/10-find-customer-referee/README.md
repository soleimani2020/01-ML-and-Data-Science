# Find Customer Referee

**LeetCode 584** · [Read the full problem](https://leetcode.com/problems/find-customer-referee/) · **Key idea:** "Not equal" and empty values

Find the names of all customers who were not referred by the customer with id 2. Customers without a referee count too.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@108a50f6206d04f4840f7097e3442f6b60082cf2/leetcode/10-find-customer-referee.mp4) (about 2 minutes)

## Steps

1. `!= 2` finds the customers with a different referee.
2. `isna` finds the customers without a referee. `|` means "or", and each condition needs its own brackets.
3. Two brackets select the `name` column.

## Solution in pandas

```python
def find_customer_referee(customer):
    customer = customer.loc[
        (customer["referee_id"] != 2) | (customer["referee_id"].isna())
    ]
    return customer[["name"]]
```

## Solution in SQL

```sql
SELECT name
FROM Customer
WHERE referee_id != 2 OR referee_id IS NULL;
```

**Remember:** In SQL, and in pandas with the type `Int64`, an empty value compared with 2 is "unknown", so the row is lost. With `float64`, `NaN != 2` is `True`. With `isna()`, the code is right in both cases.
