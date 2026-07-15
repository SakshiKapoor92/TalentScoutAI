class RequirementValidator:

    @staticmethod
    def validate(requirement: dict):

        errors = []

        role = requirement.get("job_title", "").strip()

        skills = requirement.get("mandatory_skills", [])

        experience = requirement.get("experience", 0)

        education = requirement.get("education", "").strip()

        location = requirement.get("location", "").strip()

        # ----------------------------------------
        # At least Role OR Skills should exist
        # ----------------------------------------

        if not role and len(skills) == 0:
            errors.append(
                "Unable to identify Job Role or Skills."
            )

        # ----------------------------------------
        # Check parsed requirement quality
        # ----------------------------------------

        useful_fields = 0

        if role:
            useful_fields += 1

        if skills:
            useful_fields += 1

        if experience > 0:
            useful_fields += 1

        if education:
            useful_fields += 1

        if location:
            useful_fields += 1

        if useful_fields == 0:
            errors.append(
                "Requirement contains no searchable information."
            )

        return {

            "valid": len(errors) == 0,

            "errors": errors

        }