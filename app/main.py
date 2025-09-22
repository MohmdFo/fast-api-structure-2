from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api import auth, users, fine_tune_jobs, tags
from app.container import Container
from app.core.deps import get_current_user

# Create FastAPI app
app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Set up CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create container and wire it
container = Container()
container.wire(modules=[
    "app.api.auth",
    "app.api.users", 
    "app.api.fine_tune_jobs",
    "app.api.tags",
    "app.core.deps"
])

# Include routers
app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])
app.include_router(users.router, prefix=f"{settings.API_V1_STR}/users", tags=["users"])
app.include_router(fine_tune_jobs.router, prefix=f"{settings.API_V1_STR}/fine-tune-jobs", tags=["fine-tune-jobs"])
app.include_router(tags.router, prefix=f"{settings.API_V1_STR}/tags", tags=["tags"])


@app.get("/")
def read_root():
    """Root endpoint."""
    return {"message": "Welcome to Fine Tune Gateway API"}


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
