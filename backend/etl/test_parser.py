from backend.services.resume_parser import clean_resume

sample = """
John Doe
Email: john@test.com

Python, SQL, AWS

https://linkedin.com

"""

print(clean_resume(sample))