import pandas as pd

from backend.database.connection import SessionLocal
from backend.database.models import Candidate


def safe_int(value):
    """
    Safely convert a value to integer.
    Returns None if conversion fails.
    """
    if pd.isna(value):
        return None

    try:
        return int(float(value))
    except:
        return None


# Read CSV
df = pd.read_csv("backend/data/raw/resume_dataset_v2.csv")

print(f"\nTotal Candidates in CSV: {len(df)}")

db = SessionLocal()

imported = 0
failed = 0

for index, row in df.iterrows():

    try:

        candidate = Candidate(

            candidate_name=str(row["Name"]) if pd.notna(row["Name"]) else None,

            email=str(row["Email"]) if pd.notna(row["Email"]) else None,

            phone=str(row["Phone"]) if pd.notna(row["Phone"]) else None,

            university=str(row["University"]) if pd.notna(row["University"]) else None,

            graduation_year=safe_int(row["Graduation_Year"]),

            experience=safe_int(row["Years_Experience"]),

            job_role=str(row["Job_Role"]) if pd.notna(row["Job_Role"]) else None,

            skills=str(row["Skills"]) if pd.notna(row["Skills"]) else None,

            resume_text=str(row["Resume_Text"]) if pd.notna(row["Resume_Text"]) else None,
        )

        db.add(candidate)

        imported += 1

        if imported % 100 == 0:
            db.commit()
            print(f"Imported {imported} candidates...")

    except Exception as e:

        failed += 1
        print(f"Row {index + 1} failed: {e}")

# Final commit
db.commit()
db.close()

print("\n===================================")
print(f"Successfully Imported : {imported}")
print(f"Failed                : {failed}")
print("===================================")