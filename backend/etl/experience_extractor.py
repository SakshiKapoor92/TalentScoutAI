from backend.database.connection import SessionLocal
from backend.database.models import Candidate
from backend.ai.experience_parser import extract_experience

db = SessionLocal()

candidates = db.query(Candidate).all()

print(f"\nTotal Candidates Found: {len(candidates)}\n")

updated_count = 0

for index, candidate in enumerate(candidates, start=1):

    try:
        experience = extract_experience(candidate.resume_text)

        candidate.experience = experience

        # Print first 5 candidates for debugging
        if index <= 5:
            print(f"Candidate ID      : {candidate.id}")
            print(f"Role              : {candidate.job_role}")
            print(f"Experience Found  : {candidate.experience}")
            print("-" * 50)

        updated_count += 1

        # Commit every 100 records
        if index % 100 == 0:
            db.commit()
            print(f"Committed {index} candidates...")

    except Exception as e:
        print(f"Candidate {candidate.id} failed: {e}")

# Final commit
db.commit()

print("\n====================================")
print(f"Updated Candidates : {updated_count}")
print("Experience Extraction Completed Successfully")
print("====================================")

db.close()