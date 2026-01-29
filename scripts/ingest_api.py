#pip install pyarrow - instalar no vscode

import requests
import pandas as pd
from pathlib import Path

Path("data/bronze").mkdir(parents=True, exist_ok=True)

url = "https://fakestoreapi.com/carts"
response = requests.get(url)
data = response.json()

df = pd.json_normalize(data)
df.to_parquet("data/bronze/orders.parquet", index=False)
