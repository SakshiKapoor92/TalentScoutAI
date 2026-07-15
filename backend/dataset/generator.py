import random
import pandas as pd

from faker import Faker

from backend.dataset.roles import ROLES
from backend.dataset.locations import LOCATIONS
from backend.dataset.companies import COMPANIES
from backend.dataset.universities import UNIVERSITIES
from backend.dataset.certifications import CERTIFICATIONS

fake = Faker("en_IN")


class CandidateGenerator:

    def __init__(self):

        self.roles = list(ROLES.keys())

    # =====================================
    # Random Role
    # =====================================

    def random_role(self):

        return random.choice(self.roles)

    # =====================================
    # Experience
    # =====================================

    def random_experience(self):

        return random.randint(0, 15)

    # =====================================
    # Graduation Year
    # =====================================

    def graduation_year(self, experience):

        return 2026 - experience - 4

    # =====================================
    # Salary Generator
    # =====================================

    def salary(self, experience):

        if experience <= 2:
            return random.randint(400000, 700000)

        elif experience <= 5:
            return random.randint(700000, 1400000)

        elif experience <= 8:
            return random.randint(1400000, 2200000)

        return random.randint(2200000, 4500000)

    # =====================================
    # Generate Skills
    # =====================================

    def generate_skills(self, role):

        role_data = ROLES[role]

        primary = random.sample(
            role_data["primary_skills"],
            random.randint(
                max(4, len(role_data["primary_skills"]) // 2),
                len(role_data["primary_skills"])
            )
        )

        secondary = random.sample(
            role_data["secondary_skills"],
            random.randint(
                2,
                len(role_data["secondary_skills"])
            )
        )

        skills = sorted(
            list(
                set(primary + secondary)
            )
        )

        return skills

    # =====================================
    # Resume Summary
    # =====================================

    def resume_summary(self, role, experience, skills):

        top_skills = ", ".join(skills[:5])

        return (
            f"{experience} years of experience working as a {role}. "
            f"Strong expertise in {top_skills}. "
            f"Worked on enterprise applications using modern software engineering practices. "
            f"Excellent communication and problem-solving skills."
        )

    # =====================================
    # Certifications
    # =====================================

    def generate_certifications(self, experience):

        certifications = []

        if experience >= 2:

            certifications.append(
                random.choice(CERTIFICATIONS)
            )

        if experience >= 5:

            second = random.choice(CERTIFICATIONS)

            if second not in certifications:

                certifications.append(second)

        if experience >= 8:

            third = random.choice(CERTIFICATIONS)

            if third not in certifications:

                certifications.append(third)

        return certifications

    # =====================================
    # Notice Period
    # =====================================

    def notice_period(self, experience):

        if experience == 0:
            return "Immediate"

        if experience <= 2:
            return random.choice([
                "15 Days",
                "30 Days"
            ])

        if experience <= 5:
            return random.choice([
                "30 Days",
                "60 Days"
            ])

        return random.choice([
            "60 Days",
            "90 Days"
        ])

    # =====================================
    # LinkedIn
    # =====================================

    def linkedin(self, name):

        username = name.lower().replace(" ", "")

        return f"https://linkedin.com/in/{username}"

    # =====================================
    # GitHub
    # =====================================

    def github(self, role, name):

        technical_roles = [

            "Java Developer",
            "Python Developer",
            "React Developer",
            "DevOps Engineer",
            "AI Engineer",
            "Data Scientist"

        ]

        if role not in technical_roles:

            return ""

        username = name.lower().replace(" ", "")

        return f"https://github.com/{username}"

    # =====================================
    # Education
    # =====================================

    def education(self):

        return random.choice([

            "B.Tech",
            "M.Tech",
            "BE",
            "ME",
            "BCA",
            "MCA"

        ])

    # =====================================
    # Generate Candidate
    # =====================================

    def generate_candidate(self):

        role = self.random_role()

        experience = self.random_experience()

        skills = self.generate_skills(role)

        name = fake.name()

        company = random.choice(COMPANIES)

        location = random.choice(LOCATIONS)

        university = random.choice(UNIVERSITIES)

        certifications = self.generate_certifications(experience)

        current_ctc = self.salary(experience)

        return {

            "candidate_name": name,

            "email": fake.email(),

            "phone": fake.phone_number(),

            "job_role": role,

            "experience": experience,

            "skills": ", ".join(skills),

            "education": self.education(),

            "university": university,

            "graduation_year": self.graduation_year(experience),

            "location": location,

            "current_company": company,

            "current_ctc": current_ctc,

            "expected_ctc": int(current_ctc * 1.25),

            "notice_period": self.notice_period(experience),

            "certifications": ", ".join(certifications),

            "linkedin": self.linkedin(name),

            "github": self.github(role, name),

            "resume_summary": self.resume_summary(
                role,
                experience,
                skills
            ),

            "resume_text": self.resume_summary(
                role,
                experience,
                skills
            )

        }

    # =====================================
    # Generate DataFrame
    # =====================================

    def generate_dataframe(self, total=5000):

        records = []

        for _ in range(total):

            records.append(
                self.generate_candidate()
            )

        return pd.DataFrame(records)

    # =====================================
    # Save CSV
    # =====================================

    def save_csv(self, total=5000):

        df = self.generate_dataframe(total)

        df.to_csv(
            "backend/data/candidates_v2.csv",
            index=False
        )

        print("\n" + "=" * 60)
        print(f"{total} candidates generated successfully.")
        print("Saved to backend/data/candidates_v2.csv")
        print("=" * 60)


# =====================================
# Main
# =====================================

if __name__ == "__main__":

    generator = CandidateGenerator()

    generator.save_csv(5000)