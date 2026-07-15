from pydantic import BaseModel


class CandidateResponse(BaseModel):

    id: int
    dataset_id: str
    job_role: str
    resume_text: str
    skills: str | None = None
    experience: int | None = None
    education: str | None = None