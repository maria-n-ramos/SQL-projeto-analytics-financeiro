import duckdb

con = duckdb.connect()

# Carrega Bronze
con.execute("""
    CREATE TABLE bronze_orders AS
    SELECT *
    FROM read_parquet('data/bronze/orders.parquet')
""")

# Executa Silver via SQL
silver_df = con.execute("""
    WITH orders_base AS (
        SELECT
            id        AS order_id,
            userId    AS customer_id,
            CAST(date AS DATE) AS order_date,
            products
        FROM bronze_orders
    ),

    orders_exploded AS (
        SELECT
            order_id,
            customer_id,
            order_date,
            product.productId AS product_id,
            product.quantity  AS quantity
        FROM orders_base,
        UNNEST(products) AS p(product)
    )

    SELECT *
    FROM orders_exploded
""").fetchdf()

# Salva Silver gerada por SQL
silver_df.to_parquet("data/silver/orders_sql.parquet", index=False)

