from backend.database.connection import SessionLocal
from backend.database.models import Candidate

db = SessionLocal()

roles = db.query(Candidate.job_role).distinct().all()

print("\nAvailable Roles:\n")

for role in roles:
    print(role[0])

db.close()