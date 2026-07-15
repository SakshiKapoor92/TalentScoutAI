import re


class EducationExtractor:

    EDUCATION = [

        "Bachelor",

        "Master",

        "B.Tech",

        "M.Tech",

        "MBA",

        "BE",

        "ME"

    ]

    @staticmethod
    def extract(prompt: str):

        prompt = prompt.lower()

        for education in EducationExtractor.EDUCATION:

            pattern = r"\b" + re.escape(education.lower()) + r"\b"

            if re.search(pattern, prompt):

                return education

        return ""