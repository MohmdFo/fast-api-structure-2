"""
Core CLI commands for the FastAPI application.
"""

import subprocess
import sys
import os
import argparse
from pathlib import Path


def run_server(host="0.0.0.0", port=8000, reload=True, log_level="info"):
    """Run the FastAPI development server."""
    print(f"Starting FastAPI server on {host}:{port}")
    cmd = [
        "uvicorn", 
        "app.main:app", 
        "--host", host, 
        "--port", str(port),
        "--log-level", log_level
    ]
    if reload:
        cmd.append("--reload")
    
    subprocess.run(cmd)


def run_tests(coverage=False, verbose=False, file=None):
    """Run tests."""
    cmd = ["pytest"]
    
    if coverage:
        cmd.extend(["--cov=app", "--cov-report=term-missing", "--cov-report=html"])
    
    if verbose:
        cmd.append("-v")
    
    if file:
        cmd.append(file)
    
    print(f"Running tests: {' '.join(cmd)}")
    subprocess.run(cmd)


def db_upgrade():
    """Run database migrations."""
    print("Running database migrations...")
    subprocess.run(["alembic", "upgrade", "head"])


def db_downgrade():
    """Rollback database migrations."""
    print("Rolling back database migrations...")
    subprocess.run(["alembic", "downgrade", "-1"])


def db_revision(message, autogenerate=True):
    """Create a new database migration."""
    cmd = ["alembic", "revision"]
    
    if autogenerate:
        cmd.extend(["--autogenerate", "-m", message])
    else:
        cmd.extend(["-m", message])
    
    print(f"Creating migration: {' '.join(cmd)}")
    subprocess.run(cmd)


def db_history():
    """Show migration history."""
    print("Migration history:")
    subprocess.run(["alembic", "history"])


def install_deps():
    """Install dependencies."""
    print("Installing dependencies...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])


def format_code():
    """Format code with black."""
    print("Formatting code...")
    subprocess.run(["black", "app", "tests", "manage.py", "run.py"])


def lint_code():
    """Lint code with flake8."""
    print("Linting code...")
    subprocess.run(["flake8", "app", "tests", "manage.py", "run.py"])


def clean_files():
    """Clean up temporary files."""
    print("Cleaning up...")
    
    # Remove __pycache__ directories
    for root, dirs, files in os.walk("."):
        for dir_name in dirs:
            if dir_name == "__pycache__":
                pycache_path = os.path.join(root, dir_name)
                print(f"Removing {pycache_path}")
                subprocess.run(["rm", "-rf", pycache_path])
    
    # Remove .pyc files
    subprocess.run(["find", ".", "-name", "*.pyc", "-delete"])
    
    # Remove test database
    if os.path.exists("test.db"):
        os.remove("test.db")
        print("Removed test.db")
    
    print("Cleanup complete!")


def start_shell():
    """Start Python shell with app context (Django-style)."""
    print("Starting Python shell with app context...")
    print("Available: app, settings, db, User, FineTuneJob, Tag")
    
    # Import app modules for shell context
    import code
    from app.core.config import settings
    from app.db.session import SessionLocal
    from app.models.user import User
    from app.models.fine_tune_job import FineTuneJob
    from app.models.tag import Tag
    
    # Create shell context
    shell_context = {
        'app': __import__('app'),
        'settings': settings,
        'db': SessionLocal(),
        'User': User,
        'FineTuneJob': FineTuneJob,
        'Tag': Tag,
    }
    
    # Start interactive shell
    code.interact(local=shell_context)


def check_system():
    """Check for common problems (Django-style)."""
    print("Checking system for common problems...")
    
    issues = []
    
    # Check Python version
    if sys.version_info < (3, 9):
        issues.append("Python version should be 3.9 or higher")
    
    # Check if .env file exists
    if not os.path.exists(".env"):
        issues.append("No .env file found. Copy env.example to .env and configure it.")
    
    # Check if database is accessible
    try:
        from app.core.config import get_database_url
        from sqlalchemy import create_engine
        engine = create_engine(get_database_url())
        with engine.connect() as conn:
            conn.execute("SELECT 1")
    except Exception as e:
        issues.append(f"Database connection failed: {e}")
    
    # Check if migrations are up to date
    try:
        result = subprocess.run(["alembic", "current"], capture_output=True, text=True)
        if result.returncode != 0:
            issues.append("Alembic not properly configured")
    except Exception as e:
        issues.append(f"Could not check migration status: {e}")
    
    if issues:
        print("❌ Issues found:")
        for issue in issues:
            print(f"  - {issue}")
    else:
        print("✅ No issues found. System looks good!")


def collect_static():
    """Collect static files (placeholder for Django-style command)."""
    print("Collecting static files...")
    print("Note: This is a placeholder command. FastAPI doesn't have static file collection like Django.")
    print("For static files, serve them directly with FastAPI's StaticFiles or use a reverse proxy like Nginx.")


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(description="Fine Tune Gateway CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Run server command (Django: runserver)
    runserver_parser = subparsers.add_parser("runserver", help="Run the FastAPI development server")
    runserver_parser.add_argument("--host", default="0.0.0.0", help="Host to bind to")
    runserver_parser.add_argument("--port", type=int, default=8000, help="Port to bind to")
    runserver_parser.add_argument("--reload", action="store_true", help="Enable auto-reload")
    runserver_parser.add_argument("--log-level", default="info", help="Log level")
    
    # Test command (Django: test)
    test_parser = subparsers.add_parser("test", help="Run tests")
    test_parser.add_argument("--coverage", action="store_true", help="Run tests with coverage")
    test_parser.add_argument("--verbose", action="store_true", help="Verbose output")
    test_parser.add_argument("--file", help="Run specific test file")
    
    # Database commands (Django: migrate, makemigrations)
    subparsers.add_parser("migrate", help="Run database migrations")
    subparsers.add_parser("migrate-rollback", help="Rollback database migrations")
    subparsers.add_parser("migrate-history", help="Show migration history")
    
    # DB revision command (Django: makemigrations)
    makemigrations_parser = subparsers.add_parser("makemigrations", help="Create a new database migration")
    makemigrations_parser.add_argument("message", help="Migration message")
    makemigrations_parser.add_argument("--autogenerate", action="store_true", help="Auto-generate migration")
    
    # Other commands (Django-style)
    subparsers.add_parser("install", help="Install dependencies")
    subparsers.add_parser("format", help="Format code with black")
    subparsers.add_parser("lint", help="Lint code with flake8")
    subparsers.add_parser("clean", help="Clean up temporary files")
    subparsers.add_parser("shell", help="Start Python shell with app context")
    subparsers.add_parser("check", help="Check for common problems")
    subparsers.add_parser("collectstatic", help="Collect static files (placeholder)")
    
    args = parser.parse_args()
    
    if args.command == "runserver":
        run_server(args.host, args.port, args.reload, args.log_level)
    elif args.command == "test":
        run_tests(args.coverage, args.verbose, args.file)
    elif args.command == "migrate":
        db_upgrade()
    elif args.command == "migrate-rollback":
        db_downgrade()
    elif args.command == "makemigrations":
        db_revision(args.message, args.autogenerate)
    elif args.command == "migrate-history":
        db_history()
    elif args.command == "install":
        install_deps()
    elif args.command == "format":
        format_code()
    elif args.command == "lint":
        lint_code()
    elif args.command == "clean":
        clean_files()
    elif args.command == "shell":
        start_shell()
    elif args.command == "check":
        check_system()
    elif args.command == "collectstatic":
        collect_static()
    else:
        parser.print_help()


# For compatibility with typer
cli = type('CLI', (), {'main': main})()