"""Planner Service - AI-powered planning for daily and weekly schedules."""

from datetime import datetime, timedelta, date
from typing import Any, Dict, List, Optional

from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task
from app.models.calendar_event import CalendarEvent
from app.models.goal import Goal
from app.models.habit import Habit
from app.services.ai_service import ai_service


class PlannerService:
    """Generates daily and weekly plans using AI."""

    async def generate_daily_plan(
        self, db: AsyncSession, user_id: str, target_date: Optional[date] = None
    ) -> Dict[str, Any]:
        """Generate an optimized daily plan."""
        if target_date is None:
            target_date = datetime.utcnow().date()

        day_start = datetime.combine(target_date, datetime.min.time())
        day_end = day_start + timedelta(days=1)

        # Get today's tasks
        task_result = await db.execute(
            select(Task).where(
                and_(
                    Task.user_id == user_id,
                    Task.status != "done",
                )
            ).order_by(Task.priority.desc())
        )
        tasks = list(task_result.scalars().all())

        # Get today's events
        event_result = await db.execute(
            select(CalendarEvent).where(
                and_(
                    CalendarEvent.user_id == user_id,
                    CalendarEvent.start_time >= day_start,
                    CalendarEvent.start_time < day_end,
                )
            ).order_by(CalendarEvent.start_time)
        )
        events = list(event_result.scalars().all())

        tasks_data = [
            {
                "id": t.id,
                "title": t.title,
                "priority": t.priority,
                "due_date": t.due_date.isoformat() if t.due_date else None,
                "category": t.category,
            }
            for t in tasks[:15]
        ]

        events_data = [
            {
                "id": e.id,
                "title": e.title,
                "start_time": e.start_time.isoformat(),
                "end_time": e.end_time.isoformat(),
            }
            for e in events
        ]

        plan = await ai_service.generate_daily_plan(tasks_data, events_data)
        plan["date"] = target_date.isoformat()
        plan["task_count"] = len(tasks)
        plan["event_count"] = len(events)
        return plan

    async def generate_weekly_plan(
        self, db: AsyncSession, user_id: str, week_start: Optional[date] = None
    ) -> Dict[str, Any]:
        """Generate a weekly plan."""
        if week_start is None:
            today = datetime.utcnow().date()
            week_start = today - timedelta(days=today.weekday())

        week_end_dt = datetime.combine(week_start + timedelta(days=7), datetime.min.time())
        week_start_dt = datetime.combine(week_start, datetime.min.time())

        # Get pending tasks
        task_result = await db.execute(
            select(Task).where(
                and_(Task.user_id == user_id, Task.status != "done")
            ).order_by(Task.priority.desc()).limit(20)
        )
        tasks = list(task_result.scalars().all())

        # Get goals
        goal_result = await db.execute(
            select(Goal).where(
                and_(Goal.user_id == user_id, Goal.status == "active")
            )
        )
        goals = list(goal_result.scalars().all())

        # Get habits
        habit_result = await db.execute(
            select(Habit).where(Habit.user_id == user_id)
        )
        habits = list(habit_result.scalars().all())

        # Get events for the week
        event_result = await db.execute(
            select(CalendarEvent).where(
                and_(
                    CalendarEvent.user_id == user_id,
                    CalendarEvent.start_time >= week_start_dt,
                    CalendarEvent.start_time < week_end_dt,
                )
            ).order_by(CalendarEvent.start_time)
        )
        events = list(event_result.scalars().all())

        tasks_data = [
            {"id": t.id, "title": t.title, "priority": t.priority,
             "due_date": t.due_date.isoformat() if t.due_date else None}
            for t in tasks
        ]
        goals_data = [
            {"id": g.id, "title": g.title, "progress": g.progress}
            for g in goals
        ]
        habits_data = [
            {"id": h.id, "name": h.name, "frequency": h.frequency,
             "streak_current": h.streak_current}
            for h in habits
        ]
        events_data = [
            {"id": e.id, "title": e.title,
             "start_time": e.start_time.isoformat(), "end_time": e.end_time.isoformat()}
            for e in events
        ]

        plan = await ai_service.generate_weekly_plan(
            tasks_data, goals_data, habits_data, events_data
        )
        plan["week_start"] = week_start.isoformat()
        return plan

    async def suggest_focus_blocks(
        self, db: AsyncSession, user_id: str, target_date: Optional[date] = None
    ) -> List[Dict[str, Any]]:
        """Suggest focus blocks based on free time and task priorities."""
        if target_date is None:
            target_date = datetime.utcnow().date()

        day_start = datetime.combine(target_date, datetime.min.time()).replace(hour=9)
        day_end = datetime.combine(target_date, datetime.min.time()).replace(hour=17)

        # Get events for the day
        event_result = await db.execute(
            select(CalendarEvent).where(
                and_(
                    CalendarEvent.user_id == user_id,
                    CalendarEvent.start_time >= day_start,
                    CalendarEvent.end_time <= day_end,
                )
            ).order_by(CalendarEvent.start_time)
        )
        events = list(event_result.scalars().all())

        # Find free slots
        focus_blocks: List[Dict[str, Any]] = []
        current_time = day_start

        for event in events:
            if event.start_time > current_time:
                gap_minutes = int((event.start_time - current_time).total_seconds() / 60)
                if gap_minutes >= 60:  # Only suggest blocks of 60+ minutes
                    focus_blocks.append({
                        "start": current_time.strftime("%H:%M"),
                        "end": event.start_time.strftime("%H:%M"),
                        "duration_minutes": gap_minutes,
                        "suggestion": "Deep work block",
                    })
            current_time = max(current_time, event.end_time)

        if current_time < day_end:
            gap_minutes = int((day_end - current_time).total_seconds() / 60)
            if gap_minutes >= 60:
                focus_blocks.append({
                    "start": current_time.strftime("%H:%M"),
                    "end": day_end.strftime("%H:%M"),
                    "duration_minutes": gap_minutes,
                    "suggestion": "Focus block",
                })

        if not focus_blocks:
            focus_blocks = [
                {"start": "09:00", "end": "10:30", "duration_minutes": 90,
                 "suggestion": "Morning deep work"},
                {"start": "14:00", "end": "15:30", "duration_minutes": 90,
                 "suggestion": "Afternoon focus"},
            ]

        return focus_blocks

    async def get_next_actions(
        self, db: AsyncSession, user_id: str
    ) -> List[Dict[str, Any]]:
        """Get suggested next actions based on current context."""
        # Get highest priority pending tasks
        result = await db.execute(
            select(Task).where(
                and_(Task.user_id == user_id, Task.status == "todo")
            ).order_by(Task.priority.desc()).limit(5)
        )
        tasks = list(result.scalars().all())

        actions: List[Dict[str, Any]] = []
        for task in tasks:
            actions.append({
                "task_id": task.id,
                "title": task.title,
                "priority": task.priority,
                "reason": f"Priority: {task.priority}",
                "due_date": task.due_date.isoformat() if task.due_date else None,
            })

        return actions


# Singleton instance
planner_service = PlannerService()
