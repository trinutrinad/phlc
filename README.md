# PHLC FastAPI Ingestion Service

Project structure:
```
phlc/
  application.py
  .env.example
  requirements.txt
  app/
    __init__.py
    api.py
    db.py
    models.py
    schemas.py
    crud.py
    services.py
```

## Quick start

1. Create a Python 3.10+ virtualenv
2. pip install -r requirements.txt
3. Copy `.env.example` to `.env` and update DATABASE_URL
4. Create PostgreSQL database user and DB from DATABASE_URL
5. Run the app:
   `uvicorn application:app --reload --port 8000`

## Endpoints
- POST /api/ingest — multipart/form-data file upload; returns `job_id` immediately
- GET /api/status/{job_id} — check job status and inserted record count

Notes:
- The ingestion calculates SHA-256 of the file to detect duplicates.
- Background processing uses FastAPI `BackgroundTasks`. For production, replace with Celery/RQ/Step Functions.
