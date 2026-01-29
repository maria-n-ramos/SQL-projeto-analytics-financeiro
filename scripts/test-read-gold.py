import pandas as pd

df = pd.read_parquet("data/gold/daily_metrics.parquet")
print(df.head())
print(df.dtypes)
