"""
Confidence Calculator

Determines whether the Local Parser has extracted
enough information or whether Gemini should be used.
"""


class ConfidenceCalculator:

    @staticmethod
    def calculate(requirement: dict) -> int:

        confidence = 0

        # -------------------------
        # Job Role
        # -------------------------
        if requirement.get("job_title"):
            confidence += 30

        # -------------------------
        # Skills
        # -------------------------
        mandatory = requirement.get("mandatory_skills", [])

        if mandatory:
            confidence += min(len(mandatory) * 10, 40)

        # -------------------------
        # Experience
        # -------------------------
        if requirement.get("experience", 0) > 0:
            confidence += 15

        # -------------------------
        # Education
        # -------------------------
        if requirement.get("education"):
            confidence += 5

        # -------------------------
        # Location
        # -------------------------
        if requirement.get("location"):
            confidence += 10

        return min(confidence, 100)