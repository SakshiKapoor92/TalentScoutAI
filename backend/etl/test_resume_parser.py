from backend.ai.resume_parser import extract_skills

sample_resume = """
Python Developer

Skills:
Python
FastAPI
SQL
Docker
AWS
Power BI

Worked on Machine Learning projects.
"""

skills = extract_skills(sample_resume)

print(skills)