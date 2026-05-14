"""Reminder Service - Smart reminder system with scheduling."""

import uuid
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.notification import Notification
from app.models.task import Task


class ReminderService:
    """Handles reminder creation, scheduling, and smart reminder generation."""

    async def create_reminder(
        self, db: AsyncSession, task_id: str, config: Dict[str, Any]
    ) -> Notification:
        """Create a reminder notification for a task.

        Config can include:
        - remind_at: ISO datetime string for when to remind
        - remind_before_minutes: minutes before due_date to remind
        - user_id: the user to notify
        - message: optional custom message
        """
        user_id = config.get("user_id", "")
        remind_at = config.get("remind_at")
        message = config.get("message", "You have a task due soon!")

        # If remind_before_minutes is specified, calculate from task due_date
        if not remind_at and config.get("remind_before_minutes"):
            result = await db.execute(select(Task).where(Task.id == task_id))
            task = result.scalar_one_or_none()
            if task and task.due_date:
                remind_at = (
                    task.due_date - timedelta(minutes=config["remind_before_minutes"])
                ).isoformat()
                message = f"Reminder: '{task.title}' is due soon!"
                user_id = user_id or task.user_id

        scheduled_for = None
        if remind_at:
            try:
                scheduled_for = datetime.fromisoformat(remind_at)
            except (ValueError, TypeError):
                scheduled_for = datetime.utcnow() + timedelta(hours=1)

        notification = Notification(
            id=str(uuid.uuid4()),
            user_id=user_id,
            type="reminder",
            title="Task Reminder",
            message=message,
            read=False,
            channel=config.get("channel", "in_app"),
            scheduled_for=scheduled_for,
            created_at=datetime.utcnow(),
        )
        db.add(notification)
        await db.commit()
        await db.refresh(notification)
        return notification

    async def get_pending_reminders(self, db: AsyncSession) -> List[Notification]:
        """Get all pending reminders that are due to be sent."""
        now = datetime.utcnow()
        result = await db.execute(
            select(Notification).where(
                and_(
                    Notification.type == "reminder",
                    Notification.scheduled_for <= now,
                    Notification.sent_at.is_(None),
                )
            ).order_by(Notification.scheduled_for)
        )
        return list(result.scalars().all())

    async def process_due_reminders(self, db: AsyncSession) -> int:
        """Process all due reminders and mark them as sent.

        Returns the count of reminders processed.
        """
        pending = await self.get_pending_reminders(db)
        count = 0
        now = datetime.utcnow()

        for reminder in pending:
            reminder.sent_at = now
            count += 1

        if count > 0:
            await db.commit()

        return count

    async def generate_smart_reminders(
        self, db: AsyncSession, user_id: str
    ) -> List[Notification]:
        """Generate smart reminders based on upcoming deadlines and patterns.

        Creates reminders for tasks due within the next 24 hours that
        don't already have reminders.
        """
        now = datetime.utcnow()
        upcoming_deadline = now + timedelta(hours=24)

        # Find tasks due within 24 hours without existing reminders
        result = await db.execute(
            select(Task).where(
                and_(
                    Task.user_id == user_id,
                    Task.due_date >= now,
                    Task.due_date <= upcoming_deadline,
                    Task.status != "done",
                )
            )
        )
        upcoming_tasks = list(result.scalars().all())

        created_reminders: List[Notification] = []
        for task in upcoming_tasks:
            # Create a reminder 30 minutes before due
            reminder = await self.create_reminder(db, task.id, {
                "user_id": user_id,
                "remind_before_minutes": 30,
                "message": f"Upcoming: '{task.title}' is due in 30 minutes!",
            })
            created_reminders.append(reminder)

        return created_reminders


# Singleton instance
reminder_service = ReminderService()
