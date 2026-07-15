import pandas as pd

from backend.ai.resume_parser import extract_skills

# Read the dataset
df = pd.read_csv("backend/data/raw/clean_resume_data.csv")

# Get the first resume
candidate = df.iloc[0]

print("=" * 60)
print(f"Candidate ID : {candidate['ID']}")
print(f"Job Role     : {candidate['Category']}")
print("=" * 60)

skills = extract_skills(candidate["Feature"])

print("\nDetected Skills:")
print(skills)

print("\nTotal Skills Found:", len(skills))