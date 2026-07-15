from backend.parsers.role_extractor import RoleExtractor


prompt = "Need Java Developer with 5 years experience"

print(RoleExtractor.extract(prompt))