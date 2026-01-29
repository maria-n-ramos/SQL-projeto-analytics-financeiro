import pandas as pd

df = pd.read_parquet("data/silver/orders.parquet")
print(df.head())
print(df.dtypes)
