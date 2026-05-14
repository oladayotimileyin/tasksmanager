"""Pytest configuration and shared fixtures."""

import os

# Set DEBUG=True for test environment before importing app modules
os.environ.setdefault("DEBUG", "true")

import pytest
import pytest_asyncio
from typing import AsyncGenerator
from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient
from sqlalchemy import StaticPool
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker

from app.db.base import Base
from app.db.session import get_db
from app.main import app


@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"


@pytest_asyncio.fixture
async def async_db_engine():
    """Create async test database engine."""
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()


@pytest_asyncio.fixture
async def db_session(async_db_engine) -> AsyncGenerator[AsyncSession, None]:
    """Create async test database session."""
    session_factory = async_sessionmaker(
        async_db_engine, class_=AsyncSession, expire_on_commit=False
    )
    async with session_factory() as session:
        yield session
        await session.rollback()


@pytest.fixture
def client(db_session):
    """Create FastAPI test client with overridden DB dependency."""

    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture
def mock_ai_service():
    """Mock the AI service to avoid real API calls."""
    with patch("app.services.ai_service.ai_service") as mock:
        mock._available = False
        mock.parse_task_from_text = AsyncMock(return_value={
            "title": "Follow up with John",
            "description": None,
            "due_date": None,
            "priority": "medium",
            "category": "work",
            "recurrence_rule": None,
        })
        mock.prioritize_tasks = AsyncMock(return_value=[
            {"id": "1", "title": "Task 1", "quadrant": "Q1", "priority_score": 0.9},
        ])
        mock.process_voice_command = AsyncMock(return_value={
            "intent": "create_task",
            "data": {"title": "Test task"},
            "response_text": "I'll create that task for you.",
        })
        mock.generate_daily_plan = AsyncMock(return_value={
            "time_blocks": [],
            "focus_blocks": [],
            "breaks": [],
            "recommendations": ["Focus on high-priority tasks"],
        })
        mock.chat = AsyncMock(return_value="I can help you with that!")
        yield mock


@pytest.fixture
def test_user_id():
    """Return a test user ID."""
    return "dev-user-001"
