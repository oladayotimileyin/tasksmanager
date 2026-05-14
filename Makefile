.PHONY: dev build test docker-up docker-down frontend-dev backend-dev install lint clean

# Development
dev:
	@echo "Starting all services..."
	docker compose up -d postgres redis
	@echo "Starting backend..."
	$(MAKE) backend-dev &
	@echo "Starting frontend..."
	$(MAKE) frontend-dev

frontend-dev:
	cd frontend && pnpm dev

backend-dev:
	cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Install dependencies
install:
	cd frontend && pnpm install
	cd backend && pip install -r requirements.txt

# Build
build:
	cd frontend && pnpm build
	@echo "Frontend built successfully"

# Test
test:
	cd frontend && pnpm test --passWithNoTests
	cd backend && pytest

# Docker
docker-up:
	docker compose up -d

docker-down:
	docker compose down

docker-build:
	docker compose build

# Database
db-migrate:
	cd backend && alembic upgrade head

db-revision:
	cd backend && alembic revision --autogenerate -m "$(msg)"

# Lint
lint:
	cd frontend && pnpm lint
	cd backend && python -m flake8 app/

# Clean
clean:
	rm -rf frontend/.next frontend/node_modules
	rm -rf backend/__pycache__ backend/.pytest_cache
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
