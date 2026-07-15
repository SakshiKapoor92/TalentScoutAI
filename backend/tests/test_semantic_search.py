from backend.ai.semantic_search import SemanticSearch

search = SemanticSearch()

results = search.search(
    "Need Full Stack Developer with Java React Spring Boot"
)

print("\nTop Candidate IDs\n")

print(results[:20])