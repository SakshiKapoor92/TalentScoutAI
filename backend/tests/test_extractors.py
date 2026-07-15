from backend.parsers.experience_extractor import ExperienceExtractor
from backend.parsers.education_extractor import EducationExtractor
from backend.parsers.location_extractor import LocationExtractor


print(
    ExperienceExtractor.extract(
        "Need Java Developer with 5 years experience"
    )
)

print(
    EducationExtractor.extract(
        "MBA candidate preferred"
    )
)

print(
    LocationExtractor.extract(
        "Need developer from Bangalore"
    )
)