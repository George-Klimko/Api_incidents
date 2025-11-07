from pydantic import BaseModel
from datetime import datetime
from .models import IncidentStatus, IncidentSource
from typing import Optional

class IncidentBase(BaseModel):
    description: str
    source: IncidentSource


class IncidentCreate(IncidentBase):
    pass


class IncidentUpdate(BaseModel):
    status: Optional[IncidentStatus] = None
    description: Optional[str] = None


class IncidentResponse(IncidentBase):
    id: int
    status: IncidentStatus
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class IncidentFilter(BaseModel):
    status: Optional[IncidentStatus] = None
    source: Optional[IncidentSource] = None