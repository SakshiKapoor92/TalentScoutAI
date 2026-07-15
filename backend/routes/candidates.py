from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.session import get_db
import backend.services.candidate_service as candidate_service

router = APIRouter()


@router.get("/candidates")
def get_candidates(db: Session = Depends(get_db)):

    candidates = candidate_service.get_all_candidates(db)

    return [
        {
            "id": candidate.id,
            "dataset_id": candidate.dataset_id,
            "job_role": candidate.job_role,
            "skills": candidate.skills,
            "experience": candidate.experience,
            "education": candidate.education,
        }
        for candidate in candidates
    ]


@router.get("/candidates/{candidate_id}")
def get_candidate(candidate_id: int, db: Session = Depends(get_db)):

    candidate = candidate_service.get_candidate_by_id(
        candidate_id,
        db,
    )

    if candidate is None:
        return {"message": "Candidate not found"}

    return {
        "id": candidate.id,
        "dataset_id": candidate.dataset_id,
        "job_role": candidate.job_role,
        "resume_text": candidate.resume_text,
        "skills": candidate.skills,
        "experience": candidate.experience,
        "education": candidate.education,
    }