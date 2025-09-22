from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, Enum
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.base import Base
import enum


class JobStatus(str, enum.Enum):
    """Fine-tune job status enum."""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class FineTuneJob(Base):
    """Fine-tune job model."""
    
    __tablename__ = "fine_tune_jobs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    model_name = Column(String(100), nullable=False)
    training_data = Column(Text, nullable=False)  # JSON string of training data
    status = Column(Enum(JobStatus), default=JobStatus.PENDING)
    progress = Column(Integer, default=0)  # 0-100
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="fine_tune_jobs")
    tags = relationship("Tag", secondary="job_tags", back_populates="fine_tune_jobs")
    
    def __repr__(self):
        return f"<FineTuneJob(id={self.id}, name='{self.name}', status='{self.status}')>"
