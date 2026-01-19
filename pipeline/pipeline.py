# My Pipeline

import sys
import os 
import pandas as pd

print("My Pipeline")

print("arguments", sys.argv)

month = int(sys.argv[1])



df = pd.DataFrame({"day": [1, 2], "passengers": [3, 4]})
df['month'] = month
print(df.head())

df.to_parquet(f"output_month_{sys.argv[1]}.parquet")