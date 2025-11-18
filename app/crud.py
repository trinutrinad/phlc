from sqlalchemy.orm import Session
from . import models
from uuid import UUID

def create_job(db: Session, file_hash: str):
    job = models.Job(file_hash=file_hash, status='queued')
    db.add(job)
    db.commit()
    db.refresh(job)
    return job

def get_job_by_hash(db: Session, file_hash: str):
    return db.query(models.Job).filter(models.Job.file_hash==file_hash).first()

def get_job(db: Session, job_id: UUID):
    return db.query(models.Job).filter(models.Job.id==job_id).first()

def update_job_status(db: Session, job, **kwargs):
    for k,v in kwargs.items():
        setattr(job, k, v)
    db.add(job)
    db.commit()
    db.refresh(job)
    return job
