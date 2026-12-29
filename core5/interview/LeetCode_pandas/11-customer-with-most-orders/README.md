# Customer Placing the Largest Number of Orders

**LeetCode 586** · [Read the full problem](https://leetcode.com/problems/customer-placing-the-largest-number-of-orders/) · **Key idea:** Count, then compare with the maximum

Find the customer who placed the most orders.

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@d153303f70c08e757cfaf1c611231a3d68627564/leetcode/11-customer-with-most-orders.mp4) (about 2 minutes)

## Steps

1. `groupby` and `size` count the orders of each customer.
2. `reset_index` makes a normal table again and names the new column.
3. `max` finds the largest count.
4. `loc` keeps the rows with this count, and two brackets select `customer_number`.

## Solution in pandas

```python
def largest_orders(orders):
    results = orders.groupby("customer_number").size()
    results = results.reset_index(name="count")
    max_count = results["count"].max()
    results = results.loc[results["count"] == max_count]
    return results[["customer_number"]]
```

## Solution in SQL

```sql
SELECT customer_number
FROM Orders
GROUP BY customer_number
HAVING COUNT(*) = (
    SELECT MAX(order_count)
    FROM (
        SELECT COUNT(*) AS order_count
        FROM Orders
        GROUP BY customer_number
    ) AS counts
);
```

**Remember:** `== max_count` keeps every winner if there is a tie. Sorting and taking the first row keeps only one.
