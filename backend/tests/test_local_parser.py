from backend.parsers.local_requirement_parser import LocalRequirementParser


parser = LocalRequirementParser()

tests = [

    "Need Java Developer with 3 years experience",

    "Looking for Python Developer in Bangalore",

    "Need Data Scientist with SQL AWS Machine Learning",

    "Need HR Executive with MBA",

    "Need Business Analyst in Pune with Power BI"

]

for test in tests:

    print("=" * 60)

    print(test)

    print(parser.parse(test))