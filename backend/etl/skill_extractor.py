from backend.database.connection import SessionLocal
from backend.database.models import Candidate
from backend.ai.resume_parser import extract_skills

db = SessionLocal()

candidates = db.query(Candidate).all()

print(f"\nTotal Candidates Found: {len(candidates)}\n")

updated_count = 0

for index, candidate in enumerate(candidates, start=1):

    try:
        skills = extract_skills(candidate.resume_text)

        candidate.skills = ", ".join(skills)

        # Print first 5 candidates for debugging
        if index <= 5:
            print(f"Candidate ID : {candidate.id}")
            print(f"Role         : {candidate.job_role}")
            print(f"Skills Found : {candidate.skills}")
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
print("Skill Extraction Completed Successfully")
print("====================================")

db.close()