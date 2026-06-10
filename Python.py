import pandas as pd
import numpy as np

file_path = "Downloads\\coffee_sales.csv"
df = pd.read_csv(file_path)
print(df.head())