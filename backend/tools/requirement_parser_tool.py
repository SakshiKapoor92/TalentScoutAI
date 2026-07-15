from backend.utils.requirement_validator import RequirementValidator
from backend.parsers.local_requirement_parser import LocalRequirementParser
from backend.parsers.gemini_requirement_parser import GeminiRequirementParser
from backend.cache.parser_cache import ParserCache


class RequirementParserTool:

    def __init__(self):

        self.local_parser = LocalRequirementParser()
        self.gemini_parser = GeminiRequirementParser()
        self.cache = ParserCache()

    def parse(self, prompt: str):

        print("\n")
        print("=" * 70)
        print("REQUIREMENT PARSER STARTED")
        print("=" * 70)

        print("\nRecruiter Prompt:")
        print(prompt)

        # =====================================================
        # CACHE CHECK
        # =====================================================

        cached = self.cache.get(prompt)

        if cached:

            print("\nCache Status : HIT")
            print("Returning Cached Requirement")

            print("\nFINAL PARSED REQUIREMENT")
            print(cached)

            return {

                "requirement": cached,

                "cache_status": "HIT",

                "parser_used": "CACHE",

                "confidence": 100

            }

        print("\nCache Status : MISS")

        # =====================================================
        # LOCAL PARSER
        # =====================================================

        local_requirement = self.local_parser.parse(prompt)

        confidence = local_requirement.get("confidence", 0)

        print("\n------------- LOCAL PARSER OUTPUT -------------")

        print("Role               :", local_requirement.get("job_title"))
        print("Mandatory Skills   :", local_requirement.get("mandatory_skills"))
        print("Preferred Skills   :", local_requirement.get("preferred_skills"))
        print("Experience         :", local_requirement.get("experience"))
        print("Education          :", local_requirement.get("education"))
        print("Location           :", local_requirement.get("location"))
        print("Confidence         :", confidence)

        print("-----------------------------------------------")

        # =====================================================
        # HYBRID DECISION
        # =====================================================

        if confidence >= 40:

            print("\nDecision : LOCAL PARSER")

            requirement = local_requirement

            requirement["parser_used"] = "Local Parser"

            parser_used = "LOCAL"

        else:

            print("\nDecision : GEMINI PARSER")

            requirement = self.gemini_parser.parse(prompt)

            requirement["parser_used"] = "Gemini Parser"

            parser_used = "GEMINI"

            # Gemini parsed successfully
            confidence = 100

        # =====================================================
        # VALIDATION
        # =====================================================

        validation = RequirementValidator.validate(requirement)

        if not validation["valid"]:

            print("\nRequirement Validation Failed")

            for error in validation["errors"]:
                print("-", error)

            return {

                "error": validation["errors"][0]

            }

        print("\nRequirement Validation Passed")

        # =====================================================
        # SAVE CACHE
        # =====================================================

        self.cache.save(
            prompt,
            requirement
        )

        print("\nRequirement Stored In Cache")

        # =====================================================
        # FINAL OUTPUT
        # =====================================================

        print("\n")
        print("=" * 70)
        print("FINAL PARSED REQUIREMENT")
        print("=" * 70)

        print("Parser Used      :", requirement.get("parser_used"))
        print("Job Role         :", requirement.get("job_title"))
        print("Mandatory Skills :", requirement.get("mandatory_skills"))
        print("Preferred Skills :", requirement.get("preferred_skills"))
        print("Experience       :", requirement.get("experience"))
        print("Education        :", requirement.get("education"))
        print("Location         :", requirement.get("location"))

        print("=" * 70)

        return {

            "requirement": requirement,

            "cache_status": "MISS",

            "parser_used": parser_used,

            "confidence": confidence

        }