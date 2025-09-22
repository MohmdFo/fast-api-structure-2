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


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(description="Fine Tune Gateway CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Run server command
    run_parser = subparsers.add_parser("run", help="Run the FastAPI development server")
    run_parser.add_argument("--host", default="0.0.0.0", help="Host to bind to")
    run_parser.add_argument("--port", type=int, default=8000, help="Port to bind to")
    run_parser.add_argument("--reload", action="store_true", help="Enable auto-reload")
    run_parser.add_argument("--log-level", default="info", help="Log level")
    
    # Test command
    test_parser = subparsers.add_parser("test", help="Run tests")
    test_parser.add_argument("--coverage", action="store_true", help="Run tests with coverage")
    test_parser.add_argument("--verbose", action="store_true", help="Verbose output")
    test_parser.add_argument("--file", help="Run specific test file")
    
    # Database commands
    subparsers.add_parser("db-upgrade", help="Run database migrations")
    subparsers.add_parser("db-downgrade", help="Rollback database migrations")
    subparsers.add_parser("db-history", help="Show migration history")
    
    # DB revision command
    revision_parser = subparsers.add_parser("db-revision", help="Create a new database migration")
    revision_parser.add_argument("message", help="Migration message")
    revision_parser.add_argument("--autogenerate", action="store_true", help="Auto-generate migration")
    
    # Other commands
    subparsers.add_parser("install", help="Install dependencies")
    subparsers.add_parser("format", help="Format code with black")
    subparsers.add_parser("lint", help="Lint code with flake8")
    subparsers.add_parser("clean", help="Clean up temporary files")
    
    args = parser.parse_args()
    
    if args.command == "run":
        run_server(args.host, args.port, args.reload, args.log_level)
    elif args.command == "test":
        run_tests(args.coverage, args.verbose, args.file)
    elif args.command == "db-upgrade":
        db_upgrade()
    elif args.command == "db-downgrade":
        db_downgrade()
    elif args.command == "db-revision":
        db_revision(args.message, args.autogenerate)
    elif args.command == "db-history":
        db_history()
    elif args.command == "install":
        install_deps()
    elif args.command == "format":
        format_code()
    elif args.command == "lint":
        lint_code()
    elif args.command == "clean":
        clean_files()
    else:
        parser.print_help()


# For compatibility with typer
cli = type('CLI', (), {'main': main})()