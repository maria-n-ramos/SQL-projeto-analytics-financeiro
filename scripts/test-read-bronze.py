import pandas as pd

df = pd.read_parquet("data/bronze/orders.parquet")
print(df.head())
print(df.dtypes)
