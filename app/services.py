import os
import hashlib
import pathlib
import pandas as pd
from sqlalchemy import text
from .db import engine, SessionLocal
from .crud import update_job_status
from sqlalchemy.exc import SQLAlchemyError

UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER', '/tmp/phlc_uploads')
pathlib.Path(UPLOAD_FOLDER).mkdir(parents=True, exist_ok=True)

def compute_sha256_bytes(b: bytes) -> str:
    h = hashlib.sha256()
    h.update(b)
    return h.hexdigest()

def process_uploaded_file(job_id, file_bytes, filename):
    # long-running processing: create table if not exists and insert rows
    db = SessionLocal()
    try:
        update_job_status(db, db.query.__self__.query, status='running')
    except Exception:
        # ignore
        pass

    try:
        # Read excel into DataFrame (if multiple sheets, take first)
        df = pd.read_excel(file_bytes, sheet_name=0)
        # sanitize table name from filename
        base = os.path.splitext(os.path.basename(filename))[0]
        table_name = f"phlc_{base}".lower().replace('-', '_').replace(' ', '_')
        # write df to sql; this will create table if not exists
        with engine.begin() as conn:
            # Use pandas to_sql (requires SQLAlchemy engine)
            df.to_sql(table_name, conn, if_exists='append', index=False)
            inserted = len(df)
        # update job
        db = SessionLocal()
        from .crud import get_job
        job = get_job(db, job_id)
        update_job_status(db, job, status='completed', table_name=table_name, inserted_count=inserted, message='OK')
    except Exception as e:
        db = SessionLocal()
        from .crud import get_job
        job = get_job(db, job_id)
        update_job_status(db, job, status='failed', message=str(e))
        raise
    finally:
        db.close()
