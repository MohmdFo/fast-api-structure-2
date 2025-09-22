from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.schemas.tag import Tag, TagCreate, TagUpdate
from app.services.tag_service import TagService
from dependency_injector.wiring import Provide, inject

router = APIRouter()


@router.get("/", response_model=List[Tag])
@inject
def read_tags(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    tag_service: TagService = Depends(Provide["tag_service"])
):
    """Retrieve tags."""
    tags = tag_service.get_tags(db, skip=skip, limit=limit)
    return tags


@router.get("/{tag_id}", response_model=Tag)
@inject
def read_tag(
    tag_id: int,
    db: Session = Depends(get_db),
    tag_service: TagService = Depends(Provide["tag_service"])
):
    """Get a specific tag by ID."""
    tag = tag_service.get_tag_by_id(db, tag_id=tag_id)
    if tag is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tag not found"
        )
    return tag


@router.post("/", response_model=Tag, status_code=status.HTTP_201_CREATED)
@inject
def create_tag(
    tag: TagCreate,
    db: Session = Depends(get_db),
    tag_service: TagService = Depends(Provide["tag_service"])
):
    """Create a new tag."""
    return tag_service.create_tag(db, tag=tag)


@router.put("/{tag_id}", response_model=Tag)
@inject
def update_tag(
    tag_id: int,
    tag_update: TagUpdate,
    db: Session = Depends(get_db),
    tag_service: TagService = Depends(Provide["tag_service"])
):
    """Update a tag."""
    tag = tag_service.update_tag(db, tag_id=tag_id, tag_update=tag_update)
    if tag is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tag not found"
        )
    return tag


@router.delete("/{tag_id}")
@inject
def delete_tag(
    tag_id: int,
    db: Session = Depends(get_db),
    tag_service: TagService = Depends(Provide["tag_service"])
):
    """Delete a tag."""
    success = tag_service.delete_tag(db, tag_id=tag_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tag not found"
        )
    return {"message": "Tag deleted successfully"}
