from pydantic import BaseModel
from typing import Optional
from uuid import UUID

class IngestResponse(BaseModel):
    job_id: UUID
    message: str

class StatusResponse(BaseModel):
    job_id: UUID
    status: str
    inserted_count: Optional[int] = None
    message: Optional[str] = None
