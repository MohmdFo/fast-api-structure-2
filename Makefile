# Makefile for Fine Tune Gateway

.PHONY: help install dev test test-cov format lint clean run db-upgrade db-downgrade db-revision

help: ## Show this help message
	@echo "Fine Tune Gateway - Available commands:"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install dependencies with Poetry
	poetry install

dev: ## Run development server
	poetry run python manage.py run --reload

run: ## Run production server
	poetry run python manage.py run --no-reload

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

db-upgrade: ## Run database migrations
	poetry run python manage.py db-upgrade

db-downgrade: ## Rollback database migrations
	poetry run python manage.py db-downgrade

db-revision: ## Create new database migration (usage: make db-revision MESSAGE="your message")
	poetry run python manage.py db-revision "$(MESSAGE)" --autogenerate

db-history: ## Show migration history
	poetry run python manage.py db-history

# Docker commands (if needed)
docker-build: ## Build Docker image
	docker build -t fine-tune-gateway .

docker-run: ## Run Docker container
	docker run -p 8000:8000 fine-tune-gateway

# Setup commands
setup: install db-upgrade ## Initial setup (install deps and run migrations)
	@echo "Setup complete! Run 'make dev' to start the development server."
