from sqlalchemy import Column, Integer, String
from backend.database.connection import Base


# ==========================================================
# Job Table
# ==========================================================

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)

    job_title = Column(String)
    skills = Column(String)
    experience = Column(Integer)
    location = Column(String)


# ==========================================================
# Candidate Table
# ==========================================================

class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)

    # ------------------------------------------------------
    # Personal Information
    # ------------------------------------------------------

    candidate_name = Column(String)
    email = Column(String)
    phone = Column(String)

    # ------------------------------------------------------
    # Education
    # ------------------------------------------------------

    education = Column(String)
    university = Column(String)
    graduation_year = Column(Integer)

    # ------------------------------------------------------
    # Professional Information
    # ------------------------------------------------------

    job_role = Column(String)
    experience = Column(Integer)
    skills = Column(String)

    # ------------------------------------------------------
    # Location
    # ------------------------------------------------------

    location = Column(String)

    # ------------------------------------------------------
    # Employment Details
    # ------------------------------------------------------

    current_company = Column(String)

    current_ctc = Column(Integer)

    expected_ctc = Column(Integer)

    notice_period = Column(String)

    # ------------------------------------------------------
    # Certifications
    # ------------------------------------------------------

    certifications = Column(String)

    # ------------------------------------------------------
    # Social Profiles
    # ------------------------------------------------------

    linkedin = Column(String)

    github = Column(String)

    # ------------------------------------------------------
    # Resume
    # ------------------------------------------------------

    resume_summary = Column(String)

    resume_text = Column(String)

    resume_path = Column(String, nullable=True)

    # ------------------------------------------------------
    # Future Matching
    # ------------------------------------------------------

    job_id = Column(Integer, nullable=True)