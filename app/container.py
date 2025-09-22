from dependency_injector import containers, providers
from app.services.user_service import UserService
from app.services.fine_tune_job_service import FineTuneJobService
from app.services.tag_service import TagService


class Container(containers.DeclarativeContainer):
    """Dependency injection container."""
    
    # Services
    user_service = providers.Factory(UserService)
    fine_tune_job_service = providers.Factory(FineTuneJobService)
    tag_service = providers.Factory(TagService)
