import pandas as pd
import os

data_path = 'data/raw/'
files = sorted([f for f in os.listdir(data_path) if f.endswith('.csv')])

for file in files:
    df = pd.read_csv(data_path + file)
    print(f"\n{'='*60}")
    print(f"FILE: {file}")
    print(f"Shape: {df.shape}")
    print(f"\nDtypes:\n{df.dtypes}")
    print(f"\nHead:\n{df.head()}")
    print(f"\nNull counts:\n{df.isnull().sum()}")