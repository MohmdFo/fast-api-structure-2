# Makefile for Fine Tune Gateway

.PHONY: help install dev test test-cov format lint clean run db-upgrade db-downgrade db-revision

help: ## Show this help message
	@echo "Fine Tune Gateway - Available commands:"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install dependencies with Poetry
	poetry install

dev: ## Run development server
	poetry run python manage.py runserver --reload

run: ## Run production server
	poetry run python manage.py runserver

test: ## Run tests
	poetry run python manage.py test

test-cov: ## Run tests with coverage
	poetry run python manage.py test --coverage

format: ## Format code with black
	poetry run python manage.py format

lint: ## Lint code with flake8
	poetry run python manage.py lint

clean: ## Clean up temporary files
	poetry run python manage.py clean

migrate: ## Run database migrations
	poetry run python manage.py migrate

migrate-rollback: ## Rollback database migrations
	poetry run python manage.py migrate-rollback

makemigrations: ## Create new database migration (usage: make makemigrations MESSAGE="your message")
	poetry run python manage.py makemigrations "$(MESSAGE)" --autogenerate

migrate-history: ## Show migration history
	poetry run python manage.py migrate-history

shell: ## Start Python shell with app context
	poetry run python manage.py shell

check: ## Check for common problems
	poetry run python manage.py check

# Docker commands (if needed)
docker-build: ## Build Docker image
	docker build -t fine-tune-gateway .

docker-run: ## Run Docker container
	docker run -p 8000:8000 fine-tune-gateway

# Setup commands
setup: install migrate ## Initial setup (install deps and run migrations)
	@echo "Setup complete! Run 'make dev' to start the development server."
