from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.schemas.user import User, UserUpdate
from app.services.user_service import UserService
from app.core.deps import get_current_superuser
from dependency_injector.wiring import Provide, inject

router = APIRouter()


@router.get("/", response_model=List[User])
@inject
def read_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    user_service: UserService = Depends(Provide["user_service"]),
    current_user: User = Depends(get_current_superuser)
):
    """Retrieve users. Only superusers can access this endpoint."""
    users = user_service.get_users(db, skip=skip, limit=limit)
    return users


@router.get("/{user_id}", response_model=User)
@inject
def read_user(
    user_id: int,
    db: Session = Depends(get_db),
    user_service: UserService = Depends(Provide["user_service"]),
    current_user: User = Depends(get_current_superuser)
):
    """Get a specific user by ID. Only superusers can access this endpoint."""
    user = user_service.get_user_by_id(db, user_id=user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user


@router.put("/{user_id}", response_model=User)
@inject
def update_user(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db),
    user_service: UserService = Depends(Provide["user_service"]),
    current_user: User = Depends(get_current_superuser)
):
    """Update a user. Only superusers can access this endpoint."""
    user = user_service.update_user(db, user_id=user_id, user_update=user_update)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user


@router.delete("/{user_id}")
@inject
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    user_service: UserService = Depends(Provide["user_service"]),
    current_user: User = Depends(get_current_superuser)
):
    """Delete a user. Only superusers can access this endpoint."""
    success = user_service.delete_user(db, user_id=user_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return {"message": "User deleted successfully"}
