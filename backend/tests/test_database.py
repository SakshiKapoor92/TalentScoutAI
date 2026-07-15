from backend.database.connection import SessionLocal
from backend.database.models import Candidate

db = SessionLocal()

print("=" * 80)
print("Total Candidates:", db.query(Candidate).count())
print("=" * 80)

candidates = db.query(Candidate).limit(10).all()

for c in candidates:
    print("\n--------------------------------")
    print("Name       :", c.candidate_name)
    print("Role       :", c.job_role)
    print("Experience :", c.experience)
    print("Education  :", c.education)
    print("Skills     :", c.skills)

db.close()