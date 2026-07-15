from backend.utils.semantic_skill_expander import SemanticSkillExpander


skills = [

    "Java",

    "AWS"

]

expanded = SemanticSkillExpander.expand(skills)

print(expanded)