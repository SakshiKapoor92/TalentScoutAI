from sqlalchemy import or_

from backend.database.connection import SessionLocal
from backend.database.models import Candidate

from backend.ai.semantic_search import SemanticSearch
from backend.ai.role_expander import RoleExpander

from backend.utils.skill_coverage import SkillCoverage
from backend.utils.match_classifier import MatchClassifier


class DatabaseSearchTool:

    def __init__(self):

        self.semantic = SemanticSearch()
        self.role_expander = RoleExpander()

    def search(self, requirement: dict):

        db = SessionLocal()

        try:

            print("\n" + "=" * 70)
            print("SEMANTIC SEARCH")
            print("=" * 70)

            ############################################################
            # Build Semantic Query
            ############################################################

            semantic_query = " ".join(

                [

                    requirement.get("job_title", ""),

                    " ".join(
                        requirement.get(
                            "mandatory_skills",
                            []
                        )
                    ),

                    " ".join(
                        requirement.get(
                            "preferred_skills",
                            []
                        )
                    ),

                ]

            ).strip()

            print("\nSemantic Query")
            print(semantic_query)

            ############################################################
            # Semantic Search
            ############################################################

            top_candidate_ids = self.semantic.search(
                semantic_query,
                top_k=500
            )

            print(
                f"\nTop Semantic Candidates : {len(top_candidate_ids)}"
            )

            if not top_candidate_ids:
                return []

            ############################################################
            # SQL Fetch ONLY Semantic Candidates
            ############################################################

            query = db.query(Candidate).filter(
                Candidate.id.in_(top_candidate_ids)
            )

            print(
                f"Candidates after Semantic Retrieval : {query.count()}"
            )

            ############################################################
            # Role Filter
            ############################################################

            roles = self.role_expander.expand(
                requirement.get("job_title", "")
            )

            if roles:

                role_conditions = []

                for role in roles:

                    role_conditions.append(

                        Candidate.job_role.ilike(
                            f"%{role}%"
                        )

                    )

                query = query.filter(
                    or_(*role_conditions)
                )

                print("\nExpanded Roles")

                for role in roles:
                    print("-", role)

            print(
                f"\nCandidates after Role Filter : {query.count()}"
            )

            ############################################################
            # Experience Filter
            ############################################################

            experience = requirement.get(
                "experience",
                0
            )

            if experience > 0:

                query = query.filter(
                    Candidate.experience >= experience
                )

            print(
                f"Candidates after Experience Filter : {query.count()}"
            )

            ############################################################
            # Location Filter
            ############################################################

            location = requirement.get(
                "location",
                ""
            ).strip()

            if location:

                query = query.filter(
                    Candidate.location.ilike(
                        f"%{location}%"
                    )
                )

            print(
                f"Candidates after Location Filter : {query.count()}"
            )

            ############################################################
            # Education Filter
            ############################################################

            education = requirement.get(
                "education",
                ""
            ).strip()

            if education:

                query = query.filter(
                    Candidate.education.ilike(
                        f"%{education}%"
                    )
                )

            print(
                f"Candidates after Education Filter : {query.count()}"
            )

            ############################################################
            # Fetch Candidates
            ############################################################

            candidates = query.all()

            print(
                f"\nCandidates after SQL Filters : {len(candidates)}"
            )

            ############################################################
            # DEBUG DATABASE
            ############################################################

            print("\n===== SAMPLE CANDIDATES FROM DATABASE =====")

            for candidate in candidates[:5]:

                print("--------------------------------")
                print("Name   :", candidate.candidate_name)
                print("Role   :", candidate.job_role)
                print("Skills :", candidate.skills)

            print("==========================================")

            ############################################################
            # Required Skills
            ############################################################

            required_skills = [

                skill.lower().strip()

                for skill in requirement.get(
                    "skills",
                    []
                )

            ]

            if not required_skills:
                return candidates

            minimum_required = MatchClassifier.minimum_required(
                len(required_skills)
            )

            print("\nRequired Skills")

            for skill in required_skills:
                print("-", skill)

            print(
                f"\nMinimum Matches Required : {minimum_required}"
            )

            ############################################################
            # Skill Matching
            ############################################################

            filtered_candidates = []

            for candidate in candidates:

                candidate_skills = []

                if candidate.skills:

                    candidate_skills = [

                        s.strip().lower()

                        for s in candidate.skills.split(",")

                    ]

                ####################################################
                # DEBUG ONE CANDIDATE
                ####################################################

                print("\n--------------------------------")
                print("Candidate :", candidate.candidate_name)
                print("Candidate Skills :", candidate_skills)
                print("Required Skills :", required_skills)

                matched = []

                for req_skill in required_skills:

                    for cand_skill in candidate_skills:

                        if (

                            req_skill in cand_skill

                            or cand_skill in req_skill

                        ):

                            matched.append(req_skill)
                            break

                matched = list(set(matched))

                print("Matched :", matched)
                print("Matched Count :", len(matched))

                matched_count = len(matched)

                coverage = SkillCoverage.coverage_percentage(

                    matched_count,

                    len(required_skills)

                )

                match_level = MatchClassifier.classify(
                    coverage
                )

                if (

                    matched_count >= minimum_required

                    and coverage >= 40

                ):

                    candidate.skill_match_score = matched_count

                    candidate.skill_coverage = coverage

                    candidate.match_level = match_level

                    candidate.matched_skills = matched

                    filtered_candidates.append(candidate)

            ############################################################
            # SEARCH SUMMARY
            ############################################################

            print("\n" + "=" * 70)
            print("SEARCH SUMMARY")
            print("=" * 70)
            print(f"Semantic Top-K              : {len(top_candidate_ids)}")
            print(f"Candidates after SQL Filter : {len(candidates)}")
            print(f"Candidates after Skill Match: {len(filtered_candidates)}")
            print("=" * 70)

            ############################################################
            # Final Sorting
            ############################################################

            filtered_candidates.sort(

                key=lambda x: (

                    x.skill_coverage,

                    x.skill_match_score,

                    x.experience

                ),

                reverse=True

            )

            ############################################################
            # DATABASE FINISHED
            ############################################################

            print("\n" + "=" * 70)
            print("DATABASE SEARCH FINISHED")
            print("=" * 70)
            print(f"Candidates Returned : {len(filtered_candidates)}")

            print("\nTop 10 Candidates\n")

            for candidate in filtered_candidates[:10]:

                print(

                    f"{candidate.candidate_name}"

                    f" | Coverage={candidate.skill_coverage}%"

                    f" | Matches={candidate.skill_match_score}"

                    f" | Exp={candidate.experience}"

                    f" | {candidate.match_level}"

                )

            return filtered_candidates

        finally:

            db.close()