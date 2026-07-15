import pandas as pd

from backend.database.connection import SessionLocal
from backend.database.models import Candidate


def import_candidates():

    db = SessionLocal()

    df = pd.read_csv("backend/data/raw/clean_resume_data.csv")

    print(f"Found {len(df)} resumes")

    imported = 0

    for _, row in df.iterrows():

        candidate = Candidate(
            dataset_id=str(row["ID"]),
            job_role=row["Category"],
            resume_text=row["Feature"]
        )

        db.add(candidate)
        imported += 1

    db.commit()
    db.close()

    print(f"{imported} candidates imported successfully.")


if __name__ == "__main__":
    import_candidates()