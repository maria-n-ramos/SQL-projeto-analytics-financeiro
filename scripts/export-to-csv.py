
import pandas as pd
from pathlib import Path

# Para integrar a um dashboard no Looker ou BI, exportamos o CSV
Path("dashboard").mkdir(parents=True, exist_ok=True)

df = pd.read_parquet("data/gold/daily_metrics.parquet")

# Fformato de data
df["order_date"] = pd.to_datetime(df["order_date"]).dt.strftime("%Y-%m-%d")

df.to_csv("dashboard/daily_metrics.csv", index=False)

