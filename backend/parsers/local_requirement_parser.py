from backend.parsers.role_extractor import RoleExtractor
from backend.parsers.skill_extractor import SkillExtractor
from backend.parsers.experience_extractor import ExperienceExtractor
from backend.parsers.education_extractor import EducationExtractor
from backend.parsers.location_extractor import LocationExtractor

from backend.utils.confidence_calculator import ConfidenceCalculator


class LocalRequirementParser:

    def parse(self, prompt: str):

        # =====================================================
        # Extract Individual Components
        # =====================================================

        role = RoleExtractor.extract(prompt)

        mandatory_skills = SkillExtractor.extract(prompt)

        preferred_skills = []

        experience = ExperienceExtractor.extract(prompt)

        education = EducationExtractor.extract(prompt)

        location = LocationExtractor.extract(prompt)

        # =====================================================
        # Build Requirement Object
        # =====================================================

        requirement = {

            "job_title": role,

            "mandatory_skills": mandatory_skills,

            "preferred_skills": preferred_skills,

            "experience": experience,

            "education": education,

            "location": location,

            "parser_used": "Local Parser"

        }

        # =====================================================
        # Confidence Calculation
        # =====================================================

        requirement["confidence"] = ConfidenceCalculator.calculate(
            requirement
        )

        # =====================================================
        # Debug Output
        # =====================================================

        print("\n" + "=" * 70)
        print("LOCAL REQUIREMENT PARSER")
        print("=" * 70)

        print(f"Role               : {role}")

        print("Mandatory Skills   :")

        if mandatory_skills:
            for skill in mandatory_skills:
                print(f"  - {skill}")
        else:
            print("  None")

        print("Preferred Skills   :")

        if preferred_skills:
            for skill in preferred_skills:
                print(f"  - {skill}")
        else:
            print("  None")

        print(f"Experience         : {experience}")

        print(f"Education          : {education}")

        print(f"Location           : {location}")

        print(f"Confidence         : {requirement['confidence']}%")

        print("=" * 70)

        return requirement