from difflib import SequenceMatcher

from backend.config.role_family import ROLE_FAMILIES


class RoleMatcher:

    @staticmethod
    def similarity(required_role, candidate_role):

        if not required_role or not candidate_role:
            return 0

        required = required_role.lower().strip()
        candidate = candidate_role.lower().strip()

        # Exact match
        if required == candidate:
            return 1.0

        # Check known role families
        for family, roles in ROLE_FAMILIES.items():

            family_roles = [r.lower() for r in roles]

            if required in family_roles and candidate in family_roles:
                return 0.9

        # Fallback to text similarity
        return SequenceMatcher(
            None,
            required,
            candidate
        ).ratio()
    