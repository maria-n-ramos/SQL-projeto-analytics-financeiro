import pandas as pd
from pathlib import Path

Path("data/gold").mkdir(parents=True, exist_ok=True)

# Lê Silver
df = pd.read_parquet("data/silver/orders.parquet")

# Simulação de preço
# preço fixo por produto
PRICE_PER_UNIT = 20.0
df["revenue"] = df["quantity"] * PRICE_PER_UNIT

# Métricas
gold = (
    df
    .assign(order_date=df["order_date"].dt.date)
    .groupby("order_date")
    .agg(
        total_orders=("order_id", "nunique"),
        total_items=("quantity", "sum"),
        total_revenue=("revenue", "sum")
    )
    .reset_index()
)

gold["average_ticket"] = gold["total_revenue"] / gold["total_orders"]

# Salva Gold
gold.to_parquet("data/gold/daily_metrics.parquet", index=False)

print("Gold metrics criada com sucesso")
