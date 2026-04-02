from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class JobApplicationCreate(BaseModel):
    company: str
    role: str
    status: str = "Applied"
    notes: Optional[str] = None

class JobApplicationUpdate(BaseModel):
    company: Optional[str] = None
    role: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None

class JobApplicationResponse(BaseModel):
    id: int
    company: str
    role: str
    status: str
    applied_date: datetime
    notes: Optional[str] = None

    class Config:
        from_attributes = True
