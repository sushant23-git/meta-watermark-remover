.PHONY: help setup install build up down logs test lint format clean docs

help:
	@echo "Available commands:"
	@echo "  make setup      - Setup development environment"
	@echo "  make install    - Install dependencies"
	@echo "  make build      - Build Docker images"
	@echo "  make up         - Start services with docker-compose"
	@echo "  make down       - Stop services"
	@echo "  make logs       - View service logs"
	@echo "  make test       - Run tests"
	@echo "  make lint       - Run linters"
	@echo "  make format     - Format code"
	@echo "  make clean      - Clean up build artifacts"
	@echo "  make docs       - Generate documentation"

setup:
	cp .env.example .env
	mkdir -p temp/uploads
	mkdir -p logs
	mkdir -p models

install:
	cd backend && pip install -r requirements.txt && pip install -r requirements-dev.txt
	cd ../frontend && npm install

build:
	docker-compose build

up:
	docker-compose up -d

down:
	docker-compose down

logs:
	docker-compose logs -f

test-backend:
	cd backend && pytest tests/ -v --cov=app --cov-report=html

test-frontend:
	cd frontend && npm test

test: test-backend test-frontend

lint-backend:
	cd backend && flake8 app && mypy app

lint-frontend:
	cd frontend && npm run lint

lint: lint-backend lint-frontend

format-backend:
	cd backend && black app tests && isort app tests

format-frontend:
	cd frontend && npm run format

format: format-backend format-frontend

clean:
	rm -rf backend/build backend/dist backend/__pycache__
	rm -rf frontend/.next frontend/out
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	docker-compose down -v

db-migrate:
	docker-compose exec backend alembic upgrade head

db-reset:
	docker-compose exec backend alembic downgrade base
	docker-compose exec backend alembic upgrade head

docs:
	@echo "Documentation available in ./docs/"

dev-logs:
	docker-compose logs -f backend frontend worker-1
