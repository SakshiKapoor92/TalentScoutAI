from backend.agents.recruiter_agent import RecruiterAgent


def main():

    print("=" * 70)
    print("        TalentScout AI - Recruitment Agent Test")
    print("=" * 70)

    # ------------------------------------------------------------------
    # Recruiter enters requirement in natural language
    # ------------------------------------------------------------------
    recruiter_prompt = """
    Find me a Data Scientist with Python, SQL and Machine Learning
    having at least 3 years of experience and a Bachelor's degree.
    """

    print("\nRecruiter Prompt:")
    print(recruiter_prompt)

    # ------------------------------------------------------------------
    # Create AI Agent
    # ------------------------------------------------------------------
    agent = RecruiterAgent()

    # ------------------------------------------------------------------
    # Agent thinks and returns ranked candidates
    # ------------------------------------------------------------------
    ranked_candidates = agent.think(recruiter_prompt)

    # ------------------------------------------------------------------
    # Memory
    # ------------------------------------------------------------------
    print("\n")
    print("=" * 70)
    print("Agent Memory")
    print("=" * 70)

    print(agent.memory.get_all())

    # ------------------------------------------------------------------
    # Registered Tools
    # ------------------------------------------------------------------
    print("\n")
    print("=" * 70)
    print("Registered Tools")
    print("=" * 70)

    print(agent.tools.list_tools())

    # ------------------------------------------------------------------
    # Results Summary
    # ------------------------------------------------------------------
    print("\n")
    print("=" * 70)
    print(f"Candidates Returned : {len(ranked_candidates)}")
    print("=" * 70)

    # ------------------------------------------------------------------
    # Top Candidates
    # ------------------------------------------------------------------
    print("\nTop 10 Ranked Candidates\n")

    if len(ranked_candidates) == 0:

        print("No matching candidates found.")

    else:

        for index, item in enumerate(ranked_candidates[:10], start=1):

            candidate = item["candidate"]

            print("=" * 70)
            print(f"Rank #{index}")

            print(f"Name              : {candidate.candidate_name}")

            print(f"Job Role          : {candidate.job_role}")

            print(f"Experience        : {candidate.experience} Years")

            print(f"Skills            : {candidate.skills}")

            print(f"University        : {candidate.university}")

            print(f"Graduation Year   : {candidate.graduation_year}")

            print("-" * 70)

            print(f"Overall Score     : {item['score']}")

            print(f"Skill Score       : {item['skill_score']}")

            print(f"Experience Score  : {item['experience_score']}")

            print(f"Education Score   : {item['education_score']}")

            print(f"Matched Skills    : {item['matched_skills']}")

    print("\n")
    print("=" * 70)
    print("Recruitment Agent Test Completed Successfully")
    print("=" * 70)


if __name__ == "__main__":
    main()