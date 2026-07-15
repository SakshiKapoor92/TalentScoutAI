from backend.database.connection import Base, engine
from backend.database.models import Candidate, Job

Base.metadata.create_all(bind=engine)

print("=" * 60)
print("Database Created Successfully")
print("=" * 60)