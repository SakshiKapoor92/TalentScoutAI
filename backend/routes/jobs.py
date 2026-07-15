from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.schemas.job_schema import Job
import backend.services.job_service as job_service

router = APIRouter()


# GET - Fetch all jobs
@router.get("/jobs")
def get_jobs(db: Session = Depends(get_db)):
    jobs = job_service.get_all_jobs(db)

    return [
        {
            "id": job.id,
            "job_title": job.job_title,
            "skills": job.skills.split(","),
            "experience": job.experience,
            "location": job.location,
        }
        for job in jobs
    ]


# GET - Fetch job by ID
@router.get("/jobs/{job_id}")
def get_job(job_id: int, db: Session = Depends(get_db)):
    job = job_service.get_job_by_id(job_id, db)

    if job is None:
        return {
            "message": "Job not found"
        }

    return {
        "id": job.id,
        "job_title": job.job_title,
        "skills": job.skills.split(","),
        "experience": job.experience,
        "location": job.location
    }


# POST - Create a new job
@router.post("/jobs")
def create_job(job: Job, db: Session = Depends(get_db)):
    new_job = job_service.create_job(job, db)

    return {
        "message": "Job created successfully",
        "job": {
            "id": new_job.id,
            "job_title": new_job.job_title,
            "skills": new_job.skills.split(","),
            "experience": new_job.experience,
            "location": new_job.location
        }
    }


# PUT - Update job
@router.put("/jobs/{job_id}")
def update_job(job_id: int, job: Job, db: Session = Depends(get_db)):
    updated_job = job_service.update_job(job_id, job, db)

    if updated_job is None:
        return {
            "message": "Job not found"
        }

    return {
        "message": "Job updated successfully",
        "job": {
            "id": updated_job.id,
            "job_title": updated_job.job_title,
            "skills": updated_job.skills.split(","),
            "experience": updated_job.experience,
            "location": updated_job.location
        }
    }


# DELETE - Delete job
@router.delete("/jobs/{job_id}")
def delete_job(job_id: int, db: Session = Depends(get_db)):
    deleted_job = job_service.delete_job(job_id, db)

    if deleted_job is None:
        return {
            "message": "Job not found"
        }

    return {
        "message": "Job deleted successfully",
        "deleted_job_id": job_id
    }