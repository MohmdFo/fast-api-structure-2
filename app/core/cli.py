"""
Core CLI commands for the FastAPI application.
"""

import typer
from typing import Optional
import subprocess
import sys
import os
from pathlib import Path

cli = typer.Typer(help="Core CLI commands for Fine Tune Gateway")


@cli.command()
def run(
    host: str = typer.Option("0.0.0.0", help="Host to bind to"),
    port: int = typer.Option(8000, help="Port to bind to"),
    reload: bool = typer.Option(True, help="Enable auto-reload"),
    log_level: str = typer.Option("info", help="Log level")
):
    """Run the FastAPI development server."""
    typer.echo(f"Starting FastAPI server on {host}:{port}")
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


@cli.command()
def test(
    coverage: bool = typer.Option(False, help="Run tests with coverage"),
    verbose: bool = typer.Option(False, help="Verbose output"),
    file: Optional[str] = typer.Option(None, help="Run specific test file")
):
    """Run tests."""
    cmd = ["pytest"]
    
    if coverage:
        cmd.extend(["--cov=app", "--cov-report=term-missing", "--cov-report=html"])
    
    if verbose:
        cmd.append("-v")
    
    if file:
        cmd.append(file)
    
    typer.echo(f"Running tests: {' '.join(cmd)}")
    subprocess.run(cmd)


@cli.command()
def db_upgrade():
    """Run database migrations."""
    typer.echo("Running database migrations...")
    subprocess.run(["alembic", "upgrade", "head"])


@cli.command()
def db_downgrade():
    """Rollback database migrations."""
    typer.echo("Rolling back database migrations...")
    subprocess.run(["alembic", "downgrade", "-1"])


@cli.command()
def db_revision(
    message: str = typer.Argument(..., help="Migration message"),
    autogenerate: bool = typer.Option(True, help="Auto-generate migration")
):
    """Create a new database migration."""
    cmd = ["alembic", "revision"]
    
    if autogenerate:
        cmd.extend(["--autogenerate", "-m", message])
    else:
        cmd.extend(["-m", message])
    
    typer.echo(f"Creating migration: {' '.join(cmd)}")
    subprocess.run(cmd)


@cli.command()
def db_history():
    """Show migration history."""
    typer.echo("Migration history:")
    subprocess.run(["alembic", "history"])


@cli.command()
def install():
    """Install dependencies."""
    typer.echo("Installing dependencies...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])


@cli.command()
def format_code():
    """Format code with black."""
    typer.echo("Formatting code...")
    subprocess.run(["black", "app", "tests", "manage.py", "run.py"])


@cli.command()
def lint():
    """Lint code with flake8."""
    typer.echo("Linting code...")
    subprocess.run(["flake8", "app", "tests", "manage.py", "run.py"])


@cli.command()
def clean():
    """Clean up temporary files."""
    typer.echo("Cleaning up...")
    
    # Remove __pycache__ directories
    for root, dirs, files in os.walk("."):
        for dir_name in dirs:
            if dir_name == "__pycache__":
                pycache_path = os.path.join(root, dir_name)
                typer.echo(f"Removing {pycache_path}")
                subprocess.run(["rm", "-rf", pycache_path])
    
    # Remove .pyc files
    subprocess.run(["find", ".", "-name", "*.pyc", "-delete"])
    
    # Remove test database
    if os.path.exists("test.db"):
        os.remove("test.db")
        typer.echo("Removed test.db")
    
    typer.echo("Cleanup complete!")


if __name__ == "__main__":
    cli()