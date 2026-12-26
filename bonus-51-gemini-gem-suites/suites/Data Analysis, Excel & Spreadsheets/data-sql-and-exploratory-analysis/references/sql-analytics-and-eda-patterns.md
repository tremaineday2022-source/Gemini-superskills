# Analytical SQL & EDA Patterns Reference

## 1. Clean Deduplication & Running Total CTE
```sql
WITH deduped AS (
  SELECT *,
         ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY updated_at DESC) AS rn
  FROM raw_orders
),
daily AS (
  SELECT DATE_TRUNC('day', created_at) AS day,
         COUNT(*) AS orders,
         SUM(net_amount) AS revenue
  FROM deduped
  WHERE rn = 1 AND status = 'paid'
  GROUP BY 1
)
SELECT day, orders, revenue,
       SUM(revenue) OVER (ORDER BY day) AS cumulative_revenue
FROM daily
ORDER BY day;
```

## 2. Join Fan-Out Sanity Rule
Always verify `COUNT(*)` before and after a `LEFT JOIN`—if your row count jumped unexpectedly, aggregate the right-hand table to the exact same key grain *inside a CTE* first!
