import re

from backend.ai.skill_loader import load_skills

# Load skills from skills.csv
SKILLS = load_skills()


def clean_resume(text: str) -> str:
    """
    Clean resume text before extracting skills.
    """

    # Handle NULL or empty resume
    if text is None:
        return ""

    # Convert non-string values to string
    if not isinstance(text, str):
        text = str(text)

    # Convert to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r"http\S+", " ", text)
    text = re.sub(r"www\S+", " ", text)

    # Remove email addresses
    text = re.sub(r"\S+@\S+", " ", text)

    # Keep letters, numbers, +, # and .
    text = re.sub(r"[^a-zA-Z0-9+#. ]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def extract_skills(text: str):
    """
    Extract skills using whole-word matching.
    """

    cleaned_text = clean_resume(text)

    # Return empty list if resume is empty
    if cleaned_text == "":
        return []

    found_skills = []

    for skill in SKILLS:

        pattern = r"\b" + re.escape(skill.lower()) + r"\b"

        if re.search(pattern, cleaned_text):
            found_skills.append(skill)

    # Remove duplicates and sort alphabetically
    return sorted(set(found_skills))