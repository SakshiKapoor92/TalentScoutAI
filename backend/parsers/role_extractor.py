import re

from backend.ai.role_dictionary import ROLE_DICTIONARY


class RoleExtractor:

    @staticmethod
    def extract(prompt: str):

        prompt = prompt.lower()

        matched_role = ""

        matched_alias = ""

        longest_match = 0

        for actual_role, aliases in ROLE_DICTIONARY.items():

            for alias in aliases:

                pattern = r"\b" + re.escape(alias.lower()) + r"\b"

                if re.search(pattern, prompt):

                    if len(alias) > longest_match:

                        matched_role = actual_role

                        matched_alias = alias

                        longest_match = len(alias)

        if matched_role:

            print("\nROLE EXTRACTOR")

            print(f"Matched Alias : {matched_alias}")

            print(f"Mapped Role   : {matched_role}")

            return matched_role

        print("\nROLE EXTRACTOR")

        print("No role detected.")

        return ""