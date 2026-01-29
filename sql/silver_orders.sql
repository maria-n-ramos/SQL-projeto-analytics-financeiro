WITH exploded AS (
  SELECT
    id AS order_id,
    userId AS customer_id,
    CAST(date AS DATE) AS order_date,
    product.productId AS product_id,
    product.quantity AS quantity
  FROM bronze_orders
  LATERAL VIEW explode(products) AS product
)

SELECT *
FROM exploded;
