# Sales Person

**LeetCode 607** · [Read the full problem](https://leetcode.com/problems/sales-person/) · **Key idea:** Find who did it, then exclude them

Find the names of all salespeople who never sold anything to the company "RED".

![Animated solution](animation.gif)

[Watch the video with spoken explanation](https://cdn.jsdelivr.net/gh/soleimani2020/01-ML-and-Data-Science@00edd2a014902df33e6ce84fecc2e2437d18f423/leetcode/13-sales-person.mp4) (about 2 minutes)

## Steps

1. `loc` finds the company RED.
2. `merge` with an inner join keeps only the orders of RED.
3. `unique` lists the ids of the people who sold to RED.
4. `~` and `isin` keep everyone who is not in this list.
5. Two brackets select the `name` column.

## Solution in pandas

```python
def sales_person(sales_person, company, orders):
    red_company = company.loc[company["name"] == "RED"]
    red_orders = orders.merge(red_company, on="com_id", how="inner")
    red_salespeople = red_orders["sales_id"].unique()
    results = sales_person.loc[~sales_person["sales_id"].isin(red_salespeople)]
    return results[["name"]]
```

## Solution in SQL

```sql
SELECT name
FROM SalesPerson
WHERE sales_id NOT IN (
    SELECT o.sales_id
    FROM Orders o
    JOIN Company c ON o.com_id = c.com_id
    WHERE c.name = 'RED'
);
```

**Remember:** Keeping the orders that are not from RED is wrong. Pam sold to YELLOW and to RED, so she would stay in the result.
