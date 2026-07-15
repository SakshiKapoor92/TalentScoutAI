import pandas as pd

from backend.ai.experience_parser import extract_experience

df = pd.read_csv("backend/data/raw/clean_resume_data.csv")

candidate = df.iloc[0]

print("=" * 60)
print("Candidate ID :", candidate["ID"])
print("Role         :", candidate["Category"])
print("=" * 60)

experience = extract_experience(candidate["Feature"])

print("Detected Experience:", experience)