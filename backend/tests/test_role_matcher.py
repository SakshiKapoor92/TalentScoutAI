from backend.utils.role_matcher import RoleMatcher


print(
    RoleMatcher.similarity(
        "Java Developer",
        "Java Developer"
    )
)

print(
    RoleMatcher.similarity(
        "Java Developer",
        "Senior Java Developer"
    )
)

print(
    RoleMatcher.similarity(
        "Java Developer",
        "Software Engineer"
    )
)

print(
    RoleMatcher.similarity(
        "Java Developer",
        "HR Executive"
    )
)