# Customers Who Never Order

**LeetCode 183** · [Read the full problem](https://leetcode.com/problems/customers-who-never-order/) · **Key idea:** Anti join

Find all customers who have never placed an order.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@21a65b03acee1a092cab546f41dc563d40c83ee1/core5/interview/LeetCode_pandas/05-customers-who-never-order/video.mp4) (about 2 minutes)

## Steps

1. `merge` with `how="left"` keeps every customer.
2. `isna` finds the customers without an order.
3. `rename` gives the column the requested name.

## Solution in pandas

```python
def find_customers(customers, orders):
    results = customers.merge(orders, left_on="id", right_on="customerId", how="left")
    results = results.loc[results["customerId"].isna()]
    return results[["name"]].rename(columns={"name": "Customers"})
```

## Solution in SQL

```sql
SELECT c.name AS Customers
FROM Customers c
LEFT JOIN Orders o ON c.id = o.customerId
WHERE o.customerId IS NULL;
```

**Remember:** "Never" in the question is the signal for a left join followed by `isna()`.
