from pydantic import BaseModel
from typing import Optional, List, Dict, Any, TYPE_CHECKING
from datetime import datetime
from app.models.fine_tune_job import JobStatus

if TYPE_CHECKING:
    from app.schemas.tag import Tag


class FineTuneJobBase(BaseModel):
    """Base fine-tune job schema."""
    name: str
    description: Optional[str] = None
    model_name: str
    training_data: Dict[str, Any]


class FineTuneJobCreate(FineTuneJobBase):
    """Schema for creating a fine-tune job."""
    tag_ids: Optional[List[int]] = None


class FineTuneJobUpdate(BaseModel):
    """Schema for updating a fine-tune job."""
    name: Optional[str] = None
    description: Optional[str] = None
    model_name: Optional[str] = None
    training_data: Optional[Dict[str, Any]] = None
    status: Optional[JobStatus] = None
    progress: Optional[int] = None
    error_message: Optional[str] = None
    tag_ids: Optional[List[int]] = None


class FineTuneJobInDB(FineTuneJobBase):
    """Schema for fine-tune job in database."""
    id: int
    user_id: int
    status: JobStatus
    progress: int
    error_message: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class FineTuneJob(FineTuneJobBase):
    """Schema for fine-tune job response."""
    id: int
    user_id: int
    status: JobStatus
    progress: int
    error_message: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    tags: Optional[List["Tag"]] = None

    class Config:
        from_attributes = True


class FineTuneJobList(BaseModel):
    """Schema for paginated fine-tune job list."""
    items: List[FineTuneJob]
    total: int
    page: int
    size: int
    pages: int
