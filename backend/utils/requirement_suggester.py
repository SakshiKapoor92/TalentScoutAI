class RequirementSuggester:

    @staticmethod
    def generate(requirement):

        suggestions = []

        if not requirement.get("job_title"):
            suggestions.append(
                "Specify the job role (e.g. Java Developer, Data Engineer, QA Engineer)."
            )

        if (
            not requirement.get("mandatory_skills")
            and not requirement.get("preferred_skills")
        ):
            suggestions.append(
                "Mention at least one required skill (e.g. Java, Python, AWS, SQL)."
            )

        if requirement.get("experience", 0) == 0:
            suggestions.append(
                "Mention years of experience if applicable."
            )

        if not suggestions:
            suggestions.append(
                "Please provide more details about the requirement."
            )

        return {
            "title": "Your requirement is too generic.",
            "suggestions": suggestions,
            "example": (
                "Need a Java Developer with Spring Boot, AWS and 4 years experience."
            )
        }