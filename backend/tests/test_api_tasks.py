"""Tests for Task API endpoints."""

import pytest
import pytest_asyncio
from fastapi.testclient import TestClient
from sqlalchemy import StaticPool
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker

from app.db.base import Base
from app.db.session import get_db
from app.main import app


@pytest_asyncio.fixture
async def api_db():
    """Create a fresh async test database."""
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    session_factory = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    async def override_get_db():
        async with session_factory() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.clear()
    await engine.dispose()


class TestTasksAPI:
    """Test task API endpoints."""

    @pytest.mark.asyncio
    async def test_list_tasks_empty(self, api_db):
        """Test listing tasks returns empty list."""
        with TestClient(app) as client:
            response = client.get("/api/v1/tasks/")
            assert response.status_code == 200
            assert response.json() == []

    @pytest.mark.asyncio
    async def test_create_task(self, api_db):
        """Test creating a task via API."""
        with TestClient(app) as client:
            response = client.post("/api/v1/tasks/", json={
                "title": "API Test Task",
                "description": "Created via API test",
                "priority": "high",
                "status": "todo",
            })
            assert response.status_code == 201
            data = response.json()
            assert data["title"] == "API Test Task"
            assert data["priority"] == "high"
            assert data["id"] is not None

    @pytest.mark.asyncio
    async def test_create_and_get_task(self, api_db):
        """Test creating and retrieving a task."""
        with TestClient(app) as client:
            # Create
            create_resp = client.post("/api/v1/tasks/", json={
                "title": "Retrieve Me",
            })
            assert create_resp.status_code == 201
            task_id = create_resp.json()["id"]

            # Get
            get_resp = client.get(f"/api/v1/tasks/{task_id}")
            assert get_resp.status_code == 200
            assert get_resp.json()["title"] == "Retrieve Me"

    @pytest.mark.asyncio
    async def test_update_task(self, api_db):
        """Test updating a task."""
        with TestClient(app) as client:
            # Create
            create_resp = client.post("/api/v1/tasks/", json={
                "title": "Original",
            })
            task_id = create_resp.json()["id"]

            # Update
            update_resp = client.put(f"/api/v1/tasks/{task_id}", json={
                "title": "Modified",
                "priority": "urgent",
            })
            assert update_resp.status_code == 200
            assert update_resp.json()["title"] == "Modified"
            assert update_resp.json()["priority"] == "urgent"

    @pytest.mark.asyncio
    async def test_delete_task(self, api_db):
        """Test deleting a task."""
        with TestClient(app) as client:
            # Create
            create_resp = client.post("/api/v1/tasks/", json={
                "title": "Delete Me",
            })
            task_id = create_resp.json()["id"]

            # Delete
            delete_resp = client.delete(f"/api/v1/tasks/{task_id}")
            assert delete_resp.status_code == 204

            # Verify gone
            get_resp = client.get(f"/api/v1/tasks/{task_id}")
            assert get_resp.status_code == 404

    @pytest.mark.asyncio
    async def test_get_task_not_found(self, api_db):
        """Test getting non-existent task returns 404."""
        with TestClient(app) as client:
            response = client.get("/api/v1/tasks/non-existent-id")
            assert response.status_code == 404

    @pytest.mark.asyncio
    async def test_create_task_from_ai(self, api_db):
        """Test creating a task from natural language."""
        with TestClient(app) as client:
            response = client.post("/api/v1/tasks/ai", json={
                "text": "Remind me to call the dentist tomorrow"
            })
            assert response.status_code == 201
            data = response.json()
            assert data["ai_generated"] is True
            assert len(data["title"]) > 0

    @pytest.mark.asyncio
    async def test_create_task_from_ai_no_text(self, api_db):
        """Test AI task creation requires text field."""
        with TestClient(app) as client:
            response = client.post("/api/v1/tasks/ai", json={})
            assert response.status_code == 400

    @pytest.mark.asyncio
    async def test_today_tasks(self, api_db):
        """Test getting today's tasks."""
        with TestClient(app) as client:
            response = client.get("/api/v1/tasks/today")
            assert response.status_code == 200
            assert isinstance(response.json(), list)

    @pytest.mark.asyncio
    async def test_prioritize_tasks(self, api_db):
        """Test task prioritization endpoint."""
        with TestClient(app) as client:
            response = client.post("/api/v1/tasks/prioritize")
            assert response.status_code == 200
            assert "count" in response.json()


class TestHealthEndpoint:
    """Test health check endpoint."""

    @pytest.mark.asyncio
    async def test_health_check(self, api_db):
        """Test health endpoint returns healthy status."""
        with TestClient(app) as client:
            response = client.get("/health")
            assert response.status_code == 200
            assert response.json()["status"] == "healthy"
