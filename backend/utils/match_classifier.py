class MatchClassifier:

    @staticmethod
    def classify(coverage):

        if coverage >= 80:
            return "Strong Match"

        elif coverage >= 60:
            return "Good Match"

        elif coverage >= 40:
            return "Potential Match"

        return "Rejected"

    @staticmethod
    def minimum_required(required_skill_count):

        if required_skill_count <= 3:
            return 1

        elif required_skill_count <= 6:
            return 2

        elif required_skill_count <= 10:
            return 4

        elif required_skill_count <= 15:
            return 5

        return 6