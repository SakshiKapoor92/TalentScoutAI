import re

from backend.ai.skill_loader import SkillLoader
from backend.utils.synonym_matcher import SynonymMatcher


class SkillExtractor:

    @staticmethod
    def extract(prompt: str):

        prompt_lower = prompt.lower()

        extracted = []

        skills = SkillLoader.load_skills()

        # -----------------------------
        # Exact Skill Matching
        # -----------------------------

        for skill in skills:

            pattern = r"\b" + re.escape(skill.lower()) + r"\b"

            if re.search(pattern, prompt_lower):

                extracted.append(skill)

        # -----------------------------
        # Synonym Matching
        # -----------------------------

        synonym_skills = SynonymMatcher.extract_skills(prompt)

        extracted.extend(synonym_skills)

        # -----------------------------
        # Remove duplicates
        # -----------------------------

        extracted = sorted(
            list(set(extracted))
        )

        return extracted