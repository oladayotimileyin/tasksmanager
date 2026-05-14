# Local Development Setup

## Prerequisites

- Node.js 20 or later
- Python 3.9 or later
- pnpm 11 or later
- Docker and Docker Compose
- Git

## Quick Start

### 1. Clone the Repository

```bash
git clone <repository-url>
cd tasksmanager
```

### 2. Environment Configuration

Copy the environment files:

```bash
cp .env.example .env
cp frontend/.env.example frontend/.env.local
cp backend/.env.example backend/.env
```

Edit each `.env` file with your configuration values. See individual setup guides for API keys:
- [Gemini API Setup](gemini-setup.md)
- [Google Calendar Setup](google-calendar-setup.md)

### 3. Option A: Docker (Recommended)

Start all services with Docker:

```bash
make docker-up
```

This will start:
- Frontend at http://localhost:3000
- Backend at http://localhost:8000
- PostgreSQL at localhost:5432
- Redis at localhost:6379

### 3. Option B: Manual Setup

#### Start Infrastructure

```bash
docker compose up -d postgres redis
```

#### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend

```bash
cd frontend
pnpm install
pnpm dev
```

### 4. Verify Setup

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/health
- API Docs: http://localhost:8000/docs

## Database Migrations

Create a new migration:

```bash
cd backend
alembic revision --autogenerate -m "description of changes"
```

Apply migrations:

```bash
cd backend
alembic upgrade head
```

## Common Commands

Use the Makefile for common operations:

```bash
make dev          # Start all services for development
make build        # Build frontend
make test         # Run all tests
make docker-up    # Start Docker services
make docker-down  # Stop Docker services
make db-migrate   # Apply database migrations
make lint         # Run linters
make clean        # Clean build artifacts
```
