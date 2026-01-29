SELECT
  DATE_TRUNC('month', order_date) AS month,
  COUNT(DISTINCT order_id) AS total_orders,
  SUM(quantity * 20.0) AS total_revenue
FROM silver_orders
GROUP BY DATE_TRUNC('month', order_date);
