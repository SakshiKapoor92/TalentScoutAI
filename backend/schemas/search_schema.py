from pydantic import BaseModel


class SearchRequest(BaseModel):
    prompt: str


class CandidateResult(BaseModel):

    # Ranking
    rank: int
    score: float
    match_level: str
    recommendation: str

    # Candidate
    candidate_name: str
    job_role: str
    experience: int

    # Contact
    skills: str

    # Education
    education: str | None = None
    university: str | None = None
    graduation_year: int | None = None

    # Location
    location: str | None = None

    # Company
    current_company: str | None = None

    # Salary
    current_ctc: int | None = None
    expected_ctc: int | None = None

    # Hiring
    notice_period: str | None = None

    # Certifications
    certifications: str | None = None

    # Social
    linkedin: str | None = None
    github: str | None = None

    # Resume
    resume_summary: str | None = None

    # Score Breakdown
    role_score: float
    mandatory_skill_score: float
    preferred_skill_score: float
    experience_score: float
    education_score: float
    location_score: float

    # AI Insights
    matched_skills: list[str]
    missing_skills: list[str]
    strengths: list[str]
    gaps: list[str]


class SearchResponse(BaseModel):
    candidates: list[CandidateResult]