import pandas as pd

from backend.database.connection import SessionLocal
from backend.database.models import Candidate


def import_candidates():

    db = SessionLocal()

    try:

        # ======================================================
        # DELETE EXISTING DATA
        # ======================================================

        existing = db.query(Candidate).count()

        print("\n" + "=" * 60)
        print(f"Existing Candidates : {existing}")
        print("Deleting existing candidate records...")
        print("=" * 60)

        db.query(Candidate).delete()

        db.commit()

        print("Old candidates deleted successfully.\n")

        # ======================================================
        # LOAD CSV
        # ======================================================

        df = pd.read_csv("backend/data/candidates_v2.csv")

        print(f"CSV Records Found : {len(df)}\n")

        count = 0

        # ======================================================
        # IMPORT
        # ======================================================

        for _, row in df.iterrows():

            candidate = Candidate(

                candidate_name=row["candidate_name"],
                email=row["email"],
                phone=row["phone"],

                education=row["education"],
                university=row["university"],
                graduation_year=int(row["graduation_year"]),

                job_role=row["job_role"],
                experience=int(row["experience"]),
                skills=row["skills"],

                location=row["location"],

                current_company=row["current_company"],
                current_ctc=int(row["current_ctc"]),
                expected_ctc=int(row["expected_ctc"]),

                notice_period=row["notice_period"],

                certifications=row["certifications"],

                linkedin=row["linkedin"],
                github=row["github"],

                resume_summary=row["resume_summary"],
                resume_text=row["resume_text"]

            )

            db.add(candidate)

            count += 1

            if count % 500 == 0:

                print(f"Imported {count} candidates...")

        db.commit()

        final_count = db.query(Candidate).count()

        print("\n" + "=" * 60)
        print("IMPORT COMPLETED")
        print("=" * 60)
        print(f"Imported Candidates : {count}")
        print(f"Database Count      : {final_count}")
        print("=" * 60)

    finally:

        db.close()


if __name__ == "__main__":

    import_candidates()