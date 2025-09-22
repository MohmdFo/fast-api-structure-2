from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta
from app.db.session import get_db
from app.schemas.user import User, UserCreate, Token, TokenPayload
from app.services.user_service import UserService
from app.core.security import create_access_token, verify_token
from app.core.config import settings
from dependency_injector.wiring import Provide, inject

router = APIRouter()


@router.post("/register", response_model=User, status_code=status.HTTP_201_CREATED)
@inject
def register(
    user: UserCreate,
    db: Session = Depends(get_db),
    user_service: UserService = Depends(Provide["user_service"])
):
    """Register a new user."""
    return user_service.create_user(db, user)


@router.post("/login", response_model=Token)
@inject
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
    user_service: UserService = Depends(Provide["user_service"])
):
    """Login user and return access token."""
    user = user_service.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/me", response_model=User)
@inject
def read_users_me(
    current_user: User = Depends(Provide["current_user"])
):
    """Get current user information."""
    return current_user
