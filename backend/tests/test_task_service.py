"""Tests for Task Service."""

import pytest
import pytest_asyncio
from datetime import datetime, timedelta

from sqlalchemy import StaticPool
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker

from app.db.base import Base
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate
from app.services.task_service import TaskService


@pytest_asyncio.fixture
async def task_db():
    """Create a fresh async test database for task service tests."""
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    session_factory = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    async with session_factory() as session:
        yield session

    await engine.dispose()


@pytest.fixture
def service():
    return TaskService()


USER_ID = "test-user-001"


class TestTaskServiceCRUD:
    """Test task CRUD operations."""

    @pytest.mark.asyncio
    async def test_create_task(self, task_db, service):
        """Test creating a task."""
        task_data = TaskCreate(
            title="Test Task",
            description="A test task",
            priority="high",
            status="todo",
        )
        task = await service.create_task(task_db, USER_ID, task_data)
        assert task.id is not None
        assert task.title == "Test Task"
        assert task.priority == "high"
        assert task.user_id == USER_ID
        assert task.status == "todo"

    @pytest.mark.asyncio
    async def test_get_task(self, task_db, service):
        """Test getting a task by ID."""
        task_data = TaskCreate(title="Find Me")
        created = await service.create_task(task_db, USER_ID, task_data)

        found = await service.get_task(task_db, USER_ID, created.id)
        assert found is not None
        assert found.title == "Find Me"

    @pytest.mark.asyncio
    async def test_get_task_not_found(self, task_db, service):
        """Test getting a non-existent task."""
        found = await service.get_task(task_db, USER_ID, "non-existent-id")
        assert found is None

    @pytest.mark.asyncio
    async def test_get_task_wrong_user(self, task_db, service):
        """Test that users cannot access each others tasks."""
        task_data = TaskCreate(title="Private Task")
        created = await service.create_task(task_db, USER_ID, task_data)

        found = await service.get_task(task_db, "other-user", created.id)
        assert found is None

    @pytest.mark.asyncio
    async def test_update_task(self, task_db, service):
        """Test updating a task."""
        task_data = TaskCreate(title="Original Title")
        created = await service.create_task(task_db, USER_ID, task_data)

        update_data = TaskUpdate(title="Updated Title", priority="urgent")
        updated = await service.update_task(task_db, USER_ID, created.id, update_data)
        assert updated is not None
        assert updated.title == "Updated Title"
        assert updated.priority == "urgent"

    @pytest.mark.asyncio
    async def test_update_task_not_found(self, task_db, service):
        """Test updating a non-existent task."""
        update_data = TaskUpdate(title="New Title")
        result = await service.update_task(task_db, USER_ID, "non-existent", update_data)
        assert result is None

    @pytest.mark.asyncio
    async def test_delete_task(self, task_db, service):
        """Test deleting a task."""
        task_data = TaskCreate(title="Delete Me")
        created = await service.create_task(task_db, USER_ID, task_data)

        deleted = await service.delete_task(task_db, USER_ID, created.id)
        assert deleted is True

        found = await service.get_task(task_db, USER_ID, created.id)
        assert found is None

    @pytest.mark.asyncio
    async def test_delete_task_not_found(self, task_db, service):
        """Test deleting a non-existent task."""
        deleted = await service.delete_task(task_db, USER_ID, "non-existent")
        assert deleted is False

    @pytest.mark.asyncio
    async def test_get_tasks_with_filters(self, task_db, service):
        """Test listing tasks with status filter."""
        await service.create_task(task_db, USER_ID, TaskCreate(title="Task 1", status="todo"))
        await service.create_task(task_db, USER_ID, TaskCreate(title="Task 2", status="done"))
        await service.create_task(task_db, USER_ID, TaskCreate(title="Task 3", status="todo"))

        todo_tasks = await service.get_tasks(task_db, USER_ID, {"status": "todo"})
        assert len(todo_tasks) == 2
        assert all(t.status == "todo" for t in todo_tasks)

    @pytest.mark.asyncio
    async def test_get_tasks_no_filter(self, task_db, service):
        """Test listing all tasks."""
        await service.create_task(task_db, USER_ID, TaskCreate(title="Task A"))
        await service.create_task(task_db, USER_ID, TaskCreate(title="Task B"))

        all_tasks = await service.get_tasks(task_db, USER_ID)
        assert len(all_tasks) == 2


class TestTaskServiceAI:
    """Test AI-enhanced task operations."""

    @pytest.mark.asyncio
    async def test_create_task_from_ai(self, task_db, service):
        """Test creating a task from natural language."""
        task = await service.create_task_from_ai(
            task_db, USER_ID, "Remind me to buy groceries tomorrow"
        )
        assert task.id is not None
        assert task.ai_generated is True
        assert task.user_id == USER_ID
        assert len(task.title) > 0

    @pytest.mark.asyncio
    async def test_create_task_from_ai_with_priority(self, task_db, service):
        """Test AI task creation detects priority."""
        task = await service.create_task_from_ai(
            task_db, USER_ID, "urgent: finish the quarterly report ASAP"
        )
        assert task.ai_generated is True
        assert task.priority == "urgent"

    @pytest.mark.asyncio
    async def test_auto_prioritize_empty(self, task_db, service):
        """Test auto-prioritize with no tasks."""
        result = await service.auto_prioritize(task_db, USER_ID)
        assert result == []

    @pytest.mark.asyncio
    async def test_auto_prioritize_with_tasks(self, task_db, service):
        """Test auto-prioritize updates task priorities."""
        await service.create_task(task_db, USER_ID, TaskCreate(title="Low task", priority="low"))
        await service.create_task(task_db, USER_ID, TaskCreate(title="High task", priority="high"))

        result = await service.auto_prioritize(task_db, USER_ID)
        assert len(result) == 2
