import pandas as pd

df = pd.read_csv("backend/data/raw/clean_resume_data.csv")

candidate = df.iloc[0]

print("=" * 80)
print(candidate["Feature"])
print("=" * 80)
