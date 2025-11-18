from fastapi import APIRouter, UploadFile, File, BackgroundTasks, Depends, HTTPException
from . import services, crud
from .db import SessionLocal, init_db
from .schemas import IngestResponse, StatusResponse
import io
from sqlalchemy.orm import Session
from uuid import UUID

router = APIRouter()

# initialize DB on startup (simple)
init_db()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/ingest', response_model=IngestResponse)
async def ingest(file: UploadFile = File(...), background_tasks: BackgroundTasks = None, db: Session = Depends(get_db)):
    # read file bytes
    contents = await file.read()
    file_hash = services.compute_sha256_bytes(contents)
    # check duplicate
    existing = crud.get_job_by_hash(db, file_hash)
    if existing:
        raise HTTPException(status_code=400, detail='This file has already been ingested (duplicate).')
    # create job
    job = crud.create_job(db, file_hash=file_hash)
    # schedule background processing
    # We pass bytes wrapped in a BytesIO to pandas
    bio = io.BytesIO(contents)
    background_tasks.add_task(services.process_uploaded_file, job.id, bio, file.filename)
    return IngestResponse(job_id=job.id, message='Ingestion started')

@router.get('/status/{job_id}', response_model=StatusResponse)
def status(job_id: UUID, db: Session = Depends(get_db)):
    job = crud.get_job(db, job_id)
    if not job:
        raise HTTPException(status_code=404, detail='Job not found')
    return StatusResponse(job_id=job.id, status=job.status, inserted_count=job.inserted_count, message=job.message)
