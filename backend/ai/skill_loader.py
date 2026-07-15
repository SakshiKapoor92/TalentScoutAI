import pandas as pd


class SkillLoader:

    _skills = None

    @classmethod
    def load_skills(cls):

        if cls._skills is None:

            df = pd.read_csv(
                "backend/data/skills/skills.csv"
            )

            cls._skills = sorted(
                set(
                    skill.strip()
                    for skill in df["skill"].dropna().tolist()
                ),
                key=len,
                reverse=True
            )

        return cls._skills