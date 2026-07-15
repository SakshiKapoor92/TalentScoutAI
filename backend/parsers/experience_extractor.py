import re


class ExperienceExtractor:

    @staticmethod
    def extract(prompt: str):

        prompt = prompt.lower()

        match = re.search(
            r'(\d+)\s*\+?\s*(?:years?|yrs?)',
            prompt
        )

        if match:

            return int(match.group(1))

        return 0