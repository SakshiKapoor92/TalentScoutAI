from pydantic import BaseModel


class Job(BaseModel):
    job_title: str
    skills: list[str]
    experience: int
    location: str