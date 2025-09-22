from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class TagBase(BaseModel):
    """Base tag schema."""
    name: str
    description: Optional[str] = None
    color: Optional[str] = None


class TagCreate(TagBase):
    """Schema for creating a tag."""
    pass


class TagUpdate(BaseModel):
    """Schema for updating a tag."""
    name: Optional[str] = None
    description: Optional[str] = None
    color: Optional[str] = None


class TagInDB(TagBase):
    """Schema for tag in database."""
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class Tag(TagBase):
    """Schema for tag response."""
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
