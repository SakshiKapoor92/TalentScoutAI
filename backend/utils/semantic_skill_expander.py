from backend.ai.skill_graph import SKILL_GRAPH


class SemanticSkillExpander:

    @staticmethod
    def expand(skills):

        expanded = set()

        for skill in skills:

            expanded.add(skill)

            if skill in SKILL_GRAPH:

                expanded.update(
                    SKILL_GRAPH[skill]
                )

        return sorted(expanded)