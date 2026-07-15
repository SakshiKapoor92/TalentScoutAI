from backend.utils.confidence_calculator import ConfidenceCalculator

requirement = {
    "job_title": "Software Engineer",
    "mandatory_skills": ["Java", "Spring Boot", "Docker"],
    "experience": 5,
    "education": "",
    "location": ""
}

print(ConfidenceCalculator.calculate(requirement))