
import pandas as pd
import glob
import os

os.makedirs("data/processed", exist_ok=True)

for file in glob.glob("data/raw/*.csv"):
    try:
        df = pd.read_csv(file)
        print("\nFile:", file)
        print("Shape:", df.shape)
        print("Data Types:\n", df.dtypes)
        print("First 5 Rows:\n", df.head())
        print("Missing Values:\n", df.isnull().sum())
    except Exception as e:
        print("Error:", file, e)
