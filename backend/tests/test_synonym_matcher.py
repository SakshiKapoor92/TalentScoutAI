from backend.utils.synonym_matcher import SynonymMatcher

prompt = """
Need someone experienced in
containerization,
RESTful APIs,
continuous integration,
k8s,
Amazon Web Services
"""

print(SynonymMatcher.extract_skills(prompt))