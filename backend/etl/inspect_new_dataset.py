import pandas as pd

df = pd.read_csv("backend/data/raw/resume_dataset_v2.csv")

print("\nColumns:")
print(df.columns.tolist())

print("\nTotal Records:", len(df))

print("\nFirst 5 Rows:")
print(df.head())