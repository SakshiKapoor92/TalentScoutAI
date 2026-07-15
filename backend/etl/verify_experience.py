from backend.database.connection import SessionLocal
from backend.database.models import Candidate

db = SessionLocal()

candidates = db.query(Candidate).limit(10).all()

print("=" * 70)

for candidate in candidates:
    print(f"ID          : {candidate.id}")
    print(f"Role        : {candidate.job_role}")
    print(f"Experience  : {candidate.experience}")
    print("-" * 70)

db.close()