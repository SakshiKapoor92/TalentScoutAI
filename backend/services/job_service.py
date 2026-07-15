from sqlalchemy.orm import Session
from backend.database.models import Job


def get_all_jobs(db: Session):
    return db.query(Job).all()


def get_job_by_id(job_id: int, db: Session):
    return db.query(Job).filter(Job.id == job_id).first()


def create_job(job_data, db: Session):
    new_job = Job(
        job_title=job_data.job_title,
        skills=",".join(job_data.skills),
        experience=job_data.experience,
        location=job_data.location,
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return new_job


def update_job(job_id: int, job_data, db: Session):
    existing_job = db.query(Job).filter(Job.id == job_id).first()

    if existing_job is None:
        return None

    existing_job.job_title = job_data.job_title
    existing_job.skills = ",".join(job_data.skills)
    existing_job.experience = job_data.experience
    existing_job.location = job_data.location

    db.commit()
    db.refresh(existing_job)

    return existing_job


def delete_job(job_id: int, db: Session):
    job = db.query(Job).filter(Job.id == job_id).first()

    if job is None:
        return None

    db.delete(job)
    db.commit()

    return job