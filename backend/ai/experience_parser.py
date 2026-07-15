import re
from datetime import datetime


CURRENT_YEAR = datetime.now().year


def extract_experience(text: str):
    """
    Extract total experience from resume using:
    1. Explicit mentions (e.g. 5 years)
    2. Employment date ranges (e.g. 2018-2022)
    """

    if text is None:
        return None

    text = str(text).lower()

    experiences = []

    # ------------------------------------
    # Method 1: Explicit experience
    # ------------------------------------

    patterns = [
        r"(\d+)\+?\s*(?:years|year|yrs|yr)\s*(?:of)?\s*experience",
        r"experience\s*(?:of)?\s*(\d+)\+?\s*(?:years|year|yrs|yr)",
        r"(\d+)\+?\s*(?:years|year|yrs|yr)"
    ]

    for pattern in patterns:

        matches = re.findall(pattern, text)

        for match in matches:
            try:
                experiences.append(int(match))
            except:
                pass

    # ------------------------------------
    # Method 2: Employment dates
    # Example:
    # 2018 - 2022
    # 2019 to 2024
    # ------------------------------------

    date_pattern = r"(20\d{2})\s*(?:-|to)\s*(20\d{2}|present)"

    matches = re.findall(date_pattern, text)

    total_years = 0

    for start, end in matches:

        start = int(start)

        if end == "present":
            end = CURRENT_YEAR
        else:
            end = int(end)

        if end >= start:
            total_years += end - start

    if total_years > 0:
        experiences.append(total_years)

    # ------------------------------------

    if experiences:
        return max(experiences)

    return None