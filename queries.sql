-- name: category_performance
SELECT category, ROUND(SUM(sales)) AS sales, ROUND(SUM(profit)) AS profit,
       ROUND(100.0*SUM(profit)/SUM(sales),1) AS margin_pct
FROM orders GROUP BY category ORDER BY sales DESC;

-- name: discount_impact
SELECT discount, COUNT(*) AS orders, ROUND(100.0*SUM(profit)/SUM(sales),1) AS margin_pct
FROM orders GROUP BY discount ORDER BY discount;

-- name: monthly_sales
SELECT strftime('%Y-%m', order_date) AS month, ROUND(SUM(sales)) AS sales
FROM orders GROUP BY month ORDER BY month;

-- name: region_yoy
SELECT region,
  ROUND(SUM(CASE WHEN order_date<'2025' THEN sales ELSE 0 END)) AS sales_2024,
  ROUND(SUM(CASE WHEN order_date>='2025' THEN sales ELSE 0 END)) AS sales_2025
FROM orders GROUP BY region ORDER BY region;

-- name: customer_segments
WITH rfm AS (
  SELECT customer_id,
    NTILE(4) OVER (ORDER BY MAX(order_date)) AS r,
    NTILE(4) OVER (ORDER BY COUNT(*)) AS f,
    SUM(sales) AS m
  FROM orders GROUP BY customer_id)
SELECT CASE WHEN r>=3 AND f>=3 THEN 'Loyal' WHEN r<=2 AND f>=3 THEN 'At risk'
            WHEN r>=3 THEN 'Recent, low frequency' ELSE 'Inactive' END AS segment,
  COUNT(*) AS customers, ROUND(100.0*SUM(m)/(SELECT SUM(sales) FROM orders),1) AS sales_share_pct
FROM rfm GROUP BY segment ORDER BY sales_share_pct DESC;
