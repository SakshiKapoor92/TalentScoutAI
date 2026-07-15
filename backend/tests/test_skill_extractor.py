from backend.parsers.skill_extractor import SkillExtractor


prompt = """
Need Java developer with Spring Boot,
REST API, Docker and CI/CD.
"""


print(SkillExtractor.extract(prompt))