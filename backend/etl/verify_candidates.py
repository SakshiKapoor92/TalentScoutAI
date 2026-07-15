from backend.database.connection import SessionLocal
from backend.database.models import Candidate

db = SessionLocal()

print("Total Candidates:", db.query(Candidate).count())

db.close()