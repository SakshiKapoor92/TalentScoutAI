class RoleExpander:

    ROLE_MAP = {

        "full stack developer": [
            "Full Stack Developer",
            "Java Developer",
            "Backend Developer",
            "Software Engineer",
            "Spring Boot Developer",
            "React Developer",
            "Node.js Developer"
        ],

        "java developer": [
            "Java Developer",
            "Backend Developer",
            "Software Engineer",
            "Spring Boot Developer"
        ],

        "python developer": [
            "Python Developer",
            "Backend Developer",
            "Software Engineer",
            "Django Developer",
            "Flask Developer"
        ],

        "data engineer": [
            "Data Engineer",
            "Big Data Engineer",
            "ETL Developer",
            "Spark Developer"
        ],

        "data scientist": [
            "Data Scientist",
            "ML Engineer",
            "AI Engineer"
        ],

        "business analyst": [
            "Business Analyst",
            "Techno Functional Consultant",
            "Product Analyst"
        ],

        "devops engineer": [
            "DevOps Engineer",
            "Cloud Engineer",
            "Platform Engineer"
        ]

    }

    def expand(self, role):

        if not role:
            return []

        role_lower = role.lower().strip()

        return self.ROLE_MAP.get(role_lower, [role])