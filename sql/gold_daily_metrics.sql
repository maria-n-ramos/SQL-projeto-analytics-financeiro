SELECT
  CAST(order_date AS DATE) AS order_date,
  COUNT(DISTINCT order_id) AS total_orders,
  SUM(quantity) AS total_items,
  SUM(quantity * 20.0) AS total_revenue,
  SUM(quantity * 20.0) / COUNT(DISTINCT order_id) AS average_ticket
FROM silver_orders
GROUP BY CAST(order_date AS DATE);
