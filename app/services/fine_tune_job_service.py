from sqlalchemy.orm import Session
from typing import Optional, List, Dict, Any
from app.models.fine_tune_job import FineTuneJob, JobStatus
from app.models.tag import Tag
from app.schemas.fine_tune_job import FineTuneJobCreate, FineTuneJobUpdate
from fastapi import HTTPException, status


class FineTuneJobService:
    """Fine-tune job service for business logic."""
    
    def get_job_by_id(self, db: Session, job_id: int, user_id: int) -> Optional[FineTuneJob]:
        """Get fine-tune job by ID for specific user."""
        return db.query(FineTuneJob).filter(
            FineTuneJob.id == job_id,
            FineTuneJob.user_id == user_id
        ).first()
    
    def get_jobs(self, db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[FineTuneJob]:
        """Get list of fine-tune jobs for user with pagination."""
        return db.query(FineTuneJob).filter(
            FineTuneJob.user_id == user_id
        ).offset(skip).limit(limit).all()
    
    def get_jobs_by_status(self, db: Session, user_id: int, status: JobStatus, skip: int = 0, limit: int = 100) -> List[FineTuneJob]:
        """Get fine-tune jobs by status for user."""
        return db.query(FineTuneJob).filter(
            FineTuneJob.user_id == user_id,
            FineTuneJob.status == status
        ).offset(skip).limit(limit).all()
    
    def create_job(self, db: Session, job: FineTuneJobCreate, user_id: int) -> FineTuneJob:
        """Create a new fine-tune job."""
        # Get tags if provided
        tags = []
        if job.tag_ids:
            tags = db.query(Tag).filter(Tag.id.in_(job.tag_ids)).all()
        
        # Create new job
        db_job = FineTuneJob(
            name=job.name,
            description=job.description,
            model_name=job.model_name,
            training_data=job.training_data,
            user_id=user_id,
            status=JobStatus.PENDING
        )
        
        # Add tags
        if tags:
            db_job.tags = tags
        
        db.add(db_job)
        db.commit()
        db.refresh(db_job)
        return db_job
    
    def update_job(self, db: Session, job_id: int, job_update: FineTuneJobUpdate, user_id: int) -> Optional[FineTuneJob]:
        """Update fine-tune job."""
        db_job = self.get_job_by_id(db, job_id, user_id)
        if not db_job:
            return None
        
        update_data = job_update.dict(exclude_unset=True)
        
        # Handle tags update
        if "tag_ids" in update_data:
            tag_ids = update_data.pop("tag_ids")
            if tag_ids is not None:
                tags = db.query(Tag).filter(Tag.id.in_(tag_ids)).all()
                db_job.tags = tags
        
        for field, value in update_data.items():
            setattr(db_job, field, value)
        
        db.commit()
        db.refresh(db_job)
        return db_job
    
    def delete_job(self, db: Session, job_id: int, user_id: int) -> bool:
        """Delete fine-tune job."""
        db_job = self.get_job_by_id(db, job_id, user_id)
        if not db_job:
            return False
        
        db.delete(db_job)
        db.commit()
        return True
    
    def update_job_status(self, db: Session, job_id: int, status: JobStatus, user_id: int, progress: int = None, error_message: str = None) -> Optional[FineTuneJob]:
        """Update job status and progress."""
        db_job = self.get_job_by_id(db, job_id, user_id)
        if not db_job:
            return None
        
        db_job.status = status
        if progress is not None:
            db_job.progress = progress
        if error_message is not None:
            db_job.error_message = error_message
        
        if status == JobStatus.COMPLETED:
            from datetime import datetime
            db_job.completed_at = datetime.utcnow()
        
        db.commit()
        db.refresh(db_job)
        return db_job
