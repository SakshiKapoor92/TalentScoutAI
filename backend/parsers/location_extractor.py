import re

from backend.ai.location_dictionary import LOCATION_DICTIONARY


class LocationExtractor:

    @staticmethod
    def extract(prompt: str):

        prompt = prompt.lower()

        for canonical_location, aliases in LOCATION_DICTIONARY.items():

            for alias in aliases:

                pattern = r"\b" + re.escape(alias.lower()) + r"\b"

                if re.search(pattern, prompt):

                    return canonical_location

        return ""