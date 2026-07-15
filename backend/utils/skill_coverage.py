class SkillCoverage:

    @staticmethod
    def minimum_matches(required_skill_count: int):

        if required_skill_count <= 3:
            return 1

        if required_skill_count <= 6:
            return 2

        if required_skill_count <= 10:
            return 3

        if required_skill_count <= 15:
            return 4

        return 5

    @staticmethod
    def coverage_percentage(
        matched_count,
        required_count
    ):

        if required_count == 0:
            return 100

        return round(
            (matched_count / required_count) * 100,
            2
        )