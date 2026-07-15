from backend.config.scoring_config import (
    ROLE_WEIGHT,
    MANDATORY_SKILL_WEIGHT,
    PREFERRED_SKILL_WEIGHT,
    EXPERIENCE_WEIGHT,
    EDUCATION_WEIGHT,
    LOCATION_WEIGHT,
)

from backend.utils.role_matcher import RoleMatcher
from backend.utils.skill_matcher import SkillMatcher
from backend.utils.score_calculator import ScoreCalculator
from backend.utils.recommendation import Recommendation


class RankingTool:

    def rank(self, candidates, requirement):

        ranked = []

        required_role = requirement.get("job_title", "")

        mandatory_skills = requirement.get(
            "mandatory_skills",
            requirement.get("skills", [])
        )

        preferred_skills = requirement.get(
            "preferred_skills",
            []
        )

        # NEW
        skill_groups = requirement.get(
            "skill_groups",
            []
        )

        required_experience = requirement.get(
            "experience",
            0
        )

        required_education = requirement.get(
            "education",
            ""
        )

        required_location = requirement.get(
            "location",
            ""
        )

        # =====================================================
        # Score Every Candidate
        # =====================================================

        for candidate in candidates:

            # ---------------- ROLE ----------------

            similarity = RoleMatcher.similarity(
                required_role,
                candidate.job_role
            )

            role_score = round(
                similarity * ROLE_WEIGHT,
                2
            )

            # ---------------- SKILLS ----------------

            skill_result = SkillMatcher.calculate(

                candidate.skills,

                mandatory_skills,

                preferred_skills,

                MANDATORY_SKILL_WEIGHT,

                PREFERRED_SKILL_WEIGHT,

                skill_groups

            )

            # ---------------- EXPERIENCE ----------------

            experience_score = 0

            if candidate.experience is not None:

                if required_experience == 0:

                    experience_score = EXPERIENCE_WEIGHT

                elif candidate.experience >= required_experience:

                    experience_score = EXPERIENCE_WEIGHT

                else:

                    experience_score = round(

                        (
                            candidate.experience /
                            required_experience
                        )

                        * EXPERIENCE_WEIGHT,

                        2

                    )

            # ---------------- EDUCATION ----------------

            education_score = 0

            if (

                required_education

                and getattr(candidate, "education", None)

            ):

                if candidate.education.lower() == required_education.lower():

                    education_score = EDUCATION_WEIGHT

            # ---------------- LOCATION ----------------

            location_score = 0

            if (

                required_location

                and getattr(candidate, "location", None)

            ):

                if candidate.location.lower() == required_location.lower():

                    location_score = LOCATION_WEIGHT

            # ---------------- BONUS ----------------

            bonus = 0

            if len(skill_result["missing_skills"]) == 0:
                bonus += 2

            if (

                required_experience > 0

                and candidate.experience >= required_experience + 2

            ):

                bonus += 3

            # ---------------- TOTAL ----------------

            total_score = ScoreCalculator.total(

                role_score,

                skill_result["mandatory_score"],

                skill_result["preferred_score"],

                experience_score,

                education_score,

                location_score,

                bonus

            )

            total_score = min(100, total_score)

            candidate.total_score = total_score

            # ---------------- MATCH LEVEL ----------------

            match_level, recommendation = Recommendation.level(
                total_score
            )

            # ---------------- STRENGTHS ----------------

            strengths = []

            gaps = []

            if role_score >= ROLE_WEIGHT * 0.9:

                strengths.append("Excellent role match")

            elif role_score >= ROLE_WEIGHT * 0.7:

                strengths.append("Good role match")

            else:

                gaps.append("Role differs from requirement")

            if skill_result["matched_skills"]:

                strengths.append(

                    f"{len(skill_result['matched_skills'])} required skills matched"

                )

            if skill_result["missing_skills"]:

                gaps.append(

                    "Missing Skills: "

                    + ", ".join(skill_result["missing_skills"])

                )

            if experience_score == EXPERIENCE_WEIGHT:

                strengths.append("Required experience satisfied")

            else:

                gaps.append("Experience below requirement")

            if education_score > 0:

                strengths.append("Education matches requirement")

            if location_score > 0:

                strengths.append("Location matches requirement")

            ranked.append({

                "candidate": candidate,

                "score": total_score,

                "match_level": match_level,

                "recommendation": recommendation,

                "role_score": role_score,

                "mandatory_skill_score": skill_result["mandatory_score"],

                "preferred_skill_score": skill_result["preferred_score"],

                "experience_score": experience_score,

                "education_score": education_score,

                "location_score": location_score,

                "matched_skills": skill_result["matched_skills"],

                "missing_skills": skill_result["missing_skills"],

                "strengths": strengths,

                "gaps": gaps

            })

        # =====================================================
        # SORT
        # =====================================================

        ranked.sort(

            key=lambda x: (

                x["score"],

                x["experience_score"],

                x["mandatory_skill_score"]

            ),

            reverse=True

        )

        return ranked