import pandas as pd
from pathlib import Path

Path("data/silver").mkdir(parents=True, exist_ok=True)

# Realiza leitura da camada Bronze
df = pd.read_parquet("data/bronze/orders.parquet")

# Explode lista de produtos
df = df.explode("products")

# Extrai campos do dict
df["product_id"] = df["products"].apply(lambda x: x["productId"])
df["quantity"] = df["products"].apply(lambda x: x["quantity"])

# Seleciona e renomeia colunas
silver = df[["id", "userId", "date", "product_id", "quantity"]].rename(
    columns={
        "id": "order_id",
        "userId": "customer_id",
        "date": "order_date"
    }
)

# Converte data
silver["order_date"] = pd.to_datetime(silver["order_date"])

# Salva Silver
silver.to_parquet("data/silver/orders.parquet", index=False)

