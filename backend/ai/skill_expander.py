from backend.ai.skill_dictionary import SKILL_SYNONYMS
from backend.ai.skill_knowledge_base import SKILL_KNOWLEDGE


class SkillExpander:

    def expand(self, requirement):

        mandatory = requirement.get(
            "mandatory_skills",
            []
        )

        expanded_skills = []
        skill_groups = []

        print("\n========== SKILL EXPANSION ==========")

        for skill in mandatory:

            canonical = skill.strip()
            canonical_key = canonical.lower()

            print(f"\nInput Skill : {canonical}")

            aliases = []

            # -----------------------------------------
            # Original Skill
            # -----------------------------------------

            aliases.append(canonical_key)

            # -----------------------------------------
            # Synonyms
            # -----------------------------------------

            synonyms = SKILL_SYNONYMS.get(
                canonical_key,
                []
            )

            if synonyms:

                print("Synonyms Added:")

            for synonym in synonyms:

                synonym_key = synonym.lower().strip()

                if synonym_key not in aliases:

                    aliases.append(synonym_key)

                    print(f"  - {synonym}")

            # -----------------------------------------
            # Knowledge Expansion
            # -----------------------------------------

            knowledge = SKILL_KNOWLEDGE.get(
                canonical_key,
                []
            )

            if knowledge:

                print("Knowledge Added:")

            for tech in knowledge:

                tech_key = tech.lower().strip()

                if tech_key not in aliases:

                    aliases.append(tech_key)

                    print(f"  - {tech}")

            # -----------------------------------------
            # Store Skill Group
            # -----------------------------------------

            skill_groups.append({

                "name": canonical,

                "aliases": aliases

            })

            # -----------------------------------------
            # Expanded Search Skills
            # (for semantic search only)
            # -----------------------------------------

            for alias in aliases:

                if alias not in expanded_skills:

                    expanded_skills.append(alias)

        # -----------------------------------------
        # Remove generic parent concepts
        # -----------------------------------------

        generic = {

            "machine learning",
            "artificial intelligence",
            "backend",
            "frontend"

        }

        expanded_skills = [

            skill

            for skill in expanded_skills

            if skill not in generic

        ]

        requirement["mandatory_skills"] = expanded_skills

        requirement["skill_groups"] = skill_groups

        print("\nExpanded Mandatory Skills")

        for skill in expanded_skills:

            print("-", skill)

        print("\nSkill Groups")

        for group in skill_groups:

            print(
                f"{group['name']} -> {group['aliases']}"
            )

        print("=" * 45)

        return requirement