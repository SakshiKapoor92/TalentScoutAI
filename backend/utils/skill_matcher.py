from difflib import SequenceMatcher


class SkillMatcher:

    # ---------------------------------------------------------
    # Normalize
    # ---------------------------------------------------------

    @staticmethod
    def normalize(skill: str):

        return (
            skill.lower()
            .replace("-", " ")
            .replace("/", " ")
            .replace(".", "")
            .strip()
        )

    # ---------------------------------------------------------
    # Fuzzy Match
    # ---------------------------------------------------------

    @staticmethod
    def fuzzy_match(required_skill, candidate_skill):

        required = SkillMatcher.normalize(required_skill)
        candidate = SkillMatcher.normalize(candidate_skill)

        # Exact Match

        if required == candidate:
            return True

        # Partial Match

        if required in candidate:
            return True

        if candidate in required:
            return True

        # Fuzzy Similarity

        similarity = SequenceMatcher(

            None,

            required,

            candidate

        ).ratio()

        return similarity >= 0.85

    # ---------------------------------------------------------
    # Main Skill Calculation
    # ---------------------------------------------------------

    @staticmethod
    def calculate(

        candidate_skills,

        mandatory_skills,

        preferred_skills,

        mandatory_weight,

        preferred_weight,

        skill_groups=None

    ):

        # ---------------------------------------------
        # Candidate Skills
        # ---------------------------------------------

        candidate = []

        if candidate_skills:

            candidate = [

                SkillMatcher.normalize(skill)

                for skill in candidate_skills.split(",")

                if skill.strip()

            ]

        matched_mandatory = []

        matched_preferred = []

        missing = []

        # =====================================================
        # NEW LOGIC
        # Skill Groups (Synonym-aware)
        # =====================================================

        if skill_groups:

            for group in skill_groups:

                canonical = group["name"]

                aliases = group["aliases"]

                found = False

                for alias in aliases:

                    for candidate_skill in candidate:

                        if SkillMatcher.fuzzy_match(

                            alias,

                            candidate_skill

                        ):

                            found = True
                            break

                    if found:
                        break

                if found:

                    matched_mandatory.append(canonical)

                else:

                    missing.append(canonical)

            mandatory_total = len(skill_groups)

        # =====================================================
        # OLD LOGIC
        # (Used if no skill_groups available)
        # =====================================================

        else:

            for required in mandatory_skills:

                found = False

                for candidate_skill in candidate:

                    if SkillMatcher.fuzzy_match(

                        required,

                        candidate_skill

                    ):

                        found = True
                        break

                if found:

                    matched_mandatory.append(required)

                else:

                    missing.append(required)

            mandatory_total = len(set(mandatory_skills))

        # =====================================================
        # Preferred Skills
        # =====================================================

        for required in preferred_skills:

            for candidate_skill in candidate:

                if SkillMatcher.fuzzy_match(

                    required,

                    candidate_skill

                ):

                    matched_preferred.append(required)

                    break

        preferred_total = len(set(preferred_skills))

        # =====================================================
        # Scores
        # =====================================================

        mandatory_score = 0

        if mandatory_total > 0:

            mandatory_score = (

                len(matched_mandatory)

                /

                mandatory_total

            ) * mandatory_weight

        preferred_score = 0

        if preferred_total > 0:

            preferred_score = (

                len(set(matched_preferred))

                /

                preferred_total

            ) * preferred_weight

        # =====================================================
        # Return
        # =====================================================

        return {

            "mandatory_score": round(

                mandatory_score,

                2

            ),

            "preferred_score": round(

                preferred_score,

                2

            ),

            "matched_skills": matched_mandatory + matched_preferred,

            "missing_skills": missing

        }