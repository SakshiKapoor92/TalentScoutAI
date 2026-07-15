from backend.agent_core.base_agent import BaseAgent

from backend.tools.database_search_tool import DatabaseSearchTool
from backend.tools.ranking_tool import RankingTool
from backend.tools.requirement_parser_tool import RequirementParserTool

from backend.ai.skill_expander import SkillExpander
from backend.services.analytics_service import AnalyticsService


class RecruiterAgent(BaseAgent):
    """
    Main AI Recruitment Agent

    Pipeline

    Recruiter Prompt
            ↓
        Cache Check
            ↓
     Local / Gemini Parser
            ↓
      Skill Expansion
            ↓
      Semantic Search
            ↓
          Ranking
            ↓
      Analytics Logging
    """

    def __init__(self):

        super().__init__()

        self.analytics = AnalyticsService()
        self.skill_expander = SkillExpander()

        self.tools.register(
            "requirement_parser",
            RequirementParserTool()
        )

        self.tools.register(
            "database_search",
            DatabaseSearchTool()
        )

        self.tools.register(
            "ranking",
            RankingTool()
        )

    def think(self, recruiter_prompt: str):

        print("\n" + "=" * 70)
        print("RECRUITER AGENT STARTED")
        print("=" * 70)

        parser = self.tools.get("requirement_parser")
        search_tool = self.tools.get("database_search")
        ranking_tool = self.tools.get("ranking")

        # ==========================================================
        # Parse Requirement
        # ==========================================================

        parser_result = parser.parse(recruiter_prompt)

        # ==========================================================
        # Parser Failure
        # ==========================================================

        if (
            parser_result is None
            or "requirement" not in parser_result
            or parser_result["requirement"] is None
        ):

            print("\n" + "=" * 70)
            print("REQUIREMENT PARSING FAILED")
            print("=" * 70)
            print("Unable to parse recruiter requirement.")
            print("Recruitment pipeline stopped.")
            print("=" * 70)

            return []

        requirement = parser_result["requirement"]

        cache_status = parser_result.get(
            "cache_status",
            "UNKNOWN"
        )

        parser_used = parser_result.get(
            "parser_used",
            "UNKNOWN"
        )

        confidence = parser_result.get(
            "confidence",
            0
        )

        print("\n" + "=" * 70)
        print("REQUIREMENT AFTER PARSER")
        print("=" * 70)
        print(requirement)

        # ==========================================================
        # Skill Expansion
        # ==========================================================

        requirement = self.skill_expander.expand(requirement)

        print("\n" + "=" * 70)
        print("REQUIREMENT AFTER SKILL EXPANSION")
        print("=" * 70)
        print(requirement)

        print("\nExpanded Mandatory Skills")

        for skill in requirement.get("mandatory_skills", []):

            print("-", skill)

        requirement["skills"] = (

            requirement.get("mandatory_skills", [])

            +

            requirement.get("preferred_skills", [])

        )

        print("\nFINAL REQUIREMENT SENT TO DATABASE SEARCH")

        print(requirement)

        # ==========================================================
        # Memory
        # ==========================================================

        self.memory.update(
            "requirement",
            requirement
        )

        # ==========================================================
        # Semantic Search
        # ==========================================================

        candidates = search_tool.search(
            requirement
        )

        print(
            f"\nSemantic Search Returned : {len(candidates)} candidates"
        )

        # ==========================================================
        # Ranking
        # ==========================================================

        ranked_candidates = ranking_tool.rank(
            candidates,
            requirement
        )

        print(
            f"\nRanking Completed : {len(ranked_candidates)} candidates"
        )

        # ==========================================================
        # TOP 10
        # ==========================================================

        print("\n" + "=" * 70)
        print("TOP 10 FINAL CANDIDATES")
        print("=" * 70)

        for i, item in enumerate(ranked_candidates[:10], start=1):

            candidate = item["candidate"]

            print(
                f"{i}. "
                f"{candidate.candidate_name}"
                f" | {candidate.job_role}"
                f" | Score={item['score']}"
                f" | {item['match_level']}"
            )

        # ==========================================================
        # Final Summary
        # ==========================================================

        print("\n" + "=" * 70)
        print("RECRUITMENT PIPELINE SUMMARY")
        print("=" * 70)
        print(f"Parser Used       : {parser_used}")
        print(f"Cache Status      : {cache_status}")
        print(f"Parser Confidence : {confidence}%")
        print(f"Semantic Returned : {len(candidates)}")
        print(f"Ranked Candidates : {len(ranked_candidates)}")
        print("=" * 70)

        # ==========================================================
        # Analytics
        # ==========================================================

        self.analytics.log_parser_usage(
            parser_used=parser_used,
            cache_status=cache_status,
            confidence=confidence,
            prompt=recruiter_prompt,
            semantic_candidates=len(candidates),
            final_candidates=len(ranked_candidates)
        )

        return ranked_candidates