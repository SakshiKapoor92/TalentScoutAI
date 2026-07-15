from backend.database.connection import SessionLocal
from backend.database.models import Candidate

db = SessionLocal()

deleted = (
    db.query(Candidate)
    .filter(Candidate.id > 815)
    .delete(synchronize_session=False)
)

db.commit()

print(f"Deleted {deleted} duplicate records.")

remaining = db.query(Candidate).count()
print(f"Remaining records: {remaining}")

db.close()