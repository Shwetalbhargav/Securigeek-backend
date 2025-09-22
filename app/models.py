from typing import Optional, Literal
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime, timezone

Status = Literal["open", "in_progress", "closed"]
Priority = Literal["low", "medium", "high"]

def utc_now() -> datetime:
    return datetime.now(timezone.utc)

class IssueBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=500)
    description: Optional[str] = None
    status: Status = Field(default="open")
    priority: Priority = Field(default="medium")
    assignee: Optional[str] = None

class IssueCreate(IssueBase):
    pass

class IssueUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=500)
    description: Optional[str] = None
    status: Optional[Status] = None
    priority: Optional[Priority] = None
    assignee: Optional[str] = None

class IssueDB(IssueBase):
    # Expose our integer PK (`id`) and audit fields
    id: int
    createdAt: datetime = Field(default_factory=utc_now)
    updatedAt: datetime = Field(default_factory=utc_now)

    model_config = ConfigDict(from_attributes=True)
