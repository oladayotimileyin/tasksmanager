"""Task Service - CRUD operations for tasks with AI-enhanced creation."""

import uuid
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate
from app.services.ai_service import ai_service


class TaskService:
    """Handles task CRUD operations and AI-powered task creation."""

    async def create_task(self, db: AsyncSession, user_id: str, task_data: TaskCreate) -> Task:
        """Create a new task from structured input."""
        task = Task(
            id=str(uuid.uuid4()),
            user_id=user_id,
            title=task_data.title,
            description=task_data.description,
            status=task_data.status,
            priority=task_data.priority,
            due_date=task_data.due_date,
            category=task_data.category,
            project_id=task_data.project_id,
            ai_generated=task_data.ai_generated,
            recurrence_rule=task_data.recurrence_rule,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        db.add(task)
        await db.commit()
        await db.refresh(task)
        return task

    async def create_task_from_ai(
        self, db: AsyncSession, user_id: str, natural_language_input: str
    ) -> Task:
        """Create a task from natural language using AI parsing."""
        parsed = await ai_service.parse_task_from_text(natural_language_input)

        due_date = None
        if parsed.get("due_date"):
            try:
                due_date = datetime.fromisoformat(parsed["due_date"])
            except (ValueError, TypeError):
                due_date = None

        task = Task(
            id=str(uuid.uuid4()),
            user_id=user_id,
            title=parsed.get("title", natural_language_input),
            description=parsed.get("description"),
            status="todo",
            priority=parsed.get("priority", "medium"),
            due_date=due_date,
            category=parsed.get("category"),
            ai_generated=True,
            recurrence_rule=parsed.get("recurrence_rule"),
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        db.add(task)
        await db.commit()
        await db.refresh(task)
        return task

    async def get_tasks(
        self, db: AsyncSession, user_id: str, filters: Optional[Dict[str, Any]] = None
    ) -> List[Task]:
        """Get tasks for a user with optional filters."""
        query = select(Task).where(Task.user_id == user_id)

        if filters:
            if filters.get("status"):
                query = query.where(Task.status == filters["status"])
            if filters.get("priority"):
                query = query.where(Task.priority == filters["priority"])
            if filters.get("project_id"):
                query = query.where(Task.project_id == filters["project_id"])
            if filters.get("category"):
                query = query.where(Task.category == filters["category"])
            if filters.get("due_date_from"):
                query = query.where(Task.due_date >= filters["due_date_from"])
            if filters.get("due_date_to"):
                query = query.where(Task.due_date <= filters["due_date_to"])

        query = query.order_by(Task.created_at.desc())
        result = await db.execute(query)
        return list(result.scalars().all())

    async def get_task(self, db: AsyncSession, user_id: str, task_id: str) -> Optional[Task]:
        """Get a single task by ID."""
        result = await db.execute(
            select(Task).where(and_(Task.id == task_id, Task.user_id == user_id))
        )
        return result.scalar_one_or_none()

    async def update_task(
        self, db: AsyncSession, user_id: str, task_id: str, update_data: TaskUpdate
    ) -> Optional[Task]:
        """Update a task."""
        task = await self.get_task(db, user_id, task_id)
        if not task:
            return None

        update_dict = update_data.model_dump(exclude_unset=True)
        for field, value in update_dict.items():
            setattr(task, field, value)
        task.updated_at = datetime.utcnow()

        await db.commit()
        await db.refresh(task)
        return task

    async def delete_task(self, db: AsyncSession, user_id: str, task_id: str) -> bool:
        """Delete a task."""
        task = await self.get_task(db, user_id, task_id)
        if not task:
            return False
        await db.delete(task)
        await db.commit()
        return True

    async def get_today_tasks(self, db: AsyncSession, user_id: str) -> List[Task]:
        """Get tasks due today."""
        today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        today_end = today_start + timedelta(days=1)
        result = await db.execute(
            select(Task).where(
                and_(
                    Task.user_id == user_id,
                    Task.due_date >= today_start,
                    Task.due_date < today_end,
                    Task.status != "done",
                )
            ).order_by(Task.due_date)
        )
        return list(result.scalars().all())

    async def get_overdue_tasks(self, db: AsyncSession, user_id: str) -> List[Task]:
        """Get overdue tasks."""
        now = datetime.utcnow()
        result = await db.execute(
            select(Task).where(
                and_(
                    Task.user_id == user_id,
                    Task.due_date < now,
                    Task.status != "done",
                )
            ).order_by(Task.due_date)
        )
        return list(result.scalars().all())

    async def auto_prioritize(self, db: AsyncSession, user_id: str) -> List[Task]:
        """Run AI prioritization on all pending tasks."""
        tasks = await self.get_tasks(db, user_id, {"status": "todo"})
        if not tasks:
            return []

        tasks_dicts = [
            {
                "id": t.id,
                "title": t.title,
                "due_date": t.due_date.isoformat() if t.due_date else None,
                "priority": t.priority,
                "category": t.category,
            }
            for t in tasks
        ]

        prioritized = await ai_service.prioritize_tasks(tasks_dicts)

        # Update task priorities based on AI recommendations
        priority_map = {"Q1": "urgent", "Q2": "high", "Q3": "medium", "Q4": "low"}
        for p_task in prioritized:
            task_id = p_task.get("id")
            quadrant = p_task.get("quadrant")
            if task_id and quadrant:
                for task in tasks:
                    if task.id == task_id:
                        new_priority = priority_map.get(quadrant, task.priority)
                        task.priority = new_priority
                        task.updated_at = datetime.utcnow()
                        break

        await db.commit()
        return tasks


# Singleton instance
task_service = TaskService()
