from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.schemas.fine_tune_job import FineTuneJob, FineTuneJobCreate, FineTuneJobUpdate, FineTuneJobList
from app.schemas.user import User
from app.services.fine_tune_job_service import FineTuneJobService
from app.core.deps import get_current_active_user
from dependency_injector.wiring import Provide, inject

router = APIRouter()


@router.get("/", response_model=FineTuneJobList)
@inject
def read_fine_tune_jobs(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    fine_tune_job_service: FineTuneJobService = Depends(Provide["fine_tune_job_service"]),
    current_user: User = Depends(get_current_active_user)
):
    """Retrieve fine-tune jobs for the current user."""
    jobs = fine_tune_job_service.get_jobs(db, user_id=current_user.id, skip=skip, limit=limit)
    total = len(jobs)  # In a real app, you'd want a count query
    pages = (total + limit - 1) // limit
    
    return FineTuneJobList(
        items=jobs,
        total=total,
        page=skip // limit + 1,
        size=limit,
        pages=pages
    )


@router.get("/{job_id}", response_model=FineTuneJob)
@inject
def read_fine_tune_job(
    job_id: int,
    db: Session = Depends(get_db),
    fine_tune_job_service: FineTuneJobService = Depends(Provide["fine_tune_job_service"]),
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific fine-tune job by ID."""
    job = fine_tune_job_service.get_job_by_id(db, job_id=job_id, user_id=current_user.id)
    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Fine-tune job not found"
        )
    return job


@router.post("/", response_model=FineTuneJob, status_code=status.HTTP_201_CREATED)
@inject
def create_fine_tune_job(
    job: FineTuneJobCreate,
    db: Session = Depends(get_db),
    fine_tune_job_service: FineTuneJobService = Depends(Provide["fine_tune_job_service"]),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new fine-tune job."""
    return fine_tune_job_service.create_job(db, job=job, user_id=current_user.id)


@router.put("/{job_id}", response_model=FineTuneJob)
@inject
def update_fine_tune_job(
    job_id: int,
    job_update: FineTuneJobUpdate,
    db: Session = Depends(get_db),
    fine_tune_job_service: FineTuneJobService = Depends(Provide["fine_tune_job_service"]),
    current_user: User = Depends(get_current_active_user)
):
    """Update a fine-tune job."""
    job = fine_tune_job_service.update_job(db, job_id=job_id, job_update=job_update, user_id=current_user.id)
    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Fine-tune job not found"
        )
    return job


@router.delete("/{job_id}")
@inject
def delete_fine_tune_job(
    job_id: int,
    db: Session = Depends(get_db),
    fine_tune_job_service: FineTuneJobService = Depends(Provide["fine_tune_job_service"]),
    current_user: User = Depends(get_current_active_user)
):
    """Delete a fine-tune job."""
    success = fine_tune_job_service.delete_job(db, job_id=job_id, user_id=current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Fine-tune job not found"
        )
    return {"message": "Fine-tune job deleted successfully"}
