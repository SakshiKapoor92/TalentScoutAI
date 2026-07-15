from backend.ai.experience_parser import extract_experience


samples = [

"""
Python Developer

Having 6 years of experience.
""",

"""
Infosys

Software Engineer

2018 - 2022
""",

"""
Senior Engineer

2017 to Present
""",

"""
Worked at TCS

Jan 2019 - Present
"""
]


for sample in samples:

    print("=" * 60)

    print(sample)

    print()

    print("Detected Experience :", extract_experience(sample))