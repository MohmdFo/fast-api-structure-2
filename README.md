# Fine Tune Gateway

A FastAPI-based microservice for managing fine-tuning jobs with clean architecture principles.

## Features

- **Clean Architecture**: Separation of concerns with service-repository pattern
- **JWT Authentication**: Secure user authentication with role-based access control
- **Database Support**: MySQL and PostgreSQL support with Alembic migrations
- **Dependency Injection**: Clean dependency management with dependency-injector
- **Comprehensive Testing**: Unit and integration tests with pytest
- **API Documentation**: Automatic OpenAPI/Swagger documentation
- **Type Safety**: Full type hints with Pydantic models

## Project Structure

```
fine-tune-gateway/
├── app/
│   ├── api/                    # API routes
│   │   ├── auth.py            # Authentication endpoints
│   │   ├── users.py           # User management endpoints
│   │   ├── fine_tune_jobs.py  # Fine-tune job endpoints
│   │   └── tags.py            # Tag management endpoints
│   ├── core/                  # Core configuration
│   │   ├── config.py          # Application settings
│   │   ├── security.py        # Security utilities
│   │   └── deps.py            # Dependency injection
│   ├── db/                    # Database configuration
│   │   ├── base.py            # Base model class
│   │   └── session.py         # Database session
│   ├── models/                # SQLAlchemy models
│   │   ├── user.py            # User model
│   │   ├── fine_tune_job.py   # Fine-tune job model
│   │   └── tag.py             # Tag model
│   ├── schemas/               # Pydantic schemas
│   │   ├── user.py            # User schemas
│   │   ├── fine_tune_job.py   # Fine-tune job schemas
│   │   └── tag.py             # Tag schemas
│   ├── services/              # Business logic
│   │   ├── user_service.py    # User service
│   │   ├── fine_tune_job_service.py  # Fine-tune job service
│   │   └── tag_service.py     # Tag service
│   ├── container.py           # Dependency injection container
│   └── main.py               # FastAPI application
├── tests/                     # Test files
├── migrations/                # Alembic migrations
├── requirements.txt           # Python dependencies
├── alembic.ini               # Alembic configuration
├── pytest.ini               # Pytest configuration
└── README.md                 # This file
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd fine-tune-gateway
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

5. **Set up database**:
   ```bash
   # Create database
   # Update .env with your database credentials
   
   # Run migrations
   alembic upgrade head
   ```

## Usage

### Running the Application

```bash
# Development server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Production server
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### API Documentation

Once the server is running, you can access:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/api/v1/openapi.json

### Database Migrations

```bash
# Create a new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migrations
alembic downgrade -1

# View migration history
alembic history
```

### Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_auth.py

# Run with verbose output
pytest -v
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login user
- `GET /api/v1/auth/me` - Get current user info

### Users (Admin only)
- `GET /api/v1/users/` - List all users
- `GET /api/v1/users/{user_id}` - Get user by ID
- `PUT /api/v1/users/{user_id}` - Update user
- `DELETE /api/v1/users/{user_id}` - Delete user

### Fine-tune Jobs
- `GET /api/v1/fine-tune-jobs/` - List user's fine-tune jobs
- `POST /api/v1/fine-tune-jobs/` - Create new fine-tune job
- `GET /api/v1/fine-tune-jobs/{job_id}` - Get fine-tune job by ID
- `PUT /api/v1/fine-tune-jobs/{job_id}` - Update fine-tune job
- `DELETE /api/v1/fine-tune-jobs/{job_id}` - Delete fine-tune job

### Tags
- `GET /api/v1/tags/` - List all tags
- `POST /api/v1/tags/` - Create new tag
- `GET /api/v1/tags/{tag_id}` - Get tag by ID
- `PUT /api/v1/tags/{tag_id}` - Update tag
- `DELETE /api/v1/tags/{tag_id}` - Delete tag

## Configuration

The application uses environment variables for configuration. See `env.example` for all available options.

### Database Configuration

The application supports both MySQL and PostgreSQL:

**MySQL**:
```env
DB=mysql
DB_USER=root
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=fine_tune_gateway
```

**PostgreSQL**:
```env
DB=postgresql
DB_USER=your_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=fine_tune_gateway
```

## Development

### Code Style

The project follows Python best practices:
- Type hints for all functions
- Pydantic models for data validation
- Clean architecture principles
- Comprehensive error handling
- Security best practices

### Adding New Features

1. Create models in `app/models/`
2. Create schemas in `app/schemas/`
3. Implement services in `app/services/`
4. Add API routes in `app/api/`
5. Write tests in `tests/`
6. Update migrations if needed

## Security

- JWT tokens for authentication
- Password hashing with bcrypt
- CORS protection
- Input validation with Pydantic
- SQL injection protection with SQLAlchemy ORM

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## License

This project is licensed under the MIT License.
