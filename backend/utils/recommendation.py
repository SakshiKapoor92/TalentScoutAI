class Recommendation:

    @staticmethod
    def level(score):

        if score >= 90:

            return (
                "Excellent Match",
                "Highly Recommended"
            )

        if score >= 80:

            return (
                "Strong Match",
                "Recommended"
            )

        if score >= 70:

            return (
                "Good Match",
                "Consider"
            )

        if score >= 60:

            return (
                "Moderate Match",
                "Needs Review"
            )

        return (
            "Weak Match",
            "Not Recommended"
        )