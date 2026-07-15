from backend.tools.requirement_parser_tool import RequirementParserTool


parser = RequirementParserTool()

result = parser.parse(
    """
Need a Senior Data Scientist with Python,
SQL, Machine Learning and AWS.
Minimum 5 years experience.
Bachelor's degree.
Location Bangalore.
"""
)

print(result)